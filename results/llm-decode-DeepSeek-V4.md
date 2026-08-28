# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e ppu_m890p ppu_m890l ppu_m530 --model deepseek-ai/DeepSeek-V4 --best-parallel --wordy --quant best --db-mode sol empirical --tpot-slo 50 --isl 4000 32000 64000 --osl 200 --report results/llm-decode-DeepSeek-V4.md
```
# 紧凑汇总

> **模型**:deepseek-ai/DeepSeek-V4  **量化**:`nvfp4`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `rtx_pro_6000` | `SOL` | 1/8/8 | 1 | **46** | 0.3% | 0.58x | 1 | **45** | 0.3% | 0.58x | 1 | **44** | 0.3% | 0.57x |
| `l20` | `SOL` | 1/8/8 | 1 | **17** | 0.4% | 0.21x | 1 | **16** | 0.4% | 0.21x | 1 | **16** | 0.4% | 0.21x |
| `mi308x` | `SOL` | 1/8/8 | 1 | **102** | 2.6% | 1.29x | 1 | **101** | 2.6% | 1.29x | 1 | **100** | 2.6% | 1.29x |
| `ascend_950pr` | `SOL` | 1/4/4 | 1 | **46** | 0.4% | 0.59x | 1 | **46** | 0.4% | 0.58x | 1 | **45** | 0.4% | 0.58x |
| `ppu_m890l` | `SOL` | 1/64/64 | 65 | **1307** | 17.6% | 16.55x | 53 | **1071** | 16.3% | 13.68x | 44 | **889** | 15.1% | 11.47x |
| `b300_sxm` | `SOL` | 1/8/8 | 156 | **3130** | 4.5% | 39.62x | 123 | **2474** | 3.7% | 31.59x | 100 | **2001** | 3.0% | 25.82x |
| `rtx_pro_5000` | `SOL` | 1/8/8 | 1 | **39** | 0.4% | 0.49x | 1 | **38** | 0.4% | 0.49x | 1 | **37** | 0.4% | 0.48x |
| `rtx4090` | `SOL` | 1/8/8 | 1 | **19** | 0.3% | 0.24x | 1 | **19** | 0.3% | 0.24x | 1 | **19** | 0.3% | 0.24x |
| `mi355x` | `SOL` | 1/8/8 | 150 | **3005** | 4.9% | 38.04x | 119 | **2393** | 4.0% | 30.57x | 97 | **1946** | 3.4% | 25.11x |
| `h20_96gb` | `SOL` | 1/8/8 | 1 | **79** | 2.8% | 1.00x | 1 | **78** | 2.8% | 1.00x | 1 | **78** | 2.8% | 1.00x |
| `rtx4090_48gb` | `SOL` | 1/8/8 | 1 | **19** | 0.3% | 0.24x | 1 | **19** | 0.3% | 0.24x | 1 | **19** | 0.3% | 0.24x |
| `ppu_m890p` | `SOL` | 1/64/64 | 65 | **1307** | 16.2% | 16.55x | 53 | **1071** | 15.1% | 13.68x | 44 | **889** | 14.0% | 11.47x |
| `h800_sxm` | `SOL` | 1/8/8 | 1 | **64** | 0.3% | 0.82x | 1 | **64** | 0.3% | 0.82x | 1 | **63** | 0.3% | 0.82x |
| `h100_sxm` | `SOL` | 1/8/8 | 1 | **65** | 0.3% | 0.82x | 1 | **64** | 0.3% | 0.82x | 1 | **63** | 0.3% | 0.82x |
| `ppu_m530` | `SOL` | 1/64/64 | 38 | **761** | 12.8% | 9.64x | 31 | **630** | 11.8% | 8.05x | 26 | **529** | 10.9% | 6.83x |
| `rtx5090` | `SOL` | 1/8/8 | 1 | **51** | 0.4% | 0.65x | 1 | **51** | 0.4% | 0.65x | 1 | **50** | 0.4% | 0.65x |
| `h20` | `SOL` | 1/8/8 | 1 | **79** | 2.8% | 1.00x | 1 | **78** | 2.8% | 1.00x | 1 | **78** | 2.8% | 1.00x |
| `h200_sxm` | `SOL` | 1/8/8 | 1 | **92** | 0.5% | 1.17x | 1 | **92** | 0.5% | 1.17x | 1 | **91** | 0.5% | 1.17x |
| `b200_sxm` | `SOL` | 1/8/8 | 156 | **3130** | 6.1% | 39.62x | 123 | **2474** | 5.0% | 31.59x | 100 | **2001** | 4.1% | 25.82x |
| `gb300` | `SOL` | 1/64/64 | 140 | **2816** | 3.0% | 35.66x | 119 | **2395** | 2.9% | 30.59x | 102 | **2046** | 2.9% | 26.40x |
| `gb200` | `SOL` | 1/64/64 | 140 | **2816** | 4.1% | 35.66x | 119 | **2395** | 4.1% | 30.59x | 102 | **2046** | 4.0% | 26.40x |
| `b300_sxm` | `EMPIRICAL` | 1/8/8 | 77 | **1550** | 1.8% | 30.54x | 61 | **1225** | 1.4% | 24.37x | 49 | **986** | 1.2% | 19.82x |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 77 | **1550** | 2.4% | 30.54x | 61 | **1225** | 2.0% | 24.37x | 49 | **986** | 1.6% | 19.82x |
| `h20` | `EMPIRICAL` | 1/8/8 | 1 | **51** | 1.9% | 1.00x | 1 | **50** | 1.9% | 1.00x | 1 | **50** | 1.9% | 1.00x |
| `gb200` | `EMPIRICAL` | 1/64/64 | 85 | **1711** | 2.8% | 33.71x | 71 | **1436** | 2.7% | 28.57x | 60 | **1214** | 2.6% | 24.42x |
| `gb300` | `EMPIRICAL` | 1/64/64 | 85 | **1711** | 2.0% | 33.71x | 71 | **1436** | 1.9% | 28.57x | 60 | **1214** | 1.8% | 24.42x |
| `h20_96gb` | `EMPIRICAL` | 1/8/8 | 1 | **51** | 1.9% | 1.00x | 1 | **50** | 1.9% | 1.00x | 1 | **50** | 1.9% | 1.00x |
| `h100_sxm` | `EMPIRICAL` | 1/8/8 | 1 | **42** | 0.2% | 0.83x | 1 | **42** | 0.2% | 0.83x | 1 | **41** | 0.2% | 0.83x |
| `ppu_m890p` | `EMPIRICAL` | 1/64/64 | 35 | **711** | 9.2% | 14.02x | 28 | **569** | 7.8% | 11.31x | 23 | **468** | 6.9% | 9.42x |
| `l20` | `EMPIRICAL` | 1/8/8 | 1 | **11** | 0.3% | 0.22x | 1 | **11** | 0.3% | 0.22x | 1 | **11** | 0.3% | 0.22x |
| `h800_sxm` | `EMPIRICAL` | 1/8/8 | 1 | **42** | 0.2% | 0.83x | 1 | **41** | 0.2% | 0.83x | 1 | **41** | 0.2% | 0.83x |
| `mi355x` | `EMPIRICAL` | 1/8/8 | 75 | **1510** | 2.0% | 29.75x | 60 | **1202** | 1.7% | 23.92x | 48 | **968** | 1.4% | 19.46x |
| `ascend_950pr` | `EMPIRICAL` | 1/4/4 | 1 | **30** | 0.3% | 0.59x | 1 | **30** | 0.3% | 0.59x | 1 | **29** | 0.3% | 0.59x |
| `h200_sxm` | `EMPIRICAL` | 1/8/8 | 1 | **59** | 0.3% | 1.16x | 1 | **58** | 0.3% | 1.16x | 1 | **58** | 0.3% | 1.16x |
| `mi308x` | `EMPIRICAL` | 1/8/8 | 1 | **64** | 1.7% | 1.27x | 1 | **64** | 1.7% | 1.27x | 1 | **63** | 1.7% | 1.27x |
| `rtx5090` | `EMPIRICAL` | 1/8/8 | 1 | **33** | 0.3% | 0.65x | 1 | **33** | 0.3% | 0.65x | 1 | **32** | 0.3% | 0.65x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/8/8 | 1 | **13** | 0.2% | 0.26x | 1 | **13** | 0.2% | 0.26x | 1 | **13** | 0.2% | 0.26x |
| `rtx4090` | `EMPIRICAL` | 1/8/8 | 1 | **13** | 0.2% | 0.26x | 1 | **13** | 0.2% | 0.26x | 1 | **13** | 0.2% | 0.26x |
| `ppu_m530` | `EMPIRICAL` | 1/64/64 | 19 | **386** | 6.9% | 7.60x | 15 | **308** | 5.8% | 6.14x | 13 | **261** | 5.3% | 5.26x |
| `ppu_m890l` | `EMPIRICAL` | 1/64/64 | 35 | **711** | 10.0% | 14.02x | 28 | **569** | 8.5% | 11.31x | 23 | **468** | 7.5% | 9.42x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/8/8 | 1 | **25** | 0.3% | 0.50x | 1 | **25** | 0.3% | 0.49x | 1 | **24** | 0.3% | 0.49x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/8/8 | 1 | **30** | 0.2% | 0.58x | 1 | **29** | 0.2% | 0.58x | 1 | **29** | 0.2% | 0.58x |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (decode)

> **模型**:deepseek-ai/DeepSeek-V4  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`nvfp4` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TPOT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TPOT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TPOT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `rtx_pro_6000` | `SOL` | 1 | 21.9 ms | **46** | 1 | 22.2 ms | **45** | 1 | 22.5 ms | **44** |
| `l20` | `SOL` | 1 | 60.4 ms | **17** | 1 | 61.0 ms | **16** | 1 | 61.6 ms | **16** |
| `mi308x` | `SOL` | 1 | 9.8 ms | **102** | 1 | 9.9 ms | **101** | 1 | 10.0 ms | **100** |
| `ascend_950pr` | `SOL` | 1 | 21.6 ms | **46** | 1 | 21.9 ms | **46** | 1 | 22.2 ms | **45** |
| `ppu_m890l` | `SOL` | 65 | 49.7 ms | **1307** | 53 | 49.5 ms | **1071** | 44 | 49.5 ms | **889** |
| `b300_sxm` | `SOL` | 156 | 49.8 ms | **3130** | 123 | 49.7 ms | **2474** | 100 | 50.0 ms | **2001** |
| `rtx_pro_5000` | `SOL` | 1 | 26.0 ms | **39** | 1 | 26.3 ms | **38** | 1 | 26.7 ms | **37** |
| `rtx4090` | `SOL` | 1 | 51.8 ms | **19** | 1 | 52.3 ms | **19** | 1 | 52.8 ms | **19** |
| `mi355x` | `SOL` | 150 | 49.9 ms | **3005** | 119 | 49.7 ms | **2393** | 97 | 49.8 ms | **1946** |
| `h20_96gb` | `SOL` | 1 | 12.7 ms | **79** | 1 | 12.8 ms | **78** | 1 | 12.9 ms | **78** |
| `rtx4090_48gb` | `SOL` | 1 | 51.8 ms | **19** | 1 | 52.3 ms | **19** | 1 | 52.8 ms | **19** |
| `ppu_m890p` | `SOL` | 65 | 49.7 ms | **1307** | 53 | 49.5 ms | **1071** | 44 | 49.5 ms | **889** |
| `h800_sxm` | `SOL` | 1 | 15.5 ms | **64** | 1 | 15.7 ms | **64** | 1 | 15.8 ms | **63** |
| `h100_sxm` | `SOL` | 1 | 15.5 ms | **65** | 1 | 15.6 ms | **64** | 1 | 15.8 ms | **63** |
| `ppu_m530` | `SOL` | 38 | 49.9 ms | **761** | 31 | 49.2 ms | **630** | 26 | 49.1 ms | **529** |
| `rtx5090` | `SOL` | 1 | 19.4 ms | **51** | 1 | 19.7 ms | **51** | 1 | 20.0 ms | **50** |
| `h20` | `SOL` | 1 | 12.7 ms | **79** | 1 | 12.8 ms | **78** | 1 | 12.9 ms | **78** |
| `h200_sxm` | `SOL` | 1 | 10.8 ms | **92** | 1 | 10.9 ms | **92** | 1 | 11.0 ms | **91** |
| `b200_sxm` | `SOL` | 156 | 49.8 ms | **3130** | 123 | 49.7 ms | **2474** | 100 | 50.0 ms | **2001** |
| `gb300` | `SOL` | 140 | 49.7 ms | **2816** | 119 | 49.7 ms | **2395** | 102 | 49.8 ms | **2046** |
| `gb200` | `SOL` | 140 | 49.7 ms | **2816** | 119 | 49.7 ms | **2395** | 102 | 49.8 ms | **2046** |
| `b300_sxm` | `EMPIRICAL` | 77 | 49.7 ms | **1550** | 61 | 49.8 ms | **1225** | 49 | 49.7 ms | **986** |
| `b200_sxm` | `EMPIRICAL` | 77 | 49.7 ms | **1550** | 61 | 49.8 ms | **1225** | 49 | 49.7 ms | **986** |
| `h20` | `EMPIRICAL` | 1 | 19.7 ms | **51** | 1 | 19.9 ms | **50** | 1 | 20.1 ms | **50** |
| `gb200` | `EMPIRICAL` | 85 | 49.7 ms | **1711** | 71 | 49.4 ms | **1436** | 60 | 49.4 ms | **1214** |
| `gb300` | `EMPIRICAL` | 85 | 49.7 ms | **1711** | 71 | 49.4 ms | **1436** | 60 | 49.4 ms | **1214** |
| `h20_96gb` | `EMPIRICAL` | 1 | 19.7 ms | **51** | 1 | 19.9 ms | **50** | 1 | 20.1 ms | **50** |
| `h100_sxm` | `EMPIRICAL` | 1 | 23.8 ms | **42** | 1 | 24.1 ms | **42** | 1 | 24.3 ms | **41** |
| `ppu_m890p` | `EMPIRICAL` | 35 | 49.2 ms | **711** | 28 | 49.2 ms | **569** | 23 | 49.1 ms | **468** |
| `l20` | `EMPIRICAL` | 1 | 89.5 ms | **11** | 1 | 90.4 ms | **11** | 1 | 91.4 ms | **11** |
| `h800_sxm` | `EMPIRICAL` | 1 | 23.9 ms | **42** | 1 | 24.1 ms | **41** | 1 | 24.4 ms | **41** |
| `mi355x` | `EMPIRICAL` | 75 | 49.7 ms | **1510** | 60 | 49.9 ms | **1202** | 48 | 49.6 ms | **968** |
| `ascend_950pr` | `EMPIRICAL` | 1 | 33.2 ms | **30** | 1 | 33.7 ms | **30** | 1 | 34.2 ms | **29** |
| `h200_sxm` | `EMPIRICAL` | 1 | 17.0 ms | **59** | 1 | 17.2 ms | **58** | 1 | 17.4 ms | **58** |
| `mi308x` | `EMPIRICAL` | 1 | 15.5 ms | **64** | 1 | 15.7 ms | **64** | 1 | 15.8 ms | **63** |
| `rtx5090` | `EMPIRICAL` | 1 | 30.1 ms | **33** | 1 | 30.6 ms | **33** | 1 | 31.0 ms | **32** |
| `rtx4090_48gb` | `EMPIRICAL` | 1 | 76.9 ms | **13** | 1 | 77.7 ms | **13** | 1 | 78.5 ms | **13** |
| `rtx4090` | `EMPIRICAL` | 1 | 76.9 ms | **13** | 1 | 77.7 ms | **13** | 1 | 78.5 ms | **13** |
| `ppu_m530` | `EMPIRICAL` | 19 | 49.2 ms | **386** | 15 | 48.6 ms | **308** | 13 | 49.7 ms | **261** |
| `ppu_m890l` | `EMPIRICAL` | 35 | 49.2 ms | **711** | 28 | 49.2 ms | **569** | 23 | 49.1 ms | **468** |
| `rtx_pro_5000` | `EMPIRICAL` | 1 | 39.8 ms | **25** | 1 | 40.3 ms | **25** | 1 | 41.0 ms | **24** |
| `rtx_pro_6000` | `EMPIRICAL` | 1 | 33.7 ms | **30** | 1 | 34.2 ms | **29** | 1 | 34.8 ms | **29** |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `rtx_pro_6000` | `SOL` | 0.3% | 100.0% | 0% | 0.3% | 100.0% | 0% | 0.3% | 100.0% | 0% |
| `l20` | `SOL` | 0.4% | 100.0% | 0% | 0.4% | 100.0% | 0% | 0.4% | 100.0% | 0% |
| `mi308x` | `SOL` | 2.6% | 100.0% | 0% | 2.6% | 100.0% | 0% | 2.6% | 100.0% | 0% |
| `ascend_950pr` | `SOL` | 0.4% | 100.0% | 0% | 0.4% | 100.0% | 0% | 0.4% | 100.0% | 0% |
| `ppu_m890l` | `SOL` | 17.6% | 100.0% | 0% | 16.3% | 100.0% | 0% | 15.1% | 100.0% | 0% |
| `b300_sxm` | `SOL` | 4.5% | 100.0% | 0% | 3.7% | 100.0% | 0% | 3.0% | 100.0% | 0% |
| `rtx_pro_5000` | `SOL` | 0.4% | 100.0% | 0% | 0.4% | 100.0% | 0% | 0.4% | 100.0% | 0% |
| `rtx4090` | `SOL` | 0.3% | 100.0% | 0% | 0.3% | 100.0% | 0% | 0.3% | 100.0% | 0% |
| `mi355x` | `SOL` | 4.9% | 100.0% | 0% | 4.0% | 100.0% | 0% | 3.4% | 100.0% | 0% |
| `h20_96gb` | `SOL` | 2.8% | 100.0% | 0% | 2.8% | 100.0% | 0% | 2.8% | 100.0% | 0% |
| `rtx4090_48gb` | `SOL` | 0.3% | 100.0% | 0% | 0.3% | 100.0% | 0% | 0.3% | 100.0% | 0% |
| `ppu_m890p` | `SOL` | 16.2% | 100.0% | 0% | 15.1% | 100.0% | 0% | 14.0% | 100.0% | 0% |
| `h800_sxm` | `SOL` | 0.3% | 100.0% | 0% | 0.3% | 100.0% | 0% | 0.3% | 100.0% | 0% |
| `h100_sxm` | `SOL` | 0.3% | 100.0% | 0% | 0.3% | 100.0% | 0% | 0.3% | 100.0% | 0% |
| `ppu_m530` | `SOL` | 12.8% | 100.0% | 0% | 11.8% | 100.0% | 0% | 10.9% | 100.0% | 0% |
| `rtx5090` | `SOL` | 0.4% | 100.0% | 0% | 0.4% | 100.0% | 0% | 0.4% | 100.0% | 0% |
| `h20` | `SOL` | 2.8% | 100.0% | 0% | 2.8% | 100.0% | 0% | 2.8% | 100.0% | 0% |
| `h200_sxm` | `SOL` | 0.5% | 100.0% | 0% | 0.5% | 100.0% | 0% | 0.5% | 100.0% | 0% |
| `b200_sxm` | `SOL` | 6.1% | 100.0% | 0% | 5.0% | 100.0% | 0% | 4.1% | 100.0% | 0% |
| `gb300` | `SOL` | 3.0% | 100.0% | 0% | 2.9% | 100.0% | 0% | 2.9% | 100.0% | 0% |
| `gb200` | `SOL` | 4.1% | 100.0% | 0% | 4.1% | 100.0% | 0% | 4.0% | 100.0% | 0% |
| `b300_sxm` | `EMPIRICAL` | 1.8% | 74.6% | 0% | 1.4% | 74.5% | 0% | 1.2% | 74.5% | 0% |
| `b200_sxm` | `EMPIRICAL` | 2.4% | 74.6% | 0% | 2.0% | 74.5% | 0% | 1.6% | 74.5% | 0% |
| `h20` | `EMPIRICAL` | 1.9% | 69.0% | 0% | 1.9% | 69.0% | 0% | 1.9% | 69.0% | 0% |
| `gb200` | `EMPIRICAL` | 2.8% | 71.5% | 0% | 2.7% | 71.0% | 0% | 2.6% | 70.5% | 0% |
| `gb300` | `EMPIRICAL` | 2.0% | 71.5% | 0% | 1.9% | 71.0% | 0% | 1.8% | 70.5% | 0% |
| `h20_96gb` | `EMPIRICAL` | 1.9% | 69.0% | 0% | 1.9% | 69.0% | 0% | 1.9% | 69.0% | 0% |
| `h100_sxm` | `EMPIRICAL` | 0.2% | 70.8% | 0% | 0.2% | 70.8% | 0% | 0.2% | 70.8% | 0% |
| `ppu_m890p` | `EMPIRICAL` | 9.2% | 73.4% | 0% | 7.8% | 69.6% | 0% | 6.9% | 69.1% | 0% |
| `l20` | `EMPIRICAL` | 0.3% | 76.8% | 0% | 0.3% | 76.8% | 0% | 0.3% | 76.8% | 0% |
| `h800_sxm` | `EMPIRICAL` | 0.2% | 70.8% | 0% | 0.2% | 70.8% | 0% | 0.2% | 70.8% | 0% |
| `mi355x` | `EMPIRICAL` | 2.0% | 75.3% | 0% | 1.7% | 75.2% | 0% | 1.4% | 75.0% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 0.3% | 72.5% | 0% | 0.3% | 72.5% | 0% | 0.3% | 72.5% | 0% |
| `h200_sxm` | `EMPIRICAL` | 0.3% | 67.4% | 0% | 0.3% | 67.4% | 0% | 0.3% | 67.4% | 0% |
| `mi308x` | `EMPIRICAL` | 1.7% | 66.4% | 0% | 1.7% | 66.4% | 0% | 1.7% | 66.4% | 0% |
| `rtx5090` | `EMPIRICAL` | 0.3% | 70.8% | 0% | 0.3% | 70.8% | 0% | 0.3% | 70.8% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 0.2% | 76.4% | 0% | 0.2% | 76.4% | 0% | 0.2% | 76.4% | 0% |
| `rtx4090` | `EMPIRICAL` | 0.2% | 76.4% | 0% | 0.2% | 76.4% | 0% | 0.2% | 76.4% | 0% |
| `ppu_m530` | `EMPIRICAL` | 6.9% | 74.4% | 0% | 5.8% | 71.4% | 0% | 5.3% | 71.2% | 0% |
| `ppu_m890l` | `EMPIRICAL` | 10.0% | 73.4% | 0% | 8.5% | 69.6% | 0% | 7.5% | 69.1% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 0.3% | 72.9% | 0% | 0.3% | 72.9% | 0% | 0.3% | 72.9% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 0.2% | 71.7% | 0% | 0.2% | 71.7% | 0% | 0.2% | 71.7% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TPOT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TPOT ms | `l20` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TPOT ms | `mi308x` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TPOT ms | `ascend_950pr` (SOL) tok/s/gpu | `ppu_m890l` (SOL) BS | `ppu_m890l` (SOL) TPOT ms | `ppu_m890l` (SOL) tok/s/gpu | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TPOT ms | `b300_sxm` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TPOT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TPOT ms | `rtx4090` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TPOT ms | `mi355x` (SOL) tok/s/gpu | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TPOT ms | `h20_96gb` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TPOT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `ppu_m890p` (SOL) BS | `ppu_m890p` (SOL) TPOT ms | `ppu_m890p` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TPOT ms | `h800_sxm` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TPOT ms | `h100_sxm` (SOL) tok/s/gpu | `ppu_m530` (SOL) BS | `ppu_m530` (SOL) TPOT ms | `ppu_m530` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TPOT ms | `rtx5090` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TPOT ms | `h20` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TPOT ms | `h200_sxm` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TPOT ms | `b200_sxm` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TPOT ms | `gb300` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TPOT ms | `gb200` (SOL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TPOT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TPOT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TPOT ms | `h20` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TPOT ms | `gb200` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TPOT ms | `gb300` (EMPIRICAL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TPOT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TPOT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `ppu_m890p` (EMPIRICAL) BS | `ppu_m890p` (EMPIRICAL) TPOT ms | `ppu_m890p` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TPOT ms | `l20` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TPOT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TPOT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TPOT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TPOT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TPOT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TPOT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TPOT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TPOT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `ppu_m530` (EMPIRICAL) BS | `ppu_m530` (EMPIRICAL) TPOT ms | `ppu_m530` (EMPIRICAL) tok/s/gpu | `ppu_m890l` (EMPIRICAL) BS | `ppu_m890l` (EMPIRICAL) TPOT ms | `ppu_m890l` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TPOT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TPOT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 1 | 21.9 | **46** | 1 | 60.4 | **17** | 1 | 9.8 | **102** | 1 | 21.6 | **46** | 65 | 49.7 | **1307** | 156 | 49.8 | **3130** | 1 | 26.0 | **39** | 1 | 51.8 | **19** | 150 | 49.9 | **3005** | 1 | 12.7 | **79** | 1 | 51.8 | **19** | 65 | 49.7 | **1307** | 1 | 15.5 | **64** | 1 | 15.5 | **65** | 38 | 49.9 | **761** | 1 | 19.4 | **51** | 1 | 12.7 | **79** | 1 | 10.8 | **92** | 156 | 49.8 | **3130** | 140 | 49.7 | **2816** | 140 | 49.7 | **2816** | 77 | 49.7 | **1550** | 77 | 49.7 | **1550** | 1 | 19.7 | **51** | 85 | 49.7 | **1711** | 85 | 49.7 | **1711** | 1 | 19.7 | **51** | 1 | 23.8 | **42** | 35 | 49.2 | **711** | 1 | 89.5 | **11** | 1 | 23.9 | **42** | 75 | 49.7 | **1510** | 1 | 33.2 | **30** | 1 | 17.0 | **59** | 1 | 15.5 | **64** | 1 | 30.1 | **33** | 1 | 76.9 | **13** | 1 | 76.9 | **13** | 19 | 49.2 | **386** | 35 | 49.2 | **711** | 1 | 39.8 | **25** | 1 | 33.7 | **30** |
| 32000 | 1 | 22.2 | **45** | 1 | 61.0 | **16** | 1 | 9.9 | **101** | 1 | 21.9 | **46** | 53 | 49.5 | **1071** | 123 | 49.7 | **2474** | 1 | 26.3 | **38** | 1 | 52.3 | **19** | 119 | 49.7 | **2393** | 1 | 12.8 | **78** | 1 | 52.3 | **19** | 53 | 49.5 | **1071** | 1 | 15.7 | **64** | 1 | 15.6 | **64** | 31 | 49.2 | **630** | 1 | 19.7 | **51** | 1 | 12.8 | **78** | 1 | 10.9 | **92** | 123 | 49.7 | **2474** | 119 | 49.7 | **2395** | 119 | 49.7 | **2395** | 61 | 49.8 | **1225** | 61 | 49.8 | **1225** | 1 | 19.9 | **50** | 71 | 49.4 | **1436** | 71 | 49.4 | **1436** | 1 | 19.9 | **50** | 1 | 24.1 | **42** | 28 | 49.2 | **569** | 1 | 90.4 | **11** | 1 | 24.1 | **41** | 60 | 49.9 | **1202** | 1 | 33.7 | **30** | 1 | 17.2 | **58** | 1 | 15.7 | **64** | 1 | 30.6 | **33** | 1 | 77.7 | **13** | 1 | 77.7 | **13** | 15 | 48.6 | **308** | 28 | 49.2 | **569** | 1 | 40.3 | **25** | 1 | 34.2 | **29** |
| 64000 | 1 | 22.5 | **44** | 1 | 61.6 | **16** | 1 | 10.0 | **100** | 1 | 22.2 | **45** | 44 | 49.5 | **889** | 100 | 50.0 | **2001** | 1 | 26.7 | **37** | 1 | 52.8 | **19** | 97 | 49.8 | **1946** | 1 | 12.9 | **78** | 1 | 52.8 | **19** | 44 | 49.5 | **889** | 1 | 15.8 | **63** | 1 | 15.8 | **63** | 26 | 49.1 | **529** | 1 | 20.0 | **50** | 1 | 12.9 | **78** | 1 | 11.0 | **91** | 100 | 50.0 | **2001** | 102 | 49.8 | **2046** | 102 | 49.8 | **2046** | 49 | 49.7 | **986** | 49 | 49.7 | **986** | 1 | 20.1 | **50** | 60 | 49.4 | **1214** | 60 | 49.4 | **1214** | 1 | 20.1 | **50** | 1 | 24.3 | **41** | 23 | 49.1 | **468** | 1 | 91.4 | **11** | 1 | 24.4 | **41** | 48 | 49.6 | **968** | 1 | 34.2 | **29** | 1 | 17.4 | **58** | 1 | 15.8 | **63** | 1 | 31.0 | **32** | 1 | 78.5 | **13** | 1 | 78.5 | **13** | 13 | 49.7 | **261** | 23 | 49.1 | **468** | 1 | 41.0 | **24** | 1 | 34.8 | **29** |
# 各 ISL 详细拆解

## ISL=4000, `rtx_pro_6000` (SOL), BS=1, TPOT=21.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.001 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| Logits + Other | 1.161 | 11.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.1607 ms** × 1 层 = **1.161 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.211 | 2.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0035 ms** × 61 层 = **0.211 ms** |
| * MoE Communication | 0.255 | 2.5% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms** |
| * MoE Compute | 8.519 | 83.9% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1397 ms** × 61 层 = **8.519 ms** |
| **总计** | **10.148** | **100%** | |

> 通信合计:0.26 ms(2.5%)  — 计算合计:9.89 ms(97.5%)  — 通信/计算 = 0.03×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.985 ms, group_b=1.421 ms → 计入 max = 8.985 ms;被遮蔽的 group_b(1.421 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `l20` (SOL), BS=1, TPOT=60.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.002 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| Logits + Other | 2.145 | 6.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **2.1454 ms** × 1 层 = **2.145 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| * GEMM | 0.390 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0064 ms** × 61 层 = **0.390 ms** |
| * MoE Communication | 0.490 | 1.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0040 ms** × 61 层 = **0.245 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0040 ms** × 61 层 = **0.245 ms** |
| * MoE Compute | 27.994 | 90.2% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.4589 ms** × 61 层 = **27.994 ms** |
| **总计** | **31.023** | **100%** | |

> 通信合计:0.49 ms(1.6%)  — 计算合计:30.53 ms(98.4%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=28.873 ms, group_b=4.667 ms → 计入 max = 28.873 ms;被遮蔽的 group_b(4.667 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `mi308x` (SOL), BS=1, TPOT=9.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.000 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| Logits + Other | 0.350 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.3497 ms** × 1 层 = **0.350 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.000 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 0.064 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0010 ms** × 61 层 = **0.064 ms** |
| * MoE Communication | 0.027 | 0.5% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=4.480e+11B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=4.480e+11B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 4.564 | 91.2% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.0748 ms** × 61 层 = **4.564 ms** |
| **总计** | **5.005** | **100%** | |

> 通信合计:0.03 ms(0.5%)  — 计算合计:4.98 ms(99.5%)  — 通信/计算 = 0.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=4.654 ms, group_b=0.761 ms → 计入 max = 4.654 ms;被遮蔽的 group_b(0.761 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `ascend_950pr` (SOL), BS=1, TPOT=21.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.001 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| Logits + Other | 1.159 | 11.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.1585 ms** × 1 层 = **1.159 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.210 | 2.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0035 ms** × 61 层 = **0.210 ms** |
| * MoE Communication | 0.035 | 0.4% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0003 ms** × 61 层 = **0.017 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0003 ms** × 61 层 = **0.017 ms** |
| * MoE Compute | 8.503 | 85.8% | `generation_moe` (query_moe, memory): MoE tok=4·topk=6, H=7168, I=3072, E=384/EP=4  → 单次 **0.1394 ms** × 61 层 = **8.503 ms** |
| **总计** | **9.909** | **100%** | |

> 通信合计:0.03 ms(0.4%)  — 计算合计:9.87 ms(99.6%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.749 ms, group_b=1.418 ms → 计入 max = 8.749 ms;被遮蔽的 group_b(1.418 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `ppu_m890l` (SOL), BS=65, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.033 | 0.2% | `generation_attn_norm` (query_mem_op, memory): mem-op 1,863,680B  → 单次 **0.0005 ms** × 61 层 = **0.033 ms** |
| Logits + Other | 0.551 | 4.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 65×129280×7168 (float16)  → 单次 **0.5503 ms** × 1 层 = **0.550 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 931,840B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.033 | 0.2% | `generation_ffn_norm` (query_mem_op, memory): mem-op 1,863,680B  → 单次 **0.0005 ms** × 61 层 = **0.033 ms** |
| * GEMM | 0.116 | 0.8% | `generation_router_gemm` (query_gemm, memory): GEMM 65×384×7168 (float16)  → 单次 **0.0019 ms** × 61 层 = **0.116 ms** |
| * MoE Communication | 8.953 | 65.0% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 59,637,760B on bw=800,000,000,000B/s  → 单次 **0.0734 ms** × 61 层 = **4.476 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 59,637,760B on bw=800,000,000,000B/s  → 单次 **0.0734 ms** × 61 层 = **4.476 ms** |
| * MoE Compute | 4.093 | 29.7% | `generation_moe` (query_moe, memory): MoE tok=4160·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0671 ms** × 61 层 = **4.093 ms** |
| **总计** | **13.779** | **100%** | |

> 通信合计:8.95 ms(65.0%)  — 计算合计:4.83 ms(35.0%)  — 通信/计算 = 1.85×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=13.162 ms, group_b=0.704 ms → 计入 max = 13.162 ms;被遮蔽的 group_b(0.704 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `b300_sxm` (SOL), BS=156, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.034 | 0.2% | `generation_attn_norm` (query_mem_op, memory): mem-op 4,472,832B  → 单次 **0.0006 ms** × 61 层 = **0.034 ms** |
| Logits + Other | 0.237 | 1.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 156×129280×7168 (float16)  → 单次 **0.2370 ms** × 1 层 = **0.237 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,236,416B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.034 | 0.2% | `generation_ffn_norm` (query_mem_op, memory): mem-op 4,472,832B  → 单次 **0.0006 ms** × 61 层 = **0.034 ms** |
| * GEMM | 0.060 | 0.4% | `generation_router_gemm` (query_gemm, memory): GEMM 156×384×7168 (float16)  → 单次 **0.0010 ms** × 61 层 = **0.060 ms** |
| * MoE Communication | 2.122 | 13.1% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 17,891,328B on bw=900,000,000,000B/s  → 单次 **0.0174 ms** × 61 层 = **1.061 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 17,891,328B on bw=900,000,000,000B/s  → 单次 **0.0174 ms** × 61 层 = **1.061 ms** |
| * MoE Compute | 13.695 | 84.6% | `generation_moe` (query_moe, memory): MoE tok=1248·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2245 ms** × 61 层 = **13.695 ms** |
| **总计** | **16.182** | **100%** | |

> 通信合计:2.12 ms(13.1%)  — 计算合计:14.06 ms(86.9%)  — 通信/计算 = 0.15×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=15.877 ms, group_b=0.321 ms → 计入 max = 15.877 ms;被遮蔽的 group_b(0.321 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx_pro_5000` (SOL), BS=1, TPOT=26.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.001 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| Logits + Other | 1.379 | 11.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.3792 ms** × 1 层 = **1.379 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.251 | 2.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0041 ms** × 61 层 = **0.251 ms** |
| * MoE Communication | 0.255 | 2.1% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms** |
| * MoE Compute | 10.123 | 84.3% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1659 ms** × 61 层 = **10.123 ms** |
| **总计** | **12.010** | **100%** | |

> 通信合计:0.26 ms(2.1%)  — 计算合计:11.76 ms(97.9%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.628 ms, group_b=1.688 ms → 计入 max = 10.628 ms;被遮蔽的 group_b(1.688 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx4090` (SOL), BS=1, TPOT=51.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.002 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| Logits + Other | 1.839 | 6.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.8389 ms** × 1 层 = **1.839 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| * GEMM | 0.334 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0055 ms** × 61 层 = **0.334 ms** |
| * MoE Communication | 0.437 | 1.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms** |
| * MoE Compute | 23.995 | 90.2% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.3934 ms** × 61 层 = **23.995 ms** |
| **总计** | **26.608** | **100%** | |

> 通信合计:0.44 ms(1.6%)  — 计算合计:26.17 ms(98.4%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=24.766 ms, group_b=4.000 ms → 计入 max = 24.766 ms;被遮蔽的 group_b(4.000 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `mi355x` (SOL), BS=150, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.033 | 0.2% | `generation_attn_norm` (query_mem_op, memory): mem-op 4,300,800B  → 单次 **0.0005 ms** × 61 层 = **0.033 ms** |
| Logits + Other | 0.237 | 1.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 150×129280×7168 (float16)  → 单次 **0.2368 ms** × 1 层 = **0.237 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,150,400B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.033 | 0.2% | `generation_ffn_norm` (query_mem_op, memory): mem-op 4,300,800B  → 单次 **0.0005 ms** × 61 层 = **0.033 ms** |
| * GEMM | 0.059 | 0.3% | `generation_router_gemm` (query_gemm, memory): GEMM 150×384×7168 (float16)  → 单次 **0.0010 ms** × 61 层 = **0.059 ms** |
| * MoE Communication | 3.417 | 19.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 17,203,200B on bw=5.375e+11B/s  → 单次 **0.0280 ms** × 61 层 = **1.708 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 17,203,200B on bw=5.375e+11B/s  → 单次 **0.0280 ms** × 61 层 = **1.708 ms** |
| * MoE Compute | 13.691 | 78.4% | `generation_moe` (query_moe, memory): MoE tok=1200·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2244 ms** × 61 层 = **13.691 ms** |
| **总计** | **17.470** | **100%** | |

> 通信合计:3.42 ms(19.6%)  — 计算合计:14.05 ms(80.4%)  — 通信/计算 = 0.24×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=17.167 ms, group_b=0.320 ms → 计入 max = 17.167 ms;被遮蔽的 group_b(0.320 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h20_96gb` (SOL), BS=1, TPOT=12.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.000 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| Logits + Other | 0.452 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.4521 ms** × 1 层 = **0.452 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.000 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 0.082 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0013 ms** × 61 层 = **0.082 ms** |
| * MoE Communication | 0.027 | 0.4% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 5.899 | 91.3% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.0967 ms** × 61 层 = **5.899 ms** |
| **总计** | **6.461** | **100%** | |

> 通信合计:0.03 ms(0.4%)  — 计算合计:6.43 ms(99.6%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.009 ms, group_b=0.983 ms → 计入 max = 6.009 ms;被遮蔽的 group_b(0.983 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx4090_48gb` (SOL), BS=1, TPOT=51.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.002 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| Logits + Other | 1.839 | 6.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.8389 ms** × 1 层 = **1.839 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| * GEMM | 0.334 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0055 ms** × 61 层 = **0.334 ms** |
| * MoE Communication | 0.437 | 1.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms** |
| * MoE Compute | 23.995 | 90.2% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.3934 ms** × 61 层 = **23.995 ms** |
| **总计** | **26.608** | **100%** | |

> 通信合计:0.44 ms(1.6%)  — 计算合计:26.17 ms(98.4%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=24.766 ms, group_b=4.000 ms → 计入 max = 24.766 ms;被遮蔽的 group_b(4.000 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `ppu_m890p` (SOL), BS=65, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.033 | 0.2% | `generation_attn_norm` (query_mem_op, memory): mem-op 1,863,680B  → 单次 **0.0005 ms** × 61 层 = **0.033 ms** |
| Logits + Other | 0.551 | 4.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 65×129280×7168 (float16)  → 单次 **0.5503 ms** × 1 层 = **0.550 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 931,840B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.033 | 0.2% | `generation_ffn_norm` (query_mem_op, memory): mem-op 1,863,680B  → 单次 **0.0005 ms** × 61 层 = **0.033 ms** |
| * GEMM | 0.116 | 0.8% | `generation_router_gemm` (query_gemm, memory): GEMM 65×384×7168 (float16)  → 单次 **0.0019 ms** × 61 层 = **0.116 ms** |
| * MoE Communication | 8.953 | 65.0% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 59,637,760B on bw=800,000,000,000B/s  → 单次 **0.0734 ms** × 61 层 = **4.476 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 59,637,760B on bw=800,000,000,000B/s  → 单次 **0.0734 ms** × 61 层 = **4.476 ms** |
| * MoE Compute | 4.093 | 29.7% | `generation_moe` (query_moe, memory): MoE tok=4160·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0671 ms** × 61 层 = **4.093 ms** |
| **总计** | **13.779** | **100%** | |

> 通信合计:8.95 ms(65.0%)  — 计算合计:4.83 ms(35.0%)  — 通信/计算 = 1.85×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=13.162 ms, group_b=0.704 ms → 计入 max = 13.162 ms;被遮蔽的 group_b(0.704 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h800_sxm` (SOL), BS=1, TPOT=15.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.001 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| Logits + Other | 0.553 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.5533 ms** × 1 层 = **0.553 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.101 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0016 ms** × 61 层 = **0.101 ms** |
| * MoE Communication | 0.061 | 0.8% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0005 ms** × 61 层 = **0.031 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0005 ms** × 61 层 = **0.031 ms** |
| * MoE Compute | 7.220 | 91.0% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1184 ms** × 61 层 = **7.220 ms** |
| **总计** | **7.936** | **100%** | |

> 通信合计:0.06 ms(0.8%)  — 计算合计:7.87 ms(99.2%)  — 通信/计算 = 0.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.382 ms, group_b=1.204 ms → 计入 max = 7.382 ms;被遮蔽的 group_b(1.204 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h100_sxm` (SOL), BS=1, TPOT=15.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.001 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| Logits + Other | 0.553 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.5533 ms** × 1 层 = **0.553 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.101 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0016 ms** × 61 层 = **0.101 ms** |
| * MoE Communication | 0.027 | 0.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 7.220 | 91.4% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1184 ms** × 61 层 = **7.220 ms** |
| **总计** | **7.902** | **100%** | |

> 通信合计:0.03 ms(0.3%)  — 计算合计:7.87 ms(99.7%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.348 ms, group_b=1.204 ms → 计入 max = 7.348 ms;被遮蔽的 group_b(1.204 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `ppu_m530` (SOL), BS=38, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.028 | 0.2% | `generation_attn_norm` (query_mem_op, memory): mem-op 1,089,536B  → 单次 **0.0005 ms** × 61 层 = **0.028 ms** |
| Logits + Other | 0.777 | 4.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 38×129280×7168 (float16)  → 单次 **0.7766 ms** × 1 层 = **0.777 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 544,768B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.028 | 0.2% | `generation_ffn_norm` (query_mem_op, memory): mem-op 1,089,536B  → 单次 **0.0005 ms** × 61 层 = **0.028 ms** |
| * GEMM | 0.155 | 0.9% | `generation_router_gemm` (query_gemm, memory): GEMM 38×384×7168 (float16)  → 单次 **0.0025 ms** × 61 层 = **0.155 ms** |
| * MoE Communication | 10.468 | 60.9% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 34,865,152B on bw=400,000,000,000B/s  → 单次 **0.0858 ms** × 61 层 = **5.234 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 34,865,152B on bw=400,000,000,000B/s  → 单次 **0.0858 ms** × 61 层 = **5.234 ms** |
| * MoE Compute | 5.744 | 33.4% | `generation_moe` (query_moe, memory): MoE tok=2432·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0942 ms** × 61 层 = **5.744 ms** |
| **总计** | **17.198** | **100%** | |

> 通信合计:10.47 ms(60.9%)  — 计算合计:6.73 ms(39.1%)  — 通信/计算 = 1.56×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=16.366 ms, group_b=0.975 ms → 计入 max = 16.366 ms;被遮蔽的 group_b(0.975 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx5090` (SOL), BS=1, TPOT=19.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.001 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| Logits + Other | 1.030 | 11.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.0298 ms** × 1 层 = **1.030 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.187 | 2.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * MoE Communication | 0.255 | 2.8% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms** |
| * MoE Compute | 7.558 | 83.7% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1239 ms** × 61 层 = **7.558 ms** |
| **总计** | **9.032** | **100%** | |

> 通信合计:0.26 ms(2.8%)  — 计算合计:8.78 ms(97.2%)  — 通信/计算 = 0.03×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.000 ms, group_b=1.260 ms → 计入 max = 8.000 ms;被遮蔽的 group_b(1.260 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h20` (SOL), BS=1, TPOT=12.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.000 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| Logits + Other | 0.452 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.4521 ms** × 1 层 = **0.452 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.000 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 0.082 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0013 ms** × 61 层 = **0.082 ms** |
| * MoE Communication | 0.027 | 0.4% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 5.899 | 91.3% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.0967 ms** × 61 层 = **5.899 ms** |
| **总计** | **6.461** | **100%** | |

> 通信合计:0.03 ms(0.4%)  — 计算合计:6.43 ms(99.6%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.009 ms, group_b=0.983 ms → 计入 max = 6.009 ms;被遮蔽的 group_b(0.983 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h200_sxm` (SOL), BS=1, TPOT=10.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.000 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| Logits + Other | 0.386 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.3862 ms** × 1 层 = **0.386 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.000 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 0.070 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0012 ms** × 61 层 = **0.070 ms** |
| * MoE Communication | 0.027 | 0.5% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 5.039 | 91.2% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.0826 ms** × 61 层 = **5.039 ms** |
| **总计** | **5.523** | **100%** | |

> 通信合计:0.03 ms(0.5%)  — 计算合计:5.50 ms(99.5%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.136 ms, group_b=0.840 ms → 计入 max = 5.136 ms;被遮蔽的 group_b(0.840 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `b200_sxm` (SOL), BS=156, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.034 | 0.2% | `generation_attn_norm` (query_mem_op, memory): mem-op 4,472,832B  → 单次 **0.0006 ms** × 61 层 = **0.034 ms** |
| Logits + Other | 0.237 | 1.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 156×129280×7168 (float16)  → 单次 **0.2370 ms** × 1 层 = **0.237 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,236,416B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.034 | 0.2% | `generation_ffn_norm` (query_mem_op, memory): mem-op 4,472,832B  → 单次 **0.0006 ms** × 61 层 = **0.034 ms** |
| * GEMM | 0.060 | 0.4% | `generation_router_gemm` (query_gemm, memory): GEMM 156×384×7168 (float16)  → 单次 **0.0010 ms** × 61 层 = **0.060 ms** |
| * MoE Communication | 2.122 | 13.1% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 17,891,328B on bw=900,000,000,000B/s  → 单次 **0.0174 ms** × 61 层 = **1.061 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 17,891,328B on bw=900,000,000,000B/s  → 单次 **0.0174 ms** × 61 层 = **1.061 ms** |
| * MoE Compute | 13.695 | 84.6% | `generation_moe` (query_moe, memory): MoE tok=1248·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2245 ms** × 61 层 = **13.695 ms** |
| **总计** | **16.182** | **100%** | |

> 通信合计:2.12 ms(13.1%)  — 计算合计:14.06 ms(86.9%)  — 通信/计算 = 0.15×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=15.877 ms, group_b=0.321 ms → 计入 max = 15.877 ms;被遮蔽的 group_b(0.321 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `gb300` (SOL), BS=140, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.031 | 0.2% | `generation_attn_norm` (query_mem_op, memory): mem-op 4,014,080B  → 单次 **0.0005 ms** × 61 层 = **0.031 ms** |
| Logits + Other | 0.237 | 1.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 140×129280×7168 (float16)  → 单次 **0.2364 ms** × 1 层 = **0.236 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,007,040B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.031 | 0.2% | `generation_ffn_norm` (query_mem_op, memory): mem-op 4,014,080B  → 单次 **0.0005 ms** × 61 层 = **0.031 ms** |
| * GEMM | 0.058 | 0.3% | `generation_router_gemm` (query_gemm, memory): GEMM 140×384×7168 (float16)  → 单次 **0.0010 ms** × 61 层 = **0.058 ms** |
| * MoE Communication | 17.140 | 88.9% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 128,450,560B on bw=900,000,000,000B/s  → 单次 **0.1405 ms** × 61 层 = **8.570 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 128,450,560B on bw=900,000,000,000B/s  → 单次 **0.1405 ms** × 61 层 = **8.570 ms** |
| * MoE Compute | 1.785 | 9.3% | `generation_moe` (query_moe, memory): MoE tok=8960·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0293 ms** × 61 层 = **1.785 ms** |
| **总计** | **19.281** | **100%** | |

> 通信合计:17.14 ms(88.9%)  — 计算合计:2.14 ms(11.1%)  — 通信/计算 = 8.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=18.983 ms, group_b=0.317 ms → 计入 max = 18.983 ms;被遮蔽的 group_b(0.317 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `gb200` (SOL), BS=140, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.031 | 0.2% | `generation_attn_norm` (query_mem_op, memory): mem-op 4,014,080B  → 单次 **0.0005 ms** × 61 层 = **0.031 ms** |
| Logits + Other | 0.237 | 1.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 140×129280×7168 (float16)  → 单次 **0.2364 ms** × 1 层 = **0.236 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,007,040B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.031 | 0.2% | `generation_ffn_norm` (query_mem_op, memory): mem-op 4,014,080B  → 单次 **0.0005 ms** × 61 层 = **0.031 ms** |
| * GEMM | 0.058 | 0.3% | `generation_router_gemm` (query_gemm, memory): GEMM 140×384×7168 (float16)  → 单次 **0.0010 ms** × 61 层 = **0.058 ms** |
| * MoE Communication | 17.140 | 88.9% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 128,450,560B on bw=900,000,000,000B/s  → 单次 **0.1405 ms** × 61 层 = **8.570 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 128,450,560B on bw=900,000,000,000B/s  → 单次 **0.1405 ms** × 61 层 = **8.570 ms** |
| * MoE Compute | 1.785 | 9.3% | `generation_moe` (query_moe, memory): MoE tok=8960·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0293 ms** × 61 层 = **1.785 ms** |
| **总计** | **19.281** | **100%** | |

> 通信合计:17.14 ms(88.9%)  — 计算合计:2.14 ms(11.1%)  — 通信/计算 = 8.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=18.983 ms, group_b=0.317 ms → 计入 max = 18.983 ms;被遮蔽的 group_b(0.317 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h20` (SOL), BS=1, TPOT=12.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.000 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| Logits + Other | 0.452 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.4521 ms** × 1 层 = **0.452 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.000 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 0.082 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0013 ms** × 61 层 = **0.082 ms** |
| * MoE Communication | 0.027 | 0.4% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 5.899 | 91.3% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.0967 ms** × 61 层 = **5.899 ms** |
| **总计** | **6.461** | **100%** | |

> 通信合计:0.03 ms(0.4%)  — 计算合计:6.43 ms(99.6%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.009 ms, group_b=0.983 ms → 计入 max = 6.009 ms;被遮蔽的 group_b(0.983 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `ppu_m890l` (SOL), BS=53, TPOT=49.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.027 | 0.2% | `generation_attn_norm` (query_mem_op, memory): mem-op 1,519,616B  → 单次 **0.0004 ms** × 61 层 = **0.027 ms** |
| Logits + Other | 0.550 | 4.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 53×129280×7168 (float16)  → 单次 **0.5494 ms** × 1 层 = **0.549 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 759,808B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.027 | 0.2% | `generation_ffn_norm` (query_mem_op, memory): mem-op 1,519,616B  → 单次 **0.0004 ms** × 61 层 = **0.027 ms** |
| * GEMM | 0.113 | 0.9% | `generation_router_gemm` (query_gemm, memory): GEMM 53×384×7168 (float16)  → 单次 **0.0019 ms** × 61 层 = **0.113 ms** |
| * MoE Communication | 7.300 | 60.4% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 48,627,712B on bw=800,000,000,000B/s  → 单次 **0.0598 ms** × 61 层 = **3.650 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 48,627,712B on bw=800,000,000,000B/s  → 单次 **0.0598 ms** × 61 层 = **3.650 ms** |
| * MoE Compute | 4.076 | 33.7% | `generation_moe` (query_moe, memory): MoE tok=3392·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0668 ms** × 61 层 = **4.076 ms** |
| **总计** | **12.093** | **100%** | |

> 通信合计:7.30 ms(60.4%)  — 计算合计:4.79 ms(39.6%)  — 通信/计算 = 1.52×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=11.489 ms, group_b=0.697 ms → 计入 max = 11.489 ms;被遮蔽的 group_b(0.697 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `mi355x` (SOL), BS=119, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.026 | 0.2% | `generation_attn_norm` (query_mem_op, memory): mem-op 3,411,968B  → 单次 **0.0004 ms** × 61 层 = **0.026 ms** |
| Logits + Other | 0.236 | 1.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 119×129280×7168 (float16)  → 单次 **0.2357 ms** × 1 层 = **0.236 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,705,984B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.026 | 0.2% | `generation_ffn_norm` (query_mem_op, memory): mem-op 3,411,968B  → 单次 **0.0004 ms** × 61 层 = **0.026 ms** |
| * GEMM | 0.056 | 0.3% | `generation_router_gemm` (query_gemm, memory): GEMM 119×384×7168 (float16)  → 单次 **0.0009 ms** × 61 层 = **0.056 ms** |
| * MoE Communication | 2.711 | 16.2% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 13,647,872B on bw=5.375e+11B/s  → 单次 **0.0222 ms** × 61 层 = **1.355 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 13,647,872B on bw=5.375e+11B/s  → 单次 **0.0222 ms** × 61 层 = **1.355 ms** |
| * MoE Compute | 13.672 | 81.7% | `generation_moe` (query_moe, memory): MoE tok=952·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2241 ms** × 61 层 = **13.672 ms** |
| **总计** | **16.726** | **100%** | |

> 通信合计:2.71 ms(16.2%)  — 计算合计:14.02 ms(83.8%)  — 通信/计算 = 0.19×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=16.438 ms, group_b=0.312 ms → 计入 max = 16.438 ms;被遮蔽的 group_b(0.312 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `b200_sxm` (SOL), BS=123, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.027 | 0.2% | `generation_attn_norm` (query_mem_op, memory): mem-op 3,526,656B  → 单次 **0.0004 ms** × 61 层 = **0.027 ms** |
| Logits + Other | 0.236 | 1.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 123×129280×7168 (float16)  → 单次 **0.2359 ms** × 1 层 = **0.236 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,763,328B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.027 | 0.2% | `generation_ffn_norm` (query_mem_op, memory): mem-op 3,526,656B  → 单次 **0.0004 ms** × 61 层 = **0.027 ms** |
| * GEMM | 0.056 | 0.4% | `generation_router_gemm` (query_gemm, memory): GEMM 123×384×7168 (float16)  → 单次 **0.0009 ms** × 61 层 = **0.056 ms** |
| * MoE Communication | 1.673 | 10.7% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 14,106,624B on bw=900,000,000,000B/s  → 单次 **0.0137 ms** × 61 层 = **0.837 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 14,106,624B on bw=900,000,000,000B/s  → 单次 **0.0137 ms** × 61 层 = **0.837 ms** |
| * MoE Compute | 13.675 | 87.1% | `generation_moe` (query_moe, memory): MoE tok=984·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2242 ms** × 61 层 = **13.675 ms** |
| **总计** | **15.694** | **100%** | |

> 通信合计:1.67 ms(10.7%)  — 计算合计:14.02 ms(89.3%)  — 通信/计算 = 0.12×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=15.404 ms, group_b=0.313 ms → 计入 max = 15.404 ms;被遮蔽的 group_b(0.313 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx4090` (SOL), BS=1, TPOT=52.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.002 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| Logits + Other | 1.839 | 6.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.8389 ms** × 1 层 = **1.839 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| * GEMM | 0.334 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0055 ms** × 61 层 = **0.334 ms** |
| * MoE Communication | 0.437 | 1.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms** |
| * MoE Compute | 23.995 | 90.2% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.3934 ms** × 61 层 = **23.995 ms** |
| **总计** | **26.608** | **100%** | |

> 通信合计:0.44 ms(1.6%)  — 计算合计:26.17 ms(98.4%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=24.766 ms, group_b=4.000 ms → 计入 max = 24.766 ms;被遮蔽的 group_b(4.000 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `gb200` (SOL), BS=119, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.026 | 0.2% | `generation_attn_norm` (query_mem_op, memory): mem-op 3,411,968B  → 单次 **0.0004 ms** × 61 层 = **0.026 ms** |
| Logits + Other | 0.236 | 1.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 119×129280×7168 (float16)  → 单次 **0.2357 ms** × 1 层 = **0.236 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,705,984B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.026 | 0.2% | `generation_ffn_norm` (query_mem_op, memory): mem-op 3,411,968B  → 单次 **0.0004 ms** × 61 层 = **0.026 ms** |
| * GEMM | 0.056 | 0.3% | `generation_router_gemm` (query_gemm, memory): GEMM 119×384×7168 (float16)  → 单次 **0.0009 ms** × 61 层 = **0.056 ms** |
| * MoE Communication | 14.569 | 87.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 109,182,976B on bw=900,000,000,000B/s  → 单次 **0.1194 ms** × 61 层 = **7.285 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 109,182,976B on bw=900,000,000,000B/s  → 单次 **0.1194 ms** × 61 层 = **7.285 ms** |
| * MoE Compute | 1.772 | 10.6% | `generation_moe` (query_moe, memory): MoE tok=7616·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0291 ms** × 61 层 = **1.772 ms** |
| **总计** | **16.685** | **100%** | |

> 通信合计:14.57 ms(87.3%)  — 计算合计:2.12 ms(12.7%)  — 通信/计算 = 6.89×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=16.397 ms, group_b=0.312 ms → 计入 max = 16.397 ms;被遮蔽的 group_b(0.312 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx4090_48gb` (SOL), BS=1, TPOT=52.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.002 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| Logits + Other | 1.839 | 6.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.8389 ms** × 1 层 = **1.839 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| * GEMM | 0.334 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0055 ms** × 61 层 = **0.334 ms** |
| * MoE Communication | 0.437 | 1.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms** |
| * MoE Compute | 23.995 | 90.2% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.3934 ms** × 61 层 = **23.995 ms** |
| **总计** | **26.608** | **100%** | |

> 通信合计:0.44 ms(1.6%)  — 计算合计:26.17 ms(98.4%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=24.766 ms, group_b=4.000 ms → 计入 max = 24.766 ms;被遮蔽的 group_b(4.000 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h800_sxm` (SOL), BS=1, TPOT=15.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.001 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| Logits + Other | 0.553 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.5533 ms** × 1 层 = **0.553 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.101 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0016 ms** × 61 层 = **0.101 ms** |
| * MoE Communication | 0.061 | 0.8% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0005 ms** × 61 层 = **0.031 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0005 ms** × 61 层 = **0.031 ms** |
| * MoE Compute | 7.220 | 91.0% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1184 ms** × 61 层 = **7.220 ms** |
| **总计** | **7.936** | **100%** | |

> 通信合计:0.06 ms(0.8%)  — 计算合计:7.87 ms(99.2%)  — 通信/计算 = 0.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.382 ms, group_b=1.204 ms → 计入 max = 7.382 ms;被遮蔽的 group_b(1.204 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h20_96gb` (SOL), BS=1, TPOT=12.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.000 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| Logits + Other | 0.452 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.4521 ms** × 1 层 = **0.452 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.000 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 0.082 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0013 ms** × 61 层 = **0.082 ms** |
| * MoE Communication | 0.027 | 0.4% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 5.899 | 91.3% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.0967 ms** × 61 层 = **5.899 ms** |
| **总计** | **6.461** | **100%** | |

> 通信合计:0.03 ms(0.4%)  — 计算合计:6.43 ms(99.6%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.009 ms, group_b=0.983 ms → 计入 max = 6.009 ms;被遮蔽的 group_b(0.983 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `b300_sxm` (SOL), BS=123, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.027 | 0.2% | `generation_attn_norm` (query_mem_op, memory): mem-op 3,526,656B  → 单次 **0.0004 ms** × 61 层 = **0.027 ms** |
| Logits + Other | 0.236 | 1.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 123×129280×7168 (float16)  → 单次 **0.2359 ms** × 1 层 = **0.236 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,763,328B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.027 | 0.2% | `generation_ffn_norm` (query_mem_op, memory): mem-op 3,526,656B  → 单次 **0.0004 ms** × 61 层 = **0.027 ms** |
| * GEMM | 0.056 | 0.4% | `generation_router_gemm` (query_gemm, memory): GEMM 123×384×7168 (float16)  → 单次 **0.0009 ms** × 61 层 = **0.056 ms** |
| * MoE Communication | 1.673 | 10.7% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 14,106,624B on bw=900,000,000,000B/s  → 单次 **0.0137 ms** × 61 层 = **0.837 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 14,106,624B on bw=900,000,000,000B/s  → 单次 **0.0137 ms** × 61 层 = **0.837 ms** |
| * MoE Compute | 13.675 | 87.1% | `generation_moe` (query_moe, memory): MoE tok=984·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2242 ms** × 61 层 = **13.675 ms** |
| **总计** | **15.694** | **100%** | |

> 通信合计:1.67 ms(10.7%)  — 计算合计:14.02 ms(89.3%)  — 通信/计算 = 0.12×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=15.404 ms, group_b=0.313 ms → 计入 max = 15.404 ms;被遮蔽的 group_b(0.313 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h200_sxm` (SOL), BS=1, TPOT=10.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.000 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| Logits + Other | 0.386 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.3862 ms** × 1 层 = **0.386 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.000 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 0.070 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0012 ms** × 61 层 = **0.070 ms** |
| * MoE Communication | 0.027 | 0.5% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 5.039 | 91.2% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.0826 ms** × 61 层 = **5.039 ms** |
| **总计** | **5.523** | **100%** | |

> 通信合计:0.03 ms(0.5%)  — 计算合计:5.50 ms(99.5%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.136 ms, group_b=0.840 ms → 计入 max = 5.136 ms;被遮蔽的 group_b(0.840 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `mi308x` (SOL), BS=1, TPOT=9.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.000 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| Logits + Other | 0.350 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.3497 ms** × 1 层 = **0.350 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.000 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 0.064 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0010 ms** × 61 层 = **0.064 ms** |
| * MoE Communication | 0.027 | 0.5% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=4.480e+11B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=4.480e+11B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 4.564 | 91.2% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.0748 ms** × 61 层 = **4.564 ms** |
| **总计** | **5.005** | **100%** | |

> 通信合计:0.03 ms(0.5%)  — 计算合计:4.98 ms(99.5%)  — 通信/计算 = 0.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=4.654 ms, group_b=0.761 ms → 计入 max = 4.654 ms;被遮蔽的 group_b(0.761 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `ppu_m530` (SOL), BS=31, TPOT=49.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.023 | 0.1% | `generation_attn_norm` (query_mem_op, memory): mem-op 888,832B  → 单次 **0.0004 ms** × 61 层 = **0.023 ms** |
| Logits + Other | 0.776 | 5.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 31×129280×7168 (float16)  → 单次 **0.7758 ms** × 1 层 = **0.776 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 444,416B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.023 | 0.1% | `generation_ffn_norm` (query_mem_op, memory): mem-op 888,832B  → 单次 **0.0004 ms** × 61 层 = **0.023 ms** |
| * GEMM | 0.152 | 1.0% | `generation_router_gemm` (query_gemm, memory): GEMM 31×384×7168 (float16)  → 单次 **0.0025 ms** × 61 层 = **0.152 ms** |
| * MoE Communication | 8.539 | 56.0% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 28,442,624B on bw=400,000,000,000B/s  → 单次 **0.0700 ms** × 61 层 = **4.270 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 28,442,624B on bw=400,000,000,000B/s  → 单次 **0.0700 ms** × 61 层 = **4.270 ms** |
| * MoE Compute | 5.729 | 37.6% | `generation_moe` (query_moe, memory): MoE tok=1984·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0939 ms** × 61 层 = **5.729 ms** |
| **总计** | **15.242** | **100%** | |

> 通信合计:8.54 ms(56.0%)  — 计算合计:6.70 ms(44.0%)  — 通信/计算 = 1.27×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=14.421 ms, group_b=0.969 ms → 计入 max = 14.421 ms;被遮蔽的 group_b(0.969 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `gb300` (SOL), BS=119, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.026 | 0.2% | `generation_attn_norm` (query_mem_op, memory): mem-op 3,411,968B  → 单次 **0.0004 ms** × 61 层 = **0.026 ms** |
| Logits + Other | 0.236 | 1.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 119×129280×7168 (float16)  → 单次 **0.2357 ms** × 1 层 = **0.236 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,705,984B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.026 | 0.2% | `generation_ffn_norm` (query_mem_op, memory): mem-op 3,411,968B  → 单次 **0.0004 ms** × 61 层 = **0.026 ms** |
| * GEMM | 0.056 | 0.3% | `generation_router_gemm` (query_gemm, memory): GEMM 119×384×7168 (float16)  → 单次 **0.0009 ms** × 61 层 = **0.056 ms** |
| * MoE Communication | 14.569 | 87.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 109,182,976B on bw=900,000,000,000B/s  → 单次 **0.1194 ms** × 61 层 = **7.285 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 109,182,976B on bw=900,000,000,000B/s  → 单次 **0.1194 ms** × 61 层 = **7.285 ms** |
| * MoE Compute | 1.772 | 10.6% | `generation_moe` (query_moe, memory): MoE tok=7616·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0291 ms** × 61 层 = **1.772 ms** |
| **总计** | **16.685** | **100%** | |

> 通信合计:14.57 ms(87.3%)  — 计算合计:2.12 ms(12.7%)  — 通信/计算 = 6.89×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=16.397 ms, group_b=0.312 ms → 计入 max = 16.397 ms;被遮蔽的 group_b(0.312 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx_pro_5000` (SOL), BS=1, TPOT=26.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.001 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| Logits + Other | 1.379 | 11.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.3792 ms** × 1 层 = **1.379 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.251 | 2.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0041 ms** × 61 层 = **0.251 ms** |
| * MoE Communication | 0.255 | 2.1% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms** |
| * MoE Compute | 10.123 | 84.3% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1659 ms** × 61 层 = **10.123 ms** |
| **总计** | **12.010** | **100%** | |

> 通信合计:0.26 ms(2.1%)  — 计算合计:11.76 ms(97.9%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.628 ms, group_b=1.688 ms → 计入 max = 10.628 ms;被遮蔽的 group_b(1.688 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h100_sxm` (SOL), BS=1, TPOT=15.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.001 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| Logits + Other | 0.553 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.5533 ms** × 1 层 = **0.553 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.101 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0016 ms** × 61 层 = **0.101 ms** |
| * MoE Communication | 0.027 | 0.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 7.220 | 91.4% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1184 ms** × 61 层 = **7.220 ms** |
| **总计** | **7.902** | **100%** | |

> 通信合计:0.03 ms(0.3%)  — 计算合计:7.87 ms(99.7%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.348 ms, group_b=1.204 ms → 计入 max = 7.348 ms;被遮蔽的 group_b(1.204 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx_pro_6000` (SOL), BS=1, TPOT=22.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.001 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| Logits + Other | 1.161 | 11.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.1607 ms** × 1 层 = **1.161 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.211 | 2.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0035 ms** × 61 层 = **0.211 ms** |
| * MoE Communication | 0.255 | 2.5% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms** |
| * MoE Compute | 8.519 | 83.9% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1397 ms** × 61 层 = **8.519 ms** |
| **总计** | **10.148** | **100%** | |

> 通信合计:0.26 ms(2.5%)  — 计算合计:9.89 ms(97.5%)  — 通信/计算 = 0.03×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.985 ms, group_b=1.421 ms → 计入 max = 8.985 ms;被遮蔽的 group_b(1.421 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx5090` (SOL), BS=1, TPOT=19.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.001 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| Logits + Other | 1.030 | 11.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.0298 ms** × 1 层 = **1.030 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.187 | 2.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * MoE Communication | 0.255 | 2.8% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms** |
| * MoE Compute | 7.558 | 83.7% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1239 ms** × 61 层 = **7.558 ms** |
| **总计** | **9.032** | **100%** | |

> 通信合计:0.26 ms(2.8%)  — 计算合计:8.78 ms(97.2%)  — 通信/计算 = 0.03×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.000 ms, group_b=1.260 ms → 计入 max = 8.000 ms;被遮蔽的 group_b(1.260 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `ppu_m890p` (SOL), BS=53, TPOT=49.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.027 | 0.2% | `generation_attn_norm` (query_mem_op, memory): mem-op 1,519,616B  → 单次 **0.0004 ms** × 61 层 = **0.027 ms** |
| Logits + Other | 0.550 | 4.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 53×129280×7168 (float16)  → 单次 **0.5494 ms** × 1 层 = **0.549 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 759,808B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.027 | 0.2% | `generation_ffn_norm` (query_mem_op, memory): mem-op 1,519,616B  → 单次 **0.0004 ms** × 61 层 = **0.027 ms** |
| * GEMM | 0.113 | 0.9% | `generation_router_gemm` (query_gemm, memory): GEMM 53×384×7168 (float16)  → 单次 **0.0019 ms** × 61 层 = **0.113 ms** |
| * MoE Communication | 7.300 | 60.4% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 48,627,712B on bw=800,000,000,000B/s  → 单次 **0.0598 ms** × 61 层 = **3.650 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 48,627,712B on bw=800,000,000,000B/s  → 单次 **0.0598 ms** × 61 层 = **3.650 ms** |
| * MoE Compute | 4.076 | 33.7% | `generation_moe` (query_moe, memory): MoE tok=3392·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0668 ms** × 61 层 = **4.076 ms** |
| **总计** | **12.093** | **100%** | |

> 通信合计:7.30 ms(60.4%)  — 计算合计:4.79 ms(39.6%)  — 通信/计算 = 1.52×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=11.489 ms, group_b=0.697 ms → 计入 max = 11.489 ms;被遮蔽的 group_b(0.697 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `ascend_950pr` (SOL), BS=1, TPOT=21.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.001 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| Logits + Other | 1.159 | 11.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.1585 ms** × 1 层 = **1.159 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.210 | 2.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0035 ms** × 61 层 = **0.210 ms** |
| * MoE Communication | 0.035 | 0.4% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0003 ms** × 61 层 = **0.017 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0003 ms** × 61 层 = **0.017 ms** |
| * MoE Compute | 8.503 | 85.8% | `generation_moe` (query_moe, memory): MoE tok=4·topk=6, H=7168, I=3072, E=384/EP=4  → 单次 **0.1394 ms** × 61 层 = **8.503 ms** |
| **总计** | **9.909** | **100%** | |

> 通信合计:0.03 ms(0.4%)  — 计算合计:9.87 ms(99.6%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.749 ms, group_b=1.418 ms → 计入 max = 8.749 ms;被遮蔽的 group_b(1.418 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `l20` (SOL), BS=1, TPOT=61.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.002 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| Logits + Other | 2.145 | 6.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **2.1454 ms** × 1 层 = **2.145 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| * GEMM | 0.390 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0064 ms** × 61 层 = **0.390 ms** |
| * MoE Communication | 0.490 | 1.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0040 ms** × 61 层 = **0.245 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0040 ms** × 61 层 = **0.245 ms** |
| * MoE Compute | 27.994 | 90.2% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.4589 ms** × 61 层 = **27.994 ms** |
| **总计** | **31.023** | **100%** | |

> 通信合计:0.49 ms(1.6%)  — 计算合计:30.53 ms(98.4%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=28.873 ms, group_b=4.667 ms → 计入 max = 28.873 ms;被遮蔽的 group_b(4.667 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h20_96gb` (SOL), BS=1, TPOT=12.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.000 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| Logits + Other | 0.452 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.4521 ms** × 1 层 = **0.452 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.000 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 0.082 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0013 ms** × 61 层 = **0.082 ms** |
| * MoE Communication | 0.027 | 0.4% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 5.899 | 91.3% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.0967 ms** × 61 层 = **5.899 ms** |
| **总计** | **6.461** | **100%** | |

> 通信合计:0.03 ms(0.4%)  — 计算合计:6.43 ms(99.6%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.009 ms, group_b=0.983 ms → 计入 max = 6.009 ms;被遮蔽的 group_b(0.983 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h20` (SOL), BS=1, TPOT=12.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.000 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| Logits + Other | 0.452 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.4521 ms** × 1 层 = **0.452 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.000 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 0.082 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0013 ms** × 61 层 = **0.082 ms** |
| * MoE Communication | 0.027 | 0.4% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 5.899 | 91.3% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.0967 ms** × 61 层 = **5.899 ms** |
| **总计** | **6.461** | **100%** | |

> 通信合计:0.03 ms(0.4%)  — 计算合计:6.43 ms(99.6%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.009 ms, group_b=0.983 ms → 计入 max = 6.009 ms;被遮蔽的 group_b(0.983 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `gb300` (SOL), BS=102, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.022 | 0.2% | `generation_attn_norm` (query_mem_op, memory): mem-op 2,924,544B  → 单次 **0.0004 ms** × 61 层 = **0.022 ms** |
| Logits + Other | 0.235 | 1.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 102×129280×7168 (float16)  → 单次 **0.2351 ms** × 1 层 = **0.235 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,462,272B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.022 | 0.2% | `generation_ffn_norm` (query_mem_op, memory): mem-op 2,924,544B  → 单次 **0.0004 ms** × 61 层 = **0.022 ms** |
| * GEMM | 0.054 | 0.4% | `generation_router_gemm` (query_gemm, memory): GEMM 102×384×7168 (float16)  → 单次 **0.0009 ms** × 61 层 = **0.054 ms** |
| * MoE Communication | 12.488 | 85.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 93,585,408B on bw=900,000,000,000B/s  → 单次 **0.1024 ms** × 61 层 = **6.244 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 93,585,408B on bw=900,000,000,000B/s  → 单次 **0.1024 ms** × 61 层 = **6.244 ms** |
| * MoE Compute | 1.762 | 12.1% | `generation_moe` (query_moe, memory): MoE tok=6528·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0289 ms** × 61 层 = **1.762 ms** |
| **总计** | **14.583** | **100%** | |

> 通信合计:12.49 ms(85.6%)  — 计算合计:2.10 ms(14.4%)  — 通信/计算 = 5.96×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=14.303 ms, group_b=0.308 ms → 计入 max = 14.303 ms;被遮蔽的 group_b(0.308 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `b200_sxm` (SOL), BS=100, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.022 | 0.1% | `generation_attn_norm` (query_mem_op, memory): mem-op 2,867,200B  → 单次 **0.0004 ms** × 61 层 = **0.022 ms** |
| Logits + Other | 0.235 | 1.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 100×129280×7168 (float16)  → 单次 **0.2351 ms** × 1 层 = **0.235 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,433,600B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.022 | 0.1% | `generation_ffn_norm` (query_mem_op, memory): mem-op 2,867,200B  → 单次 **0.0004 ms** × 61 层 = **0.022 ms** |
| * GEMM | 0.053 | 0.3% | `generation_router_gemm` (query_gemm, memory): GEMM 100×384×7168 (float16)  → 单次 **0.0009 ms** × 61 层 = **0.053 ms** |
| * MoE Communication | 1.360 | 8.9% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 11,468,800B on bw=900,000,000,000B/s  → 单次 **0.0112 ms** × 61 层 = **0.680 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 11,468,800B on bw=900,000,000,000B/s  → 单次 **0.0112 ms** × 61 层 = **0.680 ms** |
| * MoE Compute | 13.661 | 89.0% | `generation_moe` (query_moe, memory): MoE tok=800·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2239 ms** × 61 层 = **13.661 ms** |
| **总计** | **15.354** | **100%** | |

> 通信合计:1.36 ms(8.9%)  — 计算合计:13.99 ms(91.1%)  — 通信/计算 = 0.10×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=15.075 ms, group_b=0.307 ms → 计入 max = 15.075 ms;被遮蔽的 group_b(0.307 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `b300_sxm` (SOL), BS=100, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.022 | 0.1% | `generation_attn_norm` (query_mem_op, memory): mem-op 2,867,200B  → 单次 **0.0004 ms** × 61 层 = **0.022 ms** |
| Logits + Other | 0.235 | 1.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 100×129280×7168 (float16)  → 单次 **0.2351 ms** × 1 层 = **0.235 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,433,600B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.022 | 0.1% | `generation_ffn_norm` (query_mem_op, memory): mem-op 2,867,200B  → 单次 **0.0004 ms** × 61 层 = **0.022 ms** |
| * GEMM | 0.053 | 0.3% | `generation_router_gemm` (query_gemm, memory): GEMM 100×384×7168 (float16)  → 单次 **0.0009 ms** × 61 层 = **0.053 ms** |
| * MoE Communication | 1.360 | 8.9% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 11,468,800B on bw=900,000,000,000B/s  → 单次 **0.0112 ms** × 61 层 = **0.680 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 11,468,800B on bw=900,000,000,000B/s  → 单次 **0.0112 ms** × 61 层 = **0.680 ms** |
| * MoE Compute | 13.661 | 89.0% | `generation_moe` (query_moe, memory): MoE tok=800·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2239 ms** × 61 层 = **13.661 ms** |
| **总计** | **15.354** | **100%** | |

> 通信合计:1.36 ms(8.9%)  — 计算合计:13.99 ms(91.1%)  — 通信/计算 = 0.10×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=15.075 ms, group_b=0.307 ms → 计入 max = 15.075 ms;被遮蔽的 group_b(0.307 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx4090` (SOL), BS=1, TPOT=52.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.002 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| Logits + Other | 1.839 | 6.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.8389 ms** × 1 层 = **1.839 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| * GEMM | 0.334 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0055 ms** × 61 层 = **0.334 ms** |
| * MoE Communication | 0.437 | 1.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms** |
| * MoE Compute | 23.995 | 90.2% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.3934 ms** × 61 层 = **23.995 ms** |
| **总计** | **26.608** | **100%** | |

> 通信合计:0.44 ms(1.6%)  — 计算合计:26.17 ms(98.4%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=24.766 ms, group_b=4.000 ms → 计入 max = 24.766 ms;被遮蔽的 group_b(4.000 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h100_sxm` (SOL), BS=1, TPOT=15.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.001 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| Logits + Other | 0.553 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.5533 ms** × 1 层 = **0.553 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.101 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0016 ms** × 61 层 = **0.101 ms** |
| * MoE Communication | 0.027 | 0.3% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 7.220 | 91.4% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1184 ms** × 61 层 = **7.220 ms** |
| **总计** | **7.902** | **100%** | |

> 通信合计:0.03 ms(0.3%)  — 计算合计:7.87 ms(99.7%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.348 ms, group_b=1.204 ms → 计入 max = 7.348 ms;被遮蔽的 group_b(1.204 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `gb200` (SOL), BS=102, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.022 | 0.2% | `generation_attn_norm` (query_mem_op, memory): mem-op 2,924,544B  → 单次 **0.0004 ms** × 61 层 = **0.022 ms** |
| Logits + Other | 0.235 | 1.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 102×129280×7168 (float16)  → 单次 **0.2351 ms** × 1 层 = **0.235 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,462,272B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.022 | 0.2% | `generation_ffn_norm` (query_mem_op, memory): mem-op 2,924,544B  → 单次 **0.0004 ms** × 61 层 = **0.022 ms** |
| * GEMM | 0.054 | 0.4% | `generation_router_gemm` (query_gemm, memory): GEMM 102×384×7168 (float16)  → 单次 **0.0009 ms** × 61 层 = **0.054 ms** |
| * MoE Communication | 12.488 | 85.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 93,585,408B on bw=900,000,000,000B/s  → 单次 **0.1024 ms** × 61 层 = **6.244 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 93,585,408B on bw=900,000,000,000B/s  → 单次 **0.1024 ms** × 61 层 = **6.244 ms** |
| * MoE Compute | 1.762 | 12.1% | `generation_moe` (query_moe, memory): MoE tok=6528·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0289 ms** × 61 层 = **1.762 ms** |
| **总计** | **14.583** | **100%** | |

> 通信合计:12.49 ms(85.6%)  — 计算合计:2.10 ms(14.4%)  — 通信/计算 = 5.96×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=14.303 ms, group_b=0.308 ms → 计入 max = 14.303 ms;被遮蔽的 group_b(0.308 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `mi308x` (SOL), BS=1, TPOT=10.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.000 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| Logits + Other | 0.350 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.3497 ms** × 1 层 = **0.350 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.000 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 0.064 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0010 ms** × 61 层 = **0.064 ms** |
| * MoE Communication | 0.027 | 0.5% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=4.480e+11B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=4.480e+11B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 4.564 | 91.2% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.0748 ms** × 61 层 = **4.564 ms** |
| **总计** | **5.005** | **100%** | |

> 通信合计:0.03 ms(0.5%)  — 计算合计:4.98 ms(99.5%)  — 通信/计算 = 0.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=4.654 ms, group_b=0.761 ms → 计入 max = 4.654 ms;被遮蔽的 group_b(0.761 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h800_sxm` (SOL), BS=1, TPOT=15.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.001 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| Logits + Other | 0.553 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.5533 ms** × 1 层 = **0.553 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.101 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0016 ms** × 61 层 = **0.101 ms** |
| * MoE Communication | 0.061 | 0.8% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0005 ms** × 61 层 = **0.031 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0005 ms** × 61 层 = **0.031 ms** |
| * MoE Compute | 7.220 | 91.0% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1184 ms** × 61 层 = **7.220 ms** |
| **总计** | **7.936** | **100%** | |

> 通信合计:0.06 ms(0.8%)  — 计算合计:7.87 ms(99.2%)  — 通信/计算 = 0.01×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.382 ms, group_b=1.204 ms → 计入 max = 7.382 ms;被遮蔽的 group_b(1.204 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ascend_950pr` (SOL), BS=1, TPOT=22.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.001 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| Logits + Other | 1.159 | 11.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.1585 ms** × 1 层 = **1.159 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.210 | 2.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0035 ms** × 61 层 = **0.210 ms** |
| * MoE Communication | 0.035 | 0.4% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0003 ms** × 61 层 = **0.017 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0003 ms** × 61 层 = **0.017 ms** |
| * MoE Compute | 8.503 | 85.8% | `generation_moe` (query_moe, memory): MoE tok=4·topk=6, H=7168, I=3072, E=384/EP=4  → 单次 **0.1394 ms** × 61 层 = **8.503 ms** |
| **总计** | **9.909** | **100%** | |

> 通信合计:0.03 ms(0.4%)  — 计算合计:9.87 ms(99.6%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.749 ms, group_b=1.418 ms → 计入 max = 8.749 ms;被遮蔽的 group_b(1.418 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ppu_m530` (SOL), BS=26, TPOT=49.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.019 | 0.1% | `generation_attn_norm` (query_mem_op, memory): mem-op 745,472B  → 单次 **0.0003 ms** × 61 层 = **0.019 ms** |
| Logits + Other | 0.775 | 5.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 26×129280×7168 (float16)  → 单次 **0.7752 ms** × 1 层 = **0.775 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 372,736B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.019 | 0.1% | `generation_ffn_norm` (query_mem_op, memory): mem-op 745,472B  → 单次 **0.0003 ms** × 61 层 = **0.019 ms** |
| * GEMM | 0.150 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 26×384×7168 (float16)  → 单次 **0.0025 ms** × 61 层 = **0.150 ms** |
| * MoE Communication | 7.162 | 51.7% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 23,855,104B on bw=400,000,000,000B/s  → 单次 **0.0587 ms** × 61 层 = **3.581 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 23,855,104B on bw=400,000,000,000B/s  → 单次 **0.0587 ms** × 61 层 = **3.581 ms** |
| * MoE Compute | 5.719 | 41.3% | `generation_moe` (query_moe, memory): MoE tok=1664·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0938 ms** × 61 层 = **5.719 ms** |
| **总计** | **13.845** | **100%** | |

> 通信合计:7.16 ms(51.7%)  — 计算合计:6.68 ms(48.3%)  — 通信/计算 = 1.07×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=13.031 ms, group_b=0.965 ms → 计入 max = 13.031 ms;被遮蔽的 group_b(0.965 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `mi355x` (SOL), BS=97, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.021 | 0.1% | `generation_attn_norm` (query_mem_op, memory): mem-op 2,781,184B  → 单次 **0.0003 ms** × 61 层 = **0.021 ms** |
| Logits + Other | 0.235 | 1.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 97×129280×7168 (float16)  → 单次 **0.2350 ms** × 1 层 = **0.235 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,390,592B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.021 | 0.1% | `generation_ffn_norm` (query_mem_op, memory): mem-op 2,781,184B  → 单次 **0.0003 ms** × 61 层 = **0.021 ms** |
| * GEMM | 0.053 | 0.3% | `generation_router_gemm` (query_gemm, memory): GEMM 97×384×7168 (float16)  → 单次 **0.0009 ms** × 61 层 = **0.053 ms** |
| * MoE Communication | 2.209 | 13.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 11,124,736B on bw=5.375e+11B/s  → 单次 **0.0181 ms** × 61 层 = **1.105 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 11,124,736B on bw=5.375e+11B/s  → 单次 **0.0181 ms** × 61 层 = **1.105 ms** |
| * MoE Compute | 13.659 | 84.3% | `generation_moe` (query_moe, memory): MoE tok=776·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2239 ms** × 61 层 = **13.659 ms** |
| **总计** | **16.199** | **100%** | |

> 通信合计:2.21 ms(13.6%)  — 计算合计:13.99 ms(86.4%)  — 通信/计算 = 0.16×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=15.922 ms, group_b=0.307 ms → 计入 max = 15.922 ms;被遮蔽的 group_b(0.307 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx_pro_5000` (SOL), BS=1, TPOT=26.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.001 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| Logits + Other | 1.379 | 11.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.3792 ms** × 1 层 = **1.379 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.251 | 2.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0041 ms** × 61 层 = **0.251 ms** |
| * MoE Communication | 0.255 | 2.1% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms** |
| * MoE Compute | 10.123 | 84.3% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1659 ms** × 61 层 = **10.123 ms** |
| **总计** | **12.010** | **100%** | |

> 通信合计:0.26 ms(2.1%)  — 计算合计:11.76 ms(97.9%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.628 ms, group_b=1.688 ms → 计入 max = 10.628 ms;被遮蔽的 group_b(1.688 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ppu_m890l` (SOL), BS=44, TPOT=49.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.023 | 0.2% | `generation_attn_norm` (query_mem_op, memory): mem-op 1,261,568B  → 单次 **0.0004 ms** × 61 层 = **0.023 ms** |
| Logits + Other | 0.549 | 5.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 44×129280×7168 (float16)  → 单次 **0.5486 ms** × 1 层 = **0.549 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 630,784B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.023 | 0.2% | `generation_ffn_norm` (query_mem_op, memory): mem-op 1,261,568B  → 单次 **0.0004 ms** × 61 层 = **0.023 ms** |
| * GEMM | 0.111 | 1.0% | `generation_router_gemm` (query_gemm, memory): GEMM 44×384×7168 (float16)  → 单次 **0.0018 ms** × 61 层 = **0.111 ms** |
| * MoE Communication | 6.060 | 56.0% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 40,370,176B on bw=800,000,000,000B/s  → 单次 **0.0497 ms** × 61 层 = **3.030 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 40,370,176B on bw=800,000,000,000B/s  → 单次 **0.0497 ms** × 61 层 = **3.030 ms** |
| * MoE Compute | 4.063 | 37.5% | `generation_moe` (query_moe, memory): MoE tok=2816·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0666 ms** × 61 层 = **4.063 ms** |
| **总计** | **10.828** | **100%** | |

> 通信合计:6.06 ms(56.0%)  — 计算合计:4.77 ms(44.0%)  — 通信/计算 = 1.27×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.234 ms, group_b=0.692 ms → 计入 max = 10.234 ms;被遮蔽的 group_b(0.692 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx_pro_6000` (SOL), BS=1, TPOT=22.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.001 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| Logits + Other | 1.161 | 11.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.1607 ms** × 1 层 = **1.161 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.211 | 2.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0035 ms** × 61 层 = **0.211 ms** |
| * MoE Communication | 0.255 | 2.5% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms** |
| * MoE Compute | 8.519 | 83.9% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1397 ms** × 61 层 = **8.519 ms** |
| **总计** | **10.148** | **100%** | |

> 通信合计:0.26 ms(2.5%)  — 计算合计:9.89 ms(97.5%)  — 通信/计算 = 0.03×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.985 ms, group_b=1.421 ms → 计入 max = 8.985 ms;被遮蔽的 group_b(1.421 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h200_sxm` (SOL), BS=1, TPOT=11.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.000 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| Logits + Other | 0.386 | 7.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.3862 ms** × 1 层 = **0.386 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.000 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 0.070 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0012 ms** × 61 层 = **0.070 ms** |
| * MoE Communication | 0.027 | 0.5% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0002 ms** × 61 层 = **0.014 ms** |
| * MoE Compute | 5.039 | 91.2% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.0826 ms** × 61 层 = **5.039 ms** |
| **总计** | **5.523** | **100%** | |

> 通信合计:0.03 ms(0.5%)  — 计算合计:5.50 ms(99.5%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.136 ms, group_b=0.840 ms → 计入 max = 5.136 ms;被遮蔽的 group_b(0.840 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `l20` (SOL), BS=1, TPOT=61.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.002 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| Logits + Other | 2.145 | 6.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **2.1454 ms** × 1 层 = **2.145 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| * GEMM | 0.390 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0064 ms** × 61 层 = **0.390 ms** |
| * MoE Communication | 0.490 | 1.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0040 ms** × 61 层 = **0.245 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0040 ms** × 61 层 = **0.245 ms** |
| * MoE Compute | 27.994 | 90.2% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.4589 ms** × 61 层 = **27.994 ms** |
| **总计** | **31.023** | **100%** | |

> 通信合计:0.49 ms(1.6%)  — 计算合计:30.53 ms(98.4%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=28.873 ms, group_b=4.667 ms → 计入 max = 28.873 ms;被遮蔽的 group_b(4.667 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx5090` (SOL), BS=1, TPOT=20.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.001 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| Logits + Other | 1.030 | 11.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.0298 ms** × 1 层 = **1.030 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 0.187 | 2.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0031 ms** × 61 层 = **0.187 ms** |
| * MoE Communication | 0.255 | 2.8% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0021 ms** × 61 层 = **0.128 ms** |
| * MoE Compute | 7.558 | 83.7% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1239 ms** × 61 层 = **7.558 ms** |
| **总计** | **9.032** | **100%** | |

> 通信合计:0.26 ms(2.8%)  — 计算合计:8.78 ms(97.2%)  — 通信/计算 = 0.03×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.000 ms, group_b=1.260 ms → 计入 max = 8.000 ms;被遮蔽的 group_b(1.260 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx4090_48gb` (SOL), BS=1, TPOT=52.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.002 | 0.0% | `generation_attn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| Logits + Other | 1.839 | 6.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.8389 ms** × 1 层 = **1.839 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_ffn_norm` (query_mem_op, memory): mem-op 28,672B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| * GEMM | 0.334 | 1.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×384×7168 (float16)  → 单次 **0.0055 ms** × 61 层 = **0.334 ms** |
| * MoE Communication | 0.437 | 1.6% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0036 ms** × 61 层 = **0.219 ms** |
| * MoE Compute | 23.995 | 90.2% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.3934 ms** × 61 层 = **23.995 ms** |
| **总计** | **26.608** | **100%** | |

> 通信合计:0.44 ms(1.6%)  — 计算合计:26.17 ms(98.4%)  — 通信/计算 = 0.02×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=24.766 ms, group_b=4.000 ms → 计入 max = 24.766 ms;被遮蔽的 group_b(4.000 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ppu_m890p` (SOL), BS=44, TPOT=49.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.023 | 0.2% | `generation_attn_norm` (query_mem_op, memory): mem-op 1,261,568B  → 单次 **0.0004 ms** × 61 层 = **0.023 ms** |
| Logits + Other | 0.549 | 5.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 44×129280×7168 (float16)  → 单次 **0.5486 ms** × 1 层 = **0.549 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 630,784B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.023 | 0.2% | `generation_ffn_norm` (query_mem_op, memory): mem-op 1,261,568B  → 单次 **0.0004 ms** × 61 层 = **0.023 ms** |
| * GEMM | 0.111 | 1.0% | `generation_router_gemm` (query_gemm, memory): GEMM 44×384×7168 (float16)  → 单次 **0.0018 ms** × 61 层 = **0.111 ms** |
| * MoE Communication | 6.060 | 56.0% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 40,370,176B on bw=800,000,000,000B/s  → 单次 **0.0497 ms** × 61 层 = **3.030 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 40,370,176B on bw=800,000,000,000B/s  → 单次 **0.0497 ms** × 61 层 = **3.030 ms** |
| * MoE Compute | 4.063 | 37.5% | `generation_moe` (query_moe, memory): MoE tok=2816·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0666 ms** × 61 层 = **4.063 ms** |
| **总计** | **10.828** | **100%** | |

> 通信合计:6.06 ms(56.0%)  — 计算合计:4.77 ms(44.0%)  — 通信/计算 = 1.27×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.234 ms, group_b=0.692 ms → 计入 max = 10.234 ms;被遮蔽的 group_b(0.692 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=77, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.204 | 1.0% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.083): mem-op 2,207,744B  → 单次 **0.0033 ms** × 61 层 = **0.204 ms** |
| Logits + Other | 0.296 | 1.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 77×129280×7168 (float16)  → 单次 **0.2929 ms** × 1 层 = **0.293 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.043): mem-op 1,103,872B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.204 | 1.0% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.083): mem-op 2,207,744B  → 单次 **0.0033 ms** × 61 层 = **0.204 ms** |
| * GEMM | 0.369 | 1.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 77×384×7168 (float16)  → 单次 **0.0060 ms** × 61 层 = **0.369 ms** |
| * MoE Communication | 2.007 | 10.0% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 8,830,976B on bw=900,000,000,000B/s  → 单次 **0.0164 ms** × 61 层 = **1.003 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 8,830,976B on bw=900,000,000,000B/s  → 单次 **0.0164 ms** × 61 层 = **1.003 ms** |
| * MoE Compute | 17.059 | 84.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=616·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2796 ms** × 61 层 = **17.059 ms** |
| **总计** | **20.138** | **100%** | |

> 通信合计:2.01 ms(10.0%)  — 计算合计:18.13 ms(90.0%)  — 通信/计算 = 0.11×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=19.434 ms, group_b=1.170 ms → 计入 max = 19.434 ms;被遮蔽的 group_b(1.170 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=77, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.204 | 1.0% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.083): mem-op 2,207,744B  → 单次 **0.0033 ms** × 61 层 = **0.204 ms** |
| Logits + Other | 0.296 | 1.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 77×129280×7168 (float16)  → 单次 **0.2929 ms** × 1 层 = **0.293 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.043): mem-op 1,103,872B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.204 | 1.0% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.083): mem-op 2,207,744B  → 单次 **0.0033 ms** × 61 层 = **0.204 ms** |
| * GEMM | 0.369 | 1.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 77×384×7168 (float16)  → 单次 **0.0060 ms** × 61 层 = **0.369 ms** |
| * MoE Communication | 2.007 | 10.0% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 8,830,976B on bw=900,000,000,000B/s  → 单次 **0.0164 ms** × 61 层 = **1.003 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 8,830,976B on bw=900,000,000,000B/s  → 单次 **0.0164 ms** × 61 层 = **1.003 ms** |
| * MoE Compute | 17.059 | 84.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=616·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2796 ms** × 61 层 = **17.059 ms** |
| **总计** | **20.138** | **100%** | |

> 通信合计:2.01 ms(10.0%)  — 计算合计:18.13 ms(90.0%)  — 通信/计算 = 0.11×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=19.434 ms, group_b=1.170 ms → 计入 max = 19.434 ms;被遮蔽的 group_b(1.170 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h20` (EMPIRICAL), BS=1, TPOT=19.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 2.0% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0023): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 0.568 | 6.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.5651 ms** × 1 层 = **0.565 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 2.0% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0023): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.408 | 4.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0067 ms** × 61 层 = **0.408 ms** |
| * MoE Communication | 0.646 | 6.9% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 7.374 | 78.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1209 ms** × 61 层 = **7.374 ms** |
| **总计** | **9.363** | **100%** | |

> 通信合计:0.65 ms(6.9%)  — 计算合计:8.72 ms(93.1%)  — 通信/计算 = 0.07×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.428 ms, group_b=2.022 ms → 计入 max = 8.428 ms;被遮蔽的 group_b(2.022 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `gb200` (EMPIRICAL), BS=85, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.206 | 1.2% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.09): mem-op 2,437,120B  → 单次 **0.0034 ms** × 61 层 = **0.206 ms** |
| Logits + Other | 0.296 | 1.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 85×129280×7168 (float16)  → 单次 **0.2932 ms** × 1 层 = **0.293 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.048): mem-op 1,218,560B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.206 | 1.2% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.09): mem-op 2,437,120B  → 单次 **0.0034 ms** × 61 层 = **0.206 ms** |
| * GEMM | 0.370 | 2.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 85×384×7168 (float16)  → 单次 **0.0061 ms** × 61 层 = **0.370 ms** |
| * MoE Communication | 13.875 | 79.5% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 77,987,840B on bw=900,000,000,000B/s  → 单次 **0.1137 ms** × 61 层 = **6.938 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 77,987,840B on bw=900,000,000,000B/s  → 单次 **0.1137 ms** × 61 层 = **6.938 ms** |
| * MoE Compute | 2.494 | 14.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=5440·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0409 ms** × 61 层 = **2.494 ms** |
| **总计** | **17.448** | **100%** | |

> 通信合计:13.88 ms(79.5%)  — 计算合计:3.57 ms(20.5%)  — 通信/计算 = 3.88×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=16.739 ms, group_b=1.173 ms → 计入 max = 16.739 ms;被遮蔽的 group_b(1.173 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `gb300` (EMPIRICAL), BS=85, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.206 | 1.2% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.09): mem-op 2,437,120B  → 单次 **0.0034 ms** × 61 层 = **0.206 ms** |
| Logits + Other | 0.296 | 1.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 85×129280×7168 (float16)  → 单次 **0.2932 ms** × 1 层 = **0.293 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.048): mem-op 1,218,560B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.206 | 1.2% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.09): mem-op 2,437,120B  → 单次 **0.0034 ms** × 61 层 = **0.206 ms** |
| * GEMM | 0.370 | 2.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 85×384×7168 (float16)  → 单次 **0.0061 ms** × 61 层 = **0.370 ms** |
| * MoE Communication | 13.875 | 79.5% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 77,987,840B on bw=900,000,000,000B/s  → 单次 **0.1137 ms** × 61 层 = **6.938 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 77,987,840B on bw=900,000,000,000B/s  → 单次 **0.1137 ms** × 61 层 = **6.938 ms** |
| * MoE Compute | 2.494 | 14.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=5440·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0409 ms** × 61 层 = **2.494 ms** |
| **总计** | **17.448** | **100%** | |

> 通信合计:13.88 ms(79.5%)  — 计算合计:3.57 ms(20.5%)  — 通信/计算 = 3.88×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=16.739 ms, group_b=1.173 ms → 计入 max = 16.739 ms;被遮蔽的 group_b(1.173 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h20_96gb` (EMPIRICAL), BS=1, TPOT=19.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 2.0% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0023): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 0.568 | 6.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.5651 ms** × 1 层 = **0.565 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 2.0% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0023): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.408 | 4.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0067 ms** × 61 层 = **0.408 ms** |
| * MoE Communication | 0.646 | 6.9% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 7.374 | 78.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1209 ms** × 61 层 = **7.374 ms** |
| **总计** | **9.363** | **100%** | |

> 通信合计:0.65 ms(6.9%)  — 计算合计:8.72 ms(93.1%)  — 通信/计算 = 0.07×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.428 ms, group_b=2.022 ms → 计入 max = 8.428 ms;被遮蔽的 group_b(2.022 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h100_sxm` (EMPIRICAL), BS=1, TPOT=23.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 1.6% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0028): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 0.695 | 6.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.6917 ms** × 1 层 = **0.692 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 1.6% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0028): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.431 | 3.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0071 ms** × 61 层 = **0.431 ms** |
| * MoE Communication | 0.646 | 5.8% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 9.025 | 80.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1479 ms** × 61 层 = **9.025 ms** |
| **总计** | **11.164** | **100%** | |

> 通信合计:0.65 ms(5.8%)  — 计算合计:10.52 ms(94.2%)  — 通信/计算 = 0.06×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.102 ms, group_b=2.298 ms → 计入 max = 10.102 ms;被遮蔽的 group_b(2.298 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `ppu_m890p` (EMPIRICAL), BS=35, TPOT=49.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.206 | 1.6% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.088): mem-op 1,003,520B  → 单次 **0.0034 ms** × 61 层 = **0.206 ms** |
| Logits + Other | 0.688 | 5.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 35×129280×7168 (float16)  → 单次 **0.6849 ms** × 1 层 = **0.685 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.046): mem-op 501,760B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.206 | 1.6% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.088): mem-op 1,003,520B  → 单次 **0.0034 ms** × 61 层 = **0.206 ms** |
| * GEMM | 0.440 | 3.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 35×384×7168 (float16)  → 单次 **0.0072 ms** × 61 层 = **0.440 ms** |
| * MoE Communication | 6.428 | 49.3% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 32,112,640B on bw=800,000,000,000B/s  → 单次 **0.0527 ms** × 61 层 = **3.214 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 32,112,640B on bw=800,000,000,000B/s  → 单次 **0.0527 ms** × 61 层 = **3.214 ms** |
| * MoE Compute | 5.062 | 38.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2240·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0830 ms** × 61 层 = **5.062 ms** |
| **总计** | **13.029** | **100%** | |

> 通信合计:6.43 ms(49.3%)  — 计算合计:6.60 ms(50.7%)  — 通信/计算 = 0.97×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=11.930 ms, group_b=1.651 ms → 计入 max = 11.930 ms;被遮蔽的 group_b(1.651 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `l20` (EMPIRICAL), BS=1, TPOT=89.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.186 | 0.5% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.011): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms** |
| Logits + Other | 2.685 | 6.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **2.6818 ms** × 1 层 = **2.682 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0055): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.186 | 0.5% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.011): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms** |
| * GEMM | 0.792 | 2.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0130 ms** × 61 层 = **0.792 ms** |
| * MoE Communication | 1.562 | 3.9% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0139 ms** × 61 层 = **0.849 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0117 ms** × 61 层 = **0.713 ms** |
| * MoE Compute | 34.992 | 86.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.5736 ms** × 61 层 = **34.992 ms** |
| **总计** | **40.403** | **100%** | |

> 通信合计:1.56 ms(3.9%)  — 计算合计:38.84 ms(96.1%)  — 通信/计算 = 0.04×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=37.347 ms, group_b=6.322 ms → 计入 max = 37.347 ms;被遮蔽的 group_b(6.322 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h800_sxm` (EMPIRICAL), BS=1, TPOT=23.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 1.6% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0028): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 0.695 | 6.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.6917 ms** × 1 层 = **0.692 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 1.6% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0028): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.431 | 3.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0071 ms** × 61 层 = **0.431 ms** |
| * MoE Communication | 0.692 | 6.2% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0057 ms** × 61 层 = **0.346 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0057 ms** × 61 层 = **0.346 ms** |
| * MoE Compute | 9.025 | 80.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1479 ms** × 61 层 = **9.025 ms** |
| **总计** | **11.209** | **100%** | |

> 通信合计:0.69 ms(6.2%)  — 计算合计:10.52 ms(93.8%)  — 通信/计算 = 0.07×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.147 ms, group_b=2.298 ms → 计入 max = 10.147 ms;被遮蔽的 group_b(2.298 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `mi355x` (EMPIRICAL), BS=75, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.203 | 1.0% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.081): mem-op 2,150,400B  → 单次 **0.0033 ms** × 61 层 = **0.203 ms** |
| Logits + Other | 0.296 | 1.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 75×129280×7168 (float16)  → 单次 **0.2928 ms** × 1 层 = **0.293 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.042): mem-op 1,075,200B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.203 | 1.0% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.081): mem-op 2,150,400B  → 单次 **0.0033 ms** × 61 层 = **0.203 ms** |
| * GEMM | 0.368 | 1.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 75×384×7168 (float16)  → 单次 **0.0060 ms** × 61 层 = **0.368 ms** |
| * MoE Communication | 2.683 | 12.9% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 8,601,600B on bw=5.375e+11B/s  → 单次 **0.0225 ms** × 61 层 = **1.373 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 8,601,600B on bw=5.375e+11B/s  → 单次 **0.0215 ms** × 61 层 = **1.310 ms** |
| * MoE Compute | 17.057 | 82.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=600·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2796 ms** × 61 层 = **17.057 ms** |
| **总计** | **20.811** | **100%** | |

> 通信合计:2.68 ms(12.9%)  — 计算合计:18.13 ms(87.1%)  — 通信/计算 = 0.15×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=20.108 ms, group_b=1.170 ms → 计入 max = 20.108 ms;被遮蔽的 group_b(1.170 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `ascend_950pr` (EMPIRICAL), BS=1, TPOT=33.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 1.3% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0059): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 1.451 | 10.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.4481 ms** × 1 层 = **1.448 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.003): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 1.3% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0059): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.568 | 4.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0093 ms** × 61 层 = **0.568 ms** |
| * MoE Communication | 0.652 | 4.8% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0054 ms** × 61 层 = **0.327 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0053 ms** × 61 层 = **0.326 ms** |
| * MoE Compute | 10.629 | 77.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4·topk=6, H=7168, I=3072, E=384/EP=4  → 单次 **0.1742 ms** × 61 层 = **10.629 ms** |
| **总计** | **13.669** | **100%** | |

> 通信合计:0.65 ms(4.8%)  — 计算合计:13.02 ms(95.2%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=11.849 ms, group_b=2.565 ms → 计入 max = 11.849 ms;被遮蔽的 group_b(2.565 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h200_sxm` (EMPIRICAL), BS=1, TPOT=17.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.183 | 2.2% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.002): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| Logits + Other | 0.486 | 5.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.4827 ms** × 1 层 = **0.483 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00099): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.183 | 2.2% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.002): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 0.393 | 4.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0064 ms** × 61 层 = **0.393 ms** |
| * MoE Communication | 0.646 | 7.9% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 6.299 | 76.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1033 ms** × 61 层 = **6.299 ms** |
| **总计** | **8.190** | **100%** | |

> 通信合计:0.65 ms(7.9%)  — 计算合计:7.54 ms(92.1%)  — 通信/计算 = 0.09×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.338 ms, group_b=1.843 ms → 计入 max = 7.338 ms;被遮蔽的 group_b(1.843 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `mi308x` (EMPIRICAL), BS=1, TPOT=15.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.183 | 2.4% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0018): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| Logits + Other | 0.440 | 5.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.4372 ms** × 1 层 = **0.437 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0009): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.183 | 2.4% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0018): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 0.384 | 5.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0063 ms** × 61 层 = **0.384 ms** |
| * MoE Communication | 0.643 | 8.5% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 114,688B on bw=4.480e+11B/s  → 单次 **0.0053 ms** × 61 层 = **0.322 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 114,688B on bw=4.480e+11B/s  → 单次 **0.0053 ms** × 61 层 = **0.321 ms** |
| * MoE Compute | 5.704 | 75.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.0935 ms** × 61 层 = **5.704 ms** |
| **总计** | **7.539** | **100%** | |

> 通信合计:0.64 ms(8.5%)  — 计算合计:6.90 ms(91.5%)  — 通信/计算 = 0.09×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.732 ms, group_b=1.744 ms → 计入 max = 6.732 ms;被遮蔽的 group_b(1.744 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx5090` (EMPIRICAL), BS=1, TPOT=30.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 1.4% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0053): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 1.290 | 10.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.2872 ms** × 1 层 = **1.287 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0026): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 1.4% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0053): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.539 | 4.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0088 ms** × 61 层 = **0.539 ms** |
| * MoE Communication | 1.106 | 8.7% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0096 ms** × 61 层 = **0.588 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0085 ms** × 61 层 = **0.518 ms** |
| * MoE Compute | 9.448 | 74.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1549 ms** × 61 层 = **9.448 ms** |
| **总计** | **12.751** | **100%** | |

> 通信合计:1.11 ms(8.7%)  — 计算合计:11.65 ms(91.3%)  — 通信/计算 = 0.09×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=11.093 ms, group_b=2.368 ms → 计入 max = 11.093 ms;被遮蔽的 group_b(2.368 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx4090_48gb` (EMPIRICAL), BS=1, TPOT=76.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.185 | 0.5% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0094): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| Logits + Other | 2.302 | 6.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **2.2986 ms** × 1 层 = **2.299 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.185 | 0.5% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0094): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 0.723 | 2.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0118 ms** × 61 层 = **0.723 ms** |
| * MoE Communication | 1.460 | 4.2% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0130 ms** × 61 层 = **0.791 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0110 ms** × 61 层 = **0.669 ms** |
| * MoE Compute | 29.993 | 86.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.4917 ms** × 61 层 = **29.993 ms** |
| **总计** | **34.848** | **100%** | |

> 通信合计:1.46 ms(4.2%)  — 计算合计:33.39 ms(95.8%)  — 通信/计算 = 0.04×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=32.176 ms, group_b=5.488 ms → 计入 max = 32.176 ms;被遮蔽的 group_b(5.488 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx4090` (EMPIRICAL), BS=1, TPOT=76.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.185 | 0.5% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0094): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| Logits + Other | 2.302 | 6.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **2.2986 ms** × 1 层 = **2.299 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.185 | 0.5% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0094): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 0.723 | 2.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0118 ms** × 61 层 = **0.723 ms** |
| * MoE Communication | 1.460 | 4.2% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0130 ms** × 61 层 = **0.791 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0110 ms** × 61 层 = **0.669 ms** |
| * MoE Compute | 29.993 | 86.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.4917 ms** × 61 层 = **29.993 ms** |
| **总计** | **34.848** | **100%** | |

> 通信合计:1.46 ms(4.2%)  — 计算合计:33.39 ms(95.8%)  — 通信/计算 = 0.04×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=32.176 ms, group_b=5.488 ms → 计入 max = 32.176 ms;被遮蔽的 group_b(5.488 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `ppu_m530` (EMPIRICAL), BS=19, TPOT=49.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.200 | 1.3% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.069): mem-op 544,768B  → 单次 **0.0033 ms** × 61 层 = **0.200 ms** |
| Logits + Other | 0.971 | 6.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×129280×7168 (float16)  → 单次 **0.9680 ms** × 1 层 = **0.968 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.036): mem-op 272,384B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.200 | 1.3% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.069): mem-op 544,768B  → 单次 **0.0033 ms** × 61 层 = **0.200 ms** |
| * GEMM | 0.489 | 3.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 19×384×7168 (float16)  → 单次 **0.0080 ms** × 61 层 = **0.489 ms** |
| * MoE Communication | 6.978 | 43.7% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 17,432,576B on bw=400,000,000,000B/s  → 单次 **0.0572 ms** × 61 层 = **3.489 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 17,432,576B on bw=400,000,000,000B/s  → 单次 **0.0572 ms** × 61 层 = **3.489 ms** |
| * MoE Compute | 7.131 | 44.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1216·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.1169 ms** × 61 层 = **7.131 ms** |
| **总计** | **15.971** | **100%** | |

> 通信合计:6.98 ms(43.7%)  — 计算合计:8.99 ms(56.3%)  — 通信/计算 = 0.78×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=14.599 ms, group_b=1.993 ms → 计入 max = 14.599 ms;被遮蔽的 group_b(1.993 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `ppu_m890l` (EMPIRICAL), BS=35, TPOT=49.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.206 | 1.6% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.088): mem-op 1,003,520B  → 单次 **0.0034 ms** × 61 层 = **0.206 ms** |
| Logits + Other | 0.688 | 5.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 35×129280×7168 (float16)  → 单次 **0.6849 ms** × 1 层 = **0.685 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.046): mem-op 501,760B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.206 | 1.6% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.088): mem-op 1,003,520B  → 单次 **0.0034 ms** × 61 层 = **0.206 ms** |
| * GEMM | 0.440 | 3.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 35×384×7168 (float16)  → 单次 **0.0072 ms** × 61 层 = **0.440 ms** |
| * MoE Communication | 6.428 | 49.3% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 32,112,640B on bw=800,000,000,000B/s  → 单次 **0.0527 ms** × 61 层 = **3.214 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 32,112,640B on bw=800,000,000,000B/s  → 单次 **0.0527 ms** × 61 层 = **3.214 ms** |
| * MoE Compute | 5.062 | 38.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2240·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0830 ms** × 61 层 = **5.062 ms** |
| **总计** | **13.029** | **100%** | |

> 通信合计:6.43 ms(49.3%)  — 计算合计:6.60 ms(50.7%)  — 通信/计算 = 0.97×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=11.930 ms, group_b=1.651 ms → 计入 max = 11.930 ms;被遮蔽的 group_b(1.651 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx_pro_5000` (EMPIRICAL), BS=1, TPOT=39.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.185 | 1.1% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.007): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| Logits + Other | 1.727 | 10.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.7240 ms** × 1 层 = **1.724 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0035): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.185 | 1.1% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.007): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 0.618 | 3.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0101 ms** × 61 层 = **0.618 ms** |
| * MoE Communication | 1.106 | 6.7% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0096 ms** × 61 层 = **0.588 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0085 ms** × 61 层 = **0.518 ms** |
| * MoE Compute | 12.653 | 76.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2074 ms** × 61 层 = **12.653 ms** |
| **总计** | **16.474** | **100%** | |

> 通信合计:1.11 ms(6.7%)  — 计算合计:15.37 ms(93.3%)  — 通信/计算 = 0.07×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=14.378 ms, group_b=2.903 ms → 计入 max = 14.378 ms;被遮蔽的 group_b(2.903 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx_pro_6000` (EMPIRICAL), BS=1, TPOT=33.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 1.3% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0059): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 1.454 | 10.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.4509 ms** × 1 层 = **1.451 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.003): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 1.3% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0059): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.569 | 4.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0093 ms** × 61 层 = **0.569 ms** |
| * MoE Communication | 1.106 | 7.8% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0096 ms** × 61 层 = **0.588 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0085 ms** × 61 层 = **0.518 ms** |
| * MoE Compute | 10.649 | 75.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1746 ms** × 61 层 = **10.649 ms** |
| **总计** | **14.146** | **100%** | |

> 通信合计:1.11 ms(7.8%)  — 计算合计:13.04 ms(92.2%)  — 通信/计算 = 0.08×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=12.323 ms, group_b=2.569 ms → 计入 max = 12.323 ms;被遮蔽的 group_b(2.569 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h20` (EMPIRICAL), BS=1, TPOT=19.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 2.0% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0023): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 0.568 | 6.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.5651 ms** × 1 层 = **0.565 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 2.0% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0023): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.408 | 4.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0067 ms** × 61 层 = **0.408 ms** |
| * MoE Communication | 0.646 | 6.9% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 7.374 | 78.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1209 ms** × 61 层 = **7.374 ms** |
| **总计** | **9.363** | **100%** | |

> 通信合计:0.65 ms(6.9%)  — 计算合计:8.72 ms(93.1%)  — 通信/计算 = 0.07×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.428 ms, group_b=2.022 ms → 计入 max = 8.428 ms;被遮蔽的 group_b(2.022 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h20_96gb` (EMPIRICAL), BS=1, TPOT=19.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 2.0% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0023): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 0.568 | 6.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.5651 ms** × 1 层 = **0.565 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 2.0% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0023): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.408 | 4.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0067 ms** × 61 层 = **0.408 ms** |
| * MoE Communication | 0.646 | 6.9% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 7.374 | 78.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1209 ms** × 61 层 = **7.374 ms** |
| **总计** | **9.363** | **100%** | |

> 通信合计:0.65 ms(6.9%)  — 计算合计:8.72 ms(93.1%)  — 通信/计算 = 0.07×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.428 ms, group_b=2.022 ms → 计入 max = 8.428 ms;被遮蔽的 group_b(2.022 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `gb300` (EMPIRICAL), BS=71, TPOT=49.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.202 | 1.3% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.077): mem-op 2,035,712B  → 单次 **0.0033 ms** × 61 层 = **0.202 ms** |
| Logits + Other | 0.296 | 2.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 71×129280×7168 (float16)  → 单次 **0.2926 ms** × 1 层 = **0.293 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.04): mem-op 1,017,856B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.202 | 1.3% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.077): mem-op 2,035,712B  → 单次 **0.0033 ms** × 61 层 = **0.202 ms** |
| * GEMM | 0.368 | 2.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 71×384×7168 (float16)  → 单次 **0.0060 ms** × 61 层 = **0.368 ms** |
| * MoE Communication | 11.590 | 76.5% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 65,142,784B on bw=900,000,000,000B/s  → 单次 **0.0950 ms** × 61 层 = **5.795 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 65,142,784B on bw=900,000,000,000B/s  → 单次 **0.0950 ms** × 61 层 = **5.795 ms** |
| * MoE Compute | 2.484 | 16.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4544·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0407 ms** × 61 层 = **2.484 ms** |
| **总计** | **15.142** | **100%** | |

> 通信合计:11.59 ms(76.5%)  — 计算合计:3.55 ms(23.5%)  — 通信/计算 = 3.26×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=14.441 ms, group_b=1.169 ms → 计入 max = 14.441 ms;被遮蔽的 group_b(1.169 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h200_sxm` (EMPIRICAL), BS=1, TPOT=17.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.183 | 2.2% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.002): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| Logits + Other | 0.486 | 5.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.4827 ms** × 1 层 = **0.483 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00099): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.183 | 2.2% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.002): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 0.393 | 4.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0064 ms** × 61 层 = **0.393 ms** |
| * MoE Communication | 0.646 | 7.9% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 6.299 | 76.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1033 ms** × 61 层 = **6.299 ms** |
| **总计** | **8.190** | **100%** | |

> 通信合计:0.65 ms(7.9%)  — 计算合计:7.54 ms(92.1%)  — 通信/计算 = 0.09×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.338 ms, group_b=1.843 ms → 计入 max = 7.338 ms;被遮蔽的 group_b(1.843 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `gb200` (EMPIRICAL), BS=71, TPOT=49.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.202 | 1.3% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.077): mem-op 2,035,712B  → 单次 **0.0033 ms** × 61 层 = **0.202 ms** |
| Logits + Other | 0.296 | 2.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 71×129280×7168 (float16)  → 单次 **0.2926 ms** × 1 层 = **0.293 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.04): mem-op 1,017,856B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.202 | 1.3% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.077): mem-op 2,035,712B  → 单次 **0.0033 ms** × 61 层 = **0.202 ms** |
| * GEMM | 0.368 | 2.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 71×384×7168 (float16)  → 单次 **0.0060 ms** × 61 层 = **0.368 ms** |
| * MoE Communication | 11.590 | 76.5% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 65,142,784B on bw=900,000,000,000B/s  → 单次 **0.0950 ms** × 61 层 = **5.795 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 65,142,784B on bw=900,000,000,000B/s  → 单次 **0.0950 ms** × 61 层 = **5.795 ms** |
| * MoE Compute | 2.484 | 16.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4544·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0407 ms** × 61 层 = **2.484 ms** |
| **总计** | **15.142** | **100%** | |

> 通信合计:11.59 ms(76.5%)  — 计算合计:3.55 ms(23.5%)  — 通信/计算 = 3.26×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=14.441 ms, group_b=1.169 ms → 计入 max = 14.441 ms;被遮蔽的 group_b(1.169 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `ascend_950pr` (EMPIRICAL), BS=1, TPOT=33.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 1.3% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0059): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 1.451 | 10.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.4481 ms** × 1 层 = **1.448 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.003): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 1.3% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0059): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.568 | 4.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0093 ms** × 61 层 = **0.568 ms** |
| * MoE Communication | 0.652 | 4.8% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0054 ms** × 61 层 = **0.327 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0053 ms** × 61 层 = **0.326 ms** |
| * MoE Compute | 10.629 | 77.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4·topk=6, H=7168, I=3072, E=384/EP=4  → 单次 **0.1742 ms** × 61 层 = **10.629 ms** |
| **总计** | **13.669** | **100%** | |

> 通信合计:0.65 ms(4.8%)  — 计算合计:13.02 ms(95.2%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=11.849 ms, group_b=2.565 ms → 计入 max = 11.849 ms;被遮蔽的 group_b(2.565 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `mi355x` (EMPIRICAL), BS=60, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.199 | 1.0% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.066): mem-op 1,720,320B  → 单次 **0.0033 ms** × 61 层 = **0.199 ms** |
| Logits + Other | 0.295 | 1.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 60×129280×7168 (float16)  → 单次 **0.2921 ms** × 1 层 = **0.292 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.034): mem-op 860,160B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.199 | 1.0% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.066): mem-op 1,720,320B  → 单次 **0.0033 ms** × 61 层 = **0.199 ms** |
| * GEMM | 0.366 | 1.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 60×384×7168 (float16)  → 单次 **0.0060 ms** × 61 层 = **0.366 ms** |
| * MoE Communication | 2.268 | 11.1% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 6,881,280B on bw=5.375e+11B/s  → 单次 **0.0190 ms** × 61 层 = **1.159 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 6,881,280B on bw=5.375e+11B/s  → 单次 **0.0182 ms** × 61 层 = **1.109 ms** |
| * MoE Compute | 17.046 | 83.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=480·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2794 ms** × 61 层 = **17.046 ms** |
| **总计** | **20.374** | **100%** | |

> 通信合计:2.27 ms(11.1%)  — 计算合计:18.11 ms(88.9%)  — 通信/计算 = 0.13×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=19.680 ms, group_b=1.165 ms → 计入 max = 19.680 ms;被遮蔽的 group_b(1.165 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx_pro_5000` (EMPIRICAL), BS=1, TPOT=40.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.185 | 1.1% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.007): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| Logits + Other | 1.727 | 10.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.7240 ms** × 1 层 = **1.724 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0035): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.185 | 1.1% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.007): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 0.618 | 3.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0101 ms** × 61 层 = **0.618 ms** |
| * MoE Communication | 1.106 | 6.7% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0096 ms** × 61 层 = **0.588 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0085 ms** × 61 层 = **0.518 ms** |
| * MoE Compute | 12.653 | 76.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2074 ms** × 61 层 = **12.653 ms** |
| **总计** | **16.474** | **100%** | |

> 通信合计:1.11 ms(6.7%)  — 计算合计:15.37 ms(93.3%)  — 通信/计算 = 0.07×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=14.378 ms, group_b=2.903 ms → 计入 max = 14.378 ms;被遮蔽的 group_b(2.903 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h800_sxm` (EMPIRICAL), BS=1, TPOT=24.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 1.6% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0028): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 0.695 | 6.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.6917 ms** × 1 层 = **0.692 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 1.6% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0028): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.431 | 3.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0071 ms** × 61 层 = **0.431 ms** |
| * MoE Communication | 0.692 | 6.2% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0057 ms** × 61 层 = **0.346 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0057 ms** × 61 层 = **0.346 ms** |
| * MoE Compute | 9.025 | 80.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1479 ms** × 61 层 = **9.025 ms** |
| **总计** | **11.209** | **100%** | |

> 通信合计:0.69 ms(6.2%)  — 计算合计:10.52 ms(93.8%)  — 通信/计算 = 0.07×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.147 ms, group_b=2.298 ms → 计入 max = 10.147 ms;被遮蔽的 group_b(2.298 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=61, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.200 | 1.0% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.067): mem-op 1,748,992B  → 单次 **0.0033 ms** × 61 层 = **0.200 ms** |
| Logits + Other | 0.295 | 1.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 61×129280×7168 (float16)  → 单次 **0.2922 ms** × 1 层 = **0.292 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.035): mem-op 874,496B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.200 | 1.0% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.067): mem-op 1,748,992B  → 单次 **0.0033 ms** × 61 层 = **0.200 ms** |
| * GEMM | 0.366 | 1.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 61×384×7168 (float16)  → 单次 **0.0060 ms** × 61 层 = **0.366 ms** |
| * MoE Communication | 1.716 | 8.7% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 6,995,968B on bw=900,000,000,000B/s  → 单次 **0.0141 ms** × 61 层 = **0.858 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 6,995,968B on bw=900,000,000,000B/s  → 单次 **0.0141 ms** × 61 层 = **0.858 ms** |
| * MoE Compute | 17.046 | 86.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=488·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2794 ms** × 61 层 = **17.046 ms** |
| **总计** | **19.824** | **100%** | |

> 通信合计:1.72 ms(8.7%)  — 计算合计:18.11 ms(91.3%)  — 通信/计算 = 0.09×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=19.129 ms, group_b=1.166 ms → 计入 max = 19.129 ms;被遮蔽的 group_b(1.166 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=61, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.200 | 1.0% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.067): mem-op 1,748,992B  → 单次 **0.0033 ms** × 61 层 = **0.200 ms** |
| Logits + Other | 0.295 | 1.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 61×129280×7168 (float16)  → 单次 **0.2922 ms** × 1 层 = **0.292 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.035): mem-op 874,496B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.200 | 1.0% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.067): mem-op 1,748,992B  → 单次 **0.0033 ms** × 61 层 = **0.200 ms** |
| * GEMM | 0.366 | 1.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 61×384×7168 (float16)  → 单次 **0.0060 ms** × 61 层 = **0.366 ms** |
| * MoE Communication | 1.716 | 8.7% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 6,995,968B on bw=900,000,000,000B/s  → 单次 **0.0141 ms** × 61 层 = **0.858 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 6,995,968B on bw=900,000,000,000B/s  → 单次 **0.0141 ms** × 61 层 = **0.858 ms** |
| * MoE Compute | 17.046 | 86.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=488·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2794 ms** × 61 层 = **17.046 ms** |
| **总计** | **19.824** | **100%** | |

> 通信合计:1.72 ms(8.7%)  — 计算合计:18.11 ms(91.3%)  — 通信/计算 = 0.09×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=19.129 ms, group_b=1.166 ms → 计入 max = 19.129 ms;被遮蔽的 group_b(1.166 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `ppu_m890p` (EMPIRICAL), BS=28, TPOT=49.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.201 | 1.6% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.072): mem-op 802,816B  → 单次 **0.0033 ms** × 61 层 = **0.201 ms** |
| Logits + Other | 0.687 | 5.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 28×129280×7168 (float16)  → 单次 **0.6842 ms** × 1 层 = **0.684 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.038): mem-op 401,408B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.201 | 1.6% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.072): mem-op 802,816B  → 单次 **0.0033 ms** × 61 层 = **0.201 ms** |
| * GEMM | 0.438 | 3.6% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 28×384×7168 (float16)  → 单次 **0.0072 ms** × 61 层 = **0.438 ms** |
| * MoE Communication | 5.752 | 46.7% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 25,690,112B on bw=800,000,000,000B/s  → 单次 **0.0471 ms** × 61 层 = **2.876 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 25,690,112B on bw=800,000,000,000B/s  → 单次 **0.0471 ms** × 61 层 = **2.876 ms** |
| * MoE Compute | 5.050 | 41.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1792·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0828 ms** × 61 层 = **5.050 ms** |
| **总计** | **12.329** | **100%** | |

> 通信合计:5.75 ms(46.7%)  — 计算合计:6.58 ms(53.3%)  — 通信/计算 = 0.87×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=11.240 ms, group_b=1.646 ms → 计入 max = 11.240 ms;被遮蔽的 group_b(1.646 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `l20` (EMPIRICAL), BS=1, TPOT=90.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.186 | 0.5% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.011): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms** |
| Logits + Other | 2.685 | 6.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **2.6818 ms** × 1 层 = **2.682 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0055): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.186 | 0.5% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.011): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms** |
| * GEMM | 0.792 | 2.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0130 ms** × 61 层 = **0.792 ms** |
| * MoE Communication | 1.562 | 3.9% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0139 ms** × 61 层 = **0.849 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0117 ms** × 61 层 = **0.713 ms** |
| * MoE Compute | 34.992 | 86.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.5736 ms** × 61 层 = **34.992 ms** |
| **总计** | **40.403** | **100%** | |

> 通信合计:1.56 ms(3.9%)  — 计算合计:38.84 ms(96.1%)  — 通信/计算 = 0.04×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=37.347 ms, group_b=6.322 ms → 计入 max = 37.347 ms;被遮蔽的 group_b(6.322 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h100_sxm` (EMPIRICAL), BS=1, TPOT=24.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 1.6% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0028): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 0.695 | 6.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.6917 ms** × 1 层 = **0.692 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 1.6% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0028): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.431 | 3.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0071 ms** × 61 层 = **0.431 ms** |
| * MoE Communication | 0.646 | 5.8% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 9.025 | 80.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1479 ms** × 61 层 = **9.025 ms** |
| **总计** | **11.164** | **100%** | |

> 通信合计:0.65 ms(5.8%)  — 计算合计:10.52 ms(94.2%)  — 通信/计算 = 0.06×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.102 ms, group_b=2.298 ms → 计入 max = 10.102 ms;被遮蔽的 group_b(2.298 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx4090_48gb` (EMPIRICAL), BS=1, TPOT=77.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.185 | 0.5% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0094): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| Logits + Other | 2.302 | 6.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **2.2986 ms** × 1 层 = **2.299 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.185 | 0.5% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0094): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 0.723 | 2.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0118 ms** × 61 层 = **0.723 ms** |
| * MoE Communication | 1.460 | 4.2% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0130 ms** × 61 层 = **0.791 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0110 ms** × 61 层 = **0.669 ms** |
| * MoE Compute | 29.993 | 86.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.4917 ms** × 61 层 = **29.993 ms** |
| **总计** | **34.848** | **100%** | |

> 通信合计:1.46 ms(4.2%)  — 计算合计:33.39 ms(95.8%)  — 通信/计算 = 0.04×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=32.176 ms, group_b=5.488 ms → 计入 max = 32.176 ms;被遮蔽的 group_b(5.488 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `ppu_m530` (EMPIRICAL), BS=15, TPOT=48.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.197 | 1.3% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.056): mem-op 430,080B  → 单次 **0.0032 ms** × 61 层 = **0.197 ms** |
| Logits + Other | 0.971 | 6.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×129280×7168 (float16)  → 单次 **0.9674 ms** × 1 层 = **0.967 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.029): mem-op 215,040B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.197 | 1.3% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.056): mem-op 430,080B  → 单次 **0.0032 ms** × 61 层 = **0.197 ms** |
| * GEMM | 0.487 | 3.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×384×7168 (float16)  → 单次 **0.0080 ms** × 61 层 = **0.487 ms** |
| * MoE Communication | 6.119 | 40.5% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 13,762,560B on bw=400,000,000,000B/s  → 单次 **0.0502 ms** × 61 层 = **3.060 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 13,762,560B on bw=400,000,000,000B/s  → 单次 **0.0502 ms** × 61 层 = **3.060 ms** |
| * MoE Compute | 7.121 | 47.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=960·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.1167 ms** × 61 层 = **7.121 ms** |
| **总计** | **15.092** | **100%** | |

> 通信合计:6.12 ms(40.5%)  — 计算合计:8.97 ms(59.5%)  — 通信/计算 = 0.68×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=13.728 ms, group_b=1.989 ms → 计入 max = 13.728 ms;被遮蔽的 group_b(1.989 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx4090` (EMPIRICAL), BS=1, TPOT=77.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.185 | 0.5% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0094): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| Logits + Other | 2.302 | 6.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **2.2986 ms** × 1 层 = **2.299 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.185 | 0.5% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0094): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 0.723 | 2.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0118 ms** × 61 层 = **0.723 ms** |
| * MoE Communication | 1.460 | 4.2% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0130 ms** × 61 层 = **0.791 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0110 ms** × 61 层 = **0.669 ms** |
| * MoE Compute | 29.993 | 86.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.4917 ms** × 61 层 = **29.993 ms** |
| **总计** | **34.848** | **100%** | |

> 通信合计:1.46 ms(4.2%)  — 计算合计:33.39 ms(95.8%)  — 通信/计算 = 0.04×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=32.176 ms, group_b=5.488 ms → 计入 max = 32.176 ms;被遮蔽的 group_b(5.488 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx_pro_6000` (EMPIRICAL), BS=1, TPOT=34.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 1.3% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0059): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 1.454 | 10.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.4509 ms** × 1 层 = **1.451 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.003): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 1.3% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0059): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.569 | 4.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0093 ms** × 61 层 = **0.569 ms** |
| * MoE Communication | 1.106 | 7.8% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0096 ms** × 61 层 = **0.588 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0085 ms** × 61 层 = **0.518 ms** |
| * MoE Compute | 10.649 | 75.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1746 ms** × 61 层 = **10.649 ms** |
| **总计** | **14.146** | **100%** | |

> 通信合计:1.11 ms(7.8%)  — 计算合计:13.04 ms(92.2%)  — 通信/计算 = 0.08×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=12.323 ms, group_b=2.569 ms → 计入 max = 12.323 ms;被遮蔽的 group_b(2.569 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `mi308x` (EMPIRICAL), BS=1, TPOT=15.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.183 | 2.4% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0018): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| Logits + Other | 0.440 | 5.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.4372 ms** × 1 层 = **0.437 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0009): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.183 | 2.4% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0018): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 0.384 | 5.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0063 ms** × 61 层 = **0.384 ms** |
| * MoE Communication | 0.643 | 8.5% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 114,688B on bw=4.480e+11B/s  → 单次 **0.0053 ms** × 61 层 = **0.322 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 114,688B on bw=4.480e+11B/s  → 单次 **0.0053 ms** × 61 层 = **0.321 ms** |
| * MoE Compute | 5.704 | 75.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.0935 ms** × 61 层 = **5.704 ms** |
| **总计** | **7.539** | **100%** | |

> 通信合计:0.64 ms(8.5%)  — 计算合计:6.90 ms(91.5%)  — 通信/计算 = 0.09×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.732 ms, group_b=1.744 ms → 计入 max = 6.732 ms;被遮蔽的 group_b(1.744 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `ppu_m890l` (EMPIRICAL), BS=28, TPOT=49.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.201 | 1.6% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.072): mem-op 802,816B  → 单次 **0.0033 ms** × 61 层 = **0.201 ms** |
| Logits + Other | 0.687 | 5.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 28×129280×7168 (float16)  → 单次 **0.6842 ms** × 1 层 = **0.684 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.038): mem-op 401,408B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.201 | 1.6% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.072): mem-op 802,816B  → 单次 **0.0033 ms** × 61 层 = **0.201 ms** |
| * GEMM | 0.438 | 3.6% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 28×384×7168 (float16)  → 单次 **0.0072 ms** × 61 层 = **0.438 ms** |
| * MoE Communication | 5.752 | 46.7% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 25,690,112B on bw=800,000,000,000B/s  → 单次 **0.0471 ms** × 61 层 = **2.876 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 25,690,112B on bw=800,000,000,000B/s  → 单次 **0.0471 ms** × 61 层 = **2.876 ms** |
| * MoE Compute | 5.050 | 41.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1792·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0828 ms** × 61 层 = **5.050 ms** |
| **总计** | **12.329** | **100%** | |

> 通信合计:5.75 ms(46.7%)  — 计算合计:6.58 ms(53.3%)  — 通信/计算 = 0.87×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=11.240 ms, group_b=1.646 ms → 计入 max = 11.240 ms;被遮蔽的 group_b(1.646 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx5090` (EMPIRICAL), BS=1, TPOT=30.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 1.4% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0053): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 1.290 | 10.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.2872 ms** × 1 层 = **1.287 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0026): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 1.4% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0053): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.539 | 4.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0088 ms** × 61 层 = **0.539 ms** |
| * MoE Communication | 1.106 | 8.7% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0096 ms** × 61 层 = **0.588 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0085 ms** × 61 层 = **0.518 ms** |
| * MoE Compute | 9.448 | 74.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1549 ms** × 61 层 = **9.448 ms** |
| **总计** | **12.751** | **100%** | |

> 通信合计:1.11 ms(8.7%)  — 计算合计:11.65 ms(91.3%)  — 通信/计算 = 0.09×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=11.093 ms, group_b=2.368 ms → 计入 max = 11.093 ms;被遮蔽的 group_b(2.368 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h20` (EMPIRICAL), BS=1, TPOT=20.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 2.0% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0023): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 0.568 | 6.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.5651 ms** × 1 层 = **0.565 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 2.0% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0023): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.408 | 4.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0067 ms** × 61 层 = **0.408 ms** |
| * MoE Communication | 0.646 | 6.9% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 7.374 | 78.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1209 ms** × 61 层 = **7.374 ms** |
| **总计** | **9.363** | **100%** | |

> 通信合计:0.65 ms(6.9%)  — 计算合计:8.72 ms(93.1%)  — 通信/计算 = 0.07×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.428 ms, group_b=2.022 ms → 计入 max = 8.428 ms;被遮蔽的 group_b(2.022 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=49, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.196 | 1.0% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.055): mem-op 1,404,928B  → 单次 **0.0032 ms** × 61 层 = **0.196 ms** |
| Logits + Other | 0.295 | 1.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 49×129280×7168 (float16)  → 单次 **0.2917 ms** × 1 层 = **0.292 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.028): mem-op 702,464B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.196 | 1.0% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.055): mem-op 1,404,928B  → 单次 **0.0032 ms** × 61 层 = **0.196 ms** |
| * GEMM | 0.365 | 1.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 49×384×7168 (float16)  → 单次 **0.0060 ms** × 61 层 = **0.365 ms** |
| * MoE Communication | 1.499 | 7.7% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 5,619,712B on bw=900,000,000,000B/s  → 单次 **0.0123 ms** × 61 层 = **0.749 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 5,619,712B on bw=900,000,000,000B/s  → 单次 **0.0123 ms** × 61 层 = **0.749 ms** |
| * MoE Compute | 17.037 | 87.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=392·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2793 ms** × 61 层 = **17.037 ms** |
| **总计** | **19.588** | **100%** | |

> 通信合计:1.50 ms(7.7%)  — 计算合计:18.09 ms(92.3%)  — 通信/计算 = 0.08×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=18.901 ms, group_b=1.162 ms → 计入 max = 18.901 ms;被遮蔽的 group_b(1.162 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `gb200` (EMPIRICAL), BS=60, TPOT=49.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.199 | 1.5% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.066): mem-op 1,720,320B  → 单次 **0.0033 ms** × 61 层 = **0.199 ms** |
| Logits + Other | 0.295 | 2.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 60×129280×7168 (float16)  → 单次 **0.2921 ms** × 1 层 = **0.292 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.034): mem-op 860,160B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.199 | 1.5% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.066): mem-op 1,720,320B  → 单次 **0.0033 ms** × 61 层 = **0.199 ms** |
| * GEMM | 0.366 | 2.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 60×384×7168 (float16)  → 单次 **0.0060 ms** × 61 层 = **0.366 ms** |
| * MoE Communication | 9.794 | 73.5% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 55,050,240B on bw=900,000,000,000B/s  → 单次 **0.0803 ms** × 61 层 = **4.897 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 55,050,240B on bw=900,000,000,000B/s  → 单次 **0.0803 ms** × 61 层 = **4.897 ms** |
| * MoE Compute | 2.475 | 18.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=3840·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0406 ms** × 61 层 = **2.475 ms** |
| **总计** | **13.330** | **100%** | |

> 通信合计:9.79 ms(73.5%)  — 计算合计:3.54 ms(26.5%)  — 通信/计算 = 2.77×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=12.636 ms, group_b=1.165 ms → 计入 max = 12.636 ms;被遮蔽的 group_b(1.165 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ascend_950pr` (EMPIRICAL), BS=1, TPOT=34.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 1.3% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0059): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 1.451 | 10.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.4481 ms** × 1 层 = **1.448 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.003): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 1.3% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0059): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.568 | 4.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0093 ms** × 61 层 = **0.568 ms** |
| * MoE Communication | 0.652 | 4.8% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0054 ms** × 61 层 = **0.327 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 4-way, 57,344B on bw=1.500e+11B/s  → 单次 **0.0053 ms** × 61 层 = **0.326 ms** |
| * MoE Compute | 10.629 | 77.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4·topk=6, H=7168, I=3072, E=384/EP=4  → 单次 **0.1742 ms** × 61 层 = **10.629 ms** |
| **总计** | **13.669** | **100%** | |

> 通信合计:0.65 ms(4.8%)  — 计算合计:13.02 ms(95.2%)  — 通信/计算 = 0.05×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=11.849 ms, group_b=2.565 ms → 计入 max = 11.849 ms;被遮蔽的 group_b(2.565 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=49, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.196 | 1.0% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.055): mem-op 1,404,928B  → 单次 **0.0032 ms** × 61 层 = **0.196 ms** |
| Logits + Other | 0.295 | 1.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 49×129280×7168 (float16)  → 单次 **0.2917 ms** × 1 层 = **0.292 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.028): mem-op 702,464B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.196 | 1.0% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.055): mem-op 1,404,928B  → 单次 **0.0032 ms** × 61 层 = **0.196 ms** |
| * GEMM | 0.365 | 1.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 49×384×7168 (float16)  → 单次 **0.0060 ms** × 61 层 = **0.365 ms** |
| * MoE Communication | 1.499 | 7.7% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 5,619,712B on bw=900,000,000,000B/s  → 单次 **0.0123 ms** × 61 层 = **0.749 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 5,619,712B on bw=900,000,000,000B/s  → 单次 **0.0123 ms** × 61 层 = **0.749 ms** |
| * MoE Compute | 17.037 | 87.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=392·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2793 ms** × 61 层 = **17.037 ms** |
| **总计** | **19.588** | **100%** | |

> 通信合计:1.50 ms(7.7%)  — 计算合计:18.09 ms(92.3%)  — 通信/计算 = 0.08×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=18.901 ms, group_b=1.162 ms → 计入 max = 18.901 ms;被遮蔽的 group_b(1.162 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `mi355x` (EMPIRICAL), BS=48, TPOT=49.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.196 | 1.0% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.054): mem-op 1,376,256B  → 单次 **0.0032 ms** × 61 层 = **0.196 ms** |
| Logits + Other | 0.295 | 1.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 48×129280×7168 (float16)  → 单次 **0.2916 ms** × 1 层 = **0.292 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.028): mem-op 688,128B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.196 | 1.0% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.054): mem-op 1,376,256B  → 单次 **0.0032 ms** × 61 层 = **0.196 ms** |
| * GEMM | 0.364 | 1.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 48×384×7168 (float16)  → 单次 **0.0060 ms** × 61 层 = **0.364 ms** |
| * MoE Communication | 1.936 | 9.7% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 5,505,024B on bw=5.375e+11B/s  → 单次 **0.0162 ms** × 61 层 = **0.988 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 5,505,024B on bw=5.375e+11B/s  → 单次 **0.0155 ms** × 61 层 = **0.948 ms** |
| * MoE Compute | 17.037 | 85.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=384·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2793 ms** × 61 层 = **17.037 ms** |
| **总计** | **20.024** | **100%** | |

> 通信合计:1.94 ms(9.7%)  — 计算合计:18.09 ms(90.3%)  — 通信/计算 = 0.11×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=19.337 ms, group_b=1.162 ms → 计入 max = 19.337 ms;被遮蔽的 group_b(1.162 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ppu_m890l` (EMPIRICAL), BS=23, TPOT=49.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.198 | 1.7% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.06): mem-op 659,456B  → 单次 **0.0032 ms** × 61 层 = **0.198 ms** |
| Logits + Other | 0.687 | 6.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×129280×7168 (float16)  → 单次 **0.6837 ms** × 1 层 = **0.684 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.031): mem-op 329,728B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.198 | 1.7% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.06): mem-op 659,456B  → 单次 **0.0032 ms** × 61 层 = **0.198 ms** |
| * GEMM | 0.436 | 3.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×384×7168 (float16)  → 单次 **0.0072 ms** × 61 层 = **0.436 ms** |
| * MoE Communication | 4.834 | 42.4% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 21,102,592B on bw=800,000,000,000B/s  → 单次 **0.0396 ms** × 61 层 = **2.417 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 21,102,592B on bw=800,000,000,000B/s  → 单次 **0.0396 ms** × 61 层 = **2.417 ms** |
| * MoE Compute | 5.041 | 44.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1472·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0826 ms** × 61 层 = **5.041 ms** |
| **总计** | **11.394** | **100%** | |

> 通信合计:4.83 ms(42.4%)  — 计算合计:6.56 ms(57.6%)  — 通信/计算 = 0.74×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.311 ms, group_b=1.643 ms → 计入 max = 10.311 ms;被遮蔽的 group_b(1.643 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx_pro_6000` (EMPIRICAL), BS=1, TPOT=34.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 1.3% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0059): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 1.454 | 10.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.4509 ms** × 1 层 = **1.451 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.003): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 1.3% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0059): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.569 | 4.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0093 ms** × 61 层 = **0.569 ms** |
| * MoE Communication | 1.106 | 7.8% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0096 ms** × 61 层 = **0.588 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0085 ms** × 61 层 = **0.518 ms** |
| * MoE Compute | 10.649 | 75.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1746 ms** × 61 层 = **10.649 ms** |
| **总计** | **14.146** | **100%** | |

> 通信合计:1.11 ms(7.8%)  — 计算合计:13.04 ms(92.2%)  — 通信/计算 = 0.08×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=12.323 ms, group_b=2.569 ms → 计入 max = 12.323 ms;被遮蔽的 group_b(2.569 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h20_96gb` (EMPIRICAL), BS=1, TPOT=20.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 2.0% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0023): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 0.568 | 6.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.5651 ms** × 1 层 = **0.565 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 2.0% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0023): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.408 | 4.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0067 ms** × 61 层 = **0.408 ms** |
| * MoE Communication | 0.646 | 6.9% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 7.374 | 78.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1209 ms** × 61 层 = **7.374 ms** |
| **总计** | **9.363** | **100%** | |

> 通信合计:0.65 ms(6.9%)  — 计算合计:8.72 ms(93.1%)  — 通信/计算 = 0.07×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.428 ms, group_b=2.022 ms → 计入 max = 8.428 ms;被遮蔽的 group_b(2.022 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx_pro_5000` (EMPIRICAL), BS=1, TPOT=41.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.185 | 1.1% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.007): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| Logits + Other | 1.727 | 10.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.7240 ms** × 1 层 = **1.724 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0035): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.185 | 1.1% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.007): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 0.618 | 3.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0101 ms** × 61 层 = **0.618 ms** |
| * MoE Communication | 1.106 | 6.7% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0096 ms** × 61 层 = **0.588 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0085 ms** × 61 层 = **0.518 ms** |
| * MoE Compute | 12.653 | 76.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2074 ms** × 61 层 = **12.653 ms** |
| **总计** | **16.474** | **100%** | |

> 通信合计:1.11 ms(6.7%)  — 计算合计:15.37 ms(93.3%)  — 通信/计算 = 0.07×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=14.378 ms, group_b=2.903 ms → 计入 max = 14.378 ms;被遮蔽的 group_b(2.903 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ppu_m530` (EMPIRICAL), BS=13, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.195 | 1.4% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.049): mem-op 372,736B  → 单次 **0.0032 ms** × 61 层 = **0.195 ms** |
| Logits + Other | 0.970 | 6.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×129280×7168 (float16)  → 单次 **0.9671 ms** × 1 层 = **0.967 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.025): mem-op 186,368B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.195 | 1.4% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.049): mem-op 372,736B  → 单次 **0.0032 ms** × 61 层 = **0.195 ms** |
| * GEMM | 0.486 | 3.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×384×7168 (float16)  → 单次 **0.0080 ms** × 61 层 = **0.486 ms** |
| * MoE Communication | 5.385 | 37.5% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 11,927,552B on bw=400,000,000,000B/s  → 单次 **0.0441 ms** × 61 层 = **2.692 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 11,927,552B on bw=400,000,000,000B/s  → 单次 **0.0441 ms** × 61 层 = **2.692 ms** |
| * MoE Compute | 7.116 | 49.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=832·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.1167 ms** × 61 层 = **7.116 ms** |
| **总计** | **14.347** | **100%** | |

> 通信合计:5.38 ms(37.5%)  — 计算合计:8.96 ms(62.5%)  — 通信/计算 = 0.60×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=12.987 ms, group_b=1.987 ms → 计入 max = 12.987 ms;被遮蔽的 group_b(1.987 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `gb300` (EMPIRICAL), BS=60, TPOT=49.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.199 | 1.5% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.066): mem-op 1,720,320B  → 单次 **0.0033 ms** × 61 层 = **0.199 ms** |
| Logits + Other | 0.295 | 2.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 60×129280×7168 (float16)  → 单次 **0.2921 ms** × 1 层 = **0.292 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.034): mem-op 860,160B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.199 | 1.5% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.066): mem-op 1,720,320B  → 单次 **0.0033 ms** × 61 层 = **0.199 ms** |
| * GEMM | 0.366 | 2.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 60×384×7168 (float16)  → 单次 **0.0060 ms** × 61 层 = **0.366 ms** |
| * MoE Communication | 9.794 | 73.5% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 55,050,240B on bw=900,000,000,000B/s  → 单次 **0.0803 ms** × 61 层 = **4.897 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 55,050,240B on bw=900,000,000,000B/s  → 单次 **0.0803 ms** × 61 层 = **4.897 ms** |
| * MoE Compute | 2.475 | 18.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=3840·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0406 ms** × 61 层 = **2.475 ms** |
| **总计** | **13.330** | **100%** | |

> 通信合计:9.79 ms(73.5%)  — 计算合计:3.54 ms(26.5%)  — 通信/计算 = 2.77×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=12.636 ms, group_b=1.165 ms → 计入 max = 12.636 ms;被遮蔽的 group_b(1.165 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `l20` (EMPIRICAL), BS=1, TPOT=91.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.186 | 0.5% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.011): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms** |
| Logits + Other | 2.685 | 6.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **2.6818 ms** × 1 层 = **2.682 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0055): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.186 | 0.5% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.011): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms** |
| * GEMM | 0.792 | 2.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0130 ms** × 61 层 = **0.792 ms** |
| * MoE Communication | 1.562 | 3.9% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0139 ms** × 61 层 = **0.849 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=25,000,000,000B/s  → 单次 **0.0117 ms** × 61 层 = **0.713 ms** |
| * MoE Compute | 34.992 | 86.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.5736 ms** × 61 层 = **34.992 ms** |
| **总计** | **40.403** | **100%** | |

> 通信合计:1.56 ms(3.9%)  — 计算合计:38.84 ms(96.1%)  — 通信/计算 = 0.04×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=37.347 ms, group_b=6.322 ms → 计入 max = 37.347 ms;被遮蔽的 group_b(6.322 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h800_sxm` (EMPIRICAL), BS=1, TPOT=24.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 1.6% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0028): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 0.695 | 6.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.6917 ms** × 1 层 = **0.692 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 1.6% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0028): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.431 | 3.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0071 ms** × 61 层 = **0.431 ms** |
| * MoE Communication | 0.692 | 6.2% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0057 ms** × 61 层 = **0.346 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=200,000,000,000B/s  → 单次 **0.0057 ms** × 61 层 = **0.346 ms** |
| * MoE Compute | 9.025 | 80.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1479 ms** × 61 层 = **9.025 ms** |
| **总计** | **11.209** | **100%** | |

> 通信合计:0.69 ms(6.2%)  — 计算合计:10.52 ms(93.8%)  — 通信/计算 = 0.07×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.147 ms, group_b=2.298 ms → 计入 max = 10.147 ms;被遮蔽的 group_b(2.298 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h200_sxm` (EMPIRICAL), BS=1, TPOT=17.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.183 | 2.2% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.002): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| Logits + Other | 0.486 | 5.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.4827 ms** × 1 层 = **0.483 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00099): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.183 | 2.2% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.002): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 0.393 | 4.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0064 ms** × 61 层 = **0.393 ms** |
| * MoE Communication | 0.646 | 7.9% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 6.299 | 76.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1033 ms** × 61 层 = **6.299 ms** |
| **总计** | **8.190** | **100%** | |

> 通信合计:0.65 ms(7.9%)  — 计算合计:7.54 ms(92.1%)  — 通信/计算 = 0.09×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.338 ms, group_b=1.843 ms → 计入 max = 7.338 ms;被遮蔽的 group_b(1.843 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ppu_m890p` (EMPIRICAL), BS=23, TPOT=49.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.198 | 1.7% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.06): mem-op 659,456B  → 单次 **0.0032 ms** × 61 层 = **0.198 ms** |
| Logits + Other | 0.687 | 6.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×129280×7168 (float16)  → 单次 **0.6837 ms** × 1 层 = **0.684 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.031): mem-op 329,728B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.198 | 1.7% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.06): mem-op 659,456B  → 单次 **0.0032 ms** × 61 层 = **0.198 ms** |
| * GEMM | 0.436 | 3.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×384×7168 (float16)  → 单次 **0.0072 ms** × 61 层 = **0.436 ms** |
| * MoE Communication | 4.834 | 42.4% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 21,102,592B on bw=800,000,000,000B/s  → 单次 **0.0396 ms** × 61 层 = **2.417 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 21,102,592B on bw=800,000,000,000B/s  → 单次 **0.0396 ms** × 61 层 = **2.417 ms** |
| * MoE Compute | 5.041 | 44.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1472·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0826 ms** × 61 层 = **5.041 ms** |
| **总计** | **11.394** | **100%** | |

> 通信合计:4.83 ms(42.4%)  — 计算合计:6.56 ms(57.6%)  — 通信/计算 = 0.74×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.311 ms, group_b=1.643 ms → 计入 max = 10.311 ms;被遮蔽的 group_b(1.643 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx4090_48gb` (EMPIRICAL), BS=1, TPOT=78.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.185 | 0.5% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0094): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| Logits + Other | 2.302 | 6.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **2.2986 ms** × 1 层 = **2.299 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.185 | 0.5% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0094): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 0.723 | 2.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0118 ms** × 61 层 = **0.723 ms** |
| * MoE Communication | 1.460 | 4.2% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0130 ms** × 61 层 = **0.791 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0110 ms** × 61 层 = **0.669 ms** |
| * MoE Compute | 29.993 | 86.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.4917 ms** × 61 层 = **29.993 ms** |
| **总计** | **34.848** | **100%** | |

> 通信合计:1.46 ms(4.2%)  — 计算合计:33.39 ms(95.8%)  — 通信/计算 = 0.04×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=32.176 ms, group_b=5.488 ms → 计入 max = 32.176 ms;被遮蔽的 group_b(5.488 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx5090` (EMPIRICAL), BS=1, TPOT=31.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 1.4% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0053): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 1.290 | 10.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.2872 ms** × 1 层 = **1.287 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0026): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 1.4% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0053): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.539 | 4.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0088 ms** × 61 层 = **0.539 ms** |
| * MoE Communication | 1.106 | 8.7% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0096 ms** × 61 层 = **0.588 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=48,000,000,000B/s  → 单次 **0.0085 ms** × 61 层 = **0.518 ms** |
| * MoE Compute | 9.448 | 74.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1549 ms** × 61 层 = **9.448 ms** |
| **总计** | **12.751** | **100%** | |

> 通信合计:1.11 ms(8.7%)  — 计算合计:11.65 ms(91.3%)  — 通信/计算 = 0.09×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=11.093 ms, group_b=2.368 ms → 计入 max = 11.093 ms;被遮蔽的 group_b(2.368 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h100_sxm` (EMPIRICAL), BS=1, TPOT=24.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.184 | 1.6% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0028): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| Logits + Other | 0.695 | 6.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.6917 ms** × 1 层 = **0.692 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.184 | 1.6% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0028): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 0.431 | 3.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0071 ms** × 61 层 = **0.431 ms** |
| * MoE Communication | 0.646 | 5.8% | `generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 114,688B on bw=450,000,000,000B/s  → 单次 **0.0053 ms** × 61 层 = **0.323 ms** |
| * MoE Compute | 9.025 | 80.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1479 ms** × 61 层 = **9.025 ms** |
| **总计** | **11.164** | **100%** | |

> 通信合计:0.65 ms(5.8%)  — 计算合计:10.52 ms(94.2%)  — 通信/计算 = 0.06×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.102 ms, group_b=2.298 ms → 计入 max = 10.102 ms;被遮蔽的 group_b(2.298 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `mi308x` (EMPIRICAL), BS=1, TPOT=15.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.183 | 2.4% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0018): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| Logits + Other | 0.440 | 5.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.4372 ms** × 1 层 = **0.437 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0009): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.183 | 2.4% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0018): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 0.384 | 5.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0063 ms** × 61 层 = **0.384 ms** |
| * MoE Communication | 0.643 | 8.5% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 114,688B on bw=4.480e+11B/s  → 单次 **0.0053 ms** × 61 层 = **0.322 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 114,688B on bw=4.480e+11B/s  → 单次 **0.0053 ms** × 61 层 = **0.321 ms** |
| * MoE Compute | 5.704 | 75.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.0935 ms** × 61 层 = **5.704 ms** |
| **总计** | **7.539** | **100%** | |

> 通信合计:0.64 ms(8.5%)  — 计算合计:6.90 ms(91.5%)  — 通信/计算 = 0.09×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.732 ms, group_b=1.744 ms → 计入 max = 6.732 ms;被遮蔽的 group_b(1.744 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx4090` (EMPIRICAL), BS=1, TPOT=78.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.185 | 0.5% | `generation_attn_norm` (query_mem_op, memory, empirical ÷0.0094): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| Logits + Other | 2.302 | 6.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **2.2986 ms** × 1 层 = **2.299 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.185 | 0.5% | `generation_ffn_norm` (query_mem_op, memory, empirical ÷0.0094): mem-op 28,672B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 0.723 | 2.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×384×7168 (float16)  → 单次 **0.0118 ms** × 61 层 = **0.723 ms** |
| * MoE Communication | 1.460 | 4.2% | `generation_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0130 ms** × 61 层 = **0.791 ms**<br>`generation_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 114,688B on bw=28,000,000,000B/s  → 单次 **0.0110 ms** × 61 层 = **0.669 ms** |
| * MoE Compute | 29.993 | 86.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.4917 ms** × 61 层 = **29.993 ms** |
| **总计** | **34.848** | **100%** | |

> 通信合计:1.46 ms(4.2%)  — 计算合计:33.39 ms(95.8%)  — 通信/计算 = 0.04×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=32.176 ms, group_b=5.488 ms → 计入 max = 32.176 ms;被遮蔽的 group_b(5.488 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## 通信 vs 计算汇总


**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.26 | 2.5% | 9.89 | 97.5% | 0.03× |
| 32000 | 0.26 | 2.5% | 9.89 | 97.5% | 0.03× |
| 64000 | 0.26 | 2.5% | 9.89 | 97.5% | 0.03× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.49 | 1.6% | 30.53 | 98.4% | 0.02× |
| 32000 | 0.49 | 1.6% | 30.53 | 98.4% | 0.02× |
| 64000 | 0.49 | 1.6% | 30.53 | 98.4% | 0.02× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.03 | 0.5% | 4.98 | 99.5% | 0.01× |
| 32000 | 0.03 | 0.5% | 4.98 | 99.5% | 0.01× |
| 64000 | 0.03 | 0.5% | 4.98 | 99.5% | 0.01× |

**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.03 | 0.4% | 9.87 | 99.6% | 0.00× |
| 32000 | 0.03 | 0.4% | 9.87 | 99.6% | 0.00× |
| 64000 | 0.03 | 0.4% | 9.87 | 99.6% | 0.00× |

**`ppu_m890l` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 8.95 | 65.0% | 4.83 | 35.0% | 1.85× |
| 32000 | 7.30 | 60.4% | 4.79 | 39.6% | 1.52× |
| 64000 | 6.06 | 56.0% | 4.77 | 44.0% | 1.27× |

**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2.12 | 13.1% | 14.06 | 86.9% | 0.15× |
| 32000 | 1.67 | 10.7% | 14.02 | 89.3% | 0.12× |
| 64000 | 1.36 | 8.9% | 13.99 | 91.1% | 0.10× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.26 | 2.1% | 11.76 | 97.9% | 0.02× |
| 32000 | 0.26 | 2.1% | 11.76 | 97.9% | 0.02× |
| 64000 | 0.26 | 2.1% | 11.76 | 97.9% | 0.02× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.44 | 1.6% | 26.17 | 98.4% | 0.02× |
| 32000 | 0.44 | 1.6% | 26.17 | 98.4% | 0.02× |
| 64000 | 0.44 | 1.6% | 26.17 | 98.4% | 0.02× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3.42 | 19.6% | 14.05 | 80.4% | 0.24× |
| 32000 | 2.71 | 16.2% | 14.02 | 83.8% | 0.19× |
| 64000 | 2.21 | 13.6% | 13.99 | 86.4% | 0.16× |

**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.03 | 0.4% | 6.43 | 99.6% | 0.00× |
| 32000 | 0.03 | 0.4% | 6.43 | 99.6% | 0.00× |
| 64000 | 0.03 | 0.4% | 6.43 | 99.6% | 0.00× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.44 | 1.6% | 26.17 | 98.4% | 0.02× |
| 32000 | 0.44 | 1.6% | 26.17 | 98.4% | 0.02× |
| 64000 | 0.44 | 1.6% | 26.17 | 98.4% | 0.02× |

**`ppu_m890p` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 8.95 | 65.0% | 4.83 | 35.0% | 1.85× |
| 32000 | 7.30 | 60.4% | 4.79 | 39.6% | 1.52× |
| 64000 | 6.06 | 56.0% | 4.77 | 44.0% | 1.27× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.06 | 0.8% | 7.87 | 99.2% | 0.01× |
| 32000 | 0.06 | 0.8% | 7.87 | 99.2% | 0.01× |
| 64000 | 0.06 | 0.8% | 7.87 | 99.2% | 0.01× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.03 | 0.3% | 7.87 | 99.7% | 0.00× |
| 32000 | 0.03 | 0.3% | 7.87 | 99.7% | 0.00× |
| 64000 | 0.03 | 0.3% | 7.87 | 99.7% | 0.00× |

**`ppu_m530` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 10.47 | 60.9% | 6.73 | 39.1% | 1.56× |
| 32000 | 8.54 | 56.0% | 6.70 | 44.0% | 1.27× |
| 64000 | 7.16 | 51.7% | 6.68 | 48.3% | 1.07× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.26 | 2.8% | 8.78 | 97.2% | 0.03× |
| 32000 | 0.26 | 2.8% | 8.78 | 97.2% | 0.03× |
| 64000 | 0.26 | 2.8% | 8.78 | 97.2% | 0.03× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.03 | 0.4% | 6.43 | 99.6% | 0.00× |
| 32000 | 0.03 | 0.4% | 6.43 | 99.6% | 0.00× |
| 64000 | 0.03 | 0.4% | 6.43 | 99.6% | 0.00× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.03 | 0.5% | 5.50 | 99.5% | 0.00× |
| 32000 | 0.03 | 0.5% | 5.50 | 99.5% | 0.00× |
| 64000 | 0.03 | 0.5% | 5.50 | 99.5% | 0.00× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2.12 | 13.1% | 14.06 | 86.9% | 0.15× |
| 32000 | 1.67 | 10.7% | 14.02 | 89.3% | 0.12× |
| 64000 | 1.36 | 8.9% | 13.99 | 91.1% | 0.10× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 17.14 | 88.9% | 2.14 | 11.1% | 8.01× |
| 32000 | 14.57 | 87.3% | 2.12 | 12.7% | 6.89× |
| 64000 | 12.49 | 85.6% | 2.10 | 14.4% | 5.96× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 17.14 | 88.9% | 2.14 | 11.1% | 8.01× |
| 32000 | 14.57 | 87.3% | 2.12 | 12.7% | 6.89× |
| 64000 | 12.49 | 85.6% | 2.10 | 14.4% | 5.96× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2.01 | 10.0% | 18.13 | 90.0% | 0.11× |
| 32000 | 1.72 | 8.7% | 18.11 | 91.3% | 0.09× |
| 64000 | 1.50 | 7.7% | 18.09 | 92.3% | 0.08× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2.01 | 10.0% | 18.13 | 90.0% | 0.11× |
| 32000 | 1.72 | 8.7% | 18.11 | 91.3% | 0.09× |
| 64000 | 1.50 | 7.7% | 18.09 | 92.3% | 0.08× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.65 | 6.9% | 8.72 | 93.1% | 0.07× |
| 32000 | 0.65 | 6.9% | 8.72 | 93.1% | 0.07× |
| 64000 | 0.65 | 6.9% | 8.72 | 93.1% | 0.07× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 13.88 | 79.5% | 3.57 | 20.5% | 3.88× |
| 32000 | 11.59 | 76.5% | 3.55 | 23.5% | 3.26× |
| 64000 | 9.79 | 73.5% | 3.54 | 26.5% | 2.77× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 13.88 | 79.5% | 3.57 | 20.5% | 3.88× |
| 32000 | 11.59 | 76.5% | 3.55 | 23.5% | 3.26× |
| 64000 | 9.79 | 73.5% | 3.54 | 26.5% | 2.77× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.65 | 6.9% | 8.72 | 93.1% | 0.07× |
| 32000 | 0.65 | 6.9% | 8.72 | 93.1% | 0.07× |
| 64000 | 0.65 | 6.9% | 8.72 | 93.1% | 0.07× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.65 | 5.8% | 10.52 | 94.2% | 0.06× |
| 32000 | 0.65 | 5.8% | 10.52 | 94.2% | 0.06× |
| 64000 | 0.65 | 5.8% | 10.52 | 94.2% | 0.06× |

**`ppu_m890p` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 6.43 | 49.3% | 6.60 | 50.7% | 0.97× |
| 32000 | 5.75 | 46.7% | 6.58 | 53.3% | 0.87× |
| 64000 | 4.83 | 42.4% | 6.56 | 57.6% | 0.74× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1.56 | 3.9% | 38.84 | 96.1% | 0.04× |
| 32000 | 1.56 | 3.9% | 38.84 | 96.1% | 0.04× |
| 64000 | 1.56 | 3.9% | 38.84 | 96.1% | 0.04× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.69 | 6.2% | 10.52 | 93.8% | 0.07× |
| 32000 | 0.69 | 6.2% | 10.52 | 93.8% | 0.07× |
| 64000 | 0.69 | 6.2% | 10.52 | 93.8% | 0.07× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2.68 | 12.9% | 18.13 | 87.1% | 0.15× |
| 32000 | 2.27 | 11.1% | 18.11 | 88.9% | 0.13× |
| 64000 | 1.94 | 9.7% | 18.09 | 90.3% | 0.11× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.65 | 4.8% | 13.02 | 95.2% | 0.05× |
| 32000 | 0.65 | 4.8% | 13.02 | 95.2% | 0.05× |
| 64000 | 0.65 | 4.8% | 13.02 | 95.2% | 0.05× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.65 | 7.9% | 7.54 | 92.1% | 0.09× |
| 32000 | 0.65 | 7.9% | 7.54 | 92.1% | 0.09× |
| 64000 | 0.65 | 7.9% | 7.54 | 92.1% | 0.09× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.64 | 8.5% | 6.90 | 91.5% | 0.09× |
| 32000 | 0.64 | 8.5% | 6.90 | 91.5% | 0.09× |
| 64000 | 0.64 | 8.5% | 6.90 | 91.5% | 0.09× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1.11 | 8.7% | 11.65 | 91.3% | 0.09× |
| 32000 | 1.11 | 8.7% | 11.65 | 91.3% | 0.09× |
| 64000 | 1.11 | 8.7% | 11.65 | 91.3% | 0.09× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1.46 | 4.2% | 33.39 | 95.8% | 0.04× |
| 32000 | 1.46 | 4.2% | 33.39 | 95.8% | 0.04× |
| 64000 | 1.46 | 4.2% | 33.39 | 95.8% | 0.04× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1.46 | 4.2% | 33.39 | 95.8% | 0.04× |
| 32000 | 1.46 | 4.2% | 33.39 | 95.8% | 0.04× |
| 64000 | 1.46 | 4.2% | 33.39 | 95.8% | 0.04× |

**`ppu_m530` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 6.98 | 43.7% | 8.99 | 56.3% | 0.78× |
| 32000 | 6.12 | 40.5% | 8.97 | 59.5% | 0.68× |
| 64000 | 5.38 | 37.5% | 8.96 | 62.5% | 0.60× |

**`ppu_m890l` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 6.43 | 49.3% | 6.60 | 50.7% | 0.97× |
| 32000 | 5.75 | 46.7% | 6.58 | 53.3% | 0.87× |
| 64000 | 4.83 | 42.4% | 6.56 | 57.6% | 0.74× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1.11 | 6.7% | 15.37 | 93.3% | 0.07× |
| 32000 | 1.11 | 6.7% | 15.37 | 93.3% | 0.07× |
| 64000 | 1.11 | 6.7% | 15.37 | 93.3% | 0.07× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1.11 | 7.8% | 13.04 | 92.2% | 0.08× |
| 32000 | 1.11 | 7.8% | 13.04 | 92.2% | 0.08× |
| 64000 | 1.11 | 7.8% | 13.04 | 92.2% | 0.08× |

# 系统对比总览

## 硬件规格对比

| 指标 | rtx_pro_6000 | l20 | mi308x | ascend_950pr | ppu_m890l | b300_sxm | rtx_pro_5000 | rtx4090 | mi355x | h20_96gb | rtx4090_48gb | ppu_m890p | h800_sxm | h100_sxm | ppu_m530 | rtx5090 | h20 | h200_sxm | b200_sxm | gb300 | gb200 | 对比(vs rtx_pro_6000) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 48 GiB | 192 GiB | 128 GiB | 96 GiB | 288 GiB | 72 GiB | 24 GiB | 288 GiB | 96 GiB | 48 GiB | 144 GiB | 80 GiB | 80 GiB | 64 GiB | 32 GiB | 141 GiB | 141 GiB | 180 GiB | 278 GiB | 185 GiB | l20=0.50×, mi308x=2.00×, ascend_950pr=1.33×, ppu_m890l=1.00×, b300_sxm=3.00×, rtx_pro_5000=0.75×, rtx4090=0.25×, mi355x=3.00×, h20_96gb=1.00×, rtx4090_48gb=0.50×, ppu_m890p=1.50×, h800_sxm=0.83×, h100_sxm=0.83×, ppu_m530=0.67×, rtx5090=0.33×, h20=1.47×, h200_sxm=1.47×, b200_sxm=1.88×, gb300=2.89×, gb200=1.93× |
| HBM 带宽 | 1.6 TB/s | 0.9 TB/s | 5.3 TB/s | 1.6 TB/s | 3.4 TB/s | 8.0 TB/s | 1.3 TB/s | 1.0 TB/s | 8.0 TB/s | 4.1 TB/s | 1.0 TB/s | 3.4 TB/s | 3.4 TB/s | 3.4 TB/s | 2.4 TB/s | 1.8 TB/s | 4.1 TB/s | 4.8 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | l20=0.54×, mi308x=3.32×, ascend_950pr=1.00×, ppu_m890l=2.13×, b300_sxm=5.01×, rtx_pro_5000=0.84×, rtx4090=0.63×, mi355x=5.01×, h20_96gb=2.57×, rtx4090_48gb=0.63×, ppu_m890p=2.13×, h800_sxm=2.10×, h100_sxm=2.10×, ppu_m530=1.50×, rtx5090=1.13×, h20=2.57×, h200_sxm=3.01×, b200_sxm=5.01×, gb300=5.01×, gb200=5.01× |
| BF16/FP16 TFLOPS | 468 TFLOPS | 239 TFLOPS | 203 TFLOPS | 425 TFLOPS | 383 TFLOPS | 2250 TFLOPS | 274 TFLOPS | 330 TFLOPS | 2517 TFLOPS | 148 TFLOPS | 330 TFLOPS | 415 TFLOPS | 989 TFLOPS | 989 TFLOPS | 246 TFLOPS | 419 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | l20=0.51×, mi308x=0.43×, ascend_950pr=0.91×, ppu_m890l=0.82×, b300_sxm=4.81×, rtx_pro_5000=0.59×, rtx4090=0.71×, mi355x=5.38×, h20_96gb=0.32×, rtx4090_48gb=0.71×, ppu_m890p=0.89×, h800_sxm=2.11×, h100_sxm=2.11×, ppu_m530=0.53×, rtx5090=0.90×, h20=0.32×, h200_sxm=2.11×, b200_sxm=4.81×, gb300=5.34×, gb200=5.34× |
| FP8 TFLOPS | 1000 TFLOPS | 478 TFLOPS | 406 TFLOPS | 800 TFLOPS | 766 TFLOPS | 4500 TFLOPS | 549 TFLOPS | 661 TFLOPS | 5033 TFLOPS | 296 TFLOPS | 661 TFLOPS | 830 TFLOPS | 1979 TFLOPS | 1978 TFLOPS | 491 TFLOPS | 838 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | l20=0.48×, mi308x=0.41×, ascend_950pr=0.80×, ppu_m890l=0.77×, b300_sxm=4.50×, rtx_pro_5000=0.55×, rtx4090=0.66×, mi355x=5.03×, h20_96gb=0.30×, rtx4090_48gb=0.66×, ppu_m890p=0.83×, h800_sxm=1.98×, h100_sxm=1.98×, ppu_m530=0.49×, rtx5090=0.84×, h20=0.30×, h200_sxm=1.98×, b200_sxm=4.50×, gb300=5.00×, gb200=5.00× |
| FP4 TFLOPS | 2000 TFLOPS | — | — | 1600 TFLOPS | 1532 TFLOPS | 13125 TFLOPS | 1098 TFLOPS | — | 10066 TFLOPS | — | — | 1660 TFLOPS | — | — | 982 TFLOPS | 1678 TFLOPS | — | — | 9000 TFLOPS | 15000 TFLOPS | 10000 TFLOPS | l20=—, mi308x=—, ascend_950pr=0.80×, ppu_m890l=0.77×, b300_sxm=6.56×, rtx_pro_5000=0.55×, rtx4090=—, mi355x=5.03×, h20_96gb=—, rtx4090_48gb=—, ppu_m890p=0.83×, h800_sxm=—, h100_sxm=—, ppu_m530=0.49×, rtx5090=0.84×, h20=—, h200_sxm=—, b200_sxm=4.50×, gb300=7.50×, gb200=5.00× |
| TDP | 600 W | 275 W | 650 W | 600 W | 850 W | 1400 W | 250 W | 450 W | 750 W | 500 W | 450 W | 1000 W | 700 W | 700 W | 450 W | 575 W | 400 W | 700 W | 1000 W | 1400 W | 1200 W | l20=0.46×, mi308x=1.08×, ascend_950pr=1.00×, ppu_m890l=1.42×, b300_sxm=2.33×, rtx_pro_5000=0.42×, rtx4090=0.75×, mi355x=1.25×, h20_96gb=0.83×, rtx4090_48gb=0.75×, ppu_m890p=1.67×, h800_sxm=1.17×, h100_sxm=1.17×, ppu_m530=0.75×, rtx5090=0.96×, h20=0.67×, h200_sxm=1.17×, b200_sxm=1.67×, gb300=2.33×, gb200=2.00× |
| SM 架构版本 | 100 | 89 | 0 | 0 | 0 | 103 | 100 | 89 | 0 | 90 | 89 | 0 | 90 | 90 | 0 | 100 | 90 | 90 | 100 | 103 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 4 | 64 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 4 | 4 | — |
| 节点内单 GPU 带宽 | 48 GB/s | 25 GB/s | 448 GB/s | 150 GB/s | 800 GB/s | 900 GB/s | 48 GB/s | 28 GB/s | 538 GB/s | 450 GB/s | 28 GB/s | 800 GB/s | 200 GB/s | 450 GB/s | 400 GB/s | 48 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | l20=0.52×, mi308x=9.33×, ascend_950pr=3.12×, ppu_m890l=16.67×, b300_sxm=18.75×, rtx_pro_5000=1.00×, rtx4090=0.58×, mi355x=11.20×, h20_96gb=9.38×, rtx4090_48gb=0.58×, ppu_m890p=16.67×, h800_sxm=4.17×, h100_sxm=9.38×, ppu_m530=8.33×, rtx5090=1.00×, h20=9.38×, h200_sxm=9.38×, b200_sxm=18.75×, gb300=18.75×, gb200=18.75× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 900 GB/s | l20=1.00×, mi308x=1.00×, ascend_950pr=1.00×, ppu_m890l=16.00×, b300_sxm=2.00×, rtx_pro_5000=1.00×, rtx4090=1.00×, mi355x=1.00×, h20_96gb=1.00×, rtx4090_48gb=1.00×, ppu_m890p=16.00×, h800_sxm=1.00×, h100_sxm=1.00×, ppu_m530=8.00×, rtx5090=1.00×, h20=1.00×, h200_sxm=1.00×, b200_sxm=2.00×, gb300=18.00×, gb200=18.00× |
| 互联拓扑 | pcie | pcie | fullmesh | fullmesh | icn_switch | nvswitch | pcie | pcie | fullmesh | nvswitch | pcie | icn_switch | nvswitch | nvswitch | icn_switch | pcie | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | l20=0.50×, mi308x=1.00×, ascend_950pr=1.00×, ppu_m890l=2.00×, b300_sxm=2.00×, rtx_pro_5000=1.00×, rtx4090=0.50×, mi355x=1.00×, h20_96gb=1.00×, rtx4090_48gb=0.50×, ppu_m890p=2.00×, h800_sxm=1.00×, h100_sxm=1.00×, ppu_m530=2.00×, rtx5090=1.00×, h20=1.00×, h200_sxm=1.00×, b200_sxm=2.00×, gb300=1.00×, gb200=1.00× |

## 端到端对比

| 指标 | rtx_pro_6000 | l20 | mi308x | ascend_950pr | ppu_m890l | b300_sxm | rtx_pro_5000 | rtx4090 | mi355x | h20_96gb | rtx4090_48gb | ppu_m890p | h800_sxm | h100_sxm | ppu_m530 | rtx5090 | h20 | h200_sxm | b200_sxm | gb300 | gb200 | 对比(vs rtx_pro_6000) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **65** | **156** | **1** | **1** | **150** | **1** | **1** | **65** | **1** | **1** | **38** | **1** | **1** | **1** | **156** | **140** | **140** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 8 | 8 | 4 | 4160 | 1248 | 8 | 8 | 1200 | 8 | 8 | 4160 | 8 | 8 | 2432 | 8 | 8 | 8 | 1248 | 8960 | 8960 | — |
| 单 decode step 延时(= TPOT) | 21.884 ms | 60.438 ms | 9.800 ms | 21.623 ms | 49.718 ms | 49.843 ms | 25.956 ms | 51.821 ms | 49.918 ms | 12.660 ms | 51.821 ms | 49.718 ms | 15.523 ms | 15.488 ms | 49.927 ms | 19.445 ms | 12.660 ms | 10.818 ms | 49.843 ms | 49.709 ms | 49.709 ms | l20=2.76×, mi308x=0.45×, ascend_950pr=0.99×, ppu_m890l=2.27×, b300_sxm=2.28×, rtx_pro_5000=1.19×, rtx4090=2.37×, mi355x=2.28×, h20_96gb=0.58×, rtx4090_48gb=2.37×, ppu_m890p=2.27×, h800_sxm=0.71×, h100_sxm=0.71×, ppu_m530=2.28×, rtx5090=0.89×, h20=0.58×, h200_sxm=0.49×, b200_sxm=2.28×, gb300=2.27×, gb200=2.27×  (越低越好) |
| tokens/s/gpu | 45.695 | 16.546 | 102.041 | 46.246 | 1307.365 | 3129.825 | 38.527 | 19.297 | 3004.923 | 78.988 | 19.297 | 1307.365 | 64.423 | 64.564 | 761.112 | 51.428 | 78.988 | 92.439 | 3129.825 | 2816.393 | 2816.393 | l20=0.36×, mi308x=2.23×, ascend_950pr=1.01×, ppu_m890l=28.61×, b300_sxm=68.49×, rtx_pro_5000=0.84×, rtx4090=0.42×, mi355x=65.76×, h20_96gb=1.73×, rtx4090_48gb=0.42×, ppu_m890p=28.61×, h800_sxm=1.41×, h100_sxm=1.41×, ppu_m530=16.66×, rtx5090=1.13×, h20=1.73×, h200_sxm=2.02×, b200_sxm=68.49×, gb300=61.63×, gb200=61.63×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.029 ms | 0.110 ms | 0.130 ms | 0.035 ms | 2.423 ms | 0.727 ms | 0.052 ms | 0.080 ms | 0.851 ms | 0.178 ms | 0.080 ms | 2.236 ms | 0.027 ms | 0.027 ms | 2.209 ms | 0.034 ms | 0.178 ms | 0.027 ms | 0.990 ms | 0.574 ms | 0.800 ms | l20=3.82×, mi308x=4.50×, ascend_950pr=1.23×, ppu_m890l=83.98×, b300_sxm=25.18×, rtx_pro_5000=1.80×, rtx4090=2.77×, mi355x=29.49×, h20_96gb=6.17×, rtx4090_48gb=2.77×, ppu_m890p=77.50×, h800_sxm=0.92×, h100_sxm=0.92×, ppu_m530=76.57×, rtx5090=1.18×, h20=6.17×, h200_sxm=0.92×, b200_sxm=34.31×, gb300=19.89×, gb200=27.71×  (越低越好) |
| Σ sol_mem(SDK 口径) | 10.148 ms | 31.023 ms | 5.005 ms | 9.909 ms | 13.779 ms | 16.182 ms | 12.010 ms | 26.608 ms | 17.470 ms | 6.461 ms | 26.608 ms | 13.779 ms | 7.936 ms | 7.902 ms | 17.198 ms | 9.032 ms | 6.461 ms | 5.523 ms | 16.182 ms | 19.281 ms | 19.281 ms | l20=3.06×, mi308x=0.49×, ascend_950pr=0.98×, ppu_m890l=1.36×, b300_sxm=1.59×, rtx_pro_5000=1.18×, rtx4090=2.62×, mi355x=1.72×, h20_96gb=0.64×, rtx4090_48gb=2.62×, ppu_m890p=1.36×, h800_sxm=0.78×, h100_sxm=0.78×, ppu_m530=1.69×, rtx5090=0.89×, h20=0.64×, h200_sxm=0.54×, b200_sxm=1.59×, gb300=1.90×, gb200=1.90×  (越低越好) |
| MFU | 0.28 % | 0.36 % | 2.60 % | 0.36 % | 17.59 % | 4.49 % | 0.43 % | 0.30 % | 4.87 % | 2.76 % | 0.30 % | 16.23 % | 0.34 % | 0.34 % | 12.85 % | 0.38 % | 2.76 % | 0.48 % | 6.12 % | 2.98 % | 4.15 % | l20=1.25×, mi308x=9.13×, ascend_950pr=1.26×, ppu_m890l=61.85×, b300_sxm=15.79×, rtx_pro_5000=1.52×, rtx4090=1.05×, mi355x=17.13×, h20_96gb=9.70×, rtx4090_48gb=1.05×, ppu_m890p=57.08×, h800_sxm=1.18×, h100_sxm=1.19×, ppu_m530=45.18×, rtx5090=1.33×, h20=9.70×, h200_sxm=1.70×, b200_sxm=21.51×, gb300=10.47×, gb200=14.58×  (越高越好) |
| MBU | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | l20=1.00×, mi308x=1.00×, ascend_950pr=1.00×, ppu_m890l=1.00×, b300_sxm=1.00×, rtx_pro_5000=1.00×, rtx4090=1.00×, mi355x=1.00×, h20_96gb=1.00×, rtx4090_48gb=1.00×, ppu_m890p=1.00×, h800_sxm=1.00×, h100_sxm=1.00×, ppu_m530=1.00×, rtx5090=1.00×, h20=1.00×, h200_sxm=1.00×, b200_sxm=1.00×, gb300=1.00×, gb200=1.00×  (越高越好) |
| 显存合计 / 容量 | 127.6 / 96 GiB (❌ OOM) | 214.3 / 48 GiB (❌ OOM) | 214.3 / 192 GiB (❌ OOM) | 228.9 / 128 GiB (❌ OOM) | 41.8 / 96 GiB (✅) | 134.7 / 288 GiB (✅) | 127.6 / 72 GiB (❌ OOM) | 214.3 / 24 GiB (❌ OOM) | 134.4 / 288 GiB (✅) | 214.3 / 96 GiB (❌ OOM) | 214.3 / 48 GiB (❌ OOM) | 41.8 / 144 GiB (✅) | 214.3 / 80 GiB (❌ OOM) | 214.3 / 80 GiB (❌ OOM) | 40.5 / 64 GiB (✅) | 127.6 / 32 GiB (❌ OOM) | 214.3 / 141 GiB (❌ OOM) | 214.3 / 141 GiB (❌ OOM) | 134.7 / 180 GiB (✅) | 45.2 / 278 GiB (✅) | 45.2 / 185 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | rtx_pro_6000 | l20 | mi308x | ascend_950pr | ppu_m890l | b300_sxm | rtx_pro_5000 | rtx4090 | mi355x | h20_96gb | rtx4090_48gb | ppu_m890p | h800_sxm | h100_sxm | ppu_m530 | rtx5090 | h20 | h200_sxm | b200_sxm | gb300 | gb200 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | — | — | — | max_bs=65  TPOT=49.72ms  tok/s/gpu=1307.4 | max_bs=156  TPOT=49.84ms  tok/s/gpu=3129.8 | — | — | max_bs=150  TPOT=49.92ms  tok/s/gpu=3004.9 | — | — | max_bs=65  TPOT=49.72ms  tok/s/gpu=1307.4 | — | — | — | max_bs=38  TPOT=49.93ms  tok/s/gpu=761.1 | — | — | — | max_bs=156  TPOT=49.84ms  tok/s/gpu=3129.8 | max_bs=140  TPOT=49.71ms  tok/s/gpu=2816.4 | max_bs=140  TPOT=49.71ms  tok/s/gpu=2816.4 |

## 大类耗时对比

| 算子大类 | rtx_pro_6000 | l20 | mi308x | ascend_950pr | ppu_m890l | b300_sxm | rtx_pro_5000 | rtx4090 | mi355x | h20_96gb | rtx4090_48gb | ppu_m890p | h800_sxm | h100_sxm | ppu_m530 | rtx5090 | h20 | h200_sxm | b200_sxm | gb300 | gb200 | 差值(vs rtx_pro_6000) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 8.519 ms | 27.994 ms | 4.564 ms | 8.503 ms | 4.093 ms | 13.695 ms | 10.123 ms | 23.995 ms | 13.691 ms | 5.899 ms | 23.995 ms | 4.093 ms | 7.220 ms | 7.220 ms | 5.744 ms | 7.558 ms | 5.899 ms | 5.039 ms | 13.695 ms | 1.785 ms | 1.785 ms | +19.475 ms | 3.29× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.255 ms | 0.490 ms | 0.027 ms | 0.035 ms | 8.953 ms | 2.122 ms | 0.255 ms | 0.437 ms | 3.417 ms | 0.027 ms | 0.437 ms | 8.953 ms | 0.061 ms | 0.027 ms | 10.468 ms | 0.255 ms | 0.027 ms | 0.027 ms | 2.122 ms | 17.140 ms | 17.140 ms | +0.235 ms | 1.92× |
| GEMM | 1.372 ms | 2.535 ms | 0.413 ms | 1.369 ms | 0.667 ms | 0.297 ms | 1.630 ms | 2.173 ms | 0.296 ms | 0.534 ms | 2.173 ms | 0.667 ms | 0.654 ms | 0.654 ms | 0.931 ms | 1.217 ms | 0.534 ms | 0.456 ms | 0.297 ms | 0.295 ms | 0.295 ms | +1.164 ms | 1.85× |
| Elementwise / Norm | 0.002 ms | 0.004 ms | 0.001 ms | 0.002 ms | 0.067 ms | 0.068 ms | 0.003 ms | 0.003 ms | 0.066 ms | 0.001 ms | 0.003 ms | 0.067 ms | 0.001 ms | 0.001 ms | 0.056 ms | 0.002 ms | 0.001 ms | 0.001 ms | 0.068 ms | 0.061 ms | 0.061 ms | +0.002 ms | 1.85× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`l20` 单卡吞吐(tokens/s/gpu)= **16.5**,`rtx_pro_6000` = **45.7**,后者高 **2.76×**。问:为什么 `l20` 吞吐更低?

### 第一步:`l20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `l20` 的 TPOT?

| 算子大类 | `l20` ms(占比) | `rtx_pro_6000` ms(占比) |
|---|---|---|
| MoE 计算 | 27.994  (90.2%) | 8.519  (83.9%) |
| GEMM | 2.535  (8.2%) | 1.372  (13.5%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.490  (1.6%) | 0.255  (2.5%) |

### 第三步:根因 —— 哪个硬件轴让 `l20` 受限?

- **MoE 计算**(`l20` 耗 **27.99 ms**,占 90%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `l20` 此轴 = 1.597e+12,`rtx_pro_6000` = 8.640e+11(差 **0.54×**)。  若 `l20` 拥有 `rtx_pro_6000` 的 mem_bw,这段延时会降到 ≈ 51.74 ms(省 -23.75 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`l20` 耗 **2.54 ms**,占 8%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `l20` 此轴 = 1.597e+12,`rtx_pro_6000` = 8.640e+11(差 **0.54×**)。  若 `l20` 拥有 `rtx_pro_6000` 的 mem_bw,这段延时会降到 ≈ 4.69 ms(省 -2.15 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **21.884 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 10.148 ms |
| TPOT(decode 平均每 token) | 21.884 ms |
| tokens/s/gpu | 45.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.029 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.148 ms |
| MFU(Σ sol_math / 每步实测) | 0.28% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **127.56** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.519 | 83.9% | 7 |
| GEMM | 1.372 | 13.5% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.255 | 2.5% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **10.148** | 100.0% | 77 |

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
| `tc_flops_float16` | `468,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **60.438 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 31.023 ms |
| TPOT(decode 平均每 token) | 60.438 ms |
| tokens/s/gpu | 16.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.110 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.023 ms |
| MFU(Σ sol_math / 每步实测) | 0.36% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.27** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 27.994 | 90.2% | 7 |
| GEMM | 2.535 | 8.2% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.490 | 1.6% | 14 |
| Elementwise / Norm | 0.004 | 0.0% | 28 |
| **合计** | **31.023** | 100.0% | 77 |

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
| `tc_flops_float16` | `239,000,000,000,000` |
| `p2p_bw_Bps` | `25,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_fp8` | `478,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **9.800 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.005 ms |
| TPOT(decode 平均每 token) | 9.800 ms |
| tokens/s/gpu | 102.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.130 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 5.005 ms |
| MFU(Σ sol_math / 每步实测) | 2.60% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.27** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 4.564 | 91.2% | 7 |
| GEMM | 0.413 | 8.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.5% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **5.005** | 100.0% | 77 |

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
| `tc_flops_float16` | `203,000,000,000,000` |
| `p2p_bw_Bps` | `448000.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |
| `tc_flops_fp8` | `406,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **21.623 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.909 ms |
| TPOT(decode 平均每 token) | 21.623 ms |
| tokens/s/gpu | 46.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.035 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.909 ms |
| MFU(Σ sol_math / 每步实测) | 0.36% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 224.55 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **228.89** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.503 | 85.8% | 7 |
| GEMM | 1.369 | 13.8% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.035 | 0.4% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **9.909** | 100.0% | 77 |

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
| `tc_flops_float16` | `425,000,000,000,000` |
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**65**
- **全局 batch**(DP=1 × per-DP):**65**

### 在 max_bs=65 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.718 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.11 |
| **tokens/s/gpu(单卡吞吐)** | **1307.4** |
| tokens/s(整集群 / 单 decode worker) | 83671.4 |
| seq/s(请求速率) | 420.459 |
| seq/s/gpu | 6.5700 |

### 在 max_bs=65 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 2.43 |
| 激活 activations | 0.58 |
| NCCL / 其他       | 4.20 |
| **合计**          | **41.77** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=65 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=65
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
| 单 decode step 延时(= TPOT) | **49.718 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 13.779 ms |
| TPOT(decode 平均每 token) | 49.718 ms |
| tokens/s/gpu | 1307.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.423 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.779 ms |
| MFU(Σ sol_math / 每步实测) | 17.59% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 2.43 |
| 激活 activations  | 0.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.77** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.953 | 65.0% | 16 |
| MoE 计算 | 4.093 | 29.7% | 8 |
| GEMM | 0.667 | 4.8% | 32 |
| Elementwise / Norm | 0.067 | 0.5% | 32 |
| **合计** | **13.779** | 100.0% | 88 |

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
| `tc_flops_float16` | `383,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**156**
- **全局 batch**(DP=1 × per-DP):**156**

### 在 max_bs=156 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.843 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.06 |
| **tokens/s/gpu(单卡吞吐)** | **3129.8** |
| tokens/s(整集群 / 单 decode worker) | 25038.6 |
| seq/s(请求速率) | 125.822 |
| seq/s/gpu | 15.7280 |

### 在 max_bs=156 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 5.83 |
| 激活 activations | 1.40 |
| NCCL / 其他       | 4.20 |
| **合计**          | **134.65** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=156 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=156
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
| 单 decode step 延时(= TPOT) | **49.843 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.182 ms |
| TPOT(decode 平均每 token) | 49.843 ms |
| tokens/s/gpu | 3129.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.727 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16.182 ms |
| MFU(Σ sol_math / 每步实测) | 4.49% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 5.83 |
| 激活 activations  | 1.40 |
| NCCL / 其他        | 4.20 |
| **合计**           | **134.65** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 13.695 | 84.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.122 | 13.1% | 16 |
| GEMM | 0.297 | 1.8% | 32 |
| Elementwise / Norm | 0.068 | 0.4% | 32 |
| **合计** | **16.182** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **25.956 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.010 ms |
| TPOT(decode 平均每 token) | 25.956 ms |
| tokens/s/gpu | 38.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.052 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.010 ms |
| MFU(Σ sol_math / 每步实测) | 0.43% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **127.56** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 10.123 | 84.3% | 7 |
| GEMM | 1.630 | 13.6% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.255 | 2.1% | 14 |
| Elementwise / Norm | 0.003 | 0.0% | 28 |
| **合计** | **12.010** | 100.0% | 77 |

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
| `tc_flops_float16` | `274,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **51.821 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.608 ms |
| TPOT(decode 平均每 token) | 51.821 ms |
| tokens/s/gpu | 19.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.080 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.608 ms |
| MFU(Σ sol_math / 每步实测) | 0.30% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.27** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 23.995 | 90.2% | 7 |
| GEMM | 2.173 | 8.2% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.437 | 1.6% | 14 |
| Elementwise / Norm | 0.003 | 0.0% | 28 |
| **合计** | **26.608** | 100.0% | 77 |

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
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**150**
- **全局 batch**(DP=1 × per-DP):**150**

### 在 max_bs=150 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.918 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.03 |
| **tokens/s/gpu(单卡吞吐)** | **3004.9** |
| tokens/s(整集群 / 单 decode worker) | 24039.4 |
| seq/s(请求速率) | 120.801 |
| seq/s/gpu | 15.1000 |

### 在 max_bs=150 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 5.61 |
| 激活 activations | 1.35 |
| NCCL / 其他       | 4.20 |
| **合计**          | **134.37** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=150 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=150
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
| 单 decode step 延时(= TPOT) | **49.918 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 17.470 ms |
| TPOT(decode 平均每 token) | 49.918 ms |
| tokens/s/gpu | 3004.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.851 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 17.470 ms |
| MFU(Σ sol_math / 每步实测) | 4.87% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 5.61 |
| 激活 activations  | 1.35 |
| NCCL / 其他        | 4.20 |
| **合计**           | **134.37** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 13.691 | 78.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.417 | 19.6% | 16 |
| GEMM | 0.296 | 1.7% | 32 |
| Elementwise / Norm | 0.066 | 0.4% | 32 |
| **合计** | **17.470** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **12.660 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 6.461 ms |
| TPOT(decode 平均每 token) | 12.660 ms |
| tokens/s/gpu | 79.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.178 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.461 ms |
| MFU(Σ sol_math / 每步实测) | 2.76% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.27** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.899 | 91.3% | 7 |
| GEMM | 0.534 | 8.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.4% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **6.461** | 100.0% | 77 |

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
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **51.821 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.608 ms |
| TPOT(decode 平均每 token) | 51.821 ms |
| tokens/s/gpu | 19.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.080 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.608 ms |
| MFU(Σ sol_math / 每步实测) | 0.30% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.27** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 23.995 | 90.2% | 7 |
| GEMM | 2.173 | 8.2% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.437 | 1.6% | 14 |
| Elementwise / Norm | 0.003 | 0.0% | 28 |
| **合计** | **26.608** | 100.0% | 77 |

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
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**65**
- **全局 batch**(DP=1 × per-DP):**65**

### 在 max_bs=65 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.718 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.11 |
| **tokens/s/gpu(单卡吞吐)** | **1307.4** |
| tokens/s(整集群 / 单 decode worker) | 83671.4 |
| seq/s(请求速率) | 420.459 |
| seq/s/gpu | 6.5700 |

### 在 max_bs=65 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 2.43 |
| 激活 activations | 0.58 |
| NCCL / 其他       | 4.20 |
| **合计**          | **41.77** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=65 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=65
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
| 单 decode step 延时(= TPOT) | **49.718 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 13.779 ms |
| TPOT(decode 平均每 token) | 49.718 ms |
| tokens/s/gpu | 1307.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.236 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.779 ms |
| MFU(Σ sol_math / 每步实测) | 16.23% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 2.43 |
| 激活 activations  | 0.58 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.77** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.953 | 65.0% | 16 |
| MoE 计算 | 4.093 | 29.7% | 8 |
| GEMM | 0.667 | 4.8% | 32 |
| Elementwise / Norm | 0.067 | 0.5% | 32 |
| **合计** | **13.779** | 100.0% | 88 |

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
| `tc_flops_float16` | `415,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **15.523 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 7.936 ms |
| TPOT(decode 平均每 token) | 15.523 ms |
| tokens/s/gpu | 64.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.027 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.936 ms |
| MFU(Σ sol_math / 每步实测) | 0.34% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.27** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.220 | 91.0% | 7 |
| GEMM | 0.654 | 8.2% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.061 | 0.8% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **7.936** | 100.0% | 77 |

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
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `200,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **15.488 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 7.902 ms |
| TPOT(decode 平均每 token) | 15.488 ms |
| tokens/s/gpu | 64.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.027 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.902 ms |
| MFU(Σ sol_math / 每步实测) | 0.34% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.27** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.220 | 91.4% | 7 |
| GEMM | 0.654 | 8.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.3% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **7.902** | 100.0% | 77 |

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
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**38**
- **全局 batch**(DP=1 × per-DP):**38**

### 在 max_bs=38 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.927 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.03 |
| **tokens/s/gpu(单卡吞吐)** | **761.1** |
| tokens/s(整集群 / 单 decode worker) | 48711.2 |
| seq/s(请求速率) | 244.780 |
| seq/s/gpu | 3.8250 |

### 在 max_bs=38 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 1.42 |
| 激活 activations | 0.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **40.52** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=38 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=38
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
| 单 decode step 延时(= TPOT) | **49.927 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 17.198 ms |
| TPOT(decode 平均每 token) | 49.927 ms |
| tokens/s/gpu | 761.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.209 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 17.198 ms |
| MFU(Σ sol_math / 每步实测) | 12.85% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 1.42 |
| 激活 activations  | 0.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **40.52** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 10.468 | 60.9% | 16 |
| MoE 计算 | 5.744 | 33.4% | 8 |
| GEMM | 0.931 | 5.4% | 32 |
| Elementwise / Norm | 0.056 | 0.3% | 32 |
| **合计** | **17.198** | 100.0% | 88 |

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
| `tc_flops_float16` | `246,000,000,000,000` |
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **19.445 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.032 ms |
| TPOT(decode 平均每 token) | 19.445 ms |
| tokens/s/gpu | 51.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.034 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.032 ms |
| MFU(Σ sol_math / 每步实测) | 0.38% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **127.56** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.558 | 83.7% | 7 |
| GEMM | 1.217 | 13.5% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.255 | 2.8% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **9.032** | 100.0% | 77 |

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
| `tc_flops_float16` | `419,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **12.660 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 6.461 ms |
| TPOT(decode 平均每 token) | 12.660 ms |
| tokens/s/gpu | 79.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.178 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.461 ms |
| MFU(Σ sol_math / 每步实测) | 2.76% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.27** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.899 | 91.3% | 7 |
| GEMM | 0.534 | 8.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.4% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **6.461** | 100.0% | 77 |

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
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **10.818 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.523 ms |
| TPOT(decode 平均每 token) | 10.818 ms |
| tokens/s/gpu | 92.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.027 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 5.523 ms |
| MFU(Σ sol_math / 每步实测) | 0.48% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.27** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.039 | 91.2% | 7 |
| GEMM | 0.456 | 8.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.5% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **5.523** | 100.0% | 77 |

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
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**156**
- **全局 batch**(DP=1 × per-DP):**156**

### 在 max_bs=156 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.843 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.06 |
| **tokens/s/gpu(单卡吞吐)** | **3129.8** |
| tokens/s(整集群 / 单 decode worker) | 25038.6 |
| seq/s(请求速率) | 125.822 |
| seq/s/gpu | 15.7280 |

### 在 max_bs=156 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 5.83 |
| 激活 activations | 1.40 |
| NCCL / 其他       | 4.20 |
| **合计**          | **134.65** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=156 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=156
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
| 单 decode step 延时(= TPOT) | **49.843 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.182 ms |
| TPOT(decode 平均每 token) | 49.843 ms |
| tokens/s/gpu | 3129.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.990 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16.182 ms |
| MFU(Σ sol_math / 每步实测) | 6.12% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 5.83 |
| 激活 activations  | 1.40 |
| NCCL / 其他        | 4.20 |
| **合计**           | **134.65** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 13.695 | 84.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.122 | 13.1% | 16 |
| GEMM | 0.297 | 1.8% | 32 |
| Elementwise / Norm | 0.068 | 0.4% | 32 |
| **合计** | **16.182** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**140**
- **全局 batch**(DP=1 × per-DP):**140**

### 在 max_bs=140 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.709 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.12 |
| **tokens/s/gpu(单卡吞吐)** | **2816.4** |
| tokens/s(整集群 / 单 decode worker) | 180249.1 |
| seq/s(请求速率) | 905.775 |
| seq/s/gpu | 14.1530 |

### 在 max_bs=140 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 5.23 |
| 激活 activations | 1.26 |
| NCCL / 其他       | 4.20 |
| **合计**          | **45.25** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=140 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=140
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
| 单 decode step 延时(= TPOT) | **49.709 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 19.281 ms |
| TPOT(decode 平均每 token) | 49.709 ms |
| tokens/s/gpu | 2816.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.574 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 19.281 ms |
| MFU(Σ sol_math / 每步实测) | 2.98% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 5.23 |
| 激活 activations  | 1.26 |
| NCCL / 其他        | 4.20 |
| **合计**           | **45.25** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 17.140 | 88.9% | 16 |
| MoE 计算 | 1.785 | 9.3% | 8 |
| GEMM | 0.295 | 1.5% | 32 |
| Elementwise / Norm | 0.061 | 0.3% | 32 |
| **合计** | **19.281** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**140**
- **全局 batch**(DP=1 × per-DP):**140**

### 在 max_bs=140 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.709 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.12 |
| **tokens/s/gpu(单卡吞吐)** | **2816.4** |
| tokens/s(整集群 / 单 decode worker) | 180249.1 |
| seq/s(请求速率) | 905.775 |
| seq/s/gpu | 14.1530 |

### 在 max_bs=140 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 5.23 |
| 激活 activations | 1.26 |
| NCCL / 其他       | 4.20 |
| **合计**          | **45.25** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=140 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=140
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
| 单 decode step 延时(= TPOT) | **49.709 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 19.281 ms |
| TPOT(decode 平均每 token) | 49.709 ms |
| tokens/s/gpu | 2816.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.800 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 19.281 ms |
| MFU(Σ sol_math / 每步实测) | 4.15% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 5.23 |
| 激活 activations  | 1.26 |
| NCCL / 其他        | 4.20 |
| **合计**           | **45.25** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 17.140 | 88.9% | 16 |
| MoE 计算 | 1.785 | 9.3% | 8 |
| GEMM | 0.295 | 1.5% | 32 |
| Elementwise / Norm | 0.061 | 0.3% | 32 |
| **合计** | **19.281** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | ppu_m890l | mi355x | b200_sxm | rtx4090 | gb200 | rtx4090_48gb | h800_sxm | h20_96gb | b300_sxm | h200_sxm | mi308x | ppu_m530 | gb300 | rtx_pro_5000 | h100_sxm | rtx_pro_6000 | rtx5090 | ppu_m890p | ascend_950pr | l20 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 288 GiB | 180 GiB | 24 GiB | 185 GiB | 48 GiB | 80 GiB | 96 GiB | 288 GiB | 141 GiB | 192 GiB | 64 GiB | 278 GiB | 72 GiB | 80 GiB | 96 GiB | 32 GiB | 144 GiB | 128 GiB | 48 GiB | ppu_m890l=0.68×, mi355x=2.04×, b200_sxm=1.28×, rtx4090=0.17×, gb200=1.31×, rtx4090_48gb=0.34×, h800_sxm=0.57×, h20_96gb=0.68×, b300_sxm=2.04×, h200_sxm=1.00×, mi308x=1.36×, ppu_m530=0.45×, gb300=1.97×, rtx_pro_5000=0.51×, h100_sxm=0.57×, rtx_pro_6000=0.68×, rtx5090=0.23×, ppu_m890p=1.02×, ascend_950pr=0.91×, l20=0.34× |
| HBM 带宽 | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 1.0 TB/s | 8.0 TB/s | 1.0 TB/s | 3.4 TB/s | 4.1 TB/s | 8.0 TB/s | 4.8 TB/s | 5.3 TB/s | 2.4 TB/s | 8.0 TB/s | 1.3 TB/s | 3.4 TB/s | 1.6 TB/s | 1.8 TB/s | 3.4 TB/s | 1.6 TB/s | 0.9 TB/s | ppu_m890l=0.83×, mi355x=1.95×, b200_sxm=1.95×, rtx4090=0.25×, gb200=1.95×, rtx4090_48gb=0.25×, h800_sxm=0.82×, h20_96gb=1.00×, b300_sxm=1.95×, h200_sxm=1.17×, mi308x=1.29×, ppu_m530=0.59×, gb300=1.95×, rtx_pro_5000=0.33×, h100_sxm=0.82×, rtx_pro_6000=0.39×, rtx5090=0.44×, ppu_m890p=0.83×, ascend_950pr=0.39×, l20=0.21× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 383 TFLOPS | 2517 TFLOPS | 2250 TFLOPS | 330 TFLOPS | 2500 TFLOPS | 330 TFLOPS | 989 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 203 TFLOPS | 246 TFLOPS | 2500 TFLOPS | 274 TFLOPS | 989 TFLOPS | 468 TFLOPS | 419 TFLOPS | 415 TFLOPS | 425 TFLOPS | 239 TFLOPS | ppu_m890l=2.59×, mi355x=17.00×, b200_sxm=15.20×, rtx4090=2.23×, gb200=16.89×, rtx4090_48gb=2.23×, h800_sxm=6.68×, h20_96gb=1.00×, b300_sxm=15.20×, h200_sxm=6.68×, mi308x=1.37×, ppu_m530=1.66×, gb300=16.89×, rtx_pro_5000=1.85×, h100_sxm=6.68×, rtx_pro_6000=3.16×, rtx5090=2.83×, ppu_m890p=2.80×, ascend_950pr=2.87×, l20=1.61× |
| FP8 TFLOPS | 296 TFLOPS | 766 TFLOPS | 5033 TFLOPS | 4500 TFLOPS | 661 TFLOPS | 5000 TFLOPS | 661 TFLOPS | 1979 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 406 TFLOPS | 491 TFLOPS | 5000 TFLOPS | 549 TFLOPS | 1978 TFLOPS | 1000 TFLOPS | 838 TFLOPS | 830 TFLOPS | 800 TFLOPS | 478 TFLOPS | ppu_m890l=2.59×, mi355x=17.00×, b200_sxm=15.20×, rtx4090=2.23×, gb200=16.89×, rtx4090_48gb=2.23×, h800_sxm=6.69×, h20_96gb=1.00×, b300_sxm=15.20×, h200_sxm=6.68×, mi308x=1.37×, ppu_m530=1.66×, gb300=16.89×, rtx_pro_5000=1.85×, h100_sxm=6.68×, rtx_pro_6000=3.38×, rtx5090=2.83×, ppu_m890p=2.80×, ascend_950pr=2.70×, l20=1.61× |
| FP4 TFLOPS | — | 1532 TFLOPS | 10066 TFLOPS | 9000 TFLOPS | — | 10000 TFLOPS | — | — | — | 13125 TFLOPS | — | — | 982 TFLOPS | 15000 TFLOPS | 1098 TFLOPS | — | 2000 TFLOPS | 1678 TFLOPS | 1660 TFLOPS | 1600 TFLOPS | — | ppu_m890l=—, mi355x=—, b200_sxm=—, rtx4090=—, gb200=—, rtx4090_48gb=—, h800_sxm=—, h20_96gb=—, b300_sxm=—, h200_sxm=—, mi308x=—, ppu_m530=—, gb300=—, rtx_pro_5000=—, h100_sxm=—, rtx_pro_6000=—, rtx5090=—, ppu_m890p=—, ascend_950pr=—, l20=— |
| TDP | 400 W | 850 W | 750 W | 1000 W | 450 W | 1200 W | 450 W | 700 W | 500 W | 1400 W | 700 W | 650 W | 450 W | 1400 W | 250 W | 700 W | 600 W | 575 W | 1000 W | 600 W | 275 W | ppu_m890l=2.12×, mi355x=1.88×, b200_sxm=2.50×, rtx4090=1.12×, gb200=3.00×, rtx4090_48gb=1.12×, h800_sxm=1.75×, h20_96gb=1.25×, b300_sxm=3.50×, h200_sxm=1.75×, mi308x=1.62×, ppu_m530=1.12×, gb300=3.50×, rtx_pro_5000=0.62×, h100_sxm=1.75×, rtx_pro_6000=1.50×, rtx5090=1.44×, ppu_m890p=2.50×, ascend_950pr=1.50×, l20=0.69× |
| SM 架构版本 | 90 | 0 | 0 | 100 | 89 | 100 | 89 | 90 | 90 | 103 | 90 | 0 | 0 | 103 | 100 | 90 | 100 | 100 | 0 | 0 | 89 | — |
| 每节点 GPU 数 | 8 | 64 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 4 | 8 | 8 | 8 | 8 | 64 | 4 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 800 GB/s | 538 GB/s | 900 GB/s | 28 GB/s | 900 GB/s | 28 GB/s | 200 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 448 GB/s | 400 GB/s | 900 GB/s | 48 GB/s | 450 GB/s | 48 GB/s | 48 GB/s | 800 GB/s | 150 GB/s | 25 GB/s | ppu_m890l=1.78×, mi355x=1.19×, b200_sxm=2.00×, rtx4090=0.06×, gb200=2.00×, rtx4090_48gb=0.06×, h800_sxm=0.44×, h20_96gb=1.00×, b300_sxm=2.00×, h200_sxm=1.00×, mi308x=1.00×, ppu_m530=0.89×, gb300=2.00×, rtx_pro_5000=0.11×, h100_sxm=1.00×, rtx_pro_6000=0.11×, rtx5090=0.11×, ppu_m890p=1.78×, ascend_950pr=0.33×, l20=0.06× |
| 节点间单 GPU 带宽 | 50 GB/s | 800 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | ppu_m890l=16.00×, mi355x=1.00×, b200_sxm=2.00×, rtx4090=1.00×, gb200=18.00×, rtx4090_48gb=1.00×, h800_sxm=1.00×, h20_96gb=1.00×, b300_sxm=2.00×, h200_sxm=1.00×, mi308x=1.00×, ppu_m530=8.00×, gb300=18.00×, rtx_pro_5000=1.00×, h100_sxm=1.00×, rtx_pro_6000=1.00×, rtx5090=1.00×, ppu_m890p=16.00×, ascend_950pr=1.00×, l20=1.00× |
| 互联拓扑 | nvswitch | icn_switch | fullmesh | nvswitch | pcie | nvswitch | pcie | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | icn_switch | nvswitch | pcie | nvswitch | pcie | pcie | icn_switch | fullmesh | pcie | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | ppu_m890l=2.00×, mi355x=1.00×, b200_sxm=2.00×, rtx4090=0.50×, gb200=1.00×, rtx4090_48gb=0.50×, h800_sxm=1.00×, h20_96gb=1.00×, b300_sxm=2.00×, h200_sxm=1.00×, mi308x=1.00×, ppu_m530=2.00×, gb300=1.00×, rtx_pro_5000=1.00×, h100_sxm=1.00×, rtx_pro_6000=1.00×, rtx5090=1.00×, ppu_m890p=2.00×, ascend_950pr=1.00×, l20=0.50× |

## 端到端对比

| 指标 | h20 | ppu_m890l | mi355x | b200_sxm | rtx4090 | gb200 | rtx4090_48gb | h800_sxm | h20_96gb | b300_sxm | h200_sxm | mi308x | ppu_m530 | gb300 | rtx_pro_5000 | h100_sxm | rtx_pro_6000 | rtx5090 | ppu_m890p | ascend_950pr | l20 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **53** | **119** | **123** | **1** | **119** | **1** | **1** | **1** | **123** | **1** | **1** | **31** | **119** | **1** | **1** | **1** | **1** | **53** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 3392 | 952 | 984 | 8 | 7616 | 8 | 8 | 8 | 984 | 8 | 8 | 1984 | 7616 | 8 | 8 | 8 | 8 | 3392 | 4 | 8 | — |
| 单 decode step 延时(= TPOT) | 12.772 ms | 49.464 ms | 49.722 ms | 49.727 ms | 52.276 ms | 49.680 ms | 52.276 ms | 15.659 ms | 12.772 ms | 49.727 ms | 10.913 ms | 9.886 ms | 49.170 ms | 49.680 ms | 26.296 ms | 15.625 ms | 22.171 ms | 19.699 ms | 49.464 ms | 21.910 ms | 60.968 ms | ppu_m890l=3.87×, mi355x=3.89×, b200_sxm=3.89×, rtx4090=4.09×, gb200=3.89×, rtx4090_48gb=4.09×, h800_sxm=1.23×, h20_96gb=1.00×, b300_sxm=3.89×, h200_sxm=0.85×, mi308x=0.77×, ppu_m530=3.85×, gb300=3.89×, rtx_pro_5000=2.06×, h100_sxm=1.22×, rtx_pro_6000=1.74×, rtx5090=1.54×, ppu_m890p=3.87×, ascend_950pr=1.72×, l20=4.77×  (越低越好) |
| tokens/s/gpu | 78.297 | 1071.488 | 2393.310 | 2473.529 | 19.129 | 2395.313 | 19.129 | 63.860 | 78.297 | 2473.529 | 91.631 | 101.149 | 630.463 | 2395.313 | 38.028 | 63.999 | 45.104 | 50.763 | 1071.488 | 45.642 | 16.402 | ppu_m890l=13.68×, mi355x=30.57×, b200_sxm=31.59×, rtx4090=0.24×, gb200=30.59×, rtx4090_48gb=0.24×, h800_sxm=0.82×, h20_96gb=1.00×, b300_sxm=31.59×, h200_sxm=1.17×, mi308x=1.29×, ppu_m530=8.05×, gb300=30.59×, rtx_pro_5000=0.49×, h100_sxm=0.82×, rtx_pro_6000=0.58×, rtx5090=0.65×, ppu_m890p=13.68×, ascend_950pr=0.58×, l20=0.21×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.178 ms | 1.976 ms | 0.675 ms | 0.781 ms | 0.080 ms | 0.680 ms | 0.080 ms | 0.027 ms | 0.178 ms | 0.573 ms | 0.027 ms | 0.130 ms | 1.802 ms | 0.488 ms | 0.052 ms | 0.027 ms | 0.029 ms | 0.034 ms | 1.823 ms | 0.035 ms | 0.110 ms | ppu_m890l=11.09×, mi355x=3.79×, b200_sxm=4.38×, rtx4090=0.45×, gb200=3.81×, rtx4090_48gb=0.45×, h800_sxm=0.15×, h20_96gb=1.00×, b300_sxm=3.22×, h200_sxm=0.15×, mi308x=0.73×, ppu_m530=10.12×, gb300=2.74×, rtx_pro_5000=0.29×, h100_sxm=0.15×, rtx_pro_6000=0.16×, rtx5090=0.19×, ppu_m890p=10.24×, ascend_950pr=0.20×, l20=0.62×  (越低越好) |
| Σ sol_mem(SDK 口径) | 6.461 ms | 12.093 ms | 16.726 ms | 15.694 ms | 26.608 ms | 16.685 ms | 26.608 ms | 7.936 ms | 6.461 ms | 15.694 ms | 5.523 ms | 5.005 ms | 15.242 ms | 16.685 ms | 12.010 ms | 7.902 ms | 10.148 ms | 9.032 ms | 12.093 ms | 9.909 ms | 31.023 ms | ppu_m890l=1.87×, mi355x=2.59×, b200_sxm=2.43×, rtx4090=4.12×, gb200=2.58×, rtx4090_48gb=4.12×, h800_sxm=1.23×, h20_96gb=1.00×, b300_sxm=2.43×, h200_sxm=0.85×, mi308x=0.77×, ppu_m530=2.36×, gb300=2.58×, rtx_pro_5000=1.86×, h100_sxm=1.22×, rtx_pro_6000=1.57×, rtx5090=1.40×, ppu_m890p=1.87×, ascend_950pr=1.53×, l20=4.80×  (越低越好) |
| MFU | 2.76 % | 16.34 % | 4.04 % | 4.97 % | 0.30 % | 4.07 % | 0.30 % | 0.34 % | 2.76 % | 3.65 % | 0.48 % | 2.60 % | 11.83 % | 2.92 % | 0.43 % | 0.34 % | 0.28 % | 0.38 % | 15.08 % | 0.36 % | 0.36 % | ppu_m890l=5.93×, mi355x=1.46×, b200_sxm=1.80×, rtx4090=0.11×, gb200=1.48×, rtx4090_48gb=0.11×, h800_sxm=0.12×, h20_96gb=1.00×, b300_sxm=1.32×, h200_sxm=0.18×, mi308x=0.94×, ppu_m530=4.29×, gb300=1.06×, rtx_pro_5000=0.16×, h100_sxm=0.12×, rtx_pro_6000=0.10×, rtx5090=0.14×, ppu_m890p=5.47×, ascend_950pr=0.13×, l20=0.13×  (越高越好) |
| MBU | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | ppu_m890l=1.00×, mi355x=1.00×, b200_sxm=1.00×, rtx4090=1.00×, gb200=1.00×, rtx4090_48gb=1.00×, h800_sxm=1.00×, h20_96gb=1.00×, b300_sxm=1.00×, h200_sxm=1.00×, mi308x=1.00×, ppu_m530=1.00×, gb300=1.00×, rtx_pro_5000=1.00×, h100_sxm=1.00×, rtx_pro_6000=1.00×, rtx5090=1.00×, ppu_m890p=1.00×, ascend_950pr=1.00×, l20=1.00×  (越高越好) |
| 显存合计 / 容量 | 214.4 / 141 GiB (❌ OOM) | 47.4 / 96 GiB (✅) | 146.7 / 288 GiB (✅) | 147.4 / 180 GiB (✅) | 214.4 / 24 GiB (❌ OOM) | 58.1 / 185 GiB (✅) | 214.4 / 48 GiB (❌ OOM) | 214.4 / 80 GiB (❌ OOM) | 214.4 / 96 GiB (❌ OOM) | 147.4 / 288 GiB (✅) | 214.4 / 141 GiB (❌ OOM) | 214.4 / 192 GiB (❌ OOM) | 43.8 / 64 GiB (✅) | 58.1 / 278 GiB (✅) | 127.7 / 72 GiB (❌ OOM) | 214.4 / 80 GiB (❌ OOM) | 127.7 / 96 GiB (❌ OOM) | 127.7 / 32 GiB (❌ OOM) | 47.4 / 144 GiB (✅) | 229.0 / 128 GiB (❌ OOM) | 214.4 / 48 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | h20 | ppu_m890l | mi355x | b200_sxm | rtx4090 | gb200 | rtx4090_48gb | h800_sxm | h20_96gb | b300_sxm | h200_sxm | mi308x | ppu_m530 | gb300 | rtx_pro_5000 | h100_sxm | rtx_pro_6000 | rtx5090 | ppu_m890p | ascend_950pr | l20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | — | max_bs=53  TPOT=49.46ms  tok/s/gpu=1071.5 | max_bs=119  TPOT=49.72ms  tok/s/gpu=2393.3 | max_bs=123  TPOT=49.73ms  tok/s/gpu=2473.5 | — | max_bs=119  TPOT=49.68ms  tok/s/gpu=2395.3 | — | — | — | max_bs=123  TPOT=49.73ms  tok/s/gpu=2473.5 | — | — | max_bs=31  TPOT=49.17ms  tok/s/gpu=630.5 | max_bs=119  TPOT=49.68ms  tok/s/gpu=2395.3 | — | — | — | — | max_bs=53  TPOT=49.46ms  tok/s/gpu=1071.5 | — | — |

## 大类耗时对比

| 算子大类 | h20 | ppu_m890l | mi355x | b200_sxm | rtx4090 | gb200 | rtx4090_48gb | h800_sxm | h20_96gb | b300_sxm | h200_sxm | mi308x | ppu_m530 | gb300 | rtx_pro_5000 | h100_sxm | rtx_pro_6000 | rtx5090 | ppu_m890p | ascend_950pr | l20 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 5.899 ms | 4.076 ms | 13.672 ms | 13.675 ms | 23.995 ms | 1.772 ms | 23.995 ms | 7.220 ms | 5.899 ms | 13.675 ms | 5.039 ms | 4.564 ms | 5.729 ms | 1.772 ms | 10.123 ms | 7.220 ms | 8.519 ms | 7.558 ms | 4.076 ms | 8.503 ms | 27.994 ms | -1.824 ms | 0.69× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 ms | 7.300 ms | 2.711 ms | 1.673 ms | 0.437 ms | 14.569 ms | 0.437 ms | 0.061 ms | 0.027 ms | 1.673 ms | 0.027 ms | 0.027 ms | 8.539 ms | 14.569 ms | 0.255 ms | 0.027 ms | 0.255 ms | 0.255 ms | 7.300 ms | 0.035 ms | 0.490 ms | +7.273 ms | 268.31× |
| GEMM | 0.534 ms | 0.662 ms | 0.291 ms | 0.292 ms | 2.173 ms | 0.291 ms | 2.173 ms | 0.654 ms | 0.534 ms | 0.292 ms | 0.456 ms | 0.413 ms | 0.928 ms | 0.291 ms | 1.630 ms | 0.654 ms | 1.372 ms | 1.217 ms | 0.662 ms | 1.369 ms | 2.535 ms | +0.128 ms | 1.24× |
| Elementwise / Norm | 0.001 ms | 0.055 ms | 0.052 ms | 0.054 ms | 0.003 ms | 0.052 ms | 0.003 ms | 0.001 ms | 0.001 ms | 0.054 ms | 0.001 ms | 0.001 ms | 0.045 ms | 0.052 ms | 0.003 ms | 0.001 ms | 0.002 ms | 0.002 ms | 0.055 ms | 0.002 ms | 0.004 ms | +0.054 ms | 63.91× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **78.3**,`ppu_m890l` = **1071.5**,后者高 **13.68×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `ppu_m890l` ms(占比) |
|---|---|---|
| MoE 计算 | 5.899  (91.3%) | 4.076  (33.7%) |
| GEMM | 0.534  (8.3%) | 0.662  (5.5%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **5.90 ms**,占 91%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`ppu_m890l` = 3.400e+12(差 **0.83×**)。  若 `h20` 拥有 `ppu_m890l` 的 mem_bw,这段延时会降到 ≈ 7.11 ms(省 -1.21 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **0.53 ms**,占 8%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`ppu_m890l` = 3.400e+12(差 **0.83×**)。  若 `h20` 拥有 `ppu_m890l` 的 mem_bw,这段延时会降到 ≈ 0.64 ms(省 -0.11 ms),TPOT 放松后 max batch 才能拉大。

> ⚠️ **`h20` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **12.772 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 6.461 ms |
| TPOT(decode 平均每 token) | 12.772 ms |
| tokens/s/gpu | 78.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.178 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.461 ms |
| MFU(Σ sol_math / 每步实测) | 2.76% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.39** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.899 | 91.3% | 7 |
| GEMM | 0.534 | 8.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.4% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **6.461** | 100.0% | 77 |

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
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**53**
- **全局 batch**(DP=1 × per-DP):**53**

### 在 max_bs=53 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.464 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.22 |
| **tokens/s/gpu(单卡吞吐)** | **1071.5** |
| tokens/s(整集群 / 单 decode worker) | 68575.2 |
| seq/s(请求速率) | 344.599 |
| seq/s/gpu | 5.3840 |

### 在 max_bs=53 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 8.12 |
| 激活 activations | 0.48 |
| NCCL / 其他       | 4.20 |
| **合计**          | **47.36** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=53 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=53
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
| 单 decode step 延时(= TPOT) | **49.464 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.093 ms |
| TPOT(decode 平均每 token) | 49.464 ms |
| tokens/s/gpu | 1071.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.976 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.093 ms |
| MFU(Σ sol_math / 每步实测) | 16.34% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 8.12 |
| 激活 activations  | 0.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.36** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.300 | 60.4% | 16 |
| MoE 计算 | 4.076 | 33.7% | 8 |
| GEMM | 0.662 | 5.5% | 32 |
| Elementwise / Norm | 0.055 | 0.5% | 32 |
| **合计** | **12.093** | 100.0% | 88 |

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
| `tc_flops_float16` | `383,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**119**
- **全局 batch**(DP=1 × per-DP):**119**

### 在 max_bs=119 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.722 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.11 |
| **tokens/s/gpu(单卡吞吐)** | **2393.3** |
| tokens/s(整集群 / 单 decode worker) | 19146.5 |
| seq/s(请求速率) | 96.213 |
| seq/s/gpu | 12.0270 |

### 在 max_bs=119 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 18.24 |
| 激活 activations | 1.07 |
| NCCL / 其他       | 4.20 |
| **合计**          | **146.73** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=119 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=119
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
| 单 decode step 延时(= TPOT) | **49.722 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.726 ms |
| TPOT(decode 平均每 token) | 49.722 ms |
| tokens/s/gpu | 2393.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.675 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16.726 ms |
| MFU(Σ sol_math / 每步实测) | 4.04% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 18.24 |
| 激活 activations  | 1.07 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.73** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 13.672 | 81.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.711 | 16.2% | 16 |
| GEMM | 0.291 | 1.7% | 32 |
| Elementwise / Norm | 0.052 | 0.3% | 32 |
| **合计** | **16.726** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**123**
- **全局 batch**(DP=1 × per-DP):**123**

### 在 max_bs=123 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.727 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.11 |
| **tokens/s/gpu(单卡吞吐)** | **2473.5** |
| tokens/s(整集群 / 单 decode worker) | 19788.2 |
| seq/s(请求速率) | 99.438 |
| seq/s/gpu | 12.4300 |

### 在 max_bs=123 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 18.85 |
| 激活 activations | 1.11 |
| NCCL / 其他       | 4.20 |
| **合计**          | **147.38** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=123 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=123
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
| 单 decode step 延时(= TPOT) | **49.727 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.694 ms |
| TPOT(decode 平均每 token) | 49.727 ms |
| tokens/s/gpu | 2473.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.781 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.694 ms |
| MFU(Σ sol_math / 每步实测) | 4.97% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 18.85 |
| 激活 activations  | 1.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **147.38** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 13.675 | 87.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.673 | 10.7% | 16 |
| GEMM | 0.292 | 1.9% | 32 |
| Elementwise / Norm | 0.054 | 0.3% | 32 |
| **合计** | **15.694** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **52.276 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.608 ms |
| TPOT(decode 平均每 token) | 52.276 ms |
| tokens/s/gpu | 19.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.080 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.608 ms |
| MFU(Σ sol_math / 每步实测) | 0.30% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.39** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 23.995 | 90.2% | 7 |
| GEMM | 2.173 | 8.2% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.437 | 1.6% | 14 |
| Elementwise / Norm | 0.003 | 0.0% | 28 |
| **合计** | **26.608** | 100.0% | 77 |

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
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**119**
- **全局 batch**(DP=1 × per-DP):**119**

### 在 max_bs=119 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.680 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.13 |
| **tokens/s/gpu(单卡吞吐)** | **2395.3** |
| tokens/s(整集群 / 单 decode worker) | 153300.0 |
| seq/s(请求速率) | 770.352 |
| seq/s/gpu | 12.0370 |

### 在 max_bs=119 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 18.24 |
| 激活 activations | 1.07 |
| NCCL / 其他       | 4.20 |
| **合计**          | **58.07** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=119 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=119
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
| 单 decode step 延时(= TPOT) | **49.680 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.685 ms |
| TPOT(decode 平均每 token) | 49.680 ms |
| tokens/s/gpu | 2395.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.680 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16.685 ms |
| MFU(Σ sol_math / 每步实测) | 4.07% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 18.24 |
| 激活 activations  | 1.07 |
| NCCL / 其他        | 4.20 |
| **合计**           | **58.07** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14.569 | 87.3% | 16 |
| MoE 计算 | 1.772 | 10.6% | 8 |
| GEMM | 0.291 | 1.7% | 32 |
| Elementwise / Norm | 0.052 | 0.3% | 32 |
| **合计** | **16.685** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **52.276 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.608 ms |
| TPOT(decode 平均每 token) | 52.276 ms |
| tokens/s/gpu | 19.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.080 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.608 ms |
| MFU(Σ sol_math / 每步实测) | 0.30% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.39** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 23.995 | 90.2% | 7 |
| GEMM | 2.173 | 8.2% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.437 | 1.6% | 14 |
| Elementwise / Norm | 0.003 | 0.0% | 28 |
| **合计** | **26.608** | 100.0% | 77 |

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
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **15.659 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 7.936 ms |
| TPOT(decode 平均每 token) | 15.659 ms |
| tokens/s/gpu | 63.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.027 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.936 ms |
| MFU(Σ sol_math / 每步实测) | 0.34% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.39** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.220 | 91.0% | 7 |
| GEMM | 0.654 | 8.2% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.061 | 0.8% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **7.936** | 100.0% | 77 |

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
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `200,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **12.772 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 6.461 ms |
| TPOT(decode 平均每 token) | 12.772 ms |
| tokens/s/gpu | 78.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.178 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.461 ms |
| MFU(Σ sol_math / 每步实测) | 2.76% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.39** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.899 | 91.3% | 7 |
| GEMM | 0.534 | 8.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.4% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **6.461** | 100.0% | 77 |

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
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**123**
- **全局 batch**(DP=1 × per-DP):**123**

### 在 max_bs=123 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.727 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.11 |
| **tokens/s/gpu(单卡吞吐)** | **2473.5** |
| tokens/s(整集群 / 单 decode worker) | 19788.2 |
| seq/s(请求速率) | 99.438 |
| seq/s/gpu | 12.4300 |

### 在 max_bs=123 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 18.85 |
| 激活 activations | 1.11 |
| NCCL / 其他       | 4.20 |
| **合计**          | **147.38** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=123 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=123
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
| 单 decode step 延时(= TPOT) | **49.727 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.694 ms |
| TPOT(decode 平均每 token) | 49.727 ms |
| tokens/s/gpu | 2473.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.573 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.694 ms |
| MFU(Σ sol_math / 每步实测) | 3.65% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 18.85 |
| 激活 activations  | 1.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **147.38** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 13.675 | 87.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.673 | 10.7% | 16 |
| GEMM | 0.292 | 1.9% | 32 |
| Elementwise / Norm | 0.054 | 0.3% | 32 |
| **合计** | **15.694** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **10.913 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.523 ms |
| TPOT(decode 平均每 token) | 10.913 ms |
| tokens/s/gpu | 91.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.027 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 5.523 ms |
| MFU(Σ sol_math / 每步实测) | 0.48% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.39** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.039 | 91.2% | 7 |
| GEMM | 0.456 | 8.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.5% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **5.523** | 100.0% | 77 |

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
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **9.886 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.005 ms |
| TPOT(decode 平均每 token) | 9.886 ms |
| tokens/s/gpu | 101.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.130 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 5.005 ms |
| MFU(Σ sol_math / 每步实测) | 2.60% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.39** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 4.564 | 91.2% | 7 |
| GEMM | 0.413 | 8.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.5% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **5.005** | 100.0% | 77 |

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
| `tc_flops_float16` | `203,000,000,000,000` |
| `p2p_bw_Bps` | `448000.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |
| `tc_flops_fp8` | `406,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**31**
- **全局 batch**(DP=1 × per-DP):**31**

### 在 max_bs=31 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.170 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.34 |
| **tokens/s/gpu(单卡吞吐)** | **630.5** |
| tokens/s(整集群 / 单 decode worker) | 40349.6 |
| seq/s(请求速率) | 202.762 |
| seq/s/gpu | 3.1680 |

### 在 max_bs=31 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 4.75 |
| 激活 activations | 0.28 |
| NCCL / 其他       | 4.20 |
| **合计**          | **43.79** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=31 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **49.170 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.242 ms |
| TPOT(decode 平均每 token) | 49.170 ms |
| tokens/s/gpu | 630.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.802 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.242 ms |
| MFU(Σ sol_math / 每步实测) | 11.83% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 4.75 |
| 激活 activations  | 0.28 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.79** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.539 | 56.0% | 16 |
| MoE 计算 | 5.729 | 37.6% | 8 |
| GEMM | 0.928 | 6.1% | 32 |
| Elementwise / Norm | 0.045 | 0.3% | 32 |
| **合计** | **15.242** | 100.0% | 88 |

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
| `tc_flops_float16` | `246,000,000,000,000` |
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**119**
- **全局 batch**(DP=1 × per-DP):**119**

### 在 max_bs=119 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.680 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.13 |
| **tokens/s/gpu(单卡吞吐)** | **2395.3** |
| tokens/s(整集群 / 单 decode worker) | 153300.0 |
| seq/s(请求速率) | 770.352 |
| seq/s/gpu | 12.0370 |

### 在 max_bs=119 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 18.24 |
| 激活 activations | 1.07 |
| NCCL / 其他       | 4.20 |
| **合计**          | **58.07** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=119 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=119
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
| 单 decode step 延时(= TPOT) | **49.680 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.685 ms |
| TPOT(decode 平均每 token) | 49.680 ms |
| tokens/s/gpu | 2395.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.488 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16.685 ms |
| MFU(Σ sol_math / 每步实测) | 2.92% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 18.24 |
| 激活 activations  | 1.07 |
| NCCL / 其他        | 4.20 |
| **合计**           | **58.07** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14.569 | 87.3% | 16 |
| MoE 计算 | 1.772 | 10.6% | 8 |
| GEMM | 0.291 | 1.7% | 32 |
| Elementwise / Norm | 0.052 | 0.3% | 32 |
| **合计** | **16.685** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **26.296 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.010 ms |
| TPOT(decode 平均每 token) | 26.296 ms |
| tokens/s/gpu | 38.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.052 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.010 ms |
| MFU(Σ sol_math / 每步实测) | 0.43% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **127.68** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 10.123 | 84.3% | 7 |
| GEMM | 1.630 | 13.6% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.255 | 2.1% | 14 |
| Elementwise / Norm | 0.003 | 0.0% | 28 |
| **合计** | **12.010** | 100.0% | 77 |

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
| `tc_flops_float16` | `274,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **15.625 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 7.902 ms |
| TPOT(decode 平均每 token) | 15.625 ms |
| tokens/s/gpu | 64.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.027 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.902 ms |
| MFU(Σ sol_math / 每步实测) | 0.34% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.39** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.220 | 91.4% | 7 |
| GEMM | 0.654 | 8.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.3% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **7.902** | 100.0% | 77 |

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
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **22.171 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 10.148 ms |
| TPOT(decode 平均每 token) | 22.171 ms |
| tokens/s/gpu | 45.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.029 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.148 ms |
| MFU(Σ sol_math / 每步实测) | 0.28% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **127.68** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.519 | 83.9% | 7 |
| GEMM | 1.372 | 13.5% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.255 | 2.5% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **10.148** | 100.0% | 77 |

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
| `tc_flops_float16` | `468,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **19.699 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.032 ms |
| TPOT(decode 平均每 token) | 19.699 ms |
| tokens/s/gpu | 50.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.034 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.032 ms |
| MFU(Σ sol_math / 每步实测) | 0.38% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **127.68** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.558 | 83.7% | 7 |
| GEMM | 1.217 | 13.5% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.255 | 2.8% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **9.032** | 100.0% | 77 |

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
| `tc_flops_float16` | `419,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**53**
- **全局 batch**(DP=1 × per-DP):**53**

### 在 max_bs=53 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.464 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.22 |
| **tokens/s/gpu(单卡吞吐)** | **1071.5** |
| tokens/s(整集群 / 单 decode worker) | 68575.2 |
| seq/s(请求速率) | 344.599 |
| seq/s/gpu | 5.3840 |

### 在 max_bs=53 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 8.12 |
| 激活 activations | 0.48 |
| NCCL / 其他       | 4.20 |
| **合计**          | **47.36** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=53 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=53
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
| 单 decode step 延时(= TPOT) | **49.464 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.093 ms |
| TPOT(decode 平均每 token) | 49.464 ms |
| tokens/s/gpu | 1071.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.823 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.093 ms |
| MFU(Σ sol_math / 每步实测) | 15.08% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 8.12 |
| 激活 activations  | 0.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.36** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.300 | 60.4% | 16 |
| MoE 计算 | 4.076 | 33.7% | 8 |
| GEMM | 0.662 | 5.5% | 32 |
| Elementwise / Norm | 0.055 | 0.5% | 32 |
| **合计** | **12.093** | 100.0% | 88 |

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
| `tc_flops_float16` | `415,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **21.910 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.909 ms |
| TPOT(decode 平均每 token) | 21.910 ms |
| tokens/s/gpu | 45.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.035 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.909 ms |
| MFU(Σ sol_math / 每步实测) | 0.36% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 224.55 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **229.00** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.503 | 85.8% | 7 |
| GEMM | 1.369 | 13.8% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.035 | 0.4% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **9.909** | 100.0% | 77 |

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
| `tc_flops_float16` | `425,000,000,000,000` |
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **60.968 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 31.023 ms |
| TPOT(decode 平均每 token) | 60.968 ms |
| tokens/s/gpu | 16.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.110 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.023 ms |
| MFU(Σ sol_math / 每步实测) | 0.36% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.39** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 27.994 | 90.2% | 7 |
| GEMM | 2.535 | 8.2% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.490 | 1.6% | 14 |
| Elementwise / Norm | 0.004 | 0.0% | 28 |
| **合计** | **31.023** | 100.0% | 77 |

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
| `tc_flops_float16` | `239,000,000,000,000` |
| `p2p_bw_Bps` | `25,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_fp8` | `478,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20_96gb | h20 | gb300 | b200_sxm | b300_sxm | rtx4090 | h100_sxm | gb200 | mi308x | h800_sxm | ascend_950pr | ppu_m530 | mi355x | rtx_pro_5000 | ppu_m890l | rtx_pro_6000 | h200_sxm | l20 | rtx5090 | rtx4090_48gb | ppu_m890p | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 141 GiB | 278 GiB | 180 GiB | 288 GiB | 24 GiB | 80 GiB | 185 GiB | 192 GiB | 80 GiB | 128 GiB | 64 GiB | 288 GiB | 72 GiB | 96 GiB | 96 GiB | 141 GiB | 48 GiB | 32 GiB | 48 GiB | 144 GiB | h20=1.47×, gb300=2.89×, b200_sxm=1.88×, b300_sxm=3.00×, rtx4090=0.25×, h100_sxm=0.83×, gb200=1.93×, mi308x=2.00×, h800_sxm=0.83×, ascend_950pr=1.33×, ppu_m530=0.67×, mi355x=3.00×, rtx_pro_5000=0.75×, ppu_m890l=1.00×, rtx_pro_6000=1.00×, h200_sxm=1.47×, l20=0.50×, rtx5090=0.33×, rtx4090_48gb=0.50×, ppu_m890p=1.50× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 1.0 TB/s | 3.4 TB/s | 8.0 TB/s | 5.3 TB/s | 3.4 TB/s | 1.6 TB/s | 2.4 TB/s | 8.0 TB/s | 1.3 TB/s | 3.4 TB/s | 1.6 TB/s | 4.8 TB/s | 0.9 TB/s | 1.8 TB/s | 1.0 TB/s | 3.4 TB/s | h20=1.00×, gb300=1.95×, b200_sxm=1.95×, b300_sxm=1.95×, rtx4090=0.25×, h100_sxm=0.82×, gb200=1.95×, mi308x=1.29×, h800_sxm=0.82×, ascend_950pr=0.39×, ppu_m530=0.59×, mi355x=1.95×, rtx_pro_5000=0.33×, ppu_m890l=0.83×, rtx_pro_6000=0.39×, h200_sxm=1.17×, l20=0.21×, rtx5090=0.44×, rtx4090_48gb=0.25×, ppu_m890p=0.83× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 330 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 203 TFLOPS | 989 TFLOPS | 425 TFLOPS | 246 TFLOPS | 2517 TFLOPS | 274 TFLOPS | 383 TFLOPS | 468 TFLOPS | 989 TFLOPS | 239 TFLOPS | 419 TFLOPS | 330 TFLOPS | 415 TFLOPS | h20=1.00×, gb300=16.89×, b200_sxm=15.20×, b300_sxm=15.20×, rtx4090=2.23×, h100_sxm=6.68×, gb200=16.89×, mi308x=1.37×, h800_sxm=6.68×, ascend_950pr=2.87×, ppu_m530=1.66×, mi355x=17.00×, rtx_pro_5000=1.85×, ppu_m890l=2.59×, rtx_pro_6000=3.16×, h200_sxm=6.68×, l20=1.61×, rtx5090=2.83×, rtx4090_48gb=2.23×, ppu_m890p=2.80× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 406 TFLOPS | 1979 TFLOPS | 800 TFLOPS | 491 TFLOPS | 5033 TFLOPS | 549 TFLOPS | 766 TFLOPS | 1000 TFLOPS | 1978 TFLOPS | 478 TFLOPS | 838 TFLOPS | 661 TFLOPS | 830 TFLOPS | h20=1.00×, gb300=16.89×, b200_sxm=15.20×, b300_sxm=15.20×, rtx4090=2.23×, h100_sxm=6.68×, gb200=16.89×, mi308x=1.37×, h800_sxm=6.69×, ascend_950pr=2.70×, ppu_m530=1.66×, mi355x=17.00×, rtx_pro_5000=1.85×, ppu_m890l=2.59×, rtx_pro_6000=3.38×, h200_sxm=6.68×, l20=1.61×, rtx5090=2.83×, rtx4090_48gb=2.23×, ppu_m890p=2.80× |
| FP4 TFLOPS | — | — | 15000 TFLOPS | 9000 TFLOPS | 13125 TFLOPS | — | — | 10000 TFLOPS | — | — | 1600 TFLOPS | 982 TFLOPS | 10066 TFLOPS | 1098 TFLOPS | 1532 TFLOPS | 2000 TFLOPS | — | — | 1678 TFLOPS | — | 1660 TFLOPS | h20=—, gb300=—, b200_sxm=—, b300_sxm=—, rtx4090=—, h100_sxm=—, gb200=—, mi308x=—, h800_sxm=—, ascend_950pr=—, ppu_m530=—, mi355x=—, rtx_pro_5000=—, ppu_m890l=—, rtx_pro_6000=—, h200_sxm=—, l20=—, rtx5090=—, rtx4090_48gb=—, ppu_m890p=— |
| TDP | 500 W | 400 W | 1400 W | 1000 W | 1400 W | 450 W | 700 W | 1200 W | 650 W | 700 W | 600 W | 450 W | 750 W | 250 W | 850 W | 600 W | 700 W | 275 W | 575 W | 450 W | 1000 W | h20=0.80×, gb300=2.80×, b200_sxm=2.00×, b300_sxm=2.80×, rtx4090=0.90×, h100_sxm=1.40×, gb200=2.40×, mi308x=1.30×, h800_sxm=1.40×, ascend_950pr=1.20×, ppu_m530=0.90×, mi355x=1.50×, rtx_pro_5000=0.50×, ppu_m890l=1.70×, rtx_pro_6000=1.20×, h200_sxm=1.40×, l20=0.55×, rtx5090=1.15×, rtx4090_48gb=0.90×, ppu_m890p=2.00× |
| SM 架构版本 | 90 | 90 | 103 | 100 | 103 | 89 | 90 | 100 | 0 | 90 | 0 | 0 | 0 | 100 | 0 | 100 | 90 | 89 | 100 | 89 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 4 | 64 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 28 GB/s | 450 GB/s | 900 GB/s | 448 GB/s | 200 GB/s | 150 GB/s | 400 GB/s | 538 GB/s | 48 GB/s | 800 GB/s | 48 GB/s | 450 GB/s | 25 GB/s | 48 GB/s | 28 GB/s | 800 GB/s | h20=1.00×, gb300=2.00×, b200_sxm=2.00×, b300_sxm=2.00×, rtx4090=0.06×, h100_sxm=1.00×, gb200=2.00×, mi308x=1.00×, h800_sxm=0.44×, ascend_950pr=0.33×, ppu_m530=0.89×, mi355x=1.19×, rtx_pro_5000=0.11×, ppu_m890l=1.78×, rtx_pro_6000=0.11×, h200_sxm=1.00×, l20=0.06×, rtx5090=0.11×, rtx4090_48gb=0.06×, ppu_m890p=1.78× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 900 GB/s | 100 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | h20=1.00×, gb300=18.00×, b200_sxm=2.00×, b300_sxm=2.00×, rtx4090=1.00×, h100_sxm=1.00×, gb200=18.00×, mi308x=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, ppu_m530=8.00×, mi355x=1.00×, rtx_pro_5000=1.00×, ppu_m890l=16.00×, rtx_pro_6000=1.00×, h200_sxm=1.00×, l20=1.00×, rtx5090=1.00×, rtx4090_48gb=1.00×, ppu_m890p=16.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | nvswitch | nvswitch | fullmesh | nvswitch | fullmesh | icn_switch | fullmesh | pcie | icn_switch | pcie | nvswitch | pcie | pcie | pcie | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | h20=1.00×, gb300=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, rtx4090=0.50×, h100_sxm=1.00×, gb200=1.00×, mi308x=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, ppu_m530=2.00×, mi355x=1.00×, rtx_pro_5000=1.00×, ppu_m890l=2.00×, rtx_pro_6000=1.00×, h200_sxm=1.00×, l20=0.50×, rtx5090=1.00×, rtx4090_48gb=0.50×, ppu_m890p=2.00× |

## 端到端对比

| 指标 | h20_96gb | h20 | gb300 | b200_sxm | b300_sxm | rtx4090 | h100_sxm | gb200 | mi308x | h800_sxm | ascend_950pr | ppu_m530 | mi355x | rtx_pro_5000 | ppu_m890l | rtx_pro_6000 | h200_sxm | l20 | rtx5090 | rtx4090_48gb | ppu_m890p | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **102** | **100** | **100** | **1** | **1** | **102** | **1** | **1** | **1** | **26** | **97** | **1** | **44** | **1** | **1** | **1** | **1** | **1** | **44** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 8 | 6528 | 800 | 800 | 8 | 8 | 6528 | 8 | 8 | 4 | 1664 | 776 | 8 | 2816 | 8 | 8 | 8 | 8 | 8 | 2816 | — |
| 单 decode step 延时(= TPOT) | 12.900 ms | 12.900 ms | 49.843 ms | 49.963 ms | 49.963 ms | 52.795 ms | 15.781 ms | 49.843 ms | 9.985 ms | 15.815 ms | 22.237 ms | 49.120 ms | 49.835 ms | 26.686 ms | 49.480 ms | 22.498 ms | 11.022 ms | 61.574 ms | 19.990 ms | 52.795 ms | 49.480 ms | h20=1.00×, gb300=3.86×, b200_sxm=3.87×, b300_sxm=3.87×, rtx4090=4.09×, h100_sxm=1.22×, gb200=3.86×, mi308x=0.77×, h800_sxm=1.23×, ascend_950pr=1.72×, ppu_m530=3.81×, mi355x=3.86×, rtx_pro_5000=2.07×, ppu_m890l=3.84×, rtx_pro_6000=1.74×, h200_sxm=0.85×, l20=4.77×, rtx5090=1.55×, rtx4090_48gb=4.09×, ppu_m890p=3.84×  (越低越好) |
| tokens/s/gpu | 77.522 | 77.522 | 2046.444 | 2001.463 | 2001.463 | 18.941 | 63.366 | 2046.444 | 100.148 | 63.229 | 44.971 | 529.313 | 1946.427 | 37.473 | 889.248 | 44.447 | 90.725 | 16.241 | 50.025 | 18.941 | 889.248 | h20=1.00×, gb300=26.40×, b200_sxm=25.82×, b300_sxm=25.82×, rtx4090=0.24×, h100_sxm=0.82×, gb200=26.40×, mi308x=1.29×, h800_sxm=0.82×, ascend_950pr=0.58×, ppu_m530=6.83×, mi355x=25.11×, rtx_pro_5000=0.48×, ppu_m890l=11.47×, rtx_pro_6000=0.57×, h200_sxm=1.17×, l20=0.21×, rtx5090=0.65×, rtx4090_48gb=0.24×, ppu_m890p=11.47×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.178 ms | 0.178 ms | 0.418 ms | 0.635 ms | 0.466 ms | 0.080 ms | 0.027 ms | 0.583 ms | 0.130 ms | 0.027 ms | 0.035 ms | 1.512 ms | 0.550 ms | 0.052 ms | 1.640 ms | 0.029 ms | 0.027 ms | 0.110 ms | 0.034 ms | 0.080 ms | 1.514 ms | h20=1.00×, gb300=2.35×, b200_sxm=3.56×, b300_sxm=2.61×, rtx4090=0.45×, h100_sxm=0.15×, gb200=3.27×, mi308x=0.73×, h800_sxm=0.15×, ascend_950pr=0.20×, ppu_m530=8.49×, mi355x=3.09×, rtx_pro_5000=0.29×, ppu_m890l=9.21×, rtx_pro_6000=0.16×, h200_sxm=0.15×, l20=0.62×, rtx5090=0.19×, rtx4090_48gb=0.45×, ppu_m890p=8.50×  (越低越好) |
| Σ sol_mem(SDK 口径) | 6.461 ms | 6.461 ms | 14.583 ms | 15.354 ms | 15.354 ms | 26.608 ms | 7.902 ms | 14.583 ms | 5.005 ms | 7.936 ms | 9.909 ms | 13.845 ms | 16.199 ms | 12.010 ms | 10.828 ms | 10.148 ms | 5.523 ms | 31.023 ms | 9.032 ms | 26.608 ms | 10.828 ms | h20=1.00×, gb300=2.26×, b200_sxm=2.38×, b300_sxm=2.38×, rtx4090=4.12×, h100_sxm=1.22×, gb200=2.26×, mi308x=0.77×, h800_sxm=1.23×, ascend_950pr=1.53×, ppu_m530=2.14×, mi355x=2.51×, rtx_pro_5000=1.86×, ppu_m890l=1.68×, rtx_pro_6000=1.57×, h200_sxm=0.85×, l20=4.80×, rtx5090=1.40×, rtx4090_48gb=4.12×, ppu_m890p=1.68×  (越低越好) |
| MFU | 2.76 % | 2.76 % | 2.87 % | 4.13 % | 3.03 % | 0.30 % | 0.34 % | 3.99 % | 2.60 % | 0.34 % | 0.36 % | 10.92 % | 3.40 % | 0.43 % | 15.15 % | 0.28 % | 0.48 % | 0.36 % | 0.38 % | 0.30 % | 13.98 % | h20=1.00×, gb300=1.04×, b200_sxm=1.50×, b300_sxm=1.10×, rtx4090=0.11×, h100_sxm=0.12×, gb200=1.45×, mi308x=0.94×, h800_sxm=0.12×, ascend_950pr=0.13×, ppu_m530=3.96×, mi355x=1.23×, rtx_pro_5000=0.16×, ppu_m890l=5.49×, rtx_pro_6000=0.10×, h200_sxm=0.18×, l20=0.13×, rtx5090=0.14×, rtx4090_48gb=0.11×, ppu_m890p=5.07×  (越高越好) |
| MBU | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | h20=1.00×, gb300=1.00×, b200_sxm=1.00×, b300_sxm=1.00×, rtx4090=1.00×, h100_sxm=1.00×, gb200=1.00×, mi308x=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, ppu_m530=1.00×, mi355x=1.00×, rtx_pro_5000=1.00×, ppu_m890l=1.00×, rtx_pro_6000=1.00×, h200_sxm=1.00×, l20=1.00×, rtx5090=1.00×, rtx4090_48gb=1.00×, ppu_m890p=1.00×  (越高越好) |
| 显存合计 / 容量 | 214.5 / 96 GiB (❌ OOM) | 214.5 / 141 GiB (❌ OOM) | 68.8 / 278 GiB (✅) | 156.9 / 180 GiB (✅) | 156.9 / 288 GiB (✅) | 214.5 / 24 GiB (❌ OOM) | 214.5 / 80 GiB (❌ OOM) | 68.8 / 185 GiB (✅) | 214.5 / 192 GiB (❌ OOM) | 214.5 / 80 GiB (❌ OOM) | 229.1 / 128 GiB (❌ OOM) | 46.4 / 64 GiB (✅) | 156.0 / 288 GiB (✅) | 127.8 / 72 GiB (❌ OOM) | 51.7 / 96 GiB (✅) | 127.8 / 96 GiB (❌ OOM) | 214.5 / 141 GiB (❌ OOM) | 214.5 / 48 GiB (❌ OOM) | 127.8 / 32 GiB (❌ OOM) | 214.5 / 48 GiB (❌ OOM) | 51.7 / 144 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20_96gb | h20 | gb300 | b200_sxm | b300_sxm | rtx4090 | h100_sxm | gb200 | mi308x | h800_sxm | ascend_950pr | ppu_m530 | mi355x | rtx_pro_5000 | ppu_m890l | rtx_pro_6000 | h200_sxm | l20 | rtx5090 | rtx4090_48gb | ppu_m890p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | — | — | max_bs=102  TPOT=49.84ms  tok/s/gpu=2046.4 | max_bs=100  TPOT=49.96ms  tok/s/gpu=2001.5 | max_bs=100  TPOT=49.96ms  tok/s/gpu=2001.5 | — | — | max_bs=102  TPOT=49.84ms  tok/s/gpu=2046.4 | — | — | — | max_bs=26  TPOT=49.12ms  tok/s/gpu=529.3 | max_bs=97  TPOT=49.84ms  tok/s/gpu=1946.4 | — | max_bs=44  TPOT=49.48ms  tok/s/gpu=889.2 | — | — | — | — | — | max_bs=44  TPOT=49.48ms  tok/s/gpu=889.2 |

## 大类耗时对比

| 算子大类 | h20_96gb | h20 | gb300 | b200_sxm | b300_sxm | rtx4090 | h100_sxm | gb200 | mi308x | h800_sxm | ascend_950pr | ppu_m530 | mi355x | rtx_pro_5000 | ppu_m890l | rtx_pro_6000 | h200_sxm | l20 | rtx5090 | rtx4090_48gb | ppu_m890p | 差值(vs h20_96gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 5.899 ms | 5.899 ms | 1.762 ms | 13.661 ms | 13.661 ms | 23.995 ms | 7.220 ms | 1.762 ms | 4.564 ms | 7.220 ms | 8.503 ms | 5.719 ms | 13.659 ms | 10.123 ms | 4.063 ms | 8.519 ms | 5.039 ms | 27.994 ms | 7.558 ms | 23.995 ms | 4.063 ms | 0.000 ms | 1.00× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 ms | 0.027 ms | 12.488 ms | 1.360 ms | 1.360 ms | 0.437 ms | 0.027 ms | 12.488 ms | 0.027 ms | 0.061 ms | 0.035 ms | 7.162 ms | 2.209 ms | 0.255 ms | 6.060 ms | 0.255 ms | 0.027 ms | 0.490 ms | 0.255 ms | 0.437 ms | 6.060 ms | 0.000 ms | 1.00× |
| GEMM | 0.534 ms | 0.534 ms | 0.289 ms | 0.289 ms | 0.289 ms | 2.173 ms | 0.654 ms | 0.289 ms | 0.413 ms | 0.654 ms | 1.369 ms | 0.925 ms | 0.288 ms | 1.630 ms | 0.659 ms | 1.372 ms | 0.456 ms | 2.535 ms | 1.217 ms | 2.173 ms | 0.659 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 0.001 ms | 0.001 ms | 0.045 ms | 0.044 ms | 0.044 ms | 0.003 ms | 0.001 ms | 0.045 ms | 0.001 ms | 0.001 ms | 0.002 ms | 0.038 ms | 0.043 ms | 0.003 ms | 0.045 ms | 0.002 ms | 0.001 ms | 0.004 ms | 0.002 ms | 0.003 ms | 0.045 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **77.5**,`h20` = **77.5**,后者高 **1.00×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TPOT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| MoE 计算 | 5.899  (91.3%) | 5.899  (91.3%) |
| GEMM | 0.534  (8.3%) | 0.534  (8.3%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **MoE 计算**(`h20_96gb` 耗 **5.90 ms**,占 91%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 5.90 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20_96gb` 耗 **0.53 ms**,占 8%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 0.53 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **12.900 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 6.461 ms |
| TPOT(decode 平均每 token) | 12.900 ms |
| tokens/s/gpu | 77.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.178 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.461 ms |
| MFU(Σ sol_math / 每步实测) | 2.76% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.52** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.899 | 91.3% | 7 |
| GEMM | 0.534 | 8.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.4% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **6.461** | 100.0% | 77 |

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
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **12.900 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 6.461 ms |
| TPOT(decode 平均每 token) | 12.900 ms |
| tokens/s/gpu | 77.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.178 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.461 ms |
| MFU(Σ sol_math / 每步实测) | 2.76% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.52** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.899 | 91.3% | 7 |
| GEMM | 0.534 | 8.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.4% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **6.461** | 100.0% | 77 |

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
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**102**
- **全局 batch**(DP=1 × per-DP):**102**

### 在 max_bs=102 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.843 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.06 |
| **tokens/s/gpu(单卡吞吐)** | **2046.4** |
| tokens/s(整集群 / 单 decode worker) | 130972.4 |
| seq/s(请求速率) | 658.153 |
| seq/s/gpu | 10.2840 |

### 在 max_bs=102 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 29.14 |
| 激活 activations | 0.92 |
| NCCL / 其他       | 4.20 |
| **合计**          | **68.82** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=102 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=102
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
| 单 decode step 延时(= TPOT) | **49.843 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.583 ms |
| TPOT(decode 平均每 token) | 49.843 ms |
| tokens/s/gpu | 2046.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.418 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.583 ms |
| MFU(Σ sol_math / 每步实测) | 2.87% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 29.14 |
| 激活 activations  | 0.92 |
| NCCL / 其他        | 4.20 |
| **合计**           | **68.82** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12.488 | 85.6% | 16 |
| MoE 计算 | 1.762 | 12.1% | 8 |
| GEMM | 0.289 | 2.0% | 32 |
| Elementwise / Norm | 0.045 | 0.3% | 32 |
| **合计** | **14.583** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**100**
- **全局 batch**(DP=1 × per-DP):**100**

### 在 max_bs=100 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.963 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.02 |
| **tokens/s/gpu(单卡吞吐)** | **2001.5** |
| tokens/s(整集群 / 单 decode worker) | 16011.7 |
| seq/s(请求速率) | 80.461 |
| seq/s/gpu | 10.0580 |

### 在 max_bs=100 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 28.57 |
| 激活 activations | 0.90 |
| NCCL / 其他       | 4.20 |
| **合计**          | **156.89** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=100 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=100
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
| 单 decode step 延时(= TPOT) | **49.963 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.354 ms |
| TPOT(decode 平均每 token) | 49.963 ms |
| tokens/s/gpu | 2001.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.635 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.354 ms |
| MFU(Σ sol_math / 每步实测) | 4.13% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 28.57 |
| 激活 activations  | 0.90 |
| NCCL / 其他        | 4.20 |
| **合计**           | **156.89** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 13.661 | 89.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.360 | 8.9% | 16 |
| GEMM | 0.289 | 1.9% | 32 |
| Elementwise / Norm | 0.044 | 0.3% | 32 |
| **合计** | **15.354** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**100**
- **全局 batch**(DP=1 × per-DP):**100**

### 在 max_bs=100 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.963 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.02 |
| **tokens/s/gpu(单卡吞吐)** | **2001.5** |
| tokens/s(整集群 / 单 decode worker) | 16011.7 |
| seq/s(请求速率) | 80.461 |
| seq/s/gpu | 10.0580 |

### 在 max_bs=100 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 28.57 |
| 激活 activations | 0.90 |
| NCCL / 其他       | 4.20 |
| **合计**          | **156.89** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=100 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=100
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
| 单 decode step 延时(= TPOT) | **49.963 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.354 ms |
| TPOT(decode 平均每 token) | 49.963 ms |
| tokens/s/gpu | 2001.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.466 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.354 ms |
| MFU(Σ sol_math / 每步实测) | 3.03% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 28.57 |
| 激活 activations  | 0.90 |
| NCCL / 其他        | 4.20 |
| **合计**           | **156.89** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 13.661 | 89.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.360 | 8.9% | 16 |
| GEMM | 0.289 | 1.9% | 32 |
| Elementwise / Norm | 0.044 | 0.3% | 32 |
| **合计** | **15.354** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **52.795 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.608 ms |
| TPOT(decode 平均每 token) | 52.795 ms |
| tokens/s/gpu | 18.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.080 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.608 ms |
| MFU(Σ sol_math / 每步实测) | 0.30% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.52** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 23.995 | 90.2% | 7 |
| GEMM | 2.173 | 8.2% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.437 | 1.6% | 14 |
| Elementwise / Norm | 0.003 | 0.0% | 28 |
| **合计** | **26.608** | 100.0% | 77 |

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
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **15.781 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 7.902 ms |
| TPOT(decode 平均每 token) | 15.781 ms |
| tokens/s/gpu | 63.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.027 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.902 ms |
| MFU(Σ sol_math / 每步实测) | 0.34% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.52** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.220 | 91.4% | 7 |
| GEMM | 0.654 | 8.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.3% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **7.902** | 100.0% | 77 |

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
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**102**
- **全局 batch**(DP=1 × per-DP):**102**

### 在 max_bs=102 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.843 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.06 |
| **tokens/s/gpu(单卡吞吐)** | **2046.4** |
| tokens/s(整集群 / 单 decode worker) | 130972.4 |
| seq/s(请求速率) | 658.153 |
| seq/s/gpu | 10.2840 |

### 在 max_bs=102 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 29.14 |
| 激活 activations | 0.92 |
| NCCL / 其他       | 4.20 |
| **合计**          | **68.82** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=102 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=102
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
| 单 decode step 延时(= TPOT) | **49.843 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.583 ms |
| TPOT(decode 平均每 token) | 49.843 ms |
| tokens/s/gpu | 2046.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.583 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.583 ms |
| MFU(Σ sol_math / 每步实测) | 3.99% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 29.14 |
| 激活 activations  | 0.92 |
| NCCL / 其他        | 4.20 |
| **合计**           | **68.82** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12.488 | 85.6% | 16 |
| MoE 计算 | 1.762 | 12.1% | 8 |
| GEMM | 0.289 | 2.0% | 32 |
| Elementwise / Norm | 0.045 | 0.3% | 32 |
| **合计** | **14.583** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **9.985 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.005 ms |
| TPOT(decode 平均每 token) | 9.985 ms |
| tokens/s/gpu | 100.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.130 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 5.005 ms |
| MFU(Σ sol_math / 每步实测) | 2.60% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.52** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 4.564 | 91.2% | 7 |
| GEMM | 0.413 | 8.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.5% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **5.005** | 100.0% | 77 |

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
| `tc_flops_float16` | `203,000,000,000,000` |
| `p2p_bw_Bps` | `448000.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |
| `tc_flops_fp8` | `406,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **15.815 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 7.936 ms |
| TPOT(decode 平均每 token) | 15.815 ms |
| tokens/s/gpu | 63.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.027 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.936 ms |
| MFU(Σ sol_math / 每步实测) | 0.34% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.52** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.220 | 91.0% | 7 |
| GEMM | 0.654 | 8.2% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.061 | 0.8% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **7.936** | 100.0% | 77 |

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
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `200,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **22.237 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.909 ms |
| TPOT(decode 平均每 token) | 22.237 ms |
| tokens/s/gpu | 45.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.035 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.909 ms |
| MFU(Σ sol_math / 每步实测) | 0.36% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 224.55 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **229.14** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.503 | 85.8% | 7 |
| GEMM | 1.369 | 13.8% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.035 | 0.4% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **9.909** | 100.0% | 77 |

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
| `tc_flops_float16` | `425,000,000,000,000` |
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**26**
- **全局 batch**(DP=1 × per-DP):**26**

### 在 max_bs=26 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.120 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.36 |
| **tokens/s/gpu(单卡吞吐)** | **529.3** |
| tokens/s(整集群 / 单 decode worker) | 33876.0 |
| seq/s(请求速率) | 170.231 |
| seq/s/gpu | 2.6600 |

### 在 max_bs=26 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 7.43 |
| 激活 activations | 0.23 |
| NCCL / 其他       | 4.20 |
| **合计**          | **46.42** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=26 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=26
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
| 单 decode step 延时(= TPOT) | **49.120 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 13.845 ms |
| TPOT(decode 平均每 token) | 49.120 ms |
| tokens/s/gpu | 529.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.512 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.845 ms |
| MFU(Σ sol_math / 每步实测) | 10.92% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 7.43 |
| 激活 activations  | 0.23 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.42** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.162 | 51.7% | 16 |
| MoE 计算 | 5.719 | 41.3% | 8 |
| GEMM | 0.925 | 6.7% | 32 |
| Elementwise / Norm | 0.038 | 0.3% | 32 |
| **合计** | **13.845** | 100.0% | 88 |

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
| `tc_flops_float16` | `246,000,000,000,000` |
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**97**
- **全局 batch**(DP=1 × per-DP):**97**

### 在 max_bs=97 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.835 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.07 |
| **tokens/s/gpu(单卡吞吐)** | **1946.4** |
| tokens/s(整集群 / 单 decode worker) | 15571.4 |
| seq/s(请求速率) | 78.248 |
| seq/s/gpu | 9.7810 |

### 在 max_bs=97 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 27.71 |
| 激活 activations | 0.87 |
| NCCL / 其他       | 4.20 |
| **合计**          | **156.01** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=97 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **49.835 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.199 ms |
| TPOT(decode 平均每 token) | 49.835 ms |
| tokens/s/gpu | 1946.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.550 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16.199 ms |
| MFU(Σ sol_math / 每步实测) | 3.40% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 27.71 |
| 激活 activations  | 0.87 |
| NCCL / 其他        | 4.20 |
| **合计**           | **156.01** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 13.659 | 84.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.209 | 13.6% | 16 |
| GEMM | 0.288 | 1.8% | 32 |
| Elementwise / Norm | 0.043 | 0.3% | 32 |
| **合计** | **16.199** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **26.686 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.010 ms |
| TPOT(decode 平均每 token) | 26.686 ms |
| tokens/s/gpu | 37.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.052 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.010 ms |
| MFU(Σ sol_math / 每步实测) | 0.43% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **127.81** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 10.123 | 84.3% | 7 |
| GEMM | 1.630 | 13.6% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.255 | 2.1% | 14 |
| Elementwise / Norm | 0.003 | 0.0% | 28 |
| **合计** | **12.010** | 100.0% | 77 |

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
| `tc_flops_float16` | `274,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**44**
- **全局 batch**(DP=1 × per-DP):**44**

### 在 max_bs=44 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.480 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.21 |
| **tokens/s/gpu(单卡吞吐)** | **889.2** |
| tokens/s(整集群 / 单 decode worker) | 56911.9 |
| seq/s(请求速率) | 285.989 |
| seq/s/gpu | 4.4690 |

### 在 max_bs=44 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 12.57 |
| 激活 activations | 0.40 |
| NCCL / 其他       | 4.20 |
| **合计**          | **51.72** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=44 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=44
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
| 单 decode step 延时(= TPOT) | **49.480 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 10.828 ms |
| TPOT(decode 平均每 token) | 49.480 ms |
| tokens/s/gpu | 889.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.640 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.828 ms |
| MFU(Σ sol_math / 每步实测) | 15.15% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 12.57 |
| 激活 activations  | 0.40 |
| NCCL / 其他        | 4.20 |
| **合计**           | **51.72** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.060 | 56.0% | 16 |
| MoE 计算 | 4.063 | 37.5% | 8 |
| GEMM | 0.659 | 6.1% | 32 |
| Elementwise / Norm | 0.045 | 0.4% | 32 |
| **合计** | **10.828** | 100.0% | 88 |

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
| `tc_flops_float16` | `383,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **22.498 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 10.148 ms |
| TPOT(decode 平均每 token) | 22.498 ms |
| tokens/s/gpu | 44.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.029 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.148 ms |
| MFU(Σ sol_math / 每步实测) | 0.28% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **127.81** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.519 | 83.9% | 7 |
| GEMM | 1.372 | 13.5% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.255 | 2.5% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **10.148** | 100.0% | 77 |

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
| `tc_flops_float16` | `468,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **11.022 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.523 ms |
| TPOT(decode 平均每 token) | 11.022 ms |
| tokens/s/gpu | 90.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.027 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 5.523 ms |
| MFU(Σ sol_math / 每步实测) | 0.48% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.52** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.039 | 91.2% | 7 |
| GEMM | 0.456 | 8.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.027 | 0.5% | 14 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **5.523** | 100.0% | 77 |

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
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **61.574 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 31.023 ms |
| TPOT(decode 平均每 token) | 61.574 ms |
| tokens/s/gpu | 16.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.110 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.023 ms |
| MFU(Σ sol_math / 每步实测) | 0.36% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.52** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 27.994 | 90.2% | 7 |
| GEMM | 2.535 | 8.2% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.490 | 1.6% | 14 |
| Elementwise / Norm | 0.004 | 0.0% | 28 |
| **合计** | **31.023** | 100.0% | 77 |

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
| `tc_flops_float16` | `239,000,000,000,000` |
| `p2p_bw_Bps` | `25,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_fp8` | `478,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **19.990 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.032 ms |
| TPOT(decode 平均每 token) | 19.990 ms |
| tokens/s/gpu | 50.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.034 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.032 ms |
| MFU(Σ sol_math / 每步实测) | 0.38% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **127.81** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.558 | 83.7% | 7 |
| GEMM | 1.217 | 13.5% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.255 | 2.8% | 14 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **9.032** | 100.0% | 77 |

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
| `tc_flops_float16` | `419,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **52.795 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.608 ms |
| TPOT(decode 平均每 token) | 52.795 ms |
| tokens/s/gpu | 18.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.080 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.608 ms |
| MFU(Σ sol_math / 每步实测) | 0.30% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.52** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 23.995 | 90.2% | 7 |
| GEMM | 2.173 | 8.2% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.437 | 1.6% | 14 |
| Elementwise / Norm | 0.003 | 0.0% | 28 |
| **合计** | **26.608** | 100.0% | 77 |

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
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**44**
- **全局 batch**(DP=1 × per-DP):**44**

### 在 max_bs=44 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.480 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.21 |
| **tokens/s/gpu(单卡吞吐)** | **889.2** |
| tokens/s(整集群 / 单 decode worker) | 56911.9 |
| seq/s(请求速率) | 285.989 |
| seq/s/gpu | 4.4690 |

### 在 max_bs=44 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 12.57 |
| 激活 activations | 0.40 |
| NCCL / 其他       | 4.20 |
| **合计**          | **51.72** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=44 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=44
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
| 单 decode step 延时(= TPOT) | **49.480 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 10.828 ms |
| TPOT(decode 平均每 token) | 49.480 ms |
| tokens/s/gpu | 889.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.514 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.828 ms |
| MFU(Σ sol_math / 每步实测) | 13.98% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 12.57 |
| 激活 activations  | 0.40 |
| NCCL / 其他        | 4.20 |
| **合计**           | **51.72** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.060 | 56.0% | 16 |
| MoE 计算 | 4.063 | 37.5% | 8 |
| GEMM | 0.659 | 6.1% | 32 |
| Elementwise / Norm | 0.045 | 0.4% | 32 |
| **合计** | **10.828** | 100.0% | 88 |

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
| `tc_flops_float16` | `415,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | b300_sxm | b200_sxm | h20 | gb200 | gb300 | h20_96gb | h100_sxm | ppu_m890p | l20 | h800_sxm | mi355x | ascend_950pr | h200_sxm | mi308x | rtx5090 | rtx4090_48gb | rtx4090 | ppu_m530 | ppu_m890l | rtx_pro_5000 | rtx_pro_6000 | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 288 GiB | 180 GiB | 141 GiB | 185 GiB | 278 GiB | 96 GiB | 80 GiB | 144 GiB | 48 GiB | 80 GiB | 288 GiB | 128 GiB | 141 GiB | 192 GiB | 32 GiB | 48 GiB | 24 GiB | 64 GiB | 96 GiB | 72 GiB | 96 GiB | b200_sxm=0.62×, h20=0.49×, gb200=0.64×, gb300=0.96×, h20_96gb=0.33×, h100_sxm=0.28×, ppu_m890p=0.50×, l20=0.17×, h800_sxm=0.28×, mi355x=1.00×, ascend_950pr=0.44×, h200_sxm=0.49×, mi308x=0.67×, rtx5090=0.11×, rtx4090_48gb=0.17×, rtx4090=0.08×, ppu_m530=0.22×, ppu_m890l=0.33×, rtx_pro_5000=0.25×, rtx_pro_6000=0.33× |
| HBM 带宽 | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 3.4 TB/s | 3.4 TB/s | 0.9 TB/s | 3.4 TB/s | 8.0 TB/s | 1.6 TB/s | 4.8 TB/s | 5.3 TB/s | 1.8 TB/s | 1.0 TB/s | 1.0 TB/s | 2.4 TB/s | 3.4 TB/s | 1.3 TB/s | 1.6 TB/s | b200_sxm=1.00×, h20=0.51×, gb200=1.00×, gb300=1.00×, h20_96gb=0.51×, h100_sxm=0.42×, ppu_m890p=0.42×, l20=0.11×, h800_sxm=0.42×, mi355x=1.00×, ascend_950pr=0.20×, h200_sxm=0.60×, mi308x=0.66×, rtx5090=0.23×, rtx4090_48gb=0.13×, rtx4090=0.13×, ppu_m530=0.30×, ppu_m890l=0.42×, rtx_pro_5000=0.17×, rtx_pro_6000=0.20× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 989 TFLOPS | 415 TFLOPS | 239 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 425 TFLOPS | 989 TFLOPS | 203 TFLOPS | 419 TFLOPS | 330 TFLOPS | 330 TFLOPS | 246 TFLOPS | 383 TFLOPS | 274 TFLOPS | 468 TFLOPS | b200_sxm=1.00×, h20=0.07×, gb200=1.11×, gb300=1.11×, h20_96gb=0.07×, h100_sxm=0.44×, ppu_m890p=0.18×, l20=0.11×, h800_sxm=0.44×, mi355x=1.12×, ascend_950pr=0.19×, h200_sxm=0.44×, mi308x=0.09×, rtx5090=0.19×, rtx4090_48gb=0.15×, rtx4090=0.15×, ppu_m530=0.11×, ppu_m890l=0.17×, rtx_pro_5000=0.12×, rtx_pro_6000=0.21× |
| FP8 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 830 TFLOPS | 478 TFLOPS | 1979 TFLOPS | 5033 TFLOPS | 800 TFLOPS | 1978 TFLOPS | 406 TFLOPS | 838 TFLOPS | 661 TFLOPS | 661 TFLOPS | 491 TFLOPS | 766 TFLOPS | 549 TFLOPS | 1000 TFLOPS | b200_sxm=1.00×, h20=0.07×, gb200=1.11×, gb300=1.11×, h20_96gb=0.07×, h100_sxm=0.44×, ppu_m890p=0.18×, l20=0.11×, h800_sxm=0.44×, mi355x=1.12×, ascend_950pr=0.18×, h200_sxm=0.44×, mi308x=0.09×, rtx5090=0.19×, rtx4090_48gb=0.15×, rtx4090=0.15×, ppu_m530=0.11×, ppu_m890l=0.17×, rtx_pro_5000=0.12×, rtx_pro_6000=0.22× |
| FP4 TFLOPS | 13125 TFLOPS | 9000 TFLOPS | — | 10000 TFLOPS | 15000 TFLOPS | — | — | 1660 TFLOPS | — | — | 10066 TFLOPS | 1600 TFLOPS | — | — | 1678 TFLOPS | — | — | 982 TFLOPS | 1532 TFLOPS | 1098 TFLOPS | 2000 TFLOPS | b200_sxm=0.69×, h20=—, gb200=0.76×, gb300=1.14×, h20_96gb=—, h100_sxm=—, ppu_m890p=0.13×, l20=—, h800_sxm=—, mi355x=0.77×, ascend_950pr=0.12×, h200_sxm=—, mi308x=—, rtx5090=0.13×, rtx4090_48gb=—, rtx4090=—, ppu_m530=0.07×, ppu_m890l=0.12×, rtx_pro_5000=0.08×, rtx_pro_6000=0.15× |
| TDP | 1400 W | 1000 W | 400 W | 1200 W | 1400 W | 500 W | 700 W | 1000 W | 275 W | 700 W | 750 W | 600 W | 700 W | 650 W | 575 W | 450 W | 450 W | 450 W | 850 W | 250 W | 600 W | b200_sxm=0.71×, h20=0.29×, gb200=0.86×, gb300=1.00×, h20_96gb=0.36×, h100_sxm=0.50×, ppu_m890p=0.71×, l20=0.20×, h800_sxm=0.50×, mi355x=0.54×, ascend_950pr=0.43×, h200_sxm=0.50×, mi308x=0.46×, rtx5090=0.41×, rtx4090_48gb=0.32×, rtx4090=0.32×, ppu_m530=0.32×, ppu_m890l=0.61×, rtx_pro_5000=0.18×, rtx_pro_6000=0.43× |
| SM 架构版本 | 103 | 100 | 90 | 100 | 103 | 90 | 90 | 0 | 89 | 90 | 0 | 0 | 90 | 0 | 100 | 89 | 89 | 0 | 0 | 100 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 64 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 800 GB/s | 25 GB/s | 200 GB/s | 538 GB/s | 150 GB/s | 450 GB/s | 448 GB/s | 48 GB/s | 28 GB/s | 28 GB/s | 400 GB/s | 800 GB/s | 48 GB/s | 48 GB/s | b200_sxm=1.00×, h20=0.50×, gb200=1.00×, gb300=1.00×, h20_96gb=0.50×, h100_sxm=0.50×, ppu_m890p=0.89×, l20=0.03×, h800_sxm=0.22×, mi355x=0.60×, ascend_950pr=0.17×, h200_sxm=0.50×, mi308x=0.50×, rtx5090=0.05×, rtx4090_48gb=0.03×, rtx4090=0.03×, ppu_m530=0.44×, ppu_m890l=0.89×, rtx_pro_5000=0.05×, rtx_pro_6000=0.05× |
| 节点间单 GPU 带宽 | 100 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | b200_sxm=1.00×, h20=0.50×, gb200=9.00×, gb300=9.00×, h20_96gb=0.50×, h100_sxm=0.50×, ppu_m890p=8.00×, l20=0.50×, h800_sxm=0.50×, mi355x=0.50×, ascend_950pr=0.50×, h200_sxm=0.50×, mi308x=0.50×, rtx5090=0.50×, rtx4090_48gb=0.50×, rtx4090=0.50×, ppu_m530=4.00×, ppu_m890l=8.00×, rtx_pro_5000=0.50×, rtx_pro_6000=0.50× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | icn_switch | pcie | nvswitch | fullmesh | fullmesh | nvswitch | fullmesh | pcie | pcie | pcie | icn_switch | icn_switch | pcie | pcie | — |
| PCIe 带宽 | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | b200_sxm=1.00×, h20=0.50×, gb200=0.50×, gb300=0.50×, h20_96gb=0.50×, h100_sxm=0.50×, ppu_m890p=1.00×, l20=0.25×, h800_sxm=0.50×, mi355x=0.50×, ascend_950pr=0.50×, h200_sxm=0.50×, mi308x=0.50×, rtx5090=0.50×, rtx4090_48gb=0.25×, rtx4090=0.25×, ppu_m530=1.00×, ppu_m890l=1.00×, rtx_pro_5000=0.50×, rtx_pro_6000=0.50× |

## 端到端对比

| 指标 | b300_sxm | b200_sxm | h20 | gb200 | gb300 | h20_96gb | h100_sxm | ppu_m890p | l20 | h800_sxm | mi355x | ascend_950pr | h200_sxm | mi308x | rtx5090 | rtx4090_48gb | rtx4090 | ppu_m530 | ppu_m890l | rtx_pro_5000 | rtx_pro_6000 | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **77** | **77** | **1** | **85** | **85** | **1** | **1** | **35** | **1** | **1** | **75** | **1** | **1** | **1** | **1** | **1** | **1** | **19** | **35** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 616 | 616 | 8 | 5440 | 5440 | 8 | 8 | 2240 | 8 | 8 | 600 | 4 | 8 | 8 | 8 | 8 | 8 | 1216 | 2240 | 8 | 8 | — |
| 单 decode step 延时(= TPOT) | 49.683 ms | 49.683 ms | 19.708 ms | 49.692 ms | 49.692 ms | 19.708 ms | 23.824 ms | 49.216 ms | 89.492 ms | 23.870 ms | 49.681 ms | 33.227 ms | 17.026 ms | 15.541 ms | 30.136 ms | 76.925 ms | 76.925 ms | 49.246 ms | 49.216 ms | 39.757 ms | 33.741 ms | b200_sxm=1.00×, h20=0.40×, gb200=1.00×, gb300=1.00×, h20_96gb=0.40×, h100_sxm=0.48×, ppu_m890p=0.99×, l20=1.80×, h800_sxm=0.48×, mi355x=1.00×, ascend_950pr=0.67×, h200_sxm=0.34×, mi308x=0.31×, rtx5090=0.61×, rtx4090_48gb=1.55×, rtx4090=1.55×, ppu_m530=0.99×, ppu_m890l=0.99×, rtx_pro_5000=0.80×, rtx_pro_6000=0.68×  (越低越好) |
| tokens/s/gpu | 1549.829 | 1549.829 | 50.741 | 1710.549 | 1710.549 | 50.741 | 41.974 | 711.155 | 11.174 | 41.894 | 1509.622 | 30.096 | 58.733 | 64.344 | 33.183 | 13.000 | 13.000 | 385.817 | 711.155 | 25.153 | 29.638 | b200_sxm=1.00×, h20=0.03×, gb200=1.10×, gb300=1.10×, h20_96gb=0.03×, h100_sxm=0.03×, ppu_m890p=0.46×, l20=0.01×, h800_sxm=0.03×, mi355x=0.97×, ascend_950pr=0.02×, h200_sxm=0.04×, mi308x=0.04×, rtx5090=0.02×, rtx4090_48gb=0.01×, rtx4090=0.01×, ppu_m530=0.25×, ppu_m890l=0.46×, rtx_pro_5000=0.02×, rtx_pro_6000=0.02×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.359 ms | 0.489 ms | 0.178 ms | 0.485 ms | 0.348 ms | 0.178 ms | 0.027 ms | 1.204 ms | 0.110 ms | 0.027 ms | 0.426 ms | 0.035 ms | 0.027 ms | 0.130 ms | 0.034 ms | 0.080 ms | 0.080 ms | 1.105 ms | 1.305 ms | 0.052 ms | 0.029 ms | b200_sxm=1.36×, h20=0.50×, gb200=1.35×, gb300=0.97×, h20_96gb=0.50×, h100_sxm=0.07×, ppu_m890p=3.36×, l20=0.31×, h800_sxm=0.07×, mi355x=1.19×, ascend_950pr=0.10×, h200_sxm=0.07×, mi308x=0.36×, rtx5090=0.09×, rtx4090_48gb=0.22×, rtx4090=0.22×, ppu_m530=3.08×, ppu_m890l=3.64×, rtx_pro_5000=0.15×, rtx_pro_6000=0.08×  (越低越好) |
| Σ sol_mem(SDK 口径) | 15.013 ms | 15.013 ms | 6.461 ms | 12.482 ms | 12.482 ms | 6.461 ms | 7.902 ms | 9.563 ms | 31.023 ms | 7.936 ms | 15.672 ms | 9.909 ms | 5.523 ms | 5.005 ms | 9.032 ms | 26.608 ms | 26.608 ms | 11.888 ms | 9.563 ms | 12.010 ms | 10.148 ms | b200_sxm=1.00×, h20=0.43×, gb200=0.83×, gb300=0.83×, h20_96gb=0.43×, h100_sxm=0.53×, ppu_m890p=0.64×, l20=2.07×, h800_sxm=0.53×, mi355x=1.04×, ascend_950pr=0.66×, h200_sxm=0.37×, mi308x=0.33×, rtx5090=0.60×, rtx4090_48gb=1.77×, rtx4090=1.77×, ppu_m530=0.79×, ppu_m890l=0.64×, rtx_pro_5000=0.80×, rtx_pro_6000=0.68×  (越低越好) |
| MFU | 1.78 % | 2.43 % | 1.90 % | 2.78 % | 2.00 % | 1.90 % | 0.24 % | 9.24 % | 0.27 % | 0.24 % | 2.04 % | 0.26 % | 0.33 % | 1.72 % | 0.27 % | 0.23 % | 0.23 % | 6.92 % | 10.01 % | 0.32 % | 0.20 % | b200_sxm=1.36×, h20=1.07×, gb200=1.56×, gb300=1.12×, h20_96gb=1.07×, h100_sxm=0.13×, ppu_m890p=5.19×, l20=0.15×, h800_sxm=0.13×, mi355x=1.15×, ascend_950pr=0.15×, h200_sxm=0.18×, mi308x=0.97×, rtx5090=0.15×, rtx4090_48gb=0.13×, rtx4090=0.13×, ppu_m530=3.88×, ppu_m890l=5.62×, rtx_pro_5000=0.18×, rtx_pro_6000=0.11×  (越高越好) |
| MBU | 74.55 % | 74.55 % | 69.01 % | 71.54 % | 71.54 % | 69.01 % | 70.78 % | 73.40 % | 76.78 % | 70.80 % | 75.31 % | 72.49 % | 67.44 % | 66.39 % | 70.83 % | 76.36 % | 76.36 % | 74.44 % | 73.40 % | 72.90 % | 71.74 % | b200_sxm=1.00×, h20=0.93×, gb200=0.96×, gb300=0.96×, h20_96gb=0.93×, h100_sxm=0.95×, ppu_m890p=0.98×, l20=1.03×, h800_sxm=0.95×, mi355x=1.01×, ascend_950pr=0.97×, h200_sxm=0.90×, mi308x=0.89×, rtx5090=0.95×, rtx4090_48gb=1.02×, rtx4090=1.02×, ppu_m530=1.00×, ppu_m890l=0.98×, rtx_pro_5000=0.98×, rtx_pro_6000=0.96×  (越高越好) |
| 显存合计 / 容量 | 131.0 / 288 GiB (✅) | 131.0 / 180 GiB (✅) | 214.3 / 141 GiB (❌ OOM) | 42.7 / 185 GiB (✅) | 42.7 / 278 GiB (✅) | 214.3 / 96 GiB (❌ OOM) | 214.3 / 80 GiB (❌ OOM) | 40.4 / 144 GiB (✅) | 214.3 / 48 GiB (❌ OOM) | 214.3 / 80 GiB (❌ OOM) | 130.9 / 288 GiB (✅) | 228.9 / 128 GiB (❌ OOM) | 214.3 / 141 GiB (❌ OOM) | 214.3 / 192 GiB (❌ OOM) | 127.6 / 32 GiB (❌ OOM) | 214.3 / 48 GiB (❌ OOM) | 214.3 / 24 GiB (❌ OOM) | 39.6 / 64 GiB (✅) | 40.4 / 96 GiB (✅) | 127.6 / 72 GiB (❌ OOM) | 127.6 / 96 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | b300_sxm | b200_sxm | h20 | gb200 | gb300 | h20_96gb | h100_sxm | ppu_m890p | l20 | h800_sxm | mi355x | ascend_950pr | h200_sxm | mi308x | rtx5090 | rtx4090_48gb | rtx4090 | ppu_m530 | ppu_m890l | rtx_pro_5000 | rtx_pro_6000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=77  TPOT=49.68ms  tok/s/gpu=1549.8 | max_bs=77  TPOT=49.68ms  tok/s/gpu=1549.8 | — | max_bs=85  TPOT=49.69ms  tok/s/gpu=1710.5 | max_bs=85  TPOT=49.69ms  tok/s/gpu=1710.5 | — | — | max_bs=35  TPOT=49.22ms  tok/s/gpu=711.2 | — | — | max_bs=75  TPOT=49.68ms  tok/s/gpu=1509.6 | — | — | — | — | — | — | max_bs=19  TPOT=49.25ms  tok/s/gpu=385.8 | max_bs=35  TPOT=49.22ms  tok/s/gpu=711.2 | — | — |

## 大类耗时对比

| 算子大类 | b300_sxm | b200_sxm | h20 | gb200 | gb300 | h20_96gb | h100_sxm | ppu_m890p | l20 | h800_sxm | mi355x | ascend_950pr | h200_sxm | mi308x | rtx5090 | rtx4090_48gb | rtx4090 | ppu_m530 | ppu_m890l | rtx_pro_5000 | rtx_pro_6000 | 差值(vs b300_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 17.059 ms | 17.059 ms | 7.374 ms | 2.494 ms | 2.494 ms | 7.374 ms | 9.025 ms | 5.062 ms | 34.992 ms | 9.025 ms | 17.057 ms | 10.629 ms | 6.299 ms | 5.704 ms | 9.448 ms | 29.993 ms | 29.993 ms | 7.131 ms | 5.062 ms | 12.653 ms | 10.649 ms | 0.000 ms | 1.00× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.007 ms | 2.007 ms | 0.646 ms | 13.875 ms | 13.875 ms | 0.646 ms | 0.646 ms | 6.428 ms | 1.562 ms | 0.692 ms | 2.683 ms | 0.652 ms | 0.646 ms | 0.643 ms | 1.106 ms | 1.460 ms | 1.460 ms | 6.978 ms | 6.428 ms | 1.106 ms | 1.106 ms | 0.000 ms | 1.00× |
| GEMM | 0.661 ms | 0.661 ms | 0.973 ms | 0.663 ms | 0.663 ms | 0.973 ms | 1.122 ms | 1.125 ms | 3.474 ms | 1.122 ms | 0.661 ms | 2.016 ms | 0.875 ms | 0.822 ms | 1.826 ms | 3.021 ms | 3.021 ms | 1.457 ms | 1.125 ms | 2.342 ms | 2.019 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 0.411 ms | 0.411 ms | 0.370 ms | 0.416 ms | 0.416 ms | 0.370 ms | 0.370 ms | 0.414 ms | 0.374 ms | 0.370 ms | 0.410 ms | 0.372 ms | 0.370 ms | 0.370 ms | 0.371 ms | 0.373 ms | 0.373 ms | 0.404 ms | 0.414 ms | 0.372 ms | 0.372 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`b300_sxm` 单卡吞吐(tokens/s/gpu)= **1549.8**,`b200_sxm` = **1549.8**,后者高 **1.00×**。问:为什么 `b300_sxm` 吞吐更低?

### 第一步:`b300_sxm` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `b300_sxm` 的 TPOT?

| 算子大类 | `b300_sxm` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 17.059  (84.7%) | 17.059  (84.7%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.007  (10.0%) | 2.007  (10.0%) |
| GEMM | 0.661  (3.3%) | 0.661  (3.3%) |
| Elementwise / Norm | 0.411  (2.0%) | 0.411  (2.0%) |

### 第三步:根因 —— 哪个硬件轴让 `b300_sxm` 受限?

- **MoE 计算**(`b300_sxm` 耗 **17.06 ms**,占 85%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `b300_sxm` 此轴 = 8.000e+12,`b200_sxm` = 8.000e+12(差 **1.00×**)。  若 `b300_sxm` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 17.06 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`b300_sxm` 耗 **2.01 ms**,占 10%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `b300_sxm` 此轴 = 8.000e+12,`b200_sxm` = 8.000e+12(差 **1.00×**)。  若 `b300_sxm` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 2.01 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**77**
- **全局 batch**(DP=1 × per-DP):**77**

### 在 max_bs=77 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.683 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.13 |
| **tokens/s/gpu(单卡吞吐)** | **1549.8** |
| tokens/s(整集群 / 单 decode worker) | 12398.6 |
| seq/s(请求速率) | 62.305 |
| seq/s/gpu | 7.7880 |

### 在 max_bs=77 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 2.88 |
| 激活 activations | 0.69 |
| NCCL / 其他       | 4.20 |
| **合计**          | **130.99** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=77 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=77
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
| 单 decode step 延时(= TPOT) | **49.683 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 20.138 ms |
| TPOT(decode 平均每 token) | 49.683 ms |
| tokens/s/gpu | 1549.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.359 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.013 ms |
| MFU(Σ sol_math / 每步实测) | 1.78% |
| MBU(Σ sol_mem / 每步实测)  | 74.55% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 2.88 |
| 激活 activations  | 0.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **130.99** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 17.059 | 84.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.007 | 10.0% | 16 |
| GEMM | 0.661 | 3.3% | 32 |
| Elementwise / Norm | 0.411 | 2.0% | 32 |
| **合计** | **20.138** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.043494` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0825026` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0825026` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0550656` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**77**
- **全局 batch**(DP=1 × per-DP):**77**

### 在 max_bs=77 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.683 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.13 |
| **tokens/s/gpu(单卡吞吐)** | **1549.8** |
| tokens/s(整集群 / 单 decode worker) | 12398.6 |
| seq/s(请求速率) | 62.305 |
| seq/s/gpu | 7.7880 |

### 在 max_bs=77 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 2.88 |
| 激活 activations | 0.69 |
| NCCL / 其他       | 4.20 |
| **合计**          | **130.99** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=77 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=77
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
| 单 decode step 延时(= TPOT) | **49.683 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 20.138 ms |
| TPOT(decode 平均每 token) | 49.683 ms |
| tokens/s/gpu | 1549.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.489 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.013 ms |
| MFU(Σ sol_math / 每步实测) | 2.43% |
| MBU(Σ sol_mem / 每步实测)  | 74.55% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 2.88 |
| 激活 activations  | 0.69 |
| NCCL / 其他        | 4.20 |
| **合计**           | **130.99** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 17.059 | 84.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.007 | 10.0% | 16 |
| GEMM | 0.661 | 3.3% | 32 |
| Elementwise / Norm | 0.411 | 2.0% | 32 |
| **合计** | **20.138** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.043494` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0825026` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0825026` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0550656` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **19.708 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.363 ms |
| TPOT(decode 平均每 token) | 19.708 ms |
| tokens/s/gpu | 50.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.178 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.461 ms |
| MFU(Σ sol_math / 每步实测) | 1.90% |
| MBU(Σ sol_mem / 每步实测)  | 69.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.27** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.374 | 78.8% | 7 |
| GEMM | 0.973 | 10.4% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 6.9% | 14 |
| Elementwise / Norm | 0.370 | 4.0% | 28 |
| **合计** | **9.363** | 100.0% | 77 |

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
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00116383` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00232428` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00232428` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00149573` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**85**
- **全局 batch**(DP=1 × per-DP):**85**

### 在 max_bs=85 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.692 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.12 |
| **tokens/s/gpu(单卡吞吐)** | **1710.5** |
| tokens/s(整集群 / 单 decode worker) | 109475.1 |
| seq/s(请求速率) | 550.126 |
| seq/s/gpu | 8.5960 |

### 在 max_bs=85 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 3.18 |
| 激活 activations | 0.76 |
| NCCL / 其他       | 4.20 |
| **合计**          | **42.70** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=85 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=85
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
| 单 decode step 延时(= TPOT) | **49.692 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 17.448 ms |
| TPOT(decode 平均每 token) | 49.692 ms |
| tokens/s/gpu | 1710.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.485 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.482 ms |
| MFU(Σ sol_math / 每步实测) | 2.78% |
| MBU(Σ sol_mem / 每步实测)  | 71.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 3.18 |
| 激活 activations  | 0.76 |
| NCCL / 其他        | 4.20 |
| **合计**           | **42.70** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 13.875 | 79.5% | 16 |
| MoE 计算 | 2.494 | 14.3% | 8 |
| GEMM | 0.663 | 3.8% | 32 |
| Elementwise / Norm | 0.416 | 2.4% | 32 |
| **合计** | **17.448** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0477432` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0901088` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0901088` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.060355` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**85**
- **全局 batch**(DP=1 × per-DP):**85**

### 在 max_bs=85 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.692 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.12 |
| **tokens/s/gpu(单卡吞吐)** | **1710.5** |
| tokens/s(整集群 / 单 decode worker) | 109475.1 |
| seq/s(请求速率) | 550.126 |
| seq/s/gpu | 8.5960 |

### 在 max_bs=85 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 3.18 |
| 激活 activations | 0.76 |
| NCCL / 其他       | 4.20 |
| **合计**          | **42.70** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=85 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=85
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
| 单 decode step 延时(= TPOT) | **49.692 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 17.448 ms |
| TPOT(decode 平均每 token) | 49.692 ms |
| tokens/s/gpu | 1710.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.348 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.482 ms |
| MFU(Σ sol_math / 每步实测) | 2.00% |
| MBU(Σ sol_mem / 每步实测)  | 71.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 3.18 |
| 激活 activations  | 0.76 |
| NCCL / 其他        | 4.20 |
| **合计**           | **42.70** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 13.875 | 79.5% | 16 |
| MoE 计算 | 2.494 | 14.3% | 8 |
| GEMM | 0.663 | 3.8% | 32 |
| Elementwise / Norm | 0.416 | 2.4% | 32 |
| **合计** | **17.448** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0477432` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0901088` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0901088` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.060355` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **19.708 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.363 ms |
| TPOT(decode 平均每 token) | 19.708 ms |
| tokens/s/gpu | 50.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.178 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.461 ms |
| MFU(Σ sol_math / 每步实测) | 1.90% |
| MBU(Σ sol_mem / 每步实测)  | 69.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.27** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.374 | 78.8% | 7 |
| GEMM | 0.973 | 10.4% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 6.9% | 14 |
| Elementwise / Norm | 0.370 | 4.0% | 28 |
| **合计** | **9.363** | 100.0% | 77 |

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
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00116383` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00232428` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00232428` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00149573` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **23.824 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.164 ms |
| TPOT(decode 平均每 token) | 23.824 ms |
| tokens/s/gpu | 42.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.027 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.902 ms |
| MFU(Σ sol_math / 每步实测) | 0.24% |
| MBU(Σ sol_mem / 每步实测)  | 70.78% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.27** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 9.025 | 80.8% | 7 |
| GEMM | 1.122 | 10.1% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 5.8% | 14 |
| Elementwise / Norm | 0.370 | 3.3% | 28 |
| **合计** | **11.164** | 100.0% | 77 |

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
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00142393` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0028428` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0028428` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00182983` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**35**
- **全局 batch**(DP=1 × per-DP):**35**

### 在 max_bs=35 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.216 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.32 |
| **tokens/s/gpu(单卡吞吐)** | **711.2** |
| tokens/s(整集群 / 单 decode worker) | 45513.9 |
| seq/s(请求速率) | 228.713 |
| seq/s/gpu | 3.5740 |

### 在 max_bs=35 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 1.31 |
| 激活 activations | 0.31 |
| NCCL / 其他       | 4.20 |
| **合计**          | **40.38** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=35 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=35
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
| 单 decode step 延时(= TPOT) | **49.216 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 13.029 ms |
| TPOT(decode 平均每 token) | 49.216 ms |
| tokens/s/gpu | 711.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.204 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.563 ms |
| MFU(Σ sol_math / 每步实测) | 9.24% |
| MBU(Σ sol_mem / 每步实测)  | 73.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 1.31 |
| 激活 activations  | 0.31 |
| NCCL / 其他        | 4.20 |
| **合计**           | **40.38** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.428 | 49.3% | 16 |
| MoE 计算 | 5.062 | 38.9% | 8 |
| GEMM | 1.125 | 8.6% | 32 |
| Elementwise / Norm | 0.414 | 3.2% | 32 |
| **合计** | **13.029** | 100.0% | 88 |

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
| `tc_flops_float16` | `415,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0463425` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.08761` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.08761` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0586132` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **89.492 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.403 ms |
| TPOT(decode 平均每 token) | 89.492 ms |
| tokens/s/gpu | 11.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.110 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.023 ms |
| MFU(Σ sol_math / 每步实测) | 0.27% |
| MBU(Σ sol_mem / 每步实测)  | 76.78% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.27** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 34.992 | 86.6% | 7 |
| GEMM | 3.474 | 8.6% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.562 | 3.9% | 14 |
| Elementwise / Norm | 0.374 | 0.9% | 28 |
| **合计** | **40.403** | 100.0% | 77 |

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
| `tc_flops_float16` | `239,000,000,000,000` |
| `p2p_bw_Bps` | `25,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_fp8` | `478,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00549289` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0109109` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0109109` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00704846` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **23.870 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.209 ms |
| TPOT(decode 平均每 token) | 23.870 ms |
| tokens/s/gpu | 41.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.027 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.936 ms |
| MFU(Σ sol_math / 每步实测) | 0.24% |
| MBU(Σ sol_mem / 每步实测)  | 70.80% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.27** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 9.025 | 80.5% | 7 |
| GEMM | 1.122 | 10.0% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.692 | 6.2% | 14 |
| Elementwise / Norm | 0.370 | 3.3% | 28 |
| **合计** | **11.209** | 100.0% | 77 |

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
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `200,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00142393` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0028428` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0028428` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00182983` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**75**
- **全局 batch**(DP=1 × per-DP):**75**

### 在 max_bs=75 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.681 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.13 |
| **tokens/s/gpu(单卡吞吐)** | **1509.6** |
| tokens/s(整集群 / 单 decode worker) | 12077.0 |
| seq/s(请求速率) | 60.688 |
| seq/s/gpu | 7.5860 |

### 在 max_bs=75 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 2.80 |
| 激活 activations | 0.67 |
| NCCL / 其他       | 4.20 |
| **合计**          | **130.90** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=75 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=75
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
| 单 decode step 延时(= TPOT) | **49.681 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 20.811 ms |
| TPOT(decode 平均每 token) | 49.681 ms |
| tokens/s/gpu | 1509.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.426 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.672 ms |
| MFU(Σ sol_math / 每步实测) | 2.04% |
| MBU(Σ sol_mem / 每步实测)  | 75.31% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 2.80 |
| 激活 activations  | 0.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **130.90** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 17.057 | 82.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.683 | 12.9% | 16 |
| GEMM | 0.661 | 3.2% | 32 |
| Elementwise / Norm | 0.410 | 2.0% | 32 |
| **合计** | **20.811** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0424242` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0805755` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0805755` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0537313` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **33.227 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 13.669 ms |
| TPOT(decode 平均每 token) | 33.227 ms |
| tokens/s/gpu | 30.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.035 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.909 ms |
| MFU(Σ sol_math / 每步实测) | 0.26% |
| MBU(Σ sol_mem / 每步实测)  | 72.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 224.55 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **228.89** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 10.629 | 77.8% | 7 |
| GEMM | 2.016 | 14.7% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.652 | 4.8% | 14 |
| Elementwise / Norm | 0.372 | 2.7% | 28 |
| **合计** | **13.669** | 100.0% | 77 |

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
| `tc_flops_float16` | `425,000,000,000,000` |
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00297556` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00592906` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00592906` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00382166` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **17.026 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 8.190 ms |
| TPOT(decode 平均每 token) | 17.026 ms |
| tokens/s/gpu | 58.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.027 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 5.523 ms |
| MFU(Σ sol_math / 每步实测) | 0.33% |
| MBU(Σ sol_mem / 每步实测)  | 67.44% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.27** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.299 | 76.9% | 7 |
| GEMM | 0.875 | 10.7% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 7.9% | 14 |
| Elementwise / Norm | 0.370 | 4.5% | 28 |
| **合计** | **8.190** | 100.0% | 77 |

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
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000994318` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00198617` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00198617` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00127796` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **15.541 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 7.539 ms |
| TPOT(decode 平均每 token) | 15.541 ms |
| tokens/s/gpu | 64.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.130 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 5.005 ms |
| MFU(Σ sol_math / 每步实测) | 1.72% |
| MBU(Σ sol_mem / 每步实测)  | 66.39% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.27** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.704 | 75.7% | 7 |
| GEMM | 0.822 | 10.9% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.643 | 8.5% | 14 |
| Elementwise / Norm | 0.370 | 4.9% | 28 |
| **合计** | **7.539** | 100.0% | 77 |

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
| `tc_flops_float16` | `203,000,000,000,000` |
| `p2p_bw_Bps` | `448000.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |
| `tc_flops_fp8` | `406,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00090062` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00179921` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00179921` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00115757` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **30.136 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.751 ms |
| TPOT(decode 平均每 token) | 30.136 ms |
| tokens/s/gpu | 33.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.034 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.032 ms |
| MFU(Σ sol_math / 每步实测) | 0.27% |
| MBU(Σ sol_mem / 每步实测)  | 70.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **127.56** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 9.448 | 74.1% | 7 |
| GEMM | 1.826 | 14.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.106 | 8.7% | 14 |
| Elementwise / Norm | 0.371 | 2.9% | 28 |
| **合计** | **12.751** | 100.0% | 77 |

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
| `tc_flops_float16` | `419,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00264603` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00527462` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00527462` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00339883` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **76.925 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 34.848 ms |
| TPOT(decode 平均每 token) | 76.925 ms |
| tokens/s/gpu | 13.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.080 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.608 ms |
| MFU(Σ sol_math / 每步实测) | 0.23% |
| MBU(Σ sol_mem / 每步实测)  | 76.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.27** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 29.993 | 86.1% | 7 |
| GEMM | 3.021 | 8.7% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.460 | 4.2% | 14 |
| Elementwise / Norm | 0.373 | 1.1% | 28 |
| **合计** | **34.848** | 100.0% | 77 |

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
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00937042` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00937042` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00604915` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **76.925 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 34.848 ms |
| TPOT(decode 平均每 token) | 76.925 ms |
| tokens/s/gpu | 13.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.080 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.608 ms |
| MFU(Σ sol_math / 每步实测) | 0.23% |
| MBU(Σ sol_mem / 每步实测)  | 76.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.27** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 29.993 | 86.1% | 7 |
| GEMM | 3.021 | 8.7% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.460 | 4.2% | 14 |
| Elementwise / Norm | 0.373 | 1.1% | 28 |
| **合计** | **34.848** | 100.0% | 77 |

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
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00937042` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00937042` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00604915` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**19**
- **全局 batch**(DP=1 × per-DP):**19**

### 在 max_bs=19 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.246 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.31 |
| **tokens/s/gpu(单卡吞吐)** | **385.8** |
| tokens/s(整集群 / 单 decode worker) | 24692.3 |
| seq/s(请求速率) | 124.082 |
| seq/s/gpu | 1.9390 |

### 在 max_bs=19 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 0.71 |
| 激活 activations | 0.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **39.64** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=19 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=19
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
| 单 decode step 延时(= TPOT) | **49.246 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.971 ms |
| TPOT(decode 平均每 token) | 49.246 ms |
| tokens/s/gpu | 385.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.105 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.888 ms |
| MFU(Σ sol_math / 每步实测) | 6.92% |
| MBU(Σ sol_mem / 每步实测)  | 74.44% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.71 |
| 激活 activations  | 0.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **39.64** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.131 | 44.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.978 | 43.7% | 16 |
| GEMM | 1.457 | 9.1% | 32 |
| Elementwise / Norm | 0.404 | 2.5% | 32 |
| **合计** | **15.971** | 100.0% | 88 |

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
| `tc_flops_float16` | `246,000,000,000,000` |
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0361229` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0691246` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0691246` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0458522` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**35**
- **全局 batch**(DP=1 × per-DP):**35**

### 在 max_bs=35 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.216 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.32 |
| **tokens/s/gpu(单卡吞吐)** | **711.2** |
| tokens/s(整集群 / 单 decode worker) | 45513.9 |
| seq/s(请求速率) | 228.713 |
| seq/s/gpu | 3.5740 |

### 在 max_bs=35 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 1.31 |
| 激活 activations | 0.31 |
| NCCL / 其他       | 4.20 |
| **合计**          | **40.38** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=35 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=35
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
| 单 decode step 延时(= TPOT) | **49.216 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 13.029 ms |
| TPOT(decode 平均每 token) | 49.216 ms |
| tokens/s/gpu | 711.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.305 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.563 ms |
| MFU(Σ sol_math / 每步实测) | 10.01% |
| MBU(Σ sol_mem / 每步实测)  | 73.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 1.31 |
| 激活 activations  | 0.31 |
| NCCL / 其他        | 4.20 |
| **合计**           | **40.38** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.428 | 49.3% | 16 |
| MoE 计算 | 5.062 | 38.9% | 8 |
| GEMM | 1.125 | 8.6% | 32 |
| Elementwise / Norm | 0.414 | 3.2% | 32 |
| **合计** | **13.029** | 100.0% | 88 |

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
| `tc_flops_float16` | `383,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0463425` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.08761` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.08761` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0586132` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **39.757 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.474 ms |
| TPOT(decode 平均每 token) | 39.757 ms |
| tokens/s/gpu | 25.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.052 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.010 ms |
| MFU(Σ sol_math / 每步实测) | 0.32% |
| MBU(Σ sol_mem / 每步实测)  | 72.90% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **127.56** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 12.653 | 76.8% | 7 |
| GEMM | 2.342 | 14.2% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.106 | 6.7% | 14 |
| Elementwise / Norm | 0.372 | 2.3% | 28 |
| **合计** | **16.474** | 100.0% | 77 |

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
| `tc_flops_float16` | `274,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00353982` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00704846` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00704846` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00454545` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **33.741 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.146 ms |
| TPOT(decode 平均每 token) | 33.741 ms |
| tokens/s/gpu | 29.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.029 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.148 ms |
| MFU(Σ sol_math / 每步实测) | 0.20% |
| MBU(Σ sol_mem / 每步实测)  | 71.74% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **127.56** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 10.649 | 75.3% | 7 |
| GEMM | 2.019 | 14.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.106 | 7.8% | 14 |
| Elementwise / Norm | 0.372 | 2.6% | 28 |
| **合计** | **14.146** | 100.0% | 77 |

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
| `tc_flops_float16` | `468,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00298113` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00594012` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00594012` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0038288` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | gb300 | h200_sxm | gb200 | ascend_950pr | mi355x | rtx_pro_5000 | h800_sxm | b200_sxm | b300_sxm | ppu_m890p | l20 | h100_sxm | rtx4090_48gb | ppu_m530 | rtx4090 | rtx_pro_6000 | mi308x | ppu_m890l | rtx5090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 278 GiB | 141 GiB | 185 GiB | 128 GiB | 288 GiB | 72 GiB | 80 GiB | 180 GiB | 288 GiB | 144 GiB | 48 GiB | 80 GiB | 48 GiB | 64 GiB | 24 GiB | 96 GiB | 192 GiB | 96 GiB | 32 GiB | h20_96gb=0.68×, gb300=1.97×, h200_sxm=1.00×, gb200=1.31×, ascend_950pr=0.91×, mi355x=2.04×, rtx_pro_5000=0.51×, h800_sxm=0.57×, b200_sxm=1.28×, b300_sxm=2.04×, ppu_m890p=1.02×, l20=0.34×, h100_sxm=0.57×, rtx4090_48gb=0.34×, ppu_m530=0.45×, rtx4090=0.17×, rtx_pro_6000=0.68×, mi308x=1.36×, ppu_m890l=0.68×, rtx5090=0.23× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 4.8 TB/s | 8.0 TB/s | 1.6 TB/s | 8.0 TB/s | 1.3 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 0.9 TB/s | 3.4 TB/s | 1.0 TB/s | 2.4 TB/s | 1.0 TB/s | 1.6 TB/s | 5.3 TB/s | 3.4 TB/s | 1.8 TB/s | h20_96gb=1.00×, gb300=1.95×, h200_sxm=1.17×, gb200=1.95×, ascend_950pr=0.39×, mi355x=1.95×, rtx_pro_5000=0.33×, h800_sxm=0.82×, b200_sxm=1.95×, b300_sxm=1.95×, ppu_m890p=0.83×, l20=0.21×, h100_sxm=0.82×, rtx4090_48gb=0.25×, ppu_m530=0.59×, rtx4090=0.25×, rtx_pro_6000=0.39×, mi308x=1.29×, ppu_m890l=0.83×, rtx5090=0.44× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 425 TFLOPS | 2517 TFLOPS | 274 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 415 TFLOPS | 239 TFLOPS | 989 TFLOPS | 330 TFLOPS | 246 TFLOPS | 330 TFLOPS | 468 TFLOPS | 203 TFLOPS | 383 TFLOPS | 419 TFLOPS | h20_96gb=1.00×, gb300=16.89×, h200_sxm=6.68×, gb200=16.89×, ascend_950pr=2.87×, mi355x=17.00×, rtx_pro_5000=1.85×, h800_sxm=6.68×, b200_sxm=15.20×, b300_sxm=15.20×, ppu_m890p=2.80×, l20=1.61×, h100_sxm=6.68×, rtx4090_48gb=2.23×, ppu_m530=1.66×, rtx4090=2.23×, rtx_pro_6000=3.16×, mi308x=1.37×, ppu_m890l=2.59×, rtx5090=2.83× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 800 TFLOPS | 5033 TFLOPS | 549 TFLOPS | 1979 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 830 TFLOPS | 478 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 491 TFLOPS | 661 TFLOPS | 1000 TFLOPS | 406 TFLOPS | 766 TFLOPS | 838 TFLOPS | h20_96gb=1.00×, gb300=16.89×, h200_sxm=6.68×, gb200=16.89×, ascend_950pr=2.70×, mi355x=17.00×, rtx_pro_5000=1.85×, h800_sxm=6.69×, b200_sxm=15.20×, b300_sxm=15.20×, ppu_m890p=2.80×, l20=1.61×, h100_sxm=6.68×, rtx4090_48gb=2.23×, ppu_m530=1.66×, rtx4090=2.23×, rtx_pro_6000=3.38×, mi308x=1.37×, ppu_m890l=2.59×, rtx5090=2.83× |
| FP4 TFLOPS | — | — | 15000 TFLOPS | — | 10000 TFLOPS | 1600 TFLOPS | 10066 TFLOPS | 1098 TFLOPS | — | 9000 TFLOPS | 13125 TFLOPS | 1660 TFLOPS | — | — | — | 982 TFLOPS | — | 2000 TFLOPS | — | 1532 TFLOPS | 1678 TFLOPS | h20_96gb=—, gb300=—, h200_sxm=—, gb200=—, ascend_950pr=—, mi355x=—, rtx_pro_5000=—, h800_sxm=—, b200_sxm=—, b300_sxm=—, ppu_m890p=—, l20=—, h100_sxm=—, rtx4090_48gb=—, ppu_m530=—, rtx4090=—, rtx_pro_6000=—, mi308x=—, ppu_m890l=—, rtx5090=— |
| TDP | 400 W | 500 W | 1400 W | 700 W | 1200 W | 600 W | 750 W | 250 W | 700 W | 1000 W | 1400 W | 1000 W | 275 W | 700 W | 450 W | 450 W | 450 W | 600 W | 650 W | 850 W | 575 W | h20_96gb=1.25×, gb300=3.50×, h200_sxm=1.75×, gb200=3.00×, ascend_950pr=1.50×, mi355x=1.88×, rtx_pro_5000=0.62×, h800_sxm=1.75×, b200_sxm=2.50×, b300_sxm=3.50×, ppu_m890p=2.50×, l20=0.69×, h100_sxm=1.75×, rtx4090_48gb=1.12×, ppu_m530=1.12×, rtx4090=1.12×, rtx_pro_6000=1.50×, mi308x=1.62×, ppu_m890l=2.12×, rtx5090=1.44× |
| SM 架构版本 | 90 | 90 | 103 | 90 | 100 | 0 | 0 | 100 | 90 | 100 | 103 | 0 | 89 | 90 | 89 | 0 | 89 | 100 | 0 | 0 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 150 GB/s | 538 GB/s | 48 GB/s | 200 GB/s | 900 GB/s | 900 GB/s | 800 GB/s | 25 GB/s | 450 GB/s | 28 GB/s | 400 GB/s | 28 GB/s | 48 GB/s | 448 GB/s | 800 GB/s | 48 GB/s | h20_96gb=1.00×, gb300=2.00×, h200_sxm=1.00×, gb200=2.00×, ascend_950pr=0.33×, mi355x=1.19×, rtx_pro_5000=0.11×, h800_sxm=0.44×, b200_sxm=2.00×, b300_sxm=2.00×, ppu_m890p=1.78×, l20=0.06×, h100_sxm=1.00×, rtx4090_48gb=0.06×, ppu_m530=0.89×, rtx4090=0.06×, rtx_pro_6000=0.11×, mi308x=1.00×, ppu_m890l=1.78×, rtx5090=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 100 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | h20_96gb=1.00×, gb300=18.00×, h200_sxm=1.00×, gb200=18.00×, ascend_950pr=1.00×, mi355x=1.00×, rtx_pro_5000=1.00×, h800_sxm=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, ppu_m890p=16.00×, l20=1.00×, h100_sxm=1.00×, rtx4090_48gb=1.00×, ppu_m530=8.00×, rtx4090=1.00×, rtx_pro_6000=1.00×, mi308x=1.00×, ppu_m890l=16.00×, rtx5090=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | fullmesh | pcie | nvswitch | nvswitch | nvswitch | icn_switch | pcie | nvswitch | pcie | icn_switch | pcie | pcie | fullmesh | icn_switch | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | h20_96gb=1.00×, gb300=1.00×, h200_sxm=1.00×, gb200=1.00×, ascend_950pr=1.00×, mi355x=1.00×, rtx_pro_5000=1.00×, h800_sxm=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, ppu_m890p=2.00×, l20=0.50×, h100_sxm=1.00×, rtx4090_48gb=0.50×, ppu_m530=2.00×, rtx4090=0.50×, rtx_pro_6000=1.00×, mi308x=1.00×, ppu_m890l=2.00×, rtx5090=1.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | gb300 | h200_sxm | gb200 | ascend_950pr | mi355x | rtx_pro_5000 | h800_sxm | b200_sxm | b300_sxm | ppu_m890p | l20 | h100_sxm | rtx4090_48gb | ppu_m530 | rtx4090 | rtx_pro_6000 | mi308x | ppu_m890l | rtx5090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **71** | **1** | **71** | **1** | **60** | **1** | **1** | **61** | **61** | **28** | **1** | **1** | **1** | **15** | **1** | **1** | **1** | **28** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 8 | 4544 | 8 | 4544 | 4 | 480 | 8 | 8 | 488 | 488 | 1792 | 8 | 8 | 8 | 960 | 8 | 8 | 8 | 1792 | 8 | — |
| 单 decode step 延时(= TPOT) | 19.894 ms | 19.894 ms | 49.436 ms | 17.185 ms | 49.436 ms | 33.704 ms | 49.908 ms | 40.325 ms | 24.098 ms | 49.791 ms | 49.791 ms | 49.245 ms | 90.375 ms | 24.052 ms | 77.682 ms | 48.639 ms | 77.682 ms | 34.219 ms | 15.685 ms | 49.245 ms | 30.560 ms | h20_96gb=1.00×, gb300=2.48×, h200_sxm=0.86×, gb200=2.48×, ascend_950pr=1.69×, mi355x=2.51×, rtx_pro_5000=2.03×, h800_sxm=1.21×, b200_sxm=2.50×, b300_sxm=2.50×, ppu_m890p=2.48×, l20=4.54×, h100_sxm=1.21×, rtx4090_48gb=3.90×, ppu_m530=2.44×, rtx4090=3.90×, rtx_pro_6000=1.72×, mi308x=0.79×, ppu_m890l=2.48×, rtx5090=1.54×  (越低越好) |
| tokens/s/gpu | 50.266 | 50.266 | 1436.205 | 58.189 | 1436.205 | 29.670 | 1202.204 | 24.798 | 41.498 | 1225.125 | 1225.125 | 568.590 | 11.065 | 41.576 | 12.873 | 308.392 | 12.873 | 29.224 | 63.753 | 568.590 | 32.722 | h20_96gb=1.00×, gb300=28.57×, h200_sxm=1.16×, gb200=28.57×, ascend_950pr=0.59×, mi355x=23.92×, rtx_pro_5000=0.49×, h800_sxm=0.83×, b200_sxm=24.37×, b300_sxm=24.37×, ppu_m890p=11.31×, l20=0.22×, h100_sxm=0.83×, rtx4090_48gb=0.26×, ppu_m530=6.14×, rtx4090=0.26×, rtx_pro_6000=0.58×, mi308x=1.27×, ppu_m890l=11.31×, rtx5090=0.65×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.178 ms | 0.178 ms | 0.291 ms | 0.027 ms | 0.406 ms | 0.035 ms | 0.340 ms | 0.052 ms | 0.027 ms | 0.387 ms | 0.284 ms | 0.963 ms | 0.110 ms | 0.027 ms | 0.080 ms | 0.872 ms | 0.080 ms | 0.029 ms | 0.130 ms | 1.044 ms | 0.034 ms | h20_96gb=1.00×, gb300=1.63×, h200_sxm=0.15×, gb200=2.28×, ascend_950pr=0.20×, mi355x=1.91×, rtx_pro_5000=0.29×, h800_sxm=0.15×, b200_sxm=2.17×, b300_sxm=1.59×, ppu_m890p=5.41×, l20=0.62×, h100_sxm=0.15×, rtx4090_48gb=0.45×, ppu_m530=4.90×, rtx4090=0.45×, rtx_pro_6000=0.16×, mi308x=0.73×, ppu_m890l=5.86×, rtx5090=0.19×  (越低越好) |
| Σ sol_mem(SDK 口径) | 6.461 ms | 6.461 ms | 10.751 ms | 5.523 ms | 10.751 ms | 9.909 ms | 15.312 ms | 12.010 ms | 7.936 ms | 14.776 ms | 14.776 ms | 8.579 ms | 31.023 ms | 7.902 ms | 26.608 ms | 10.771 ms | 26.608 ms | 10.148 ms | 5.005 ms | 8.579 ms | 9.032 ms | h20_96gb=1.00×, gb300=1.66×, h200_sxm=0.85×, gb200=1.66×, ascend_950pr=1.53×, mi355x=2.37×, rtx_pro_5000=1.86×, h800_sxm=1.23×, b200_sxm=2.29×, b300_sxm=2.29×, ppu_m890p=1.33×, l20=4.80×, h100_sxm=1.22×, rtx4090_48gb=4.12×, ppu_m530=1.67×, rtx4090=4.12×, rtx_pro_6000=1.57×, mi308x=0.77×, ppu_m890l=1.33×, rtx5090=1.40×  (越低越好) |
| MFU | 1.90 % | 1.90 % | 1.92 % | 0.33 % | 2.68 % | 0.26 % | 1.67 % | 0.32 % | 0.24 % | 1.95 % | 1.43 % | 7.81 % | 0.27 % | 0.24 % | 0.23 % | 5.78 % | 0.23 % | 0.20 % | 1.72 % | 8.47 % | 0.27 % | h20_96gb=1.00×, gb300=1.01×, h200_sxm=0.17×, gb200=1.41×, ascend_950pr=0.14×, mi355x=0.88×, rtx_pro_5000=0.17×, h800_sxm=0.12×, b200_sxm=1.03×, b300_sxm=0.75×, ppu_m890p=4.11×, l20=0.14×, h100_sxm=0.13×, rtx4090_48gb=0.12×, ppu_m530=3.04×, rtx4090=0.12×, rtx_pro_6000=0.11×, mi308x=0.91×, ppu_m890l=4.45×, rtx5090=0.14×  (越高越好) |
| MBU | 69.01 % | 69.01 % | 71.00 % | 67.44 % | 71.00 % | 72.49 % | 75.16 % | 72.90 % | 70.80 % | 74.54 % | 74.54 % | 69.58 % | 76.78 % | 70.78 % | 76.36 % | 71.37 % | 76.36 % | 71.74 % | 66.39 % | 69.58 % | 70.83 % | h20_96gb=1.00×, gb300=1.03×, h200_sxm=0.98×, gb200=1.03×, ascend_950pr=1.05×, mi355x=1.09×, rtx_pro_5000=1.06×, h800_sxm=1.03×, b200_sxm=1.08×, b300_sxm=1.08×, ppu_m890p=1.01×, l20=1.11×, h100_sxm=1.03×, rtx4090_48gb=1.11×, ppu_m530=1.03×, rtx4090=1.11×, rtx_pro_6000=1.04×, mi308x=0.96×, ppu_m890l=1.01×, rtx5090=1.03×  (越高越好) |
| 显存合计 / 容量 | 214.4 / 141 GiB (❌ OOM) | 214.4 / 96 GiB (❌ OOM) | 50.3 / 278 GiB (✅) | 214.4 / 141 GiB (❌ OOM) | 50.3 / 185 GiB (✅) | 229.0 / 128 GiB (❌ OOM) | 137.2 / 288 GiB (✅) | 127.7 / 72 GiB (❌ OOM) | 214.4 / 80 GiB (❌ OOM) | 137.3 / 180 GiB (✅) | 137.3 / 288 GiB (✅) | 43.3 / 144 GiB (✅) | 214.4 / 48 GiB (❌ OOM) | 214.4 / 80 GiB (❌ OOM) | 214.4 / 48 GiB (❌ OOM) | 41.2 / 64 GiB (✅) | 214.4 / 24 GiB (❌ OOM) | 127.7 / 96 GiB (❌ OOM) | 214.4 / 192 GiB (❌ OOM) | 43.3 / 96 GiB (✅) | 127.7 / 32 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | gb300 | h200_sxm | gb200 | ascend_950pr | mi355x | rtx_pro_5000 | h800_sxm | b200_sxm | b300_sxm | ppu_m890p | l20 | h100_sxm | rtx4090_48gb | ppu_m530 | rtx4090 | rtx_pro_6000 | mi308x | ppu_m890l | rtx5090 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | — | — | max_bs=71  TPOT=49.44ms  tok/s/gpu=1436.2 | — | max_bs=71  TPOT=49.44ms  tok/s/gpu=1436.2 | — | max_bs=60  TPOT=49.91ms  tok/s/gpu=1202.2 | — | — | max_bs=61  TPOT=49.79ms  tok/s/gpu=1225.1 | max_bs=61  TPOT=49.79ms  tok/s/gpu=1225.1 | max_bs=28  TPOT=49.24ms  tok/s/gpu=568.6 | — | — | — | max_bs=15  TPOT=48.64ms  tok/s/gpu=308.4 | — | — | — | max_bs=28  TPOT=49.24ms  tok/s/gpu=568.6 | — |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | gb300 | h200_sxm | gb200 | ascend_950pr | mi355x | rtx_pro_5000 | h800_sxm | b200_sxm | b300_sxm | ppu_m890p | l20 | h100_sxm | rtx4090_48gb | ppu_m530 | rtx4090 | rtx_pro_6000 | mi308x | ppu_m890l | rtx5090 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 7.374 ms | 7.374 ms | 2.484 ms | 6.299 ms | 2.484 ms | 10.629 ms | 17.046 ms | 12.653 ms | 9.025 ms | 17.046 ms | 17.046 ms | 5.050 ms | 34.992 ms | 9.025 ms | 29.993 ms | 7.121 ms | 29.993 ms | 10.649 ms | 5.704 ms | 5.050 ms | 9.448 ms | 0.000 ms | 1.00× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 ms | 0.646 ms | 11.590 ms | 0.646 ms | 11.590 ms | 0.652 ms | 2.268 ms | 1.106 ms | 0.692 ms | 1.716 ms | 1.716 ms | 5.752 ms | 1.562 ms | 0.646 ms | 1.460 ms | 6.119 ms | 1.460 ms | 1.106 ms | 0.643 ms | 5.752 ms | 1.106 ms | 0.000 ms | 1.00× |
| GEMM | 0.973 ms | 0.973 ms | 0.660 ms | 0.875 ms | 0.660 ms | 2.016 ms | 0.658 ms | 2.342 ms | 1.122 ms | 0.658 ms | 0.658 ms | 1.122 ms | 3.474 ms | 1.122 ms | 3.021 ms | 1.455 ms | 3.021 ms | 2.019 ms | 0.822 ms | 1.122 ms | 1.826 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 0.370 ms | 0.370 ms | 0.408 ms | 0.370 ms | 0.408 ms | 0.372 ms | 0.402 ms | 0.372 ms | 0.370 ms | 0.402 ms | 0.402 ms | 0.405 ms | 0.374 ms | 0.370 ms | 0.373 ms | 0.396 ms | 0.373 ms | 0.372 ms | 0.370 ms | 0.405 ms | 0.371 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **50.3**,`h20_96gb` = **50.3**,后者高 **1.00×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| MoE 计算 | 7.374  (78.8%) | 7.374  (78.8%) |
| GEMM | 0.973  (10.4%) | 0.973  (10.4%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646  (6.9%) | 0.646  (6.9%) |
| Elementwise / Norm | 0.370  (4.0%) | 0.370  (4.0%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **7.37 ms**,占 79%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 7.37 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **0.97 ms**,占 10%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 0.97 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **0.65 ms**,占 7%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 0.65 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **19.894 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.363 ms |
| TPOT(decode 平均每 token) | 19.894 ms |
| tokens/s/gpu | 50.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.178 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.461 ms |
| MFU(Σ sol_math / 每步实测) | 1.90% |
| MBU(Σ sol_mem / 每步实测)  | 69.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.39** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.374 | 78.8% | 7 |
| GEMM | 0.973 | 10.4% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 6.9% | 14 |
| Elementwise / Norm | 0.370 | 4.0% | 28 |
| **合计** | **9.363** | 100.0% | 77 |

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
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00116383` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00232428` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00232428` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00149573` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **19.894 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.363 ms |
| TPOT(decode 平均每 token) | 19.894 ms |
| tokens/s/gpu | 50.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.178 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.461 ms |
| MFU(Σ sol_math / 每步实测) | 1.90% |
| MBU(Σ sol_mem / 每步实测)  | 69.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.39** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.374 | 78.8% | 7 |
| GEMM | 0.973 | 10.4% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 6.9% | 14 |
| Elementwise / Norm | 0.370 | 4.0% | 28 |
| **合计** | **9.363** | 100.0% | 77 |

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
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00116383` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00232428` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00232428` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00149573` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**71**
- **全局 batch**(DP=1 × per-DP):**71**

### 在 max_bs=71 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.436 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.23 |
| **tokens/s/gpu(单卡吞吐)** | **1436.2** |
| tokens/s(整集群 / 单 decode worker) | 91917.1 |
| seq/s(请求速率) | 461.895 |
| seq/s/gpu | 7.2170 |

### 在 max_bs=71 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 10.88 |
| 激活 activations | 0.64 |
| NCCL / 其他       | 4.20 |
| **合计**          | **50.28** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=71 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=71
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
| 单 decode step 延时(= TPOT) | **49.436 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.142 ms |
| TPOT(decode 平均每 token) | 49.436 ms |
| tokens/s/gpu | 1436.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.291 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.751 ms |
| MFU(Σ sol_math / 每步实测) | 1.92% |
| MBU(Σ sol_mem / 每步实测)  | 71.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 10.88 |
| 激活 activations  | 0.64 |
| NCCL / 其他        | 4.20 |
| **合计**           | **50.28** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 11.590 | 76.5% | 16 |
| MoE 计算 | 2.484 | 16.4% | 8 |
| GEMM | 0.660 | 4.4% | 32 |
| Elementwise / Norm | 0.408 | 2.7% | 32 |
| **合计** | **15.142** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0402755` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0766901` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0766901` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0510485` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **17.185 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 8.190 ms |
| TPOT(decode 平均每 token) | 17.185 ms |
| tokens/s/gpu | 58.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.027 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 5.523 ms |
| MFU(Σ sol_math / 每步实测) | 0.33% |
| MBU(Σ sol_mem / 每步实测)  | 67.44% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.39** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.299 | 76.9% | 7 |
| GEMM | 0.875 | 10.7% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 7.9% | 14 |
| Elementwise / Norm | 0.370 | 4.5% | 28 |
| **合计** | **8.190** | 100.0% | 77 |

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
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000994318` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00198617` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00198617` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00127796` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**71**
- **全局 batch**(DP=1 × per-DP):**71**

### 在 max_bs=71 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.436 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.23 |
| **tokens/s/gpu(单卡吞吐)** | **1436.2** |
| tokens/s(整集群 / 单 decode worker) | 91917.1 |
| seq/s(请求速率) | 461.895 |
| seq/s/gpu | 7.2170 |

### 在 max_bs=71 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 10.88 |
| 激活 activations | 0.64 |
| NCCL / 其他       | 4.20 |
| **合计**          | **50.28** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=71 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=71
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
| 单 decode step 延时(= TPOT) | **49.436 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.142 ms |
| TPOT(decode 平均每 token) | 49.436 ms |
| tokens/s/gpu | 1436.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.406 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.751 ms |
| MFU(Σ sol_math / 每步实测) | 2.68% |
| MBU(Σ sol_mem / 每步实测)  | 71.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 10.88 |
| 激活 activations  | 0.64 |
| NCCL / 其他        | 4.20 |
| **合计**           | **50.28** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 11.590 | 76.5% | 16 |
| MoE 计算 | 2.484 | 16.4% | 8 |
| GEMM | 0.660 | 4.4% | 32 |
| Elementwise / Norm | 0.408 | 2.7% | 32 |
| **合计** | **15.142** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0402755` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0766901` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0766901` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0510485` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **33.704 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 13.669 ms |
| TPOT(decode 平均每 token) | 33.704 ms |
| tokens/s/gpu | 29.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.035 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.909 ms |
| MFU(Σ sol_math / 每步实测) | 0.26% |
| MBU(Σ sol_mem / 每步实测)  | 72.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 224.55 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **229.00** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 10.629 | 77.8% | 7 |
| GEMM | 2.016 | 14.7% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.652 | 4.8% | 14 |
| Elementwise / Norm | 0.372 | 2.7% | 28 |
| **合计** | **13.669** | 100.0% | 77 |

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
| `tc_flops_float16` | `425,000,000,000,000` |
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00297556` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00592906` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00592906` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00382166` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**60**
- **全局 batch**(DP=1 × per-DP):**60**

### 在 max_bs=60 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.908 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.04 |
| **tokens/s/gpu(单卡吞吐)** | **1202.2** |
| tokens/s(整集群 / 单 decode worker) | 9617.6 |
| seq/s(请求速率) | 48.330 |
| seq/s/gpu | 6.0410 |

### 在 max_bs=60 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 9.20 |
| 激活 activations | 0.54 |
| NCCL / 其他       | 4.20 |
| **合计**          | **137.16** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=60 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=60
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
| 单 decode step 延时(= TPOT) | **49.908 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 20.374 ms |
| TPOT(decode 平均每 token) | 49.908 ms |
| tokens/s/gpu | 1202.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.340 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.312 ms |
| MFU(Σ sol_math / 每步实测) | 1.67% |
| MBU(Σ sol_mem / 每步实测)  | 75.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 9.20 |
| 激活 activations  | 0.54 |
| NCCL / 其他        | 4.20 |
| **合计**           | **137.16** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 17.046 | 83.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.268 | 11.1% | 16 |
| GEMM | 0.658 | 3.2% | 32 |
| Elementwise / Norm | 0.402 | 2.0% | 32 |
| **合计** | **20.374** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0343032` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0657856` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0657856` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0435703` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **40.325 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.474 ms |
| TPOT(decode 平均每 token) | 40.325 ms |
| tokens/s/gpu | 24.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.052 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.010 ms |
| MFU(Σ sol_math / 每步实测) | 0.32% |
| MBU(Σ sol_mem / 每步实测)  | 72.90% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **127.68** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 12.653 | 76.8% | 7 |
| GEMM | 2.342 | 14.2% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.106 | 6.7% | 14 |
| Elementwise / Norm | 0.372 | 2.3% | 28 |
| **合计** | **16.474** | 100.0% | 77 |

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
| `tc_flops_float16` | `274,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00353982` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00704846` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00704846` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00454545` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **24.098 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.209 ms |
| TPOT(decode 平均每 token) | 24.098 ms |
| tokens/s/gpu | 41.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.027 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.936 ms |
| MFU(Σ sol_math / 每步实测) | 0.24% |
| MBU(Σ sol_mem / 每步实测)  | 70.80% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.39** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 9.025 | 80.5% | 7 |
| GEMM | 1.122 | 10.0% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.692 | 6.2% | 14 |
| Elementwise / Norm | 0.370 | 3.3% | 28 |
| **合计** | **11.209** | 100.0% | 77 |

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
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `200,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00142393` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0028428` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0028428` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00182983` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**61**
- **全局 batch**(DP=1 × per-DP):**61**

### 在 max_bs=61 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.791 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.08 |
| **tokens/s/gpu(单卡吞吐)** | **1225.1** |
| tokens/s(整集群 / 单 decode worker) | 9801.0 |
| seq/s(请求速率) | 49.251 |
| seq/s/gpu | 6.1560 |

### 在 max_bs=61 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 9.35 |
| 激活 activations | 0.55 |
| NCCL / 其他       | 4.20 |
| **合计**          | **137.32** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=61 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=61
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
| 单 decode step 延时(= TPOT) | **49.791 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 19.824 ms |
| TPOT(decode 平均每 token) | 49.791 ms |
| tokens/s/gpu | 1225.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.387 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.776 ms |
| MFU(Σ sol_math / 每步实测) | 1.95% |
| MBU(Σ sol_mem / 每步实测)  | 74.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 9.35 |
| 激活 activations  | 0.55 |
| NCCL / 其他        | 4.20 |
| **合计**           | **137.32** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 17.046 | 86.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.716 | 8.7% | 16 |
| GEMM | 0.658 | 3.3% | 32 |
| Elementwise / Norm | 0.402 | 2.0% | 32 |
| **合计** | **19.824** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.03485` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0667905` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0667905` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0442563` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**61**
- **全局 batch**(DP=1 × per-DP):**61**

### 在 max_bs=61 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.791 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.08 |
| **tokens/s/gpu(单卡吞吐)** | **1225.1** |
| tokens/s(整集群 / 单 decode worker) | 9801.0 |
| seq/s(请求速率) | 49.251 |
| seq/s/gpu | 6.1560 |

### 在 max_bs=61 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 9.35 |
| 激活 activations | 0.55 |
| NCCL / 其他       | 4.20 |
| **合计**          | **137.32** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=61 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=61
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
| 单 decode step 延时(= TPOT) | **49.791 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 19.824 ms |
| TPOT(decode 平均每 token) | 49.791 ms |
| tokens/s/gpu | 1225.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.284 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.776 ms |
| MFU(Σ sol_math / 每步实测) | 1.43% |
| MBU(Σ sol_mem / 每步实测)  | 74.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 9.35 |
| 激活 activations  | 0.55 |
| NCCL / 其他        | 4.20 |
| **合计**           | **137.32** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 17.046 | 86.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.716 | 8.7% | 16 |
| GEMM | 0.658 | 3.3% | 32 |
| Elementwise / Norm | 0.402 | 2.0% | 32 |
| **合计** | **19.824** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.03485` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0667905` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0667905` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0442563` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**28**
- **全局 batch**(DP=1 × per-DP):**28**

### 在 max_bs=28 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.245 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.31 |
| **tokens/s/gpu(单卡吞吐)** | **568.6** |
| tokens/s(整集群 / 单 decode worker) | 36389.7 |
| seq/s(请求速率) | 182.863 |
| seq/s/gpu | 2.8570 |

### 在 max_bs=28 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 4.29 |
| 激活 activations | 0.25 |
| NCCL / 其他       | 4.20 |
| **合计**          | **43.30** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=28 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=28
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
| 单 decode step 延时(= TPOT) | **49.245 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.329 ms |
| TPOT(decode 平均每 token) | 49.245 ms |
| tokens/s/gpu | 568.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.963 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8.579 ms |
| MFU(Σ sol_math / 每步实测) | 7.81% |
| MBU(Σ sol_mem / 每步实测)  | 69.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 4.29 |
| 激活 activations  | 0.25 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.30** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.752 | 46.7% | 16 |
| MoE 计算 | 5.050 | 41.0% | 8 |
| GEMM | 1.122 | 9.1% | 32 |
| Elementwise / Norm | 0.405 | 3.3% | 32 |
| **合计** | **12.329** | 100.0% | 88 |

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
| `tc_flops_float16` | `415,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0375086` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0716575` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0716575` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0475879` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **90.375 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.403 ms |
| TPOT(decode 平均每 token) | 90.375 ms |
| tokens/s/gpu | 11.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.110 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.023 ms |
| MFU(Σ sol_math / 每步实测) | 0.27% |
| MBU(Σ sol_mem / 每步实测)  | 76.78% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.39** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 34.992 | 86.6% | 7 |
| GEMM | 3.474 | 8.6% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.562 | 3.9% | 14 |
| Elementwise / Norm | 0.374 | 0.9% | 28 |
| **合计** | **40.403** | 100.0% | 77 |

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
| `tc_flops_float16` | `239,000,000,000,000` |
| `p2p_bw_Bps` | `25,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_fp8` | `478,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00549289` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0109109` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0109109` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00704846` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **24.052 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.164 ms |
| TPOT(decode 平均每 token) | 24.052 ms |
| tokens/s/gpu | 41.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.027 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.902 ms |
| MFU(Σ sol_math / 每步实测) | 0.24% |
| MBU(Σ sol_mem / 每步实测)  | 70.78% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.39** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 9.025 | 80.8% | 7 |
| GEMM | 1.122 | 10.1% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 5.8% | 14 |
| Elementwise / Norm | 0.370 | 3.3% | 28 |
| **合计** | **11.164** | 100.0% | 77 |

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
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00142393` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0028428` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0028428` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00182983` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **77.682 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 34.848 ms |
| TPOT(decode 平均每 token) | 77.682 ms |
| tokens/s/gpu | 12.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.080 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.608 ms |
| MFU(Σ sol_math / 每步实测) | 0.23% |
| MBU(Σ sol_mem / 每步实测)  | 76.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.39** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 29.993 | 86.1% | 7 |
| GEMM | 3.021 | 8.7% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.460 | 4.2% | 14 |
| Elementwise / Norm | 0.373 | 1.1% | 28 |
| **合计** | **34.848** | 100.0% | 77 |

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
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00937042` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00937042` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00604915` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**15**
- **全局 batch**(DP=1 × per-DP):**15**

### 在 max_bs=15 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.639 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.56 |
| **tokens/s/gpu(单卡吞吐)** | **308.4** |
| tokens/s(整集群 / 单 decode worker) | 19737.1 |
| seq/s(请求速率) | 99.181 |
| seq/s/gpu | 1.5500 |

### 在 max_bs=15 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 2.30 |
| 激活 activations | 0.13 |
| NCCL / 其他       | 4.20 |
| **合计**          | **41.19** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=15 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=15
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
| 单 decode step 延时(= TPOT) | **48.639 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.092 ms |
| TPOT(decode 平均每 token) | 48.639 ms |
| tokens/s/gpu | 308.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.872 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.771 ms |
| MFU(Σ sol_math / 每步实测) | 5.78% |
| MBU(Σ sol_mem / 每步实测)  | 71.37% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 2.30 |
| 激活 activations  | 0.13 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.19** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.121 | 47.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.119 | 40.5% | 16 |
| GEMM | 1.455 | 9.6% | 32 |
| Elementwise / Norm | 0.396 | 2.6% | 32 |
| **合计** | **15.092** | 100.0% | 88 |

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
| `tc_flops_float16` | `246,000,000,000,000` |
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0287918` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0555831` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0555831` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0366412` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **77.682 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 34.848 ms |
| TPOT(decode 平均每 token) | 77.682 ms |
| tokens/s/gpu | 12.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.080 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.608 ms |
| MFU(Σ sol_math / 每步实测) | 0.23% |
| MBU(Σ sol_mem / 每步实测)  | 76.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.39** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 29.993 | 86.1% | 7 |
| GEMM | 3.021 | 8.7% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.460 | 4.2% | 14 |
| Elementwise / Norm | 0.373 | 1.1% | 28 |
| **合计** | **34.848** | 100.0% | 77 |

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
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00937042` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00937042` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00604915` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **34.219 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.146 ms |
| TPOT(decode 平均每 token) | 34.219 ms |
| tokens/s/gpu | 29.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.029 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.148 ms |
| MFU(Σ sol_math / 每步实测) | 0.20% |
| MBU(Σ sol_mem / 每步实测)  | 71.74% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **127.68** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 10.649 | 75.3% | 7 |
| GEMM | 2.019 | 14.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.106 | 7.8% | 14 |
| Elementwise / Norm | 0.372 | 2.6% | 28 |
| **合计** | **14.146** | 100.0% | 77 |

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
| `tc_flops_float16` | `468,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00298113` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00594012` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00594012` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0038288` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **15.685 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 7.539 ms |
| TPOT(decode 平均每 token) | 15.685 ms |
| tokens/s/gpu | 63.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.130 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 5.005 ms |
| MFU(Σ sol_math / 每步实测) | 1.72% |
| MBU(Σ sol_mem / 每步实测)  | 66.39% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.39** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.704 | 75.7% | 7 |
| GEMM | 0.822 | 10.9% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.643 | 8.5% | 14 |
| Elementwise / Norm | 0.370 | 4.9% | 28 |
| **合计** | **7.539** | 100.0% | 77 |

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
| `tc_flops_float16` | `203,000,000,000,000` |
| `p2p_bw_Bps` | `448000.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |
| `tc_flops_fp8` | `406,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00090062` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00179921` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00179921` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00115757` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**28**
- **全局 batch**(DP=1 × per-DP):**28**

### 在 max_bs=28 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.245 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.31 |
| **tokens/s/gpu(单卡吞吐)** | **568.6** |
| tokens/s(整集群 / 单 decode worker) | 36389.7 |
| seq/s(请求速率) | 182.863 |
| seq/s/gpu | 2.8570 |

### 在 max_bs=28 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 4.29 |
| 激活 activations | 0.25 |
| NCCL / 其他       | 4.20 |
| **合计**          | **43.30** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=28 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=28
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
| 单 decode step 延时(= TPOT) | **49.245 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.329 ms |
| TPOT(decode 平均每 token) | 49.245 ms |
| tokens/s/gpu | 568.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.044 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8.579 ms |
| MFU(Σ sol_math / 每步实测) | 8.47% |
| MBU(Σ sol_mem / 每步实测)  | 69.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 4.29 |
| 激活 activations  | 0.25 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.30** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.752 | 46.7% | 16 |
| MoE 计算 | 5.050 | 41.0% | 8 |
| GEMM | 1.122 | 9.1% | 32 |
| Elementwise / Norm | 0.405 | 3.3% | 32 |
| **合计** | **12.329** | 100.0% | 88 |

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
| `tc_flops_float16` | `383,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0375086` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0716575` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0716575` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0475879` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **30.560 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.751 ms |
| TPOT(decode 平均每 token) | 30.560 ms |
| tokens/s/gpu | 32.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.034 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.032 ms |
| MFU(Σ sol_math / 每步实测) | 0.27% |
| MBU(Σ sol_mem / 每步实测)  | 70.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **127.68** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 9.448 | 74.1% | 7 |
| GEMM | 1.826 | 14.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.106 | 8.7% | 14 |
| Elementwise / Norm | 0.371 | 2.9% | 28 |
| **合计** | **12.751** | 100.0% | 77 |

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
| `tc_flops_float16` | `419,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00264603` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00527462` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00527462` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00339883` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b200_sxm | gb200 | ascend_950pr | b300_sxm | mi355x | ppu_m890l | rtx_pro_6000 | h20_96gb | rtx_pro_5000 | ppu_m530 | gb300 | l20 | h800_sxm | h200_sxm | ppu_m890p | rtx4090_48gb | rtx5090 | h100_sxm | mi308x | rtx4090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 180 GiB | 185 GiB | 128 GiB | 288 GiB | 288 GiB | 96 GiB | 96 GiB | 96 GiB | 72 GiB | 64 GiB | 278 GiB | 48 GiB | 80 GiB | 141 GiB | 144 GiB | 48 GiB | 32 GiB | 80 GiB | 192 GiB | 24 GiB | b200_sxm=1.28×, gb200=1.31×, ascend_950pr=0.91×, b300_sxm=2.04×, mi355x=2.04×, ppu_m890l=0.68×, rtx_pro_6000=0.68×, h20_96gb=0.68×, rtx_pro_5000=0.51×, ppu_m530=0.45×, gb300=1.97×, l20=0.34×, h800_sxm=0.57×, h200_sxm=1.00×, ppu_m890p=1.02×, rtx4090_48gb=0.34×, rtx5090=0.23×, h100_sxm=0.57×, mi308x=1.36×, rtx4090=0.17× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 1.6 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 1.6 TB/s | 4.1 TB/s | 1.3 TB/s | 2.4 TB/s | 8.0 TB/s | 0.9 TB/s | 3.4 TB/s | 4.8 TB/s | 3.4 TB/s | 1.0 TB/s | 1.8 TB/s | 3.4 TB/s | 5.3 TB/s | 1.0 TB/s | b200_sxm=1.95×, gb200=1.95×, ascend_950pr=0.39×, b300_sxm=1.95×, mi355x=1.95×, ppu_m890l=0.83×, rtx_pro_6000=0.39×, h20_96gb=1.00×, rtx_pro_5000=0.33×, ppu_m530=0.59×, gb300=1.95×, l20=0.21×, h800_sxm=0.82×, h200_sxm=1.17×, ppu_m890p=0.83×, rtx4090_48gb=0.25×, rtx5090=0.44×, h100_sxm=0.82×, mi308x=1.29×, rtx4090=0.25× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 425 TFLOPS | 2250 TFLOPS | 2517 TFLOPS | 383 TFLOPS | 468 TFLOPS | 148 TFLOPS | 274 TFLOPS | 246 TFLOPS | 2500 TFLOPS | 239 TFLOPS | 989 TFLOPS | 989 TFLOPS | 415 TFLOPS | 330 TFLOPS | 419 TFLOPS | 989 TFLOPS | 203 TFLOPS | 330 TFLOPS | b200_sxm=15.20×, gb200=16.89×, ascend_950pr=2.87×, b300_sxm=15.20×, mi355x=17.00×, ppu_m890l=2.59×, rtx_pro_6000=3.16×, h20_96gb=1.00×, rtx_pro_5000=1.85×, ppu_m530=1.66×, gb300=16.89×, l20=1.61×, h800_sxm=6.68×, h200_sxm=6.68×, ppu_m890p=2.80×, rtx4090_48gb=2.23×, rtx5090=2.83×, h100_sxm=6.68×, mi308x=1.37×, rtx4090=2.23× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 800 TFLOPS | 4500 TFLOPS | 5033 TFLOPS | 766 TFLOPS | 1000 TFLOPS | 296 TFLOPS | 549 TFLOPS | 491 TFLOPS | 5000 TFLOPS | 478 TFLOPS | 1979 TFLOPS | 1978 TFLOPS | 830 TFLOPS | 661 TFLOPS | 838 TFLOPS | 1978 TFLOPS | 406 TFLOPS | 661 TFLOPS | b200_sxm=15.20×, gb200=16.89×, ascend_950pr=2.70×, b300_sxm=15.20×, mi355x=17.00×, ppu_m890l=2.59×, rtx_pro_6000=3.38×, h20_96gb=1.00×, rtx_pro_5000=1.85×, ppu_m530=1.66×, gb300=16.89×, l20=1.61×, h800_sxm=6.69×, h200_sxm=6.68×, ppu_m890p=2.80×, rtx4090_48gb=2.23×, rtx5090=2.83×, h100_sxm=6.68×, mi308x=1.37×, rtx4090=2.23× |
| FP4 TFLOPS | — | 9000 TFLOPS | 10000 TFLOPS | 1600 TFLOPS | 13125 TFLOPS | 10066 TFLOPS | 1532 TFLOPS | 2000 TFLOPS | — | 1098 TFLOPS | 982 TFLOPS | 15000 TFLOPS | — | — | — | 1660 TFLOPS | — | 1678 TFLOPS | — | — | — | b200_sxm=—, gb200=—, ascend_950pr=—, b300_sxm=—, mi355x=—, ppu_m890l=—, rtx_pro_6000=—, h20_96gb=—, rtx_pro_5000=—, ppu_m530=—, gb300=—, l20=—, h800_sxm=—, h200_sxm=—, ppu_m890p=—, rtx4090_48gb=—, rtx5090=—, h100_sxm=—, mi308x=—, rtx4090=— |
| TDP | 400 W | 1000 W | 1200 W | 600 W | 1400 W | 750 W | 850 W | 600 W | 500 W | 250 W | 450 W | 1400 W | 275 W | 700 W | 700 W | 1000 W | 450 W | 575 W | 700 W | 650 W | 450 W | b200_sxm=2.50×, gb200=3.00×, ascend_950pr=1.50×, b300_sxm=3.50×, mi355x=1.88×, ppu_m890l=2.12×, rtx_pro_6000=1.50×, h20_96gb=1.25×, rtx_pro_5000=0.62×, ppu_m530=1.12×, gb300=3.50×, l20=0.69×, h800_sxm=1.75×, h200_sxm=1.75×, ppu_m890p=2.50×, rtx4090_48gb=1.12×, rtx5090=1.44×, h100_sxm=1.75×, mi308x=1.62×, rtx4090=1.12× |
| SM 架构版本 | 90 | 100 | 100 | 0 | 103 | 0 | 0 | 100 | 90 | 100 | 0 | 103 | 89 | 90 | 90 | 0 | 89 | 100 | 90 | 0 | 89 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 4 | 8 | 8 | 64 | 8 | 8 | 8 | 64 | 4 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 900 GB/s | 150 GB/s | 900 GB/s | 538 GB/s | 800 GB/s | 48 GB/s | 450 GB/s | 48 GB/s | 400 GB/s | 900 GB/s | 25 GB/s | 200 GB/s | 450 GB/s | 800 GB/s | 28 GB/s | 48 GB/s | 450 GB/s | 448 GB/s | 28 GB/s | b200_sxm=2.00×, gb200=2.00×, ascend_950pr=0.33×, b300_sxm=2.00×, mi355x=1.19×, ppu_m890l=1.78×, rtx_pro_6000=0.11×, h20_96gb=1.00×, rtx_pro_5000=0.11×, ppu_m530=0.89×, gb300=2.00×, l20=0.06×, h800_sxm=0.44×, h200_sxm=1.00×, ppu_m890p=1.78×, rtx4090_48gb=0.06×, rtx5090=0.11×, h100_sxm=1.00×, mi308x=1.00×, rtx4090=0.06× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | b200_sxm=2.00×, gb200=18.00×, ascend_950pr=1.00×, b300_sxm=2.00×, mi355x=1.00×, ppu_m890l=16.00×, rtx_pro_6000=1.00×, h20_96gb=1.00×, rtx_pro_5000=1.00×, ppu_m530=8.00×, gb300=18.00×, l20=1.00×, h800_sxm=1.00×, h200_sxm=1.00×, ppu_m890p=16.00×, rtx4090_48gb=1.00×, rtx5090=1.00×, h100_sxm=1.00×, mi308x=1.00×, rtx4090=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | fullmesh | icn_switch | pcie | nvswitch | pcie | icn_switch | nvswitch | pcie | nvswitch | nvswitch | icn_switch | pcie | pcie | nvswitch | fullmesh | pcie | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | b200_sxm=2.00×, gb200=1.00×, ascend_950pr=1.00×, b300_sxm=2.00×, mi355x=1.00×, ppu_m890l=2.00×, rtx_pro_6000=1.00×, h20_96gb=1.00×, rtx_pro_5000=1.00×, ppu_m530=2.00×, gb300=1.00×, l20=0.50×, h800_sxm=1.00×, h200_sxm=1.00×, ppu_m890p=2.00×, rtx4090_48gb=0.50×, rtx5090=1.00×, h100_sxm=1.00×, mi308x=1.00×, rtx4090=0.50× |

## 端到端对比

| 指标 | h20 | b200_sxm | gb200 | ascend_950pr | b300_sxm | mi355x | ppu_m890l | rtx_pro_6000 | h20_96gb | rtx_pro_5000 | ppu_m530 | gb300 | l20 | h800_sxm | h200_sxm | ppu_m890p | rtx4090_48gb | rtx5090 | h100_sxm | mi308x | rtx4090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **49** | **60** | **1** | **49** | **48** | **23** | **1** | **1** | **1** | **13** | **60** | **1** | **1** | **1** | **23** | **1** | **1** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 392 | 3840 | 4 | 392 | 384 | 1472 | 8 | 8 | 8 | 832 | 3840 | 8 | 8 | 8 | 1472 | 8 | 8 | 8 | 8 | 8 | — |
| 单 decode step 延时(= TPOT) | 20.107 ms | 49.705 ms | 49.405 ms | 34.249 ms | 49.705 ms | 49.599 ms | 49.118 ms | 34.765 ms | 20.107 ms | 40.974 ms | 49.734 ms | 49.405 ms | 91.385 ms | 24.358 ms | 17.367 ms | 49.118 ms | 78.547 ms | 31.045 ms | 24.313 ms | 15.850 ms | 78.547 ms | b200_sxm=2.47×, gb200=2.46×, ascend_950pr=1.70×, b300_sxm=2.47×, mi355x=2.47×, ppu_m890l=2.44×, rtx_pro_6000=1.73×, h20_96gb=1.00×, rtx_pro_5000=2.04×, ppu_m530=2.47×, gb300=2.46×, l20=4.54×, h800_sxm=1.21×, h200_sxm=0.86×, ppu_m890p=2.44×, rtx4090_48gb=3.91×, rtx5090=1.54×, h100_sxm=1.21×, mi308x=0.79×, rtx4090=3.91×  (越低越好) |
| tokens/s/gpu | 49.735 | 985.819 | 1214.446 | 29.198 | 985.819 | 967.753 | 468.258 | 28.765 | 49.735 | 24.406 | 261.389 | 1214.446 | 10.943 | 41.054 | 57.580 | 468.258 | 12.731 | 32.211 | 41.131 | 63.091 | 12.731 | b200_sxm=19.82×, gb200=24.42×, ascend_950pr=0.59×, b300_sxm=19.82×, mi355x=19.46×, ppu_m890l=9.42×, rtx_pro_6000=0.58×, h20_96gb=1.00×, rtx_pro_5000=0.49×, ppu_m530=5.26×, gb300=24.42×, l20=0.22×, h800_sxm=0.83×, h200_sxm=1.16×, ppu_m890p=9.42×, rtx4090_48gb=0.26×, rtx5090=0.65×, h100_sxm=0.83×, mi308x=1.27×, rtx4090=0.26×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.178 ms | 0.311 ms | 0.343 ms | 0.035 ms | 0.228 ms | 0.272 ms | 0.857 ms | 0.029 ms | 0.178 ms | 0.052 ms | 0.756 ms | 0.246 ms | 0.110 ms | 0.027 ms | 0.027 ms | 0.791 ms | 0.080 ms | 0.034 ms | 0.027 ms | 0.130 ms | 0.080 ms | b200_sxm=1.75×, gb200=1.92×, ascend_950pr=0.20×, b300_sxm=1.28×, mi355x=1.53×, ppu_m890l=4.81×, rtx_pro_6000=0.16×, h20_96gb=1.00×, rtx_pro_5000=0.29×, ppu_m530=4.24×, gb300=1.38×, l20=0.62×, h800_sxm=0.15×, h200_sxm=0.15×, ppu_m890p=4.44×, rtx4090_48gb=0.45×, rtx5090=0.19×, h100_sxm=0.15×, mi308x=0.73×, rtx4090=0.45×  (越低越好) |
| Σ sol_mem(SDK 口径) | 6.461 ms | 14.599 ms | 9.391 ms | 9.909 ms | 14.599 ms | 15.024 ms | 7.876 ms | 10.148 ms | 6.461 ms | 12.010 ms | 10.212 ms | 9.391 ms | 31.023 ms | 7.936 ms | 5.523 ms | 7.876 ms | 26.608 ms | 9.032 ms | 7.902 ms | 5.005 ms | 26.608 ms | b200_sxm=2.26×, gb200=1.45×, ascend_950pr=1.53×, b300_sxm=2.26×, mi355x=2.33×, ppu_m890l=1.22×, rtx_pro_6000=1.57×, h20_96gb=1.00×, rtx_pro_5000=1.86×, ppu_m530=1.58×, gb300=1.45×, l20=4.80×, h800_sxm=1.23×, h200_sxm=0.85×, ppu_m890p=1.22×, rtx4090_48gb=4.12×, rtx5090=1.40×, h100_sxm=1.22×, mi308x=0.77×, rtx4090=4.12×  (越低越好) |
| MFU | 1.90 % | 1.59 % | 2.57 % | 0.26 % | 1.17 % | 1.36 % | 7.53 % | 0.20 % | 1.90 % | 0.32 % | 5.27 % | 1.85 % | 0.27 % | 0.24 % | 0.33 % | 6.95 % | 0.23 % | 0.27 % | 0.24 % | 1.72 % | 0.23 % | b200_sxm=0.83×, gb200=1.35×, ascend_950pr=0.14×, b300_sxm=0.61×, mi355x=0.71×, ppu_m890l=3.96×, rtx_pro_6000=0.11×, h20_96gb=1.00×, rtx_pro_5000=0.17×, ppu_m530=2.77×, gb300=0.97×, l20=0.14×, h800_sxm=0.12×, h200_sxm=0.17×, ppu_m890p=3.65×, rtx4090_48gb=0.12×, rtx5090=0.14×, h100_sxm=0.13×, mi308x=0.91×, rtx4090=0.12×  (越高越好) |
| MBU | 69.01 % | 74.53 % | 70.45 % | 72.49 % | 74.53 % | 75.03 % | 69.13 % | 71.74 % | 69.01 % | 72.90 % | 71.18 % | 70.45 % | 76.78 % | 70.80 % | 67.44 % | 69.13 % | 76.36 % | 70.83 % | 70.78 % | 66.39 % | 76.36 % | b200_sxm=1.08×, gb200=1.02×, ascend_950pr=1.05×, b300_sxm=1.08×, mi355x=1.09×, ppu_m890l=1.00×, rtx_pro_6000=1.04×, h20_96gb=1.00×, rtx_pro_5000=1.06×, ppu_m530=1.03×, gb300=1.02×, l20=1.11×, h800_sxm=1.03×, h200_sxm=0.98×, ppu_m890p=1.00×, rtx4090_48gb=1.11×, rtx5090=1.03×, h100_sxm=1.03×, mi308x=0.96×, rtx4090=1.11×  (越高越好) |
| 显存合计 / 容量 | 214.5 / 141 GiB (❌ OOM) | 141.9 / 180 GiB (✅) | 56.4 / 185 GiB (✅) | 229.1 / 128 GiB (❌ OOM) | 141.9 / 288 GiB (✅) | 141.6 / 288 GiB (✅) | 45.5 / 96 GiB (✅) | 127.8 / 96 GiB (❌ OOM) | 214.5 / 96 GiB (❌ OOM) | 127.8 / 72 GiB (❌ OOM) | 42.6 / 64 GiB (✅) | 56.4 / 278 GiB (✅) | 214.5 / 48 GiB (❌ OOM) | 214.5 / 80 GiB (❌ OOM) | 214.5 / 141 GiB (❌ OOM) | 45.5 / 144 GiB (✅) | 214.5 / 48 GiB (❌ OOM) | 127.8 / 32 GiB (❌ OOM) | 214.5 / 80 GiB (❌ OOM) | 214.5 / 192 GiB (❌ OOM) | 214.5 / 24 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | h20 | b200_sxm | gb200 | ascend_950pr | b300_sxm | mi355x | ppu_m890l | rtx_pro_6000 | h20_96gb | rtx_pro_5000 | ppu_m530 | gb300 | l20 | h800_sxm | h200_sxm | ppu_m890p | rtx4090_48gb | rtx5090 | h100_sxm | mi308x | rtx4090 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | — | max_bs=49  TPOT=49.70ms  tok/s/gpu=985.8 | max_bs=60  TPOT=49.41ms  tok/s/gpu=1214.4 | — | max_bs=49  TPOT=49.70ms  tok/s/gpu=985.8 | max_bs=48  TPOT=49.60ms  tok/s/gpu=967.8 | max_bs=23  TPOT=49.12ms  tok/s/gpu=468.3 | — | — | — | max_bs=13  TPOT=49.73ms  tok/s/gpu=261.4 | max_bs=60  TPOT=49.41ms  tok/s/gpu=1214.4 | — | — | — | max_bs=23  TPOT=49.12ms  tok/s/gpu=468.3 | — | — | — | — | — |

## 大类耗时对比

| 算子大类 | h20 | b200_sxm | gb200 | ascend_950pr | b300_sxm | mi355x | ppu_m890l | rtx_pro_6000 | h20_96gb | rtx_pro_5000 | ppu_m530 | gb300 | l20 | h800_sxm | h200_sxm | ppu_m890p | rtx4090_48gb | rtx5090 | h100_sxm | mi308x | rtx4090 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 7.374 ms | 17.037 ms | 2.475 ms | 10.629 ms | 17.037 ms | 17.037 ms | 5.041 ms | 10.649 ms | 7.374 ms | 12.653 ms | 7.116 ms | 2.475 ms | 34.992 ms | 9.025 ms | 6.299 ms | 5.041 ms | 29.993 ms | 9.448 ms | 9.025 ms | 5.704 ms | 29.993 ms | +9.663 ms | 2.31× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 ms | 1.499 ms | 9.794 ms | 0.652 ms | 1.499 ms | 1.936 ms | 4.834 ms | 1.106 ms | 0.646 ms | 1.106 ms | 5.385 ms | 9.794 ms | 1.562 ms | 0.692 ms | 0.646 ms | 4.834 ms | 1.460 ms | 1.106 ms | 0.646 ms | 0.643 ms | 1.460 ms | +0.852 ms | 2.32× |
| GEMM | 0.973 ms | 0.656 ms | 0.658 ms | 2.016 ms | 0.656 ms | 0.656 ms | 1.120 ms | 2.019 ms | 0.973 ms | 2.342 ms | 1.453 ms | 0.658 ms | 3.474 ms | 1.122 ms | 0.875 ms | 1.120 ms | 3.021 ms | 1.826 ms | 1.122 ms | 0.822 ms | 3.021 ms | -0.317 ms | 0.67× |
| Elementwise / Norm | 0.370 ms | 0.396 ms | 0.402 ms | 0.372 ms | 0.396 ms | 0.395 ms | 0.399 ms | 0.372 ms | 0.370 ms | 0.372 ms | 0.393 ms | 0.402 ms | 0.374 ms | 0.370 ms | 0.370 ms | 0.399 ms | 0.373 ms | 0.371 ms | 0.370 ms | 0.370 ms | 0.373 ms | +0.026 ms | 1.07× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **49.7**,`b200_sxm` = **985.8**,后者高 **19.82×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 7.374  (78.8%) | 17.037  (87.0%) |
| GEMM | 0.973  (10.4%) | 0.656  (3.3%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646  (6.9%) | 1.499  (7.7%) |
| Elementwise / Norm | 0.370  (4.0%) | 0.396  (2.0%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **7.37 ms**,占 79%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 3.78 ms(省 3.59 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **0.97 ms**,占 10%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 0.50 ms(省 0.47 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **0.65 ms**,占 7%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 0.33 ms(省 0.32 ms),TPOT 放松后 max batch 才能拉大。

> ⚠️ **`h20` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **20.107 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.363 ms |
| TPOT(decode 平均每 token) | 20.107 ms |
| tokens/s/gpu | 49.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.178 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.461 ms |
| MFU(Σ sol_math / 每步实测) | 1.90% |
| MBU(Σ sol_mem / 每步实测)  | 69.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.52** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.374 | 78.8% | 7 |
| GEMM | 0.973 | 10.4% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 6.9% | 14 |
| Elementwise / Norm | 0.370 | 4.0% | 28 |
| **合计** | **9.363** | 100.0% | 77 |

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
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00116383` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00232428` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00232428` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00149573` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**49**
- **全局 batch**(DP=1 × per-DP):**49**

### 在 max_bs=49 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.705 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.12 |
| **tokens/s/gpu(单卡吞吐)** | **985.8** |
| tokens/s(整集群 / 单 decode worker) | 7886.5 |
| seq/s(请求速率) | 39.631 |
| seq/s/gpu | 4.9540 |

### 在 max_bs=49 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 14.00 |
| 激活 activations | 0.44 |
| NCCL / 其他       | 4.20 |
| **合计**          | **141.86** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=49 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=49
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
| 单 decode step 延时(= TPOT) | **49.705 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 19.588 ms |
| TPOT(decode 平均每 token) | 49.705 ms |
| tokens/s/gpu | 985.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.311 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.599 ms |
| MFU(Σ sol_math / 每步实测) | 1.59% |
| MBU(Σ sol_mem / 每步实测)  | 74.53% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 14.00 |
| 激活 activations  | 0.44 |
| NCCL / 其他        | 4.20 |
| **合计**           | **141.86** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 17.037 | 87.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.499 | 7.7% | 16 |
| GEMM | 0.656 | 3.3% | 32 |
| Elementwise / Norm | 0.396 | 2.0% | 32 |
| **合计** | **19.588** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0282363` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0545473` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0545473` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0359413` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**60**
- **全局 batch**(DP=1 × per-DP):**60**

### 在 max_bs=60 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.405 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.24 |
| **tokens/s/gpu(单卡吞吐)** | **1214.4** |
| tokens/s(整集群 / 单 decode worker) | 77724.5 |
| seq/s(请求速率) | 390.576 |
| seq/s/gpu | 6.1030 |

### 在 max_bs=60 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 17.14 |
| 激活 activations | 0.54 |
| NCCL / 其他       | 4.20 |
| **合计**          | **56.44** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=60 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=60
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
| 单 decode step 延时(= TPOT) | **49.405 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 13.330 ms |
| TPOT(decode 平均每 token) | 49.405 ms |
| tokens/s/gpu | 1214.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.343 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.391 ms |
| MFU(Σ sol_math / 每步实测) | 2.57% |
| MBU(Σ sol_mem / 每步实测)  | 70.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 17.14 |
| 激活 activations  | 0.54 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.44** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 9.794 | 73.5% | 16 |
| MoE 计算 | 2.475 | 18.6% | 8 |
| GEMM | 0.658 | 4.9% | 32 |
| Elementwise / Norm | 0.402 | 3.0% | 32 |
| **合计** | **13.330** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0343032` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0657856` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0657856` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0435703` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **34.249 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 13.669 ms |
| TPOT(decode 平均每 token) | 34.249 ms |
| tokens/s/gpu | 29.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.035 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.909 ms |
| MFU(Σ sol_math / 每步实测) | 0.26% |
| MBU(Σ sol_mem / 每步实测)  | 72.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 224.55 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **229.14** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 10.629 | 77.8% | 7 |
| GEMM | 2.016 | 14.7% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.652 | 4.8% | 14 |
| Elementwise / Norm | 0.372 | 2.7% | 28 |
| **合计** | **13.669** | 100.0% | 77 |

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
| `tc_flops_float16` | `425,000,000,000,000` |
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00297556` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00592906` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00592906` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00382166` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**49**
- **全局 batch**(DP=1 × per-DP):**49**

### 在 max_bs=49 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.705 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.12 |
| **tokens/s/gpu(单卡吞吐)** | **985.8** |
| tokens/s(整集群 / 单 decode worker) | 7886.5 |
| seq/s(请求速率) | 39.631 |
| seq/s/gpu | 4.9540 |

### 在 max_bs=49 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 14.00 |
| 激活 activations | 0.44 |
| NCCL / 其他       | 4.20 |
| **合计**          | **141.86** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=49 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=49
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
| 单 decode step 延时(= TPOT) | **49.705 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 19.588 ms |
| TPOT(decode 平均每 token) | 49.705 ms |
| tokens/s/gpu | 985.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.228 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.599 ms |
| MFU(Σ sol_math / 每步实测) | 1.17% |
| MBU(Σ sol_mem / 每步实测)  | 74.53% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 14.00 |
| 激活 activations  | 0.44 |
| NCCL / 其他        | 4.20 |
| **合计**           | **141.86** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 17.037 | 87.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.499 | 7.7% | 16 |
| GEMM | 0.656 | 3.3% | 32 |
| Elementwise / Norm | 0.396 | 2.0% | 32 |
| **合计** | **19.588** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0282363` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0545473` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0545473` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0359413` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**48**
- **全局 batch**(DP=1 × per-DP):**48**

### 在 max_bs=48 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.599 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.16 |
| **tokens/s/gpu(单卡吞吐)** | **967.8** |
| tokens/s(整集群 / 单 decode worker) | 7742.0 |
| seq/s(请求速率) | 38.905 |
| seq/s/gpu | 4.8630 |

### 在 max_bs=48 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 13.71 |
| 激活 activations | 0.43 |
| NCCL / 其他       | 4.20 |
| **合计**          | **141.57** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=48 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=48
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
| 单 decode step 延时(= TPOT) | **49.599 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 20.024 ms |
| TPOT(decode 平均每 token) | 49.599 ms |
| tokens/s/gpu | 967.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.272 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.024 ms |
| MFU(Σ sol_math / 每步实测) | 1.36% |
| MBU(Σ sol_mem / 每步实测)  | 75.03% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 13.71 |
| 激活 activations  | 0.43 |
| NCCL / 其他        | 4.20 |
| **合计**           | **141.57** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 17.037 | 85.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.936 | 9.7% | 16 |
| GEMM | 0.656 | 3.3% | 32 |
| Elementwise / Norm | 0.395 | 2.0% | 32 |
| **合计** | **20.024** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.02768` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0535085` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0535085` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0352401` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**23**
- **全局 batch**(DP=1 × per-DP):**23**

### 在 max_bs=23 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.118 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.36 |
| **tokens/s/gpu(单卡吞吐)** | **468.3** |
| tokens/s(整集群 / 单 decode worker) | 29968.5 |
| seq/s(请求速率) | 150.596 |
| seq/s/gpu | 2.3530 |

### 在 max_bs=23 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 6.57 |
| 激活 activations | 0.21 |
| NCCL / 其他       | 4.20 |
| **合计**          | **45.54** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=23 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=23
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
| 单 decode step 延时(= TPOT) | **49.118 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.394 ms |
| TPOT(decode 平均每 token) | 49.118 ms |
| tokens/s/gpu | 468.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.857 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.876 ms |
| MFU(Σ sol_math / 每步实测) | 7.53% |
| MBU(Σ sol_mem / 每步实测)  | 69.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 6.57 |
| 激活 activations  | 0.21 |
| NCCL / 其他        | 4.20 |
| **合计**           | **45.54** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.041 | 44.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.834 | 42.4% | 16 |
| GEMM | 1.120 | 9.8% | 32 |
| Elementwise / Norm | 0.399 | 3.5% | 32 |
| **合计** | **11.394** | 100.0% | 88 |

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
| `tc_flops_float16` | `383,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0310708` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0598183` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0598183` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0395097` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **34.765 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.146 ms |
| TPOT(decode 平均每 token) | 34.765 ms |
| tokens/s/gpu | 28.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.029 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.148 ms |
| MFU(Σ sol_math / 每步实测) | 0.20% |
| MBU(Σ sol_mem / 每步实测)  | 71.74% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **127.81** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 10.649 | 75.3% | 7 |
| GEMM | 2.019 | 14.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.106 | 7.8% | 14 |
| Elementwise / Norm | 0.372 | 2.6% | 28 |
| **合计** | **14.146** | 100.0% | 77 |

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
| `tc_flops_float16` | `468,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00298113` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00594012` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00594012` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0038288` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **20.107 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.363 ms |
| TPOT(decode 平均每 token) | 20.107 ms |
| tokens/s/gpu | 49.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.178 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.461 ms |
| MFU(Σ sol_math / 每步实测) | 1.90% |
| MBU(Σ sol_mem / 每步实测)  | 69.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.52** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.374 | 78.8% | 7 |
| GEMM | 0.973 | 10.4% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 6.9% | 14 |
| Elementwise / Norm | 0.370 | 4.0% | 28 |
| **合计** | **9.363** | 100.0% | 77 |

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
| `tc_flops_float16` | `148,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00116383` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00232428` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00232428` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00149573` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **40.974 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.474 ms |
| TPOT(decode 平均每 token) | 40.974 ms |
| tokens/s/gpu | 24.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.052 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.010 ms |
| MFU(Σ sol_math / 每步实测) | 0.32% |
| MBU(Σ sol_mem / 每步实测)  | 72.90% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **127.81** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 12.653 | 76.8% | 7 |
| GEMM | 2.342 | 14.2% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.106 | 6.7% | 14 |
| Elementwise / Norm | 0.372 | 2.3% | 28 |
| **合计** | **16.474** | 100.0% | 77 |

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
| `tc_flops_float16` | `274,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00353982` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00704846` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00704846` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00454545` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**13**
- **全局 batch**(DP=1 × per-DP):**13**

### 在 max_bs=13 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.734 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.11 |
| **tokens/s/gpu(单卡吞吐)** | **261.4** |
| tokens/s(整集群 / 单 decode worker) | 16728.9 |
| seq/s(请求速率) | 84.065 |
| seq/s/gpu | 1.3140 |

### 在 max_bs=13 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 3.71 |
| 激活 activations | 0.12 |
| NCCL / 其他       | 4.20 |
| **合计**          | **42.59** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=13 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=13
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
| 单 decode step 延时(= TPOT) | **49.734 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.347 ms |
| TPOT(decode 平均每 token) | 49.734 ms |
| tokens/s/gpu | 261.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.756 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.212 ms |
| MFU(Σ sol_math / 每步实测) | 5.27% |
| MBU(Σ sol_mem / 每步实测)  | 71.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 3.71 |
| 激活 activations  | 0.12 |
| NCCL / 其他        | 4.20 |
| **合计**           | **42.59** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.116 | 49.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.385 | 37.5% | 16 |
| GEMM | 1.453 | 10.1% | 32 |
| Elementwise / Norm | 0.393 | 2.7% | 32 |
| **合计** | **14.347** | 100.0% | 88 |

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
| `tc_flops_float16` | `246,000,000,000,000` |
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0250732` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0486225` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0486225` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0319508` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**60**
- **全局 batch**(DP=1 × per-DP):**60**

### 在 max_bs=60 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.405 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.24 |
| **tokens/s/gpu(单卡吞吐)** | **1214.4** |
| tokens/s(整集群 / 单 decode worker) | 77724.5 |
| seq/s(请求速率) | 390.576 |
| seq/s/gpu | 6.1030 |

### 在 max_bs=60 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 17.14 |
| 激活 activations | 0.54 |
| NCCL / 其他       | 4.20 |
| **合计**          | **56.44** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=60 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=60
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
| 单 decode step 延时(= TPOT) | **49.405 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 13.330 ms |
| TPOT(decode 平均每 token) | 49.405 ms |
| tokens/s/gpu | 1214.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.246 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.391 ms |
| MFU(Σ sol_math / 每步实测) | 1.85% |
| MBU(Σ sol_mem / 每步实测)  | 70.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 17.14 |
| 激活 activations  | 0.54 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.44** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 9.794 | 73.5% | 16 |
| MoE 计算 | 2.475 | 18.6% | 8 |
| GEMM | 0.658 | 4.9% | 32 |
| Elementwise / Norm | 0.402 | 3.0% | 32 |
| **合计** | **13.330** | 100.0% | 88 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0343032` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0657856` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0657856` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0435703` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **91.385 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.403 ms |
| TPOT(decode 平均每 token) | 91.385 ms |
| tokens/s/gpu | 10.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.110 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.023 ms |
| MFU(Σ sol_math / 每步实测) | 0.27% |
| MBU(Σ sol_mem / 每步实测)  | 76.78% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.52** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 34.992 | 86.6% | 7 |
| GEMM | 3.474 | 8.6% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.562 | 3.9% | 14 |
| Elementwise / Norm | 0.374 | 0.9% | 28 |
| **合计** | **40.403** | 100.0% | 77 |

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
| `tc_flops_float16` | `239,000,000,000,000` |
| `p2p_bw_Bps` | `25,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_fp8` | `478,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00549289` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0109109` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0109109` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00704846` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **24.358 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.209 ms |
| TPOT(decode 平均每 token) | 24.358 ms |
| tokens/s/gpu | 41.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.027 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.936 ms |
| MFU(Σ sol_math / 每步实测) | 0.24% |
| MBU(Σ sol_mem / 每步实测)  | 70.80% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.52** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 9.025 | 80.5% | 7 |
| GEMM | 1.122 | 10.0% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.692 | 6.2% | 14 |
| Elementwise / Norm | 0.370 | 3.3% | 28 |
| **合计** | **11.209** | 100.0% | 77 |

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
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `200,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00142393` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0028428` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0028428` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00182983` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **17.367 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 8.190 ms |
| TPOT(decode 平均每 token) | 17.367 ms |
| tokens/s/gpu | 57.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.027 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 5.523 ms |
| MFU(Σ sol_math / 每步实测) | 0.33% |
| MBU(Σ sol_mem / 每步实测)  | 67.44% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.52** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.299 | 76.9% | 7 |
| GEMM | 0.875 | 10.7% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 7.9% | 14 |
| Elementwise / Norm | 0.370 | 4.5% | 28 |
| **合计** | **8.190** | 100.0% | 77 |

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
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000994318` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00198617` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00198617` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00127796` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**23**
- **全局 batch**(DP=1 × per-DP):**23**

### 在 max_bs=23 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.118 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.36 |
| **tokens/s/gpu(单卡吞吐)** | **468.3** |
| tokens/s(整集群 / 单 decode worker) | 29968.5 |
| seq/s(请求速率) | 150.596 |
| seq/s/gpu | 2.3530 |

### 在 max_bs=23 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 6.57 |
| 激活 activations | 0.21 |
| NCCL / 其他       | 4.20 |
| **合计**          | **45.54** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=23 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=23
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
| 单 decode step 延时(= TPOT) | **49.118 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.394 ms |
| TPOT(decode 平均每 token) | 49.118 ms |
| tokens/s/gpu | 468.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.791 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.876 ms |
| MFU(Σ sol_math / 每步实测) | 6.95% |
| MBU(Σ sol_mem / 每步实测)  | 69.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 6.57 |
| 激活 activations  | 0.21 |
| NCCL / 其他        | 4.20 |
| **合计**           | **45.54** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.041 | 44.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.834 | 42.4% | 16 |
| GEMM | 1.120 | 9.8% | 32 |
| Elementwise / Norm | 0.399 | 3.5% | 32 |
| **合计** | **11.394** | 100.0% | 88 |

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
| `tc_flops_float16` | `415,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0310708` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0598183` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0598183` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0395097` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **78.547 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 34.848 ms |
| TPOT(decode 平均每 token) | 78.547 ms |
| tokens/s/gpu | 12.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.080 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.608 ms |
| MFU(Σ sol_math / 每步实测) | 0.23% |
| MBU(Σ sol_mem / 每步实测)  | 76.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.52** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 29.993 | 86.1% | 7 |
| GEMM | 3.021 | 8.7% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.460 | 4.2% | 14 |
| Elementwise / Norm | 0.373 | 1.1% | 28 |
| **合计** | **34.848** | 100.0% | 77 |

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
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00937042` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00937042` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00604915` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **31.045 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.751 ms |
| TPOT(decode 平均每 token) | 31.045 ms |
| tokens/s/gpu | 32.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.034 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.032 ms |
| MFU(Σ sol_math / 每步实测) | 0.27% |
| MBU(Σ sol_mem / 每步实测)  | 70.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **127.81** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 9.448 | 74.1% | 7 |
| GEMM | 1.826 | 14.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.106 | 8.7% | 14 |
| Elementwise / Norm | 0.371 | 2.9% | 28 |
| **合计** | **12.751** | 100.0% | 77 |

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
| `tc_flops_float16` | `419,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00264603` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00527462` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00527462` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00339883` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **24.313 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.164 ms |
| TPOT(decode 平均每 token) | 24.313 ms |
| tokens/s/gpu | 41.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.027 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.902 ms |
| MFU(Σ sol_math / 每步实测) | 0.24% |
| MBU(Σ sol_mem / 每步实测)  | 70.78% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.52** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 9.025 | 80.8% | 7 |
| GEMM | 1.122 | 10.1% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.646 | 5.8% | 14 |
| Elementwise / Norm | 0.370 | 3.3% | 28 |
| **合计** | **11.164** | 100.0% | 77 |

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
| `tc_flops_float16` | `989,000,000,000,000` |
| `p2p_bw_Bps` | `450,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00142393` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.0028428` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.0028428` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00182983` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **15.850 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 7.539 ms |
| TPOT(decode 平均每 token) | 15.850 ms |
| tokens/s/gpu | 63.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.130 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 5.005 ms |
| MFU(Σ sol_math / 每步实测) | 1.72% |
| MBU(Σ sol_mem / 每步实测)  | 66.39% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.52** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.704 | 75.7% | 7 |
| GEMM | 0.822 | 10.9% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.643 | 8.5% | 14 |
| Elementwise / Norm | 0.370 | 4.9% | 28 |
| **合计** | **7.539** | 100.0% | 77 |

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
| `tc_flops_float16` | `203,000,000,000,000` |
| `p2p_bw_Bps` | `448000.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |
| `tc_flops_fp8` | `406,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00090062` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00179921` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00179921` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00115757` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| 单 decode step 延时(= TPOT) | **78.547 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 34.848 ms |
| TPOT(decode 平均每 token) | 78.547 ms |
| tokens/s/gpu | 12.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.080 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.608 ms |
| MFU(Σ sol_math / 每步实测) | 0.23% |
| MBU(Σ sol_mem / 每步实测)  | 76.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **214.52** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 29.993 | 86.1% | 7 |
| GEMM | 3.021 | 8.7% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.460 | 4.2% | 14 |
| Elementwise / Norm | 0.373 | 1.1% | 28 |
| **合计** | **34.848** | 100.0% | 77 |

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
| `tc_flops_float16` | `330,000,000,000,000` |
| `p2p_bw_Bps` | `28,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_attn_norm/EMPIRICAL` | `0.00937042` | `final = sol_time / scale` |
| `query_mem_op/generation_ffn_norm/EMPIRICAL` | `0.00937042` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/generation_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00604915` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

