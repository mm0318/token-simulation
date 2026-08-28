# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e ppu_m890p ppu_m890l ppu_m530 --model Qwen/Qwen3-235B-A22B-FP8 --best-parallel --wordy --quant best --db-mode sol empirical --tpot-slo 50 --isl 4000 32000 64000 --osl 200 --report results/llm-decode-Qwen3-235B-A22B-FP8.md
```
# 紧凑汇总

> **模型**:Qwen/Qwen3-235B-A22B-FP8  **量化**:`fp8`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20` | `SOL` | 1/8/8 | 169 | **3391** | 81.1% | 1.00x | 35 | **874** | 53.8% | 1.00x | 17 | **439** | 46.6% | 1.00x |
| `h800_sxm` | `SOL` | 1/8/8 | 110 | **3210** | 37.7% | 0.95x | 14 | **493** | 19.5% | 0.56x | 7 | **250** | 17.9% | 0.57x |
| `rtx4090_48gb` | `SOL` | 1/8/8 | 12 | **242** | 19.1% | 0.07x | 2 | **43** | 10.6% | 0.05x | 1 | **31** | 14.0% | 0.07x |
| `rtx_pro_5000` | `SOL` | 1/8/8 | 57 | **1145** | 41.0% | 0.34x | 12 | **241** | 18.3% | 0.28x | 6 | **124** | 15.6% | 0.28x |
| `mi308x` | `SOL` | 1/8/8 | 215 | **4301** | 80.7% | 1.27x | 53 | **1209** | 54.8% | 1.38x | 26 | **622** | 47.9% | 1.42x |
| `ppu_m890p` | `SOL` | 1/64/64 | 288 | **5761** | 40.5% | 1.70x | 46 | **946** | 23.0% | 1.08x | 23 | **479** | 21.2% | 1.09x |
| `mi355x` | `SOL` | 1/8/8 | 570 | **11414** | 43.8% | 3.37x | 91 | **2070** | 18.7% | 2.37x | 45 | **1064** | 16.2% | 2.42x |
| `ascend_950pr` | `SOL` | 1/4/4 | 66 | **1329** | 25.3% | 0.39x | 11 | **223** | 13.0% | 0.26x | 5 | **107** | 12.0% | 0.24x |
| `rtx5090` | `SOL` | 1/8/8 | 21 | **839** | 37.7% | 0.25x | 2 | **103** | 23.3% | 0.12x | 1 | **68** | 28.9% | 0.15x |
| `h20_96gb` | `SOL` | 1/8/8 | 153 | **3365** | 81.3% | 0.99x | 20 | **707** | 49.2% | 0.81x | 10 | **357** | 43.5% | 0.81x |
| `b300_sxm` | `SOL` | 1/8/8 | 683 | **13660** | 33.0% | 4.03x | 91 | **2125** | 16.8% | 2.43x | 45 | **1078** | 15.4% | 2.46x |
| `rtx_pro_6000` | `SOL` | 1/8/8 | 68 | **1364** | 43.4% | 0.40x | 15 | **303** | 18.2% | 0.35x | 8 | **161** | 14.8% | 0.37x |
| `l20` | `SOL` | 1/8/8 | 4 | **81** | 12.1% | 0.02x | 1 | **30** | 13.4% | 0.03x | 1 | **27** | 12.7% | 0.06x |
| `rtx4090` | `SOL` | 1/8/8 | 1 | **38** | 15.9% | 0.01x | 1 | **34** | 14.9% | 0.04x | 1 | **31** | 14.0% | 0.07x |
| `ppu_m890l` | `SOL` | 1/64/64 | 225 | **5567** | 43.2% | 1.64x | 29 | **886** | 26.8% | 1.01x | 14 | **444** | 25.4% | 1.01x |
| `ppu_m530` | `SOL` | 1/64/64 | 140 | **3703** | 47.3% | 1.09x | 18 | **590** | 28.6% | 0.68x | 9 | **298** | 26.7% | 0.68x |
| `h100_sxm` | `SOL` | 1/8/8 | 110 | **3555** | 31.0% | 1.05x | 14 | **500** | 18.3% | 0.57x | 7 | **252** | 17.2% | 0.57x |
| `gb200` | `SOL` | 1/64/64 | 462 | **13271** | 36.4% | 3.91x | 60 | **2093** | 20.8% | 2.39x | 30 | **1064** | 19.3% | 2.42x |
| `h200_sxm` | `SOL` | 1/8/8 | 272 | **6498** | 43.4% | 1.92x | 35 | **1003** | 20.5% | 1.15x | 17 | **505** | 18.6% | 1.15x |
| `gb300` | `SOL` | 1/64/64 | 702 | **14051** | 32.7% | 4.14x | 92 | **2218** | 16.9% | 2.54x | 46 | **1128** | 15.4% | 2.57x |
| `b200_sxm` | `SOL` | 1/8/8 | 414 | **12632** | 36.9% | 3.72x | 54 | **1928** | 21.0% | 2.21x | 27 | **978** | 19.6% | 2.23x |
| `h20` | `EMPIRICAL` | 1/8/8 | 112 | **2254** | 56.5% | 1.00x | 29 | **586** | 37.4% | 1.00x | 15 | **302** | 33.0% | 1.00x |
| `h20_96gb` | `EMPIRICAL` | 1/8/8 | 112 | **2254** | 56.5% | 1.00x | 20 | **493** | 34.4% | 0.84x | 10 | **250** | 30.5% | 0.83x |
| `h100_sxm` | `EMPIRICAL` | 1/8/8 | 110 | **2419** | 21.1% | 1.07x | 14 | **350** | 12.8% | 0.60x | 7 | **177** | 12.1% | 0.59x |
| `ascend_950pr` | `EMPIRICAL` | 1/4/4 | 23 | **461** | 13.7% | 0.20x | 4 | **82** | 9.7% | 0.14x | 3 | **64** | 10.3% | 0.21x |
| `gb200` | `EMPIRICAL` | 1/64/64 | 430 | **8602** | 24.1% | 3.82x | 60 | **1441** | 14.3% | 2.46x | 30 | **735** | 13.4% | 2.43x |
| `rtx5090` | `EMPIRICAL` | 1/8/8 | 21 | **530** | 23.8% | 0.24x | 2 | **67** | 15.1% | 0.11x | 1 | **42** | 17.8% | 0.14x |
| `b300_sxm` | `EMPIRICAL` | 1/8/8 | 415 | **8303** | 23.0% | 3.68x | 72 | **1442** | 13.0% | 2.46x | 37 | **741** | 12.0% | 2.45x |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 414 | **8283** | 24.2% | 3.68x | 54 | **1325** | 14.4% | 2.26x | 27 | **675** | 13.5% | 2.23x |
| `l20` | `EMPIRICAL` | 1/8/8 | 1 | **23** | 10.0% | 0.01x | 1 | **21** | 9.6% | 0.04x | 1 | **20** | 9.2% | 0.06x |
| `rtx4090` | `EMPIRICAL` | 1/8/8 | 1 | **26** | 10.9% | 0.01x | 1 | **24** | 10.3% | 0.04x | 1 | **22** | 9.9% | 0.07x |
| `h800_sxm` | `EMPIRICAL` | 1/8/8 | 101 | **2031** | 24.5% | 0.90x | 14 | **343** | 13.5% | 0.58x | 7 | **175** | 12.5% | 0.58x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/8/8 | 25 | **500** | 22.2% | 0.22x | 6 | **122** | 13.1% | 0.21x | 3 | **63** | 11.8% | 0.21x |
| `gb300` | `EMPIRICAL` | 1/64/64 | 436 | **8723** | 23.2% | 3.87x | 76 | **1526** | 12.9% | 2.61x | 39 | **784** | 11.9% | 2.60x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/8/8 | 30 | **609** | 23.7% | 0.27x | 8 | **163** | 13.4% | 0.28x | 4 | **85** | 11.8% | 0.28x |
| `ppu_m890p` | `EMPIRICAL` | 1/64/64 | 189 | **3793** | 29.2% | 1.68x | 32 | **640** | 17.8% | 1.09x | 16 | **324** | 16.7% | 1.07x |
| `ppu_m530` | `EMPIRICAL` | 1/64/64 | 123 | **2466** | 32.4% | 1.09x | 18 | **411** | 20.0% | 0.70x | 9 | **209** | 18.7% | 0.69x |
| `mi355x` | `EMPIRICAL` | 1/8/8 | 324 | **6485** | 28.1% | 2.88x | 68 | **1371** | 14.3% | 2.34x | 36 | **723** | 12.5% | 2.39x |
| `h200_sxm` | `EMPIRICAL` | 1/8/8 | 198 | **3961** | 28.5% | 1.76x | 35 | **714** | 14.6% | 1.22x | 17 | **360** | 13.2% | 1.19x |
| `mi308x` | `EMPIRICAL` | 1/8/8 | 139 | **2784** | 54.9% | 1.24x | 40 | **802** | 38.2% | 1.37x | 21 | **420** | 33.8% | 1.39x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/8/8 | 1 | **26** | 10.9% | 0.01x | 1 | **24** | 10.3% | 0.04x | 1 | **22** | 9.9% | 0.07x |
| `ppu_m890l` | `EMPIRICAL` | 1/64/64 | 187 | **3743** | 30.3% | 1.66x | 29 | **624** | 18.9% | 1.07x | 14 | **312** | 17.8% | 1.03x |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (decode)

> **模型**:Qwen/Qwen3-235B-A22B-FP8  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`fp8` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TPOT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TPOT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TPOT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20` | `SOL` | 169 | 49.8 ms | **3391** | 35 | 40.0 ms | **874** | 17 | 38.7 ms | **439** |
| `h800_sxm` | `SOL` | 110 | 34.3 ms | **3210** | 14 | 28.4 ms | **493** | 7 | 28.0 ms | **250** |
| `rtx4090_48gb` | `SOL` | 12 | 49.5 ms | **242** | 2 | 46.9 ms | **43** | 1 | 32.4 ms | **31** |
| `rtx_pro_5000` | `SOL` | 57 | 49.8 ms | **1145** | 12 | 49.9 ms | **241** | 6 | 48.4 ms | **124** |
| `mi308x` | `SOL` | 215 | 50.0 ms | **4301** | 53 | 43.9 ms | **1209** | 26 | 41.8 ms | **622** |
| `ppu_m890p` | `SOL` | 288 | 50.0 ms | **5761** | 46 | 48.6 ms | **946** | 23 | 48.0 ms | **479** |
| `mi355x` | `SOL` | 570 | 49.9 ms | **11414** | 91 | 44.0 ms | **2070** | 45 | 42.3 ms | **1064** |
| `ascend_950pr` | `SOL` | 66 | 49.7 ms | **1329** | 11 | 49.2 ms | **223** | 5 | 46.7 ms | **107** |
| `rtx5090` | `SOL` | 21 | 25.0 ms | **839** | 2 | 19.4 ms | **103** | 1 | 14.7 ms | **68** |
| `h20_96gb` | `SOL` | 153 | 45.5 ms | **3365** | 20 | 28.3 ms | **707** | 10 | 28.0 ms | **357** |
| `b300_sxm` | `SOL` | 683 | 50.0 ms | **13660** | 91 | 42.8 ms | **2125** | 45 | 41.7 ms | **1078** |
| `rtx_pro_6000` | `SOL` | 68 | 49.8 ms | **1364** | 15 | 49.5 ms | **303** | 8 | 49.8 ms | **161** |
| `l20` | `SOL` | 4 | 49.6 ms | **81** | 1 | 33.5 ms | **30** | 1 | 37.1 ms | **27** |
| `rtx4090` | `SOL` | 1 | 26.6 ms | **38** | 1 | 29.3 ms | **34** | 1 | 32.4 ms | **31** |
| `ppu_m890l` | `SOL` | 225 | 40.4 ms | **5567** | 29 | 32.7 ms | **886** | 14 | 31.5 ms | **444** |
| `ppu_m530` | `SOL` | 140 | 37.8 ms | **3703** | 18 | 30.5 ms | **590** | 9 | 30.2 ms | **298** |
| `h100_sxm` | `SOL` | 110 | 30.9 ms | **3555** | 14 | 28.0 ms | **500** | 7 | 27.7 ms | **252** |
| `gb200` | `SOL` | 462 | 34.8 ms | **13271** | 60 | 28.7 ms | **2093** | 30 | 28.2 ms | **1064** |
| `h200_sxm` | `SOL` | 272 | 41.9 ms | **6498** | 35 | 34.9 ms | **1003** | 17 | 33.7 ms | **505** |
| `gb300` | `SOL` | 702 | 50.0 ms | **14051** | 92 | 41.5 ms | **2218** | 46 | 40.8 ms | **1128** |
| `b200_sxm` | `SOL` | 414 | 32.8 ms | **12632** | 54 | 28.0 ms | **1928** | 27 | 27.6 ms | **978** |
| `h20` | `EMPIRICAL` | 112 | 49.7 ms | **2254** | 29 | 49.5 ms | **586** | 15 | 49.6 ms | **302** |
| `h20_96gb` | `EMPIRICAL` | 112 | 49.7 ms | **2254** | 20 | 40.5 ms | **493** | 10 | 40.0 ms | **250** |
| `h100_sxm` | `EMPIRICAL` | 110 | 45.5 ms | **2419** | 14 | 40.0 ms | **350** | 7 | 39.6 ms | **177** |
| `ascend_950pr` | `EMPIRICAL` | 23 | 49.9 ms | **461** | 4 | 48.9 ms | **82** | 3 | 47.2 ms | **64** |
| `gb200` | `EMPIRICAL` | 430 | 50.0 ms | **8602** | 60 | 41.6 ms | **1441** | 30 | 40.8 ms | **735** |
| `rtx5090` | `EMPIRICAL` | 21 | 39.6 ms | **530** | 2 | 29.8 ms | **67** | 1 | 23.8 ms | **42** |
| `b300_sxm` | `EMPIRICAL` | 415 | 50.0 ms | **8303** | 72 | 49.9 ms | **1442** | 37 | 49.9 ms | **741** |
| `b200_sxm` | `EMPIRICAL` | 414 | 50.0 ms | **8283** | 54 | 40.8 ms | **1325** | 27 | 40.0 ms | **675** |
| `l20` | `EMPIRICAL` | 1 | 43.1 ms | **23** | 1 | 47.0 ms | **21** | 1 | 51.0 ms | **20** |
| `rtx4090` | `EMPIRICAL` | 1 | 38.8 ms | **26** | 1 | 42.2 ms | **24** | 1 | 45.5 ms | **22** |
| `h800_sxm` | `EMPIRICAL` | 101 | 49.7 ms | **2031** | 14 | 40.9 ms | **343** | 7 | 40.0 ms | **175** |
| `rtx_pro_5000` | `EMPIRICAL` | 25 | 50.0 ms | **500** | 6 | 49.2 ms | **122** | 3 | 47.7 ms | **63** |
| `gb300` | `EMPIRICAL` | 436 | 50.0 ms | **8723** | 76 | 49.8 ms | **1526** | 39 | 49.7 ms | **784** |
| `rtx_pro_6000` | `EMPIRICAL` | 30 | 49.2 ms | **609** | 8 | 49.1 ms | **163** | 4 | 47.2 ms | **85** |
| `ppu_m890p` | `EMPIRICAL` | 189 | 49.8 ms | **3793** | 32 | 50.0 ms | **640** | 16 | 49.4 ms | **324** |
| `ppu_m530` | `EMPIRICAL` | 123 | 49.9 ms | **2466** | 18 | 43.8 ms | **411** | 9 | 43.2 ms | **209** |
| `mi355x` | `EMPIRICAL` | 324 | 50.0 ms | **6485** | 68 | 49.6 ms | **1371** | 36 | 49.8 ms | **723** |
| `h200_sxm` | `EMPIRICAL` | 198 | 50.0 ms | **3961** | 35 | 49.0 ms | **714** | 17 | 47.2 ms | **360** |
| `mi308x` | `EMPIRICAL` | 139 | 49.9 ms | **2784** | 40 | 49.9 ms | **802** | 21 | 50.0 ms | **420** |
| `rtx4090_48gb` | `EMPIRICAL` | 1 | 38.8 ms | **26** | 1 | 42.2 ms | **24** | 1 | 45.5 ms | **22** |
| `ppu_m890l` | `EMPIRICAL` | 187 | 50.0 ms | **3743** | 29 | 46.5 ms | **624** | 14 | 44.8 ms | **312** |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20` | `SOL` | 81.1% | 52.2% | 0% | 53.8% | 88.5% | 0% | 46.6% | 89.2% | 0% |
| `h800_sxm` | `SOL` | 37.7% | 71.6% | 0% | 19.5% | 84.1% | 0% | 17.9% | 85.2% | 0% |
| `rtx4090_48gb` | `SOL` | 19.1% | 83.0% | 0% | 10.6% | 90.3% | 0% | 14.0% | 87.2% | 0% |
| `rtx_pro_5000` | `SOL` | 41.0% | 66.5% | 0% | 18.3% | 87.0% | 0% | 15.6% | 89.4% | 0% |
| `mi308x` | `SOL` | 80.7% | 47.5% | 0% | 54.8% | 86.6% | 0% | 47.9% | 89.2% | 0% |
| `ppu_m890p` | `SOL` | 40.5% | 73.7% | 0% | 23.0% | 90.7% | 0% | 21.2% | 91.5% | 0% |
| `mi355x` | `SOL` | 43.8% | 63.8% | 0% | 18.7% | 86.4% | 0% | 16.2% | 88.5% | 0% |
| `ascend_950pr` | `SOL` | 25.3% | 80.7% | 0% | 13.0% | 90.4% | 0% | 12.0% | 91.0% | 0% |
| `rtx5090` | `SOL` | 37.7% | 66.0% | 0% | 23.3% | 78.3% | 0% | 28.9% | 72.9% | 0% |
| `h20_96gb` | `SOL` | 81.3% | 53.7% | 0% | 49.2% | 85.0% | 0% | 43.5% | 85.7% | 0% |
| `b300_sxm` | `SOL` | 33.0% | 75.4% | 0% | 16.8% | 88.7% | 0% | 15.4% | 89.7% | 0% |
| `rtx_pro_6000` | `SOL` | 43.4% | 61.6% | 0% | 18.2% | 85.5% | 0% | 14.8% | 88.8% | 0% |
| `l20` | `SOL` | 12.1% | 88.9% | 0% | 13.4% | 87.5% | 0% | 12.7% | 88.7% | 0% |
| `rtx4090` | `SOL` | 15.9% | 84.4% | 0% | 14.9% | 85.8% | 0% | 14.0% | 87.2% | 0% |
| `ppu_m890l` | `SOL` | 43.2% | 72.4% | 0% | 26.8% | 87.3% | 0% | 25.4% | 87.5% | 0% |
| `ppu_m530` | `SOL` | 47.3% | 71.2% | 0% | 28.6% | 86.1% | 0% | 26.7% | 86.7% | 0% |
| `h100_sxm` | `SOL` | 31.0% | 79.3% | 0% | 18.3% | 85.4% | 0% | 17.2% | 85.8% | 0% |
| `gb200` | `SOL` | 36.4% | 70.7% | 0% | 20.8% | 84.4% | 0% | 19.3% | 85.4% | 0% |
| `h200_sxm` | `SOL` | 43.4% | 74.4% | 0% | 20.5% | 86.8% | 0% | 18.6% | 87.6% | 0% |
| `gb300` | `SOL` | 32.7% | 73.9% | 0% | 16.9% | 88.3% | 0% | 15.4% | 89.4% | 0% |
| `b200_sxm` | `SOL` | 36.9% | 72.9% | 0% | 21.0% | 84.2% | 0% | 19.6% | 85.2% | 0% |
| `h20` | `EMPIRICAL` | 56.5% | 40.7% | 0% | 37.4% | 62.4% | 0% | 33.0% | 63.5% | 0% |
| `h20_96gb` | `EMPIRICAL` | 56.5% | 40.7% | 0% | 34.4% | 59.4% | 0% | 30.5% | 60.0% | 0% |
| `h100_sxm` | `EMPIRICAL` | 21.1% | 53.9% | 0% | 12.8% | 59.7% | 0% | 12.1% | 60.1% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 13.7% | 58.3% | 0% | 9.7% | 63.3% | 0% | 10.3% | 63.0% | 0% |
| `gb200` | `EMPIRICAL` | 24.1% | 45.9% | 0% | 14.3% | 58.1% | 0% | 13.4% | 59.0% | 0% |
| `rtx5090` | `EMPIRICAL` | 23.8% | 41.6% | 0% | 15.1% | 50.8% | 0% | 17.8% | 45.0% | 0% |
| `b300_sxm` | `EMPIRICAL` | 23.0% | 47.9% | 0% | 13.0% | 61.2% | 0% | 12.0% | 62.6% | 0% |
| `b200_sxm` | `EMPIRICAL` | 24.2% | 47.8% | 0% | 14.4% | 57.9% | 0% | 13.5% | 58.8% | 0% |
| `l20` | `EMPIRICAL` | 10.0% | 60.8% | 0% | 9.6% | 62.4% | 0% | 9.2% | 64.5% | 0% |
| `rtx4090` | `EMPIRICAL` | 10.9% | 57.9% | 0% | 10.3% | 59.6% | 0% | 9.9% | 61.9% | 0% |
| `h800_sxm` | `EMPIRICAL` | 24.5% | 47.1% | 0% | 13.5% | 58.4% | 0% | 12.5% | 59.5% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 22.2% | 46.7% | 0% | 13.1% | 60.1% | 0% | 11.8% | 61.8% | 0% |
| `gb300` | `EMPIRICAL` | 23.2% | 46.5% | 0% | 12.9% | 61.0% | 0% | 11.9% | 62.4% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 23.7% | 42.5% | 0% | 13.4% | 58.6% | 0% | 11.8% | 60.8% | 0% |
| `ppu_m890p` | `EMPIRICAL` | 29.2% | 50.0% | 0% | 17.8% | 62.7% | 0% | 16.7% | 63.2% | 0% |
| `ppu_m530` | `EMPIRICAL` | 32.4% | 48.1% | 0% | 20.0% | 60.0% | 0% | 18.7% | 60.6% | 0% |
| `mi355x` | `EMPIRICAL` | 28.1% | 38.6% | 0% | 14.3% | 58.5% | 0% | 12.5% | 61.2% | 0% |
| `h200_sxm` | `EMPIRICAL` | 28.5% | 49.5% | 0% | 14.6% | 61.7% | 0% | 13.2% | 62.5% | 0% |
| `mi308x` | `EMPIRICAL` | 54.9% | 35.6% | 0% | 38.2% | 60.9% | 0% | 33.8% | 62.8% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 10.9% | 57.9% | 0% | 10.3% | 59.6% | 0% | 9.9% | 61.9% | 0% |
| `ppu_m890l` | `EMPIRICAL` | 30.3% | 49.4% | 0% | 18.9% | 61.5% | 0% | 17.8% | 61.5% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `h20` (SOL) BS | `h20` (SOL) TPOT ms | `h20` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TPOT ms | `h800_sxm` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TPOT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TPOT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TPOT ms | `mi308x` (SOL) tok/s/gpu | `ppu_m890p` (SOL) BS | `ppu_m890p` (SOL) TPOT ms | `ppu_m890p` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TPOT ms | `mi355x` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TPOT ms | `ascend_950pr` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TPOT ms | `rtx5090` (SOL) tok/s/gpu | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TPOT ms | `h20_96gb` (SOL) tok/s/gpu | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TPOT ms | `b300_sxm` (SOL) tok/s/gpu | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TPOT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TPOT ms | `l20` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TPOT ms | `rtx4090` (SOL) tok/s/gpu | `ppu_m890l` (SOL) BS | `ppu_m890l` (SOL) TPOT ms | `ppu_m890l` (SOL) tok/s/gpu | `ppu_m530` (SOL) BS | `ppu_m530` (SOL) TPOT ms | `ppu_m530` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TPOT ms | `h100_sxm` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TPOT ms | `gb200` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TPOT ms | `h200_sxm` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TPOT ms | `gb300` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TPOT ms | `b200_sxm` (SOL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TPOT ms | `h20` (EMPIRICAL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TPOT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TPOT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TPOT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TPOT ms | `gb200` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TPOT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TPOT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TPOT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TPOT ms | `l20` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TPOT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TPOT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TPOT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TPOT ms | `gb300` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TPOT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu | `ppu_m890p` (EMPIRICAL) BS | `ppu_m890p` (EMPIRICAL) TPOT ms | `ppu_m890p` (EMPIRICAL) tok/s/gpu | `ppu_m530` (EMPIRICAL) BS | `ppu_m530` (EMPIRICAL) TPOT ms | `ppu_m530` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TPOT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TPOT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TPOT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TPOT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `ppu_m890l` (EMPIRICAL) BS | `ppu_m890l` (EMPIRICAL) TPOT ms | `ppu_m890l` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 169 | 49.8 | **3391** | 110 | 34.3 | **3210** | 12 | 49.5 | **242** | 57 | 49.8 | **1145** | 215 | 50.0 | **4301** | 288 | 50.0 | **5761** | 570 | 49.9 | **11414** | 66 | 49.7 | **1329** | 21 | 25.0 | **839** | 153 | 45.5 | **3365** | 683 | 50.0 | **13660** | 68 | 49.8 | **1364** | 4 | 49.6 | **81** | 1 | 26.6 | **38** | 225 | 40.4 | **5567** | 140 | 37.8 | **3703** | 110 | 30.9 | **3555** | 462 | 34.8 | **13271** | 272 | 41.9 | **6498** | 702 | 50.0 | **14051** | 414 | 32.8 | **12632** | 112 | 49.7 | **2254** | 112 | 49.7 | **2254** | 110 | 45.5 | **2419** | 23 | 49.9 | **461** | 430 | 50.0 | **8602** | 21 | 39.6 | **530** | 415 | 50.0 | **8303** | 414 | 50.0 | **8283** | 1 | 43.1 | **23** | 1 | 38.8 | **26** | 101 | 49.7 | **2031** | 25 | 50.0 | **500** | 436 | 50.0 | **8723** | 30 | 49.2 | **609** | 189 | 49.8 | **3793** | 123 | 49.9 | **2466** | 324 | 50.0 | **6485** | 198 | 50.0 | **3961** | 139 | 49.9 | **2784** | 1 | 38.8 | **26** | 187 | 50.0 | **3743** |
| 32000 | 35 | 40.0 | **874** | 14 | 28.4 | **493** | 2 | 46.9 | **43** | 12 | 49.9 | **241** | 53 | 43.9 | **1209** | 46 | 48.6 | **946** | 91 | 44.0 | **2070** | 11 | 49.2 | **223** | 2 | 19.4 | **103** | 20 | 28.3 | **707** | 91 | 42.8 | **2125** | 15 | 49.5 | **303** | 1 | 33.5 | **30** | 1 | 29.3 | **34** | 29 | 32.7 | **886** | 18 | 30.5 | **590** | 14 | 28.0 | **500** | 60 | 28.7 | **2093** | 35 | 34.9 | **1003** | 92 | 41.5 | **2218** | 54 | 28.0 | **1928** | 29 | 49.5 | **586** | 20 | 40.5 | **493** | 14 | 40.0 | **350** | 4 | 48.9 | **82** | 60 | 41.6 | **1441** | 2 | 29.8 | **67** | 72 | 49.9 | **1442** | 54 | 40.8 | **1325** | 1 | 47.0 | **21** | 1 | 42.2 | **24** | 14 | 40.9 | **343** | 6 | 49.2 | **122** | 76 | 49.8 | **1526** | 8 | 49.1 | **163** | 32 | 50.0 | **640** | 18 | 43.8 | **411** | 68 | 49.6 | **1371** | 35 | 49.0 | **714** | 40 | 49.9 | **802** | 1 | 42.2 | **24** | 29 | 46.5 | **624** |
| 64000 | 17 | 38.7 | **439** | 7 | 28.0 | **250** | 1 | 32.4 | **31** | 6 | 48.4 | **124** | 26 | 41.8 | **622** | 23 | 48.0 | **479** | 45 | 42.3 | **1064** | 5 | 46.7 | **107** | 1 | 14.7 | **68** | 10 | 28.0 | **357** | 45 | 41.7 | **1078** | 8 | 49.8 | **161** | 1 | 37.1 | **27** | 1 | 32.4 | **31** | 14 | 31.5 | **444** | 9 | 30.2 | **298** | 7 | 27.7 | **252** | 30 | 28.2 | **1064** | 17 | 33.7 | **505** | 46 | 40.8 | **1128** | 27 | 27.6 | **978** | 15 | 49.6 | **302** | 10 | 40.0 | **250** | 7 | 39.6 | **177** | 3 | 47.2 | **64** | 30 | 40.8 | **735** | 1 | 23.8 | **42** | 37 | 49.9 | **741** | 27 | 40.0 | **675** | 1 | 51.0 | **20** | 1 | 45.5 | **22** | 7 | 40.0 | **175** | 3 | 47.7 | **63** | 39 | 49.7 | **784** | 4 | 47.2 | **85** | 16 | 49.4 | **324** | 9 | 43.2 | **209** | 36 | 49.8 | **723** | 17 | 47.2 | **360** | 21 | 50.0 | **420** | 1 | 45.5 | **22** | 14 | 44.8 | **312** |
# 各 ISL 详细拆解

## ISL=4000, `h20` (SOL), BS=169, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.998 | 48.2% | `generation_attention` (query_generation_attention, memory): attn b=169 s=4176 n=64/n_kv=4 h=128  → 单次 **0.1739 ms** × 94 层 = **16.345 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 169×9216×4096 (fp8)  → 单次 **0.0431 ms** × 94 层 = **4.052 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 169×4096×8192 (fp8)  → 单次 **0.0383 ms** × 94 层 = **3.602 ms** |
| Logits + Other | 1.422 | 2.9% | `generation_logits_gemm` (query_gemm, compute): GEMM 169×151936×4096 (float16)  → 单次 **1.4213 ms** × 1 层 = **1.421 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,384,448B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.254 | 0.5% | `generation_add_norm_1` (query_mem_op, memory): mem-op 5,537,792B  → 单次 **0.0014 ms** × 94 层 = **0.127 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 5,537,792B  → 单次 **0.0014 ms** × 94 层 = **0.127 ms** |
| * GEMM | 0.113 | 0.2% | `generation_router_gemm` (query_gemm, compute): GEMM 169×128×4096 (float16)  → 单次 **0.0012 ms** × 94 层 = **0.113 ms** |
| * MoE Communication | 7.843 | 15.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=169·topk=8, H=4096, D+C=5,537,792+11,075,584B, intra on bw=450,000,000,000B/s  → 单次 **0.0834 ms** × 94 层 = **7.843 ms** |
| * MoE Compute | 16.207 | 32.5% | `generation_moe` (query_moe, compute): MoE tok=1352·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1724 ms** × 94 层 = **16.207 ms** |
| **总计** | **49.836** | **100%** | |

> 通信合计:7.84 ms(15.7%)  — 计算合计:41.99 ms(84.3%)  — 通信/计算 = 0.19×

## ISL=4000, `h800_sxm` (SOL), BS=110, TPOT=34.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.100 | 44.1% | `generation_attention` (query_generation_attention, memory): attn b=110 s=4176 n=64/n_kv=4 h=128  → 单次 **0.1385 ms** × 94 层 = **13.020 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 110×9216×4096 (fp8)  → 单次 **0.0117 ms** × 94 层 = **1.100 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 110×4096×8192 (fp8)  → 单次 **0.0104 ms** × 94 层 = **0.979 ms** |
| Logits + Other | 0.382 | 1.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 110×151936×4096 (float16)  → 单次 **0.3818 ms** × 1 层 = **0.382 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 901,120B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.202 | 0.6% | `generation_add_norm_1` (query_mem_op, memory): mem-op 3,604,480B  → 单次 **0.0011 ms** × 94 层 = **0.101 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 3,604,480B  → 单次 **0.0011 ms** × 94 层 = **0.101 ms** |
| * GEMM | 0.055 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 110×128×4096 (float16)  → 单次 **0.0006 ms** × 94 层 = **0.055 ms** |
| * MoE Communication | 9.739 | 28.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=110·topk=8, H=4096, D+C=3,604,480+7,208,960B, intra on bw=200,000,000,000B/s  → 单次 **0.1036 ms** × 94 层 = **9.739 ms** |
| * MoE Compute | 8.790 | 25.6% | `generation_moe` (query_moe, memory): MoE tok=880·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0935 ms** × 94 层 = **8.790 ms** |
| **总计** | **34.269** | **100%** | |

> 通信合计:9.74 ms(28.4%)  — 计算合计:24.53 ms(71.6%)  — 通信/计算 = 0.40×

## ISL=4000, `rtx4090_48gb` (SOL), BS=12, TPOT=49.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11.399 | 23.0% | `generation_attention` (query_generation_attention, memory): attn b=12 s=4176 n=64/n_kv=4 h=128  → 单次 **0.0502 ms** × 94 层 = **4.721 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 12×9216×4096 (fp8)  → 单次 **0.0376 ms** × 94 层 = **3.535 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 12×4096×8192 (fp8)  → 单次 **0.0334 ms** × 94 层 = **3.143 ms** |
| Logits + Other | 1.239 | 2.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 12×151936×4096 (float16)  → 单次 **1.2385 ms** × 1 层 = **1.238 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 98,304B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.073 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 393,216B  → 单次 **0.0004 ms** × 94 层 = **0.037 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 393,216B  → 单次 **0.0004 ms** × 94 层 = **0.037 ms** |
| * GEMM | 0.107 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 12×128×4096 (float16)  → 单次 **0.0011 ms** × 94 层 = **0.107 ms** |
| * MoE Communication | 8.419 | 17.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=12·topk=8, H=4096, D+C=393,216+786,432B, intra on bw=28,000,000,000B/s  → 单次 **0.0896 ms** × 94 层 = **8.419 ms** |
| * MoE Compute | 28.276 | 57.1% | `generation_moe` (query_moe, memory): MoE tok=96·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.3008 ms** × 94 层 = **28.276 ms** |
| **总计** | **49.513** | **100%** | |

> 通信合计:8.42 ms(17.0%)  — 计算合计:41.09 ms(83.0%)  — 通信/计算 = 0.20×

## ISL=4000, `rtx_pro_5000` (SOL), BS=57, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.680 | 39.5% | `generation_attention` (query_generation_attention, memory): attn b=57 s=4176 n=64/n_kv=4 h=128  → 单次 **0.1789 ms** × 94 层 = **16.817 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 57×9216×4096 (nvfp4)  → 单次 **0.0161 ms** × 94 层 = **1.515 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 57×4096×8192 (nvfp4)  → 单次 **0.0143 ms** × 94 层 = **1.348 ms** |
| Logits + Other | 0.940 | 1.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 57×151936×4096 (float16)  → 单次 **0.9393 ms** × 1 层 = **0.939 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 466,944B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.261 | 0.5% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,867,776B  → 单次 **0.0014 ms** × 94 层 = **0.131 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,867,776B  → 单次 **0.0014 ms** × 94 层 = **0.131 ms** |
| * GEMM | 0.107 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 57×128×4096 (float16)  → 单次 **0.0011 ms** × 94 层 = **0.107 ms** |
| * MoE Communication | 16.670 | 33.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=57·topk=8, H=4096, D+C=1,867,776+3,735,552B, intra on bw=48,000,000,000B/s  → 单次 **0.1773 ms** × 94 层 = **16.670 ms** |
| * MoE Compute | 12.110 | 24.3% | `generation_moe` (query_moe, memory): MoE tok=456·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1288 ms** × 94 层 = **12.110 ms** |
| **总计** | **49.768** | **100%** | |

> 通信合计:16.67 ms(33.5%)  — 计算合计:33.10 ms(66.5%)  — 通信/计算 = 0.50×

## ISL=4000, `mi308x` (SOL), BS=215, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.184 | 46.4% | `generation_attention` (query_generation_attention, memory): attn b=215 s=4176 n=64/n_kv=4 h=128  → 单次 **0.1711 ms** × 94 层 = **16.086 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 215×9216×4096 (fp8)  → 单次 **0.0400 ms** × 94 层 = **3.758 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 215×4096×8192 (fp8)  → 单次 **0.0355 ms** × 94 层 = **3.341 ms** |
| Logits + Other | 1.319 | 2.6% | `generation_logits_gemm` (query_gemm, compute): GEMM 215×151936×4096 (float16)  → 单次 **1.3182 ms** × 1 层 = **1.318 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,761,280B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.250 | 0.5% | `generation_add_norm_1` (query_mem_op, memory): mem-op 7,045,120B  → 单次 **0.0013 ms** × 94 层 = **0.125 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 7,045,120B  → 单次 **0.0013 ms** × 94 层 = **0.125 ms** |
| * GEMM | 0.104 | 0.2% | `generation_router_gemm` (query_gemm, compute): GEMM 215×128×4096 (float16)  → 单次 **0.0011 ms** × 94 层 = **0.104 ms** |
| * MoE Communication | 10.095 | 20.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=215·topk=8, H=4096, D+C=7,045,120+14,090,240B, intra on bw=4.480e+11B/s  → 单次 **0.1074 ms** × 94 层 = **10.095 ms** |
| * MoE Compute | 15.033 | 30.1% | `generation_moe` (query_moe, compute): MoE tok=1720·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1599 ms** × 94 层 = **15.033 ms** |
| **总计** | **49.985** | **100%** | |

> 通信合计:10.10 ms(20.2%)  — 计算合计:39.89 ms(79.8%)  — 通信/计算 = 0.25×

## ISL=4000, `ppu_m890p` (SOL), BS=288, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.914 | 71.8% | `generation_attention` (query_generation_attention, memory): attn b=288 s=4176 n=64/n_kv=4 h=128  → 单次 **0.3573 ms** × 94 层 = **33.588 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 288×9216×4096 (nvfp4)  → 单次 **0.0131 ms** × 94 层 = **1.231 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 288×4096×8192 (nvfp4)  → 单次 **0.0116 ms** × 94 层 = **1.094 ms** |
| Logits + Other | 0.864 | 1.7% | `generation_logits_gemm` (query_gemm, compute): GEMM 288×151936×4096 (float16)  → 单次 **0.8638 ms** × 1 层 = **0.864 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,359,296B  → 单次 **0.0007 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.522 | 1.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 9,437,184B  → 单次 **0.0028 ms** × 94 层 = **0.261 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 9,437,184B  → 单次 **0.0028 ms** × 94 层 = **0.261 ms** |
| * GEMM | 0.096 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 288×128×4096 (float16)  → 单次 **0.0010 ms** × 94 层 = **0.096 ms** |
| * MoE Communication | 7.674 | 15.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=288·topk=8, H=4096, D+C=9,437,184+18,874,368B, intra on bw=800,000,000,000B/s  → 单次 **0.0816 ms** × 94 层 = **7.674 ms** |
| * MoE Compute | 4.925 | 9.9% | `generation_moe` (query_moe, compute): MoE tok=18432·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0524 ms** × 94 层 = **4.925 ms** |
| **总计** | **49.995** | **100%** | |

> 通信合计:7.67 ms(15.3%)  — 计算合计:42.32 ms(84.7%)  — 通信/计算 = 0.18×

## ISL=4000, `mi355x` (SOL), BS=570, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.012 | 58.1% | `generation_attention` (query_generation_attention, memory): attn b=570 s=4176 n=64/n_kv=4 h=128  → 单次 **0.3006 ms** × 94 层 = **28.253 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 570×9216×4096 (nvfp4)  → 单次 **0.0043 ms** × 94 层 = **0.402 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 570×4096×8192 (nvfp4)  → 单次 **0.0038 ms** × 94 层 = **0.357 ms** |
| Logits + Other | 0.282 | 0.6% | `generation_logits_gemm` (query_gemm, compute): GEMM 570×151936×4096 (float16)  → 单次 **0.2819 ms** × 1 层 = **0.282 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 4,669,440B  → 单次 **0.0006 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.439 | 0.9% | `generation_add_norm_1` (query_mem_op, memory): mem-op 18,677,760B  → 单次 **0.0023 ms** × 94 层 = **0.219 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 18,677,760B  → 单次 **0.0023 ms** × 94 层 = **0.219 ms** |
| * GEMM | 0.069 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 570×128×4096 (float16)  → 单次 **0.0007 ms** × 94 层 = **0.069 ms** |
| * MoE Communication | 17.759 | 35.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=570·topk=8, H=4096, D+C=18,677,760+37,355,520B, intra on bw=5.375e+11B/s  → 单次 **0.1889 ms** × 94 层 = **17.759 ms** |
| * MoE Compute | 2.382 | 4.8% | `generation_moe` (query_moe, memory): MoE tok=4560·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0253 ms** × 94 层 = **2.382 ms** |
| **总计** | **49.943** | **100%** | |

> 通信合计:17.76 ms(35.6%)  — 计算合计:32.18 ms(64.4%)  — 通信/计算 = 0.55×

## ISL=4000, `ascend_950pr` (SOL), BS=66, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18.769 | 37.8% | `generation_attention` (query_generation_attention, memory): attn b=66 s=4176 n=64/n_kv=4 h=128  → 单次 **0.1740 ms** × 94 层 = **16.357 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 66×9216×4096 (nvfp4)  → 单次 **0.0136 ms** × 94 层 = **1.277 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 66×4096×8192 (nvfp4)  → 单次 **0.0121 ms** × 94 层 = **1.136 ms** |
| Logits + Other | 0.791 | 1.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 66×151936×4096 (float16)  → 单次 **0.7908 ms** × 1 层 = **0.791 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 540,672B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.254 | 0.5% | `generation_add_norm_1` (query_mem_op, memory): mem-op 2,162,688B  → 单次 **0.0014 ms** × 94 层 = **0.127 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 2,162,688B  → 单次 **0.0014 ms** × 94 层 = **0.127 ms** |
| * GEMM | 0.094 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 66×128×4096 (float16)  → 单次 **0.0010 ms** × 94 层 = **0.094 ms** |
| * MoE Communication | 9.568 | 19.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=66·topk=8, H=4096, D+C=2,162,688+4,325,376B, intra on bw=1.500e+11B/s  → 单次 **0.1018 ms** × 94 层 = **9.568 ms** |
| * MoE Compute | 20.183 | 40.6% | `generation_moe` (query_moe, memory): MoE tok=264·topk=8, H=4096, I=1536, E=128/EP=4  → 单次 **0.2147 ms** × 94 层 = **20.183 ms** |
| **总计** | **49.660** | **100%** | |

> 通信合计:9.57 ms(19.3%)  — 计算合计:40.09 ms(80.7%)  — 通信/计算 = 0.24×

## ISL=4000, `rtx5090` (SOL), BS=21, TPOT=25.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.736 | 26.9% | `generation_attention` (query_generation_attention, memory): attn b=21 s=4176 n=64/n_kv=4 h=128  → 单次 **0.0492 ms** × 94 层 = **4.626 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 21×9216×4096 (nvfp4)  → 单次 **0.0119 ms** × 94 层 = **1.117 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 21×4096×8192 (nvfp4)  → 单次 **0.0106 ms** × 94 层 = **0.993 ms** |
| Logits + Other | 0.695 | 2.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 21×151936×4096 (float16)  → 单次 **0.6951 ms** × 1 层 = **0.695 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.072 | 0.3% | `generation_add_norm_1` (query_mem_op, memory): mem-op 688,128B  → 单次 **0.0004 ms** × 94 层 = **0.036 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 688,128B  → 单次 **0.0004 ms** × 94 层 = **0.036 ms** |
| * GEMM | 0.064 | 0.3% | `generation_router_gemm` (query_gemm, memory): GEMM 21×128×4096 (float16)  → 单次 **0.0007 ms** × 94 层 = **0.064 ms** |
| * MoE Communication | 8.516 | 34.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=21·topk=8, H=4096, D+C=688,128+1,376,256B, intra on bw=48,000,000,000B/s  → 单次 **0.0906 ms** × 94 层 = **8.516 ms** |
| * MoE Compute | 8.934 | 35.7% | `generation_moe` (query_moe, memory): MoE tok=168·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0950 ms** × 94 层 = **8.934 ms** |
| **总计** | **25.018** | **100%** | |

> 通信合计:8.52 ms(34.0%)  — 计算合计:16.50 ms(66.0%)  — 通信/计算 = 0.52×

## ISL=4000, `h20_96gb` (SOL), BS=153, TPOT=45.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.726 | 47.8% | `generation_attention` (query_generation_attention, memory): attn b=153 s=4176 n=64/n_kv=4 h=128  → 单次 **0.1574 ms** × 94 层 = **14.797 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 153×9216×4096 (fp8)  → 单次 **0.0390 ms** × 94 层 = **3.668 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 153×4096×8192 (fp8)  → 单次 **0.0347 ms** × 94 层 = **3.261 ms** |
| Logits + Other | 1.287 | 2.8% | `generation_logits_gemm` (query_gemm, compute): GEMM 153×151936×4096 (float16)  → 单次 **1.2867 ms** × 1 层 = **1.287 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,253,376B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.230 | 0.5% | `generation_add_norm_1` (query_mem_op, memory): mem-op 5,013,504B  → 单次 **0.0012 ms** × 94 层 = **0.115 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 5,013,504B  → 单次 **0.0012 ms** × 94 层 = **0.115 ms** |
| * GEMM | 0.102 | 0.2% | `generation_router_gemm` (query_gemm, compute): GEMM 153×128×4096 (float16)  → 单次 **0.0011 ms** × 94 层 = **0.102 ms** |
| * MoE Communication | 7.456 | 16.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=153·topk=8, H=4096, D+C=5,013,504+10,027,008B, intra on bw=450,000,000,000B/s  → 单次 **0.0793 ms** × 94 层 = **7.456 ms** |
| * MoE Compute | 14.673 | 32.3% | `generation_moe` (query_moe, compute): MoE tok=1224·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1561 ms** × 94 层 = **14.673 ms** |
| **总计** | **45.474** | **100%** | |

> 通信合计:7.46 ms(16.4%)  — 计算合计:38.02 ms(83.6%)  — 通信/计算 = 0.20×

## ISL=4000, `b300_sxm` (SOL), BS=683, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.551 | 69.1% | `generation_attention` (query_generation_attention, memory): attn b=683 s=4176 n=64/n_kv=4 h=128  → 单次 **0.3601 ms** × 94 层 = **33.853 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 683×9216×4096 (nvfp4)  → 单次 **0.0039 ms** × 94 层 = **0.369 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 683×4096×8192 (nvfp4)  → 单次 **0.0035 ms** × 94 层 = **0.328 ms** |
| Logits + Other | 0.379 | 0.8% | `generation_logits_gemm` (query_gemm, compute): GEMM 683×151936×4096 (float16)  → 单次 **0.3778 ms** × 1 层 = **0.378 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 5,595,136B  → 单次 **0.0007 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.526 | 1.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 22,380,544B  → 单次 **0.0028 ms** × 94 层 = **0.263 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 22,380,544B  → 单次 **0.0028 ms** × 94 层 = **0.263 ms** |
| * GEMM | 0.080 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 683×128×4096 (float16)  → 单次 **0.0009 ms** × 94 层 = **0.080 ms** |
| * MoE Communication | 12.010 | 24.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=683·topk=8, H=4096, D+C=22,380,544+44,761,088B, intra on bw=900,000,000,000B/s  → 单次 **0.1278 ms** × 94 层 = **12.010 ms** |
| * MoE Compute | 2.458 | 4.9% | `generation_moe` (query_moe, memory): MoE tok=5464·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0262 ms** × 94 层 = **2.458 ms** |
| **总计** | **50.004** | **100%** | |

> 通信合计:12.01 ms(24.0%)  — 计算合计:37.99 ms(76.0%)  — 通信/计算 = 0.32×

## ISL=4000, `rtx_pro_6000` (SOL), BS=68, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.302 | 38.7% | `generation_attention` (query_generation_attention, memory): attn b=68 s=4176 n=64/n_kv=4 h=128  → 单次 **0.1796 ms** × 94 层 = **16.884 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 68×9216×4096 (nvfp4)  → 单次 **0.0136 ms** × 94 层 = **1.280 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 68×4096×8192 (nvfp4)  → 单次 **0.0121 ms** × 94 层 = **1.139 ms** |
| Logits + Other | 0.793 | 1.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 68×151936×4096 (float16)  → 单次 **0.7927 ms** × 1 层 = **0.793 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 557,056B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.262 | 0.5% | `generation_add_norm_1` (query_mem_op, memory): mem-op 2,228,224B  → 单次 **0.0014 ms** × 94 层 = **0.131 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 2,228,224B  → 单次 **0.0014 ms** × 94 层 = **0.131 ms** |
| * GEMM | 0.096 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 68×128×4096 (float16)  → 单次 **0.0010 ms** × 94 层 = **0.096 ms** |
| * MoE Communication | 19.161 | 38.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=68·topk=8, H=4096, D+C=2,228,224+4,456,448B, intra on bw=48,000,000,000B/s  → 单次 **0.2038 ms** × 94 层 = **19.161 ms** |
| * MoE Compute | 10.229 | 20.5% | `generation_moe` (query_moe, memory): MoE tok=544·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1088 ms** × 94 层 = **10.229 ms** |
| **总计** | **49.843** | **100%** | |

> 通信合计:19.16 ms(38.4%)  — 计算合计:30.68 ms(61.6%)  — 通信/计算 = 0.62×

## ISL=4000, `l20` (SOL), BS=4, TPOT=49.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9.604 | 19.4% | `generation_qkv_gemm` (query_gemm, memory): GEMM 4×9216×4096 (fp8)  → 单次 **0.0438 ms** × 94 层 = **4.113 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 4×4096×8192 (fp8)  → 单次 **0.0389 ms** × 94 层 = **3.656 ms**<br>`generation_attention` (query_generation_attention, memory): attn b=4 s=4176 n=64/n_kv=4 h=128  → 单次 **0.0195 ms** × 94 层 = **1.836 ms** |
| Logits + Other | 1.442 | 2.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 4×151936×4096 (float16)  → 单次 **1.4420 ms** × 1 层 = **1.442 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 32,768B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.029 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 131,072B  → 单次 **0.0002 ms** × 94 层 = **0.014 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 131,072B  → 单次 **0.0002 ms** × 94 层 = **0.014 ms** |
| * GEMM | 0.118 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 4×128×4096 (float16)  → 单次 **0.0013 ms** × 94 层 = **0.118 ms** |
| * MoE Communication | 5.499 | 11.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=4·topk=8, H=4096, D+C=131,072+262,144B, intra on bw=25,000,000,000B/s  → 单次 **0.0585 ms** × 94 层 = **5.499 ms** |
| * MoE Compute | 32.900 | 66.3% | `generation_moe` (query_moe, memory): MoE tok=32·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.3500 ms** × 94 层 = **32.900 ms** |
| **总计** | **49.592** | **100%** | |

> 通信合计:5.50 ms(11.1%)  — 计算合计:44.09 ms(88.9%)  — 通信/计算 = 0.12×

## ISL=4000, `rtx4090` (SOL), BS=1, TPOT=26.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.046 | 26.5% | `generation_qkv_gemm` (query_gemm, memory): GEMM 1×9216×4096 (fp8)  → 单次 **0.0375 ms** × 94 层 = **3.521 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×4096×8192 (fp8)  → 单次 **0.0333 ms** × 94 层 = **3.130 ms**<br>`generation_attention` (query_generation_attention, memory): attn b=1 s=4193 n=64/n_kv=4 h=128  → 单次 **0.0042 ms** × 94 层 = **0.394 ms** |
| Logits + Other | 1.235 | 4.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×151936×4096 (float16)  → 单次 **1.2351 ms** × 1 层 = **1.235 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 8,192B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.006 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 32,768B  → 单次 **0.0000 ms** × 94 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 32,768B  → 单次 **0.0000 ms** × 94 层 = **0.003 ms** |
| * GEMM | 0.099 | 0.4% | `generation_router_gemm` (query_gemm, memory): GEMM 1×128×4096 (float16)  → 单次 **0.0010 ms** × 94 层 = **0.099 ms** |
| * MoE Communication | 4.148 | 15.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=4096, D+C=32,768+65,536B, intra on bw=28,000,000,000B/s  → 单次 **0.0441 ms** × 94 层 = **4.148 ms** |
| * MoE Compute | 14.090 | 52.9% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1499 ms** × 94 层 = **14.090 ms** |
| **总计** | **26.624** | **100%** | |

> 通信合计:4.15 ms(15.6%)  — 计算合计:22.48 ms(84.4%)  — 通信/计算 = 0.18×

## ISL=4000, `ppu_m890l` (SOL), BS=225, TPOT=40.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 28.209 | 69.8% | `generation_attention` (query_generation_attention, memory): attn b=225 s=4176 n=64/n_kv=4 h=128  → 单次 **0.2792 ms** × 94 层 = **26.241 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 225×9216×4096 (nvfp4)  → 单次 **0.0111 ms** × 94 层 = **1.042 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 225×4096×8192 (nvfp4)  → 单次 **0.0099 ms** × 94 层 = **0.926 ms** |
| Logits + Other | 0.732 | 1.8% | `generation_logits_gemm` (query_gemm, compute): GEMM 225×151936×4096 (float16)  → 单次 **0.7312 ms** × 1 层 = **0.731 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,843,200B  → 单次 **0.0005 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.408 | 1.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 7,372,800B  → 单次 **0.0022 ms** × 94 层 = **0.204 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 7,372,800B  → 单次 **0.0022 ms** × 94 层 = **0.204 ms** |
| * GEMM | 0.082 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 225×128×4096 (float16)  → 单次 **0.0009 ms** × 94 层 = **0.082 ms** |
| * MoE Communication | 6.818 | 16.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=225·topk=8, H=4096, D+C=7,372,800+14,745,600B, intra on bw=800,000,000,000B/s  → 单次 **0.0725 ms** × 94 层 = **6.818 ms** |
| * MoE Compute | 4.169 | 10.3% | `generation_moe` (query_moe, compute): MoE tok=14400·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0444 ms** × 94 层 = **4.169 ms** |
| **总计** | **40.417** | **100%** | |

> 通信合计:6.82 ms(16.9%)  — 计算合计:33.60 ms(83.1%)  — 通信/计算 = 0.20×

## ISL=4000, `ppu_m530` (SOL), BS=140, TPOT=37.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 25.042 | 66.2% | `generation_attention` (query_generation_attention, memory): attn b=140 s=4176 n=64/n_kv=4 h=128  → 单次 **0.2461 ms** × 94 层 = **23.131 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 140×9216×4096 (nvfp4)  → 单次 **0.0108 ms** × 94 层 = **1.012 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 140×4096×8192 (nvfp4)  → 单次 **0.0096 ms** × 94 层 = **0.899 ms** |
| Logits + Other | 0.709 | 1.9% | `generation_logits_gemm` (query_gemm, compute): GEMM 140×151936×4096 (float16)  → 单次 **0.7083 ms** × 1 层 = **0.708 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,146,880B  → 单次 **0.0005 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.359 | 1.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 4,587,520B  → 单次 **0.0019 ms** × 94 层 = **0.180 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 4,587,520B  → 单次 **0.0019 ms** × 94 层 = **0.180 ms** |
| * GEMM | 0.087 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 140×128×4096 (float16)  → 单次 **0.0009 ms** × 94 层 = **0.087 ms** |
| * MoE Communication | 7.565 | 20.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=140·topk=8, H=4096, D+C=4,587,520+9,175,040B, intra on bw=400,000,000,000B/s  → 单次 **0.0805 ms** × 94 层 = **7.565 ms** |
| * MoE Compute | 4.047 | 10.7% | `generation_moe` (query_moe, compute): MoE tok=8960·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0431 ms** × 94 层 = **4.047 ms** |
| **总计** | **37.809** | **100%** | |

> 通信合计:7.56 ms(20.0%)  — 计算合计:30.24 ms(80.0%)  — 通信/计算 = 0.25×

## ISL=4000, `h100_sxm` (SOL), BS=110, TPOT=30.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.100 | 48.8% | `generation_attention` (query_generation_attention, memory): attn b=110 s=4176 n=64/n_kv=4 h=128  → 单次 **0.1385 ms** × 94 层 = **13.020 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 110×9216×4096 (fp8)  → 单次 **0.0117 ms** × 94 层 = **1.100 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 110×4096×8192 (fp8)  → 单次 **0.0104 ms** × 94 层 = **0.979 ms** |
| Logits + Other | 0.382 | 1.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 110×151936×4096 (float16)  → 单次 **0.3818 ms** × 1 层 = **0.382 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 901,120B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.202 | 0.7% | `generation_add_norm_1` (query_mem_op, memory): mem-op 3,604,480B  → 单次 **0.0011 ms** × 94 层 = **0.101 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 3,604,480B  → 单次 **0.0011 ms** × 94 层 = **0.101 ms** |
| * GEMM | 0.055 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 110×128×4096 (float16)  → 单次 **0.0006 ms** × 94 层 = **0.055 ms** |
| * MoE Communication | 6.417 | 20.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=110·topk=8, H=4096, D+C=3,604,480+7,208,960B, intra on bw=450,000,000,000B/s  → 单次 **0.0683 ms** × 94 层 = **6.417 ms** |
| * MoE Compute | 8.790 | 28.4% | `generation_moe` (query_moe, memory): MoE tok=880·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0935 ms** × 94 层 = **8.790 ms** |
| **总计** | **30.947** | **100%** | |

> 通信合计:6.42 ms(20.7%)  — 计算合计:24.53 ms(79.3%)  — 通信/计算 = 0.26×

## ISL=4000, `gb200` (SOL), BS=462, TPOT=34.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.519 | 67.6% | `generation_attention` (query_generation_attention, memory): attn b=462 s=4176 n=64/n_kv=4 h=128  → 单次 **0.2436 ms** × 94 层 = **22.899 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 462×9216×4096 (nvfp4)  → 单次 **0.0035 ms** × 94 层 = **0.328 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 462×4096×8192 (nvfp4)  → 单次 **0.0031 ms** × 94 层 = **0.291 ms** |
| Logits + Other | 0.230 | 0.7% | `generation_logits_gemm` (query_gemm, compute): GEMM 462×151936×4096 (float16)  → 单次 **0.2300 ms** × 1 层 = **0.230 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 3,784,704B  → 单次 **0.0005 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.356 | 1.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 15,138,816B  → 单次 **0.0019 ms** × 94 层 = **0.178 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 15,138,816B  → 单次 **0.0019 ms** × 94 层 = **0.178 ms** |
| * GEMM | 0.058 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 462×128×4096 (float16)  → 单次 **0.0006 ms** × 94 层 = **0.058 ms** |
| * MoE Communication | 9.341 | 26.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=462·topk=8, H=4096, D+C=15,138,816+30,277,632B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0994 ms** × 94 层 = **9.341 ms** |
| * MoE Compute | 1.311 | 3.8% | `generation_moe` (query_moe, compute): MoE tok=29568·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0140 ms** × 94 层 = **1.311 ms** |
| **总计** | **34.815** | **100%** | |

> 通信合计:9.34 ms(26.8%)  — 计算合计:25.47 ms(73.2%)  — 通信/计算 = 0.37×

## ISL=4000, `h200_sxm` (SOL), BS=272, TPOT=41.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.313 | 58.1% | `generation_attention` (query_generation_attention, memory): attn b=272 s=4176 n=64/n_kv=4 h=128  → 单次 **0.2390 ms** × 94 层 = **22.470 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 272×9216×4096 (fp8)  → 单次 **0.0104 ms** × 94 层 = **0.976 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 272×4096×8192 (fp8)  → 单次 **0.0092 ms** × 94 层 = **0.867 ms** |
| Logits + Other | 0.343 | 0.8% | `generation_logits_gemm` (query_gemm, compute): GEMM 272×151936×4096 (float16)  → 单次 **0.3423 ms** × 1 层 = **0.342 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,228,224B  → 单次 **0.0005 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.349 | 0.8% | `generation_add_norm_1` (query_mem_op, memory): mem-op 8,912,896B  → 单次 **0.0019 ms** × 94 层 = **0.175 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 8,912,896B  → 单次 **0.0019 ms** × 94 层 = **0.175 ms** |
| * GEMM | 0.066 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 272×128×4096 (float16)  → 单次 **0.0007 ms** × 94 层 = **0.066 ms** |
| * MoE Communication | 10.331 | 24.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=272·topk=8, H=4096, D+C=8,912,896+17,825,792B, intra on bw=450,000,000,000B/s  → 单次 **0.1099 ms** × 94 层 = **10.331 ms** |
| * MoE Compute | 6.459 | 15.4% | `generation_moe` (query_moe, memory): MoE tok=2176·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0687 ms** × 94 层 = **6.459 ms** |
| **总计** | **41.861** | **100%** | |

> 通信合计:10.33 ms(24.7%)  — 计算合计:31.53 ms(75.3%)  — 通信/计算 = 0.33×

## ISL=4000, `gb300` (SOL), BS=702, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.423 | 70.9% | `generation_attention` (query_generation_attention, memory): attn b=702 s=4176 n=64/n_kv=4 h=128  → 单次 **0.3702 ms** × 94 层 = **34.795 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 702×9216×4096 (nvfp4)  → 单次 **0.0035 ms** × 94 层 = **0.332 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 702×4096×8192 (nvfp4)  → 单次 **0.0031 ms** × 94 层 = **0.295 ms** |
| Logits + Other | 0.350 | 0.7% | `generation_logits_gemm` (query_gemm, compute): GEMM 702×151936×4096 (float16)  → 单次 **0.3495 ms** × 1 层 = **0.350 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 5,750,784B  → 单次 **0.0007 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.541 | 1.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 23,003,136B  → 单次 **0.0029 ms** × 94 层 = **0.270 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 23,003,136B  → 单次 **0.0029 ms** × 94 层 = **0.270 ms** |
| * GEMM | 0.082 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 702×128×4096 (float16)  → 单次 **0.0009 ms** × 94 层 = **0.082 ms** |
| * MoE Communication | 12.240 | 24.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=702·topk=8, H=4096, D+C=23,003,136+46,006,272B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.1302 ms** × 94 层 = **12.240 ms** |
| * MoE Compute | 1.329 | 2.7% | `generation_moe` (query_moe, compute): MoE tok=44928·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0141 ms** × 94 层 = **1.329 ms** |
| **总计** | **49.963** | **100%** | |

> 通信合计:12.24 ms(24.5%)  — 计算合计:37.72 ms(75.5%)  — 通信/计算 = 0.32×

## ISL=4000, `b200_sxm` (SOL), BS=414, TPOT=32.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.137 | 64.5% | `generation_attention` (query_generation_attention, memory): attn b=414 s=4176 n=64/n_kv=4 h=128  → 单次 **0.2183 ms** × 94 层 = **20.520 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 414×9216×4096 (nvfp4)  → 单次 **0.0035 ms** × 94 层 = **0.326 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 414×4096×8192 (nvfp4)  → 单次 **0.0031 ms** × 94 层 = **0.290 ms** |
| Logits + Other | 0.229 | 0.7% | `generation_logits_gemm` (query_gemm, compute): GEMM 414×151936×4096 (float16)  → 单次 **0.2290 ms** × 1 层 = **0.229 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 3,391,488B  → 单次 **0.0004 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.319 | 1.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 13,565,952B  → 单次 **0.0017 ms** × 94 层 = **0.159 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 13,565,952B  → 单次 **0.0017 ms** × 94 层 = **0.159 ms** |
| * GEMM | 0.053 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 414×128×4096 (float16)  → 单次 **0.0006 ms** × 94 层 = **0.053 ms** |
| * MoE Communication | 8.761 | 26.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=414·topk=8, H=4096, D+C=13,565,952+27,131,904B, intra on bw=900,000,000,000B/s  → 单次 **0.0932 ms** × 94 层 = **8.761 ms** |
| * MoE Compute | 2.276 | 6.9% | `generation_moe` (query_moe, memory): MoE tok=3312·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0242 ms** × 94 层 = **2.276 ms** |
| **总计** | **32.775** | **100%** | |

> 通信合计:8.76 ms(26.7%)  — 计算合计:24.01 ms(73.3%)  — 通信/计算 = 0.36×

## ISL=32000, `h20` (SOL), BS=35, TPOT=40.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 28.048 | 70.0% | `generation_attention` (query_generation_attention, memory): attn b=35 s=32176 n=64/n_kv=4 h=128  → 单次 **0.2808 ms** × 94 层 = **26.393 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 35×9216×4096 (fp8)  → 单次 **0.0093 ms** × 94 层 = **0.876 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 35×4096×8192 (fp8)  → 单次 **0.0083 ms** × 94 层 = **0.779 ms** |
| Logits + Other | 0.306 | 0.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 35×151936×4096 (float16)  → 单次 **0.3062 ms** × 1 层 = **0.306 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 286,720B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.053 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,146,880B  → 单次 **0.0003 ms** × 94 层 = **0.026 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,146,880B  → 单次 **0.0003 ms** × 94 层 = **0.026 ms** |
| * GEMM | 0.031 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 35×128×4096 (float16)  → 单次 **0.0003 ms** × 94 层 = **0.031 ms** |
| * MoE Communication | 4.606 | 11.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=35·topk=8, H=4096, D+C=1,146,880+2,293,760B, intra on bw=450,000,000,000B/s  → 单次 **0.0490 ms** × 94 层 = **4.606 ms** |
| * MoE Compute | 7.006 | 17.5% | `generation_moe` (query_moe, memory): MoE tok=280·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0745 ms** × 94 层 = **7.006 ms** |
| **总计** | **40.049** | **100%** | |

> 通信合计:4.61 ms(11.5%)  — 计算合计:35.44 ms(88.5%)  — 通信/计算 = 0.13×

## ISL=32000, `h800_sxm` (SOL), BS=14, TPOT=28.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.931 | 52.6% | `generation_attention` (query_generation_attention, memory): attn b=14 s=32176 n=64/n_kv=4 h=128  → 单次 **0.1375 ms** × 94 层 = **12.921 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 14×9216×4096 (fp8)  → 单次 **0.0113 ms** × 94 层 = **1.064 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 14×4096×8192 (fp8)  → 单次 **0.0101 ms** × 94 层 = **0.946 ms** |
| Logits + Other | 0.373 | 1.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 14×151936×4096 (float16)  → 单次 **0.3728 ms** × 1 层 = **0.373 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 114,688B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.026 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 458,752B  → 单次 **0.0001 ms** × 94 层 = **0.013 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 458,752B  → 单次 **0.0001 ms** × 94 层 = **0.013 ms** |
| * GEMM | 0.033 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 14×128×4096 (float16)  → 单次 **0.0003 ms** × 94 层 = **0.033 ms** |
| * MoE Communication | 4.521 | 15.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=14·topk=8, H=4096, D+C=458,752+917,504B, intra on bw=200,000,000,000B/s  → 单次 **0.0481 ms** × 94 层 = **4.521 ms** |
| * MoE Compute | 8.514 | 30.0% | `generation_moe` (query_moe, memory): MoE tok=112·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0906 ms** × 94 层 = **8.514 ms** |
| **总计** | **28.398** | **100%** | |

> 通信合计:4.52 ms(15.9%)  — 计算合计:23.88 ms(84.1%)  — 通信/计算 = 0.19×

## ISL=32000, `b200_sxm` (SOL), BS=54, TPOT=28.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.349 | 76.2% | `generation_attention` (query_generation_attention, memory): attn b=54 s=32176 n=64/n_kv=4 h=128  → 单次 **0.2220 ms** × 94 层 = **20.869 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 54×9216×4096 (nvfp4)  → 单次 **0.0027 ms** × 94 层 = **0.254 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 54×4096×8192 (nvfp4)  → 单次 **0.0024 ms** × 94 层 = **0.226 ms** |
| Logits + Other | 0.158 | 0.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 54×151936×4096 (float16)  → 单次 **0.1577 ms** × 1 层 = **0.158 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 442,368B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.042 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,769,472B  → 单次 **0.0002 ms** × 94 层 = **0.021 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,769,472B  → 单次 **0.0002 ms** × 94 层 = **0.021 ms** |
| * GEMM | 0.018 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 54×128×4096 (float16)  → 单次 **0.0002 ms** × 94 层 = **0.018 ms** |
| * MoE Communication | 4.412 | 15.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=54·topk=8, H=4096, D+C=1,769,472+3,538,944B, intra on bw=900,000,000,000B/s  → 单次 **0.0469 ms** × 94 层 = **4.412 ms** |
| * MoE Compute | 2.033 | 7.3% | `generation_moe` (query_moe, memory): MoE tok=432·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0216 ms** × 94 层 = **2.033 ms** |
| **总计** | **28.011** | **100%** | |

> 通信合计:4.41 ms(15.8%)  — 计算合计:23.60 ms(84.2%)  — 通信/计算 = 0.19×

## ISL=32000, `h20_96gb` (SOL), BS=20, TPOT=28.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.728 | 59.1% | `generation_attention` (query_generation_attention, memory): attn b=20 s=32176 n=64/n_kv=4 h=128  → 单次 **0.1604 ms** × 94 层 = **15.081 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 20×9216×4096 (fp8)  → 单次 **0.0093 ms** × 94 层 = **0.872 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 20×4096×8192 (fp8)  → 单次 **0.0082 ms** × 94 层 = **0.775 ms** |
| Logits + Other | 0.305 | 1.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 20×151936×4096 (float16)  → 单次 **0.3051 ms** × 1 层 = **0.305 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 163,840B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.030 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 655,360B  → 单次 **0.0002 ms** × 94 层 = **0.015 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 655,360B  → 单次 **0.0002 ms** × 94 层 = **0.015 ms** |
| * GEMM | 0.028 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 20×128×4096 (float16)  → 单次 **0.0003 ms** × 94 层 = **0.028 ms** |
| * MoE Communication | 4.243 | 15.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=20·topk=8, H=4096, D+C=655,360+1,310,720B, intra on bw=450,000,000,000B/s  → 单次 **0.0451 ms** × 94 层 = **4.243 ms** |
| * MoE Compute | 6.971 | 24.6% | `generation_moe` (query_moe, memory): MoE tok=160·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0742 ms** × 94 层 = **6.971 ms** |
| **总计** | **28.305** | **100%** | |

> 通信合计:4.24 ms(15.0%)  — 计算合计:24.06 ms(85.0%)  — 通信/计算 = 0.18×

## ISL=32000, `h200_sxm` (SOL), BS=35, TPOT=34.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.958 | 68.7% | `generation_attention` (query_generation_attention, memory): attn b=35 s=32176 n=64/n_kv=4 h=128  → 单次 **0.2398 ms** × 94 层 = **22.544 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 35×9216×4096 (fp8)  → 单次 **0.0080 ms** × 94 层 = **0.748 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 35×4096×8192 (fp8)  → 单次 **0.0071 ms** × 94 层 = **0.666 ms** |
| Logits + Other | 0.262 | 0.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 35×151936×4096 (float16)  → 单次 **0.2616 ms** × 1 层 = **0.262 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 286,720B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.045 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,146,880B  → 单次 **0.0002 ms** × 94 层 = **0.022 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,146,880B  → 单次 **0.0002 ms** × 94 层 = **0.022 ms** |
| * GEMM | 0.026 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 35×128×4096 (float16)  → 单次 **0.0003 ms** × 94 层 = **0.026 ms** |
| * MoE Communication | 4.606 | 13.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=35·topk=8, H=4096, D+C=1,146,880+2,293,760B, intra on bw=450,000,000,000B/s  → 单次 **0.0490 ms** × 94 层 = **4.606 ms** |
| * MoE Compute | 5.984 | 17.2% | `generation_moe` (query_moe, memory): MoE tok=280·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0637 ms** × 94 层 = **5.984 ms** |
| **总计** | **34.880** | **100%** | |

> 通信合计:4.61 ms(13.2%)  — 计算合计:30.27 ms(86.8%)  — 通信/计算 = 0.15×

## ISL=32000, `rtx5090` (SOL), BS=2, TPOT=19.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.531 | 28.5% | `generation_attention` (query_generation_attention, memory): attn b=2 s=32176 n=64/n_kv=4 h=128  → 单次 **0.0365 ms** × 94 层 = **3.435 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 2×9216×4096 (nvfp4)  → 单次 **0.0118 ms** × 94 层 = **1.110 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 2×4096×8192 (nvfp4)  → 单次 **0.0105 ms** × 94 层 = **0.986 ms** |
| Logits + Other | 0.692 | 3.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 2×151936×4096 (float16)  → 单次 **0.6918 ms** × 1 层 = **0.692 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 16,384B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.007 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 65,536B  → 单次 **0.0000 ms** × 94 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 65,536B  → 单次 **0.0000 ms** × 94 层 = **0.003 ms** |
| * GEMM | 0.056 | 0.3% | `generation_router_gemm` (query_gemm, memory): GEMM 2×128×4096 (float16)  → 单次 **0.0006 ms** × 94 层 = **0.056 ms** |
| * MoE Communication | 4.213 | 21.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=2·topk=8, H=4096, D+C=65,536+131,072B, intra on bw=48,000,000,000B/s  → 单次 **0.0448 ms** × 94 层 = **4.213 ms** |
| * MoE Compute | 8.877 | 45.8% | `generation_moe` (query_moe, memory): MoE tok=16·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0944 ms** × 94 层 = **8.877 ms** |
| **总计** | **19.376** | **100%** | |

> 通信合计:4.21 ms(21.7%)  — 计算合计:15.16 ms(78.3%)  — 通信/计算 = 0.28×

## ISL=32000, `ascend_950pr` (SOL), BS=11, TPOT=49.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.621 | 48.0% | `generation_attention` (query_generation_attention, memory): attn b=11 s=32176 n=64/n_kv=4 h=128  → 单次 **0.2261 ms** × 94 层 = **21.255 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 11×9216×4096 (nvfp4)  → 单次 **0.0133 ms** × 94 层 = **1.252 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 11×4096×8192 (nvfp4)  → 单次 **0.0118 ms** × 94 层 = **1.113 ms** |
| Logits + Other | 0.780 | 1.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 11×151936×4096 (float16)  → 单次 **0.7801 ms** × 1 层 = **0.780 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 90,112B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.042 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 360,448B  → 单次 **0.0002 ms** × 94 层 = **0.021 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 360,448B  → 单次 **0.0002 ms** × 94 层 = **0.021 ms** |
| * GEMM | 0.067 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 11×128×4096 (float16)  → 单次 **0.0007 ms** × 94 层 = **0.067 ms** |
| * MoE Communication | 4.728 | 9.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=11·topk=8, H=4096, D+C=360,448+720,896B, intra on bw=1.500e+11B/s  → 单次 **0.0503 ms** × 94 层 = **4.728 ms** |
| * MoE Compute | 19.997 | 40.6% | `generation_moe` (query_moe, memory): MoE tok=44·topk=8, H=4096, I=1536, E=128/EP=4  → 单次 **0.2127 ms** × 94 层 = **19.997 ms** |
| **总计** | **49.236** | **100%** | |

> 通信合计:4.73 ms(9.6%)  — 计算合计:44.51 ms(90.4%)  — 通信/计算 = 0.11×

## ISL=32000, `l20` (SOL), BS=1, TPOT=33.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11.339 | 33.8% | `generation_qkv_gemm` (query_gemm, memory): GEMM 1×9216×4096 (fp8)  → 单次 **0.0437 ms** × 94 层 = **4.108 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×4096×8192 (fp8)  → 单次 **0.0389 ms** × 94 层 = **3.652 ms**<br>`generation_attention` (query_generation_attention, memory): attn b=1 s=32176 n=64/n_kv=4 h=128  → 单次 **0.0381 ms** × 94 层 = **3.578 ms** |
| Logits + Other | 1.441 | 4.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×151936×4096 (float16)  → 单次 **1.4409 ms** × 1 层 = **1.441 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 8,192B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.007 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 32,768B  → 单次 **0.0000 ms** × 94 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 32,768B  → 单次 **0.0000 ms** × 94 层 = **0.004 ms** |
| * GEMM | 0.115 | 0.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×128×4096 (float16)  → 单次 **0.0012 ms** × 94 层 = **0.115 ms** |
| * MoE Communication | 4.195 | 12.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=4096, D+C=32,768+65,536B, intra on bw=25,000,000,000B/s  → 单次 **0.0446 ms** × 94 层 = **4.195 ms** |
| * MoE Compute | 16.439 | 49.0% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1749 ms** × 94 层 = **16.439 ms** |
| **总计** | **33.535** | **100%** | |

> 通信合计:4.19 ms(12.5%)  — 计算合计:29.34 ms(87.5%)  — 通信/计算 = 0.14×

## ISL=32000, `gb300` (SOL), BS=92, TPOT=41.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 36.041 | 86.9% | `generation_attention` (query_generation_attention, memory): attn b=92 s=32176 n=64/n_kv=4 h=128  → 单次 **0.3782 ms** × 94 层 = **35.554 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 92×9216×4096 (nvfp4)  → 单次 **0.0027 ms** × 94 层 = **0.258 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 92×4096×8192 (nvfp4)  → 单次 **0.0024 ms** × 94 层 = **0.229 ms** |
| Logits + Other | 0.159 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 92×151936×4096 (float16)  → 单次 **0.1592 ms** × 1 层 = **0.159 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 753,664B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.071 | 0.2% | `generation_add_norm_1` (query_mem_op, memory): mem-op 3,014,656B  → 单次 **0.0004 ms** × 94 层 = **0.035 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 3,014,656B  → 单次 **0.0004 ms** × 94 层 = **0.035 ms** |
| * GEMM | 0.021 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 92×128×4096 (float16)  → 单次 **0.0002 ms** × 94 层 = **0.021 ms** |
| * MoE Communication | 4.871 | 11.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=92·topk=8, H=4096, D+C=3,014,656+6,029,312B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0518 ms** × 94 层 = **4.871 ms** |
| * MoE Compute | 0.312 | 0.8% | `generation_moe` (query_moe, memory): MoE tok=5888·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0033 ms** × 94 层 = **0.312 ms** |
| **总计** | **41.476** | **100%** | |

> 通信合计:4.87 ms(11.7%)  — 计算合计:36.60 ms(88.3%)  — 通信/计算 = 0.13×

## ISL=32000, `gb200` (SOL), BS=60, TPOT=28.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.669 | 82.6% | `generation_attention` (query_generation_attention, memory): attn b=60 s=32176 n=64/n_kv=4 h=128  → 单次 **0.2467 ms** × 94 层 = **23.188 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 60×9216×4096 (nvfp4)  → 单次 **0.0027 ms** × 94 层 = **0.255 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 60×4096×8192 (nvfp4)  → 单次 **0.0024 ms** × 94 层 = **0.227 ms** |
| Logits + Other | 0.158 | 0.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 60×151936×4096 (float16)  → 单次 **0.1579 ms** × 1 层 = **0.158 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 491,520B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.046 | 0.2% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,966,080B  → 单次 **0.0002 ms** × 94 层 = **0.023 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,966,080B  → 单次 **0.0002 ms** × 94 层 = **0.023 ms** |
| * GEMM | 0.018 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 60×128×4096 (float16)  → 单次 **0.0002 ms** × 94 层 = **0.018 ms** |
| * MoE Communication | 4.485 | 15.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=60·topk=8, H=4096, D+C=1,966,080+3,932,160B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0477 ms** × 94 层 = **4.485 ms** |
| * MoE Compute | 0.290 | 1.0% | `generation_moe` (query_moe, memory): MoE tok=3840·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0031 ms** × 94 层 = **0.290 ms** |
| **总计** | **28.666** | **100%** | |

> 通信合计:4.48 ms(15.6%)  — 计算合计:24.18 ms(84.4%)  — 通信/计算 = 0.19×

## ISL=32000, `b300_sxm` (SOL), BS=91, TPOT=42.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.655 | 83.3% | `generation_attention` (query_generation_attention, memory): attn b=91 s=32176 n=64/n_kv=4 h=128  → 单次 **0.3741 ms** × 94 层 = **35.168 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 91×9216×4096 (nvfp4)  → 单次 **0.0027 ms** × 94 层 = **0.258 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 91×4096×8192 (nvfp4)  → 单次 **0.0024 ms** × 94 层 = **0.229 ms** |
| Logits + Other | 0.159 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 91×151936×4096 (float16)  → 单次 **0.1591 ms** × 1 层 = **0.159 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 745,472B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.070 | 0.2% | `generation_add_norm_1` (query_mem_op, memory): mem-op 2,981,888B  → 单次 **0.0004 ms** × 94 层 = **0.035 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 2,981,888B  → 单次 **0.0004 ms** × 94 层 = **0.035 ms** |
| * GEMM | 0.021 | 0.0% | `generation_router_gemm` (query_gemm, memory): GEMM 91×128×4096 (float16)  → 单次 **0.0002 ms** × 94 层 = **0.021 ms** |
| * MoE Communication | 4.859 | 11.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=91·topk=8, H=4096, D+C=2,981,888+5,963,776B, intra on bw=900,000,000,000B/s  → 单次 **0.0517 ms** × 94 层 = **4.859 ms** |
| * MoE Compute | 2.058 | 4.8% | `generation_moe` (query_moe, memory): MoE tok=728·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0219 ms** × 94 层 = **2.058 ms** |
| **总计** | **42.822** | **100%** | |

> 通信合计:4.86 ms(11.3%)  — 计算合计:37.96 ms(88.7%)  — 通信/计算 = 0.13×

## ISL=32000, `mi308x` (SOL), BS=53, TPOT=43.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 32.667 | 74.5% | `generation_attention` (query_generation_attention, memory): attn b=53 s=32176 n=64/n_kv=4 h=128  → 单次 **0.3289 ms** × 94 层 = **30.917 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 53×9216×4096 (fp8)  → 单次 **0.0099 ms** × 94 层 = **0.926 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 53×4096×8192 (fp8)  → 单次 **0.0088 ms** × 94 层 = **0.823 ms** |
| Logits + Other | 0.325 | 0.7% | `generation_logits_gemm` (query_gemm, compute): GEMM 53×151936×4096 (float16)  → 单次 **0.3250 ms** × 1 层 = **0.325 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 434,176B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.062 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,736,704B  → 单次 **0.0003 ms** × 94 层 = **0.031 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,736,704B  → 单次 **0.0003 ms** × 94 层 = **0.031 ms** |
| * GEMM | 0.027 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 53×128×4096 (float16)  → 单次 **0.0003 ms** × 94 层 = **0.027 ms** |
| * MoE Communication | 5.322 | 12.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=53·topk=8, H=4096, D+C=1,736,704+3,473,408B, intra on bw=4.480e+11B/s  → 单次 **0.0566 ms** × 94 层 = **5.322 ms** |
| * MoE Compute | 5.452 | 12.4% | `generation_moe` (query_moe, memory): MoE tok=424·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0580 ms** × 94 层 = **5.452 ms** |
| **总计** | **43.854** | **100%** | |

> 通信合计:5.32 ms(12.1%)  — 计算合计:38.53 ms(87.9%)  — 通信/计算 = 0.14×

## ISL=32000, `h100_sxm` (SOL), BS=14, TPOT=28.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.931 | 53.4% | `generation_attention` (query_generation_attention, memory): attn b=14 s=32176 n=64/n_kv=4 h=128  → 单次 **0.1375 ms** × 94 层 = **12.921 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 14×9216×4096 (fp8)  → 单次 **0.0113 ms** × 94 层 = **1.064 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 14×4096×8192 (fp8)  → 单次 **0.0101 ms** × 94 层 = **0.946 ms** |
| Logits + Other | 0.373 | 1.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 14×151936×4096 (float16)  → 单次 **0.3728 ms** × 1 层 = **0.373 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 114,688B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.026 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 458,752B  → 单次 **0.0001 ms** × 94 层 = **0.013 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 458,752B  → 单次 **0.0001 ms** × 94 层 = **0.013 ms** |
| * GEMM | 0.033 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 14×128×4096 (float16)  → 单次 **0.0003 ms** × 94 层 = **0.033 ms** |
| * MoE Communication | 4.098 | 14.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=14·topk=8, H=4096, D+C=458,752+917,504B, intra on bw=450,000,000,000B/s  → 单次 **0.0436 ms** × 94 层 = **4.098 ms** |
| * MoE Compute | 8.514 | 30.4% | `generation_moe` (query_moe, memory): MoE tok=112·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0906 ms** × 94 层 = **8.514 ms** |
| **总计** | **27.975** | **100%** | |

> 通信合计:4.10 ms(14.6%)  — 计算合计:23.88 ms(85.4%)  — 通信/计算 = 0.17×

## ISL=32000, `rtx4090_48gb` (SOL), BS=2, TPOT=46.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 12.788 | 27.3% | `generation_attention` (query_generation_attention, memory): attn b=2 s=32176 n=64/n_kv=4 h=128  → 单次 **0.0653 ms** × 94 层 = **6.134 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 2×9216×4096 (fp8)  → 单次 **0.0375 ms** × 94 层 = **3.523 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 2×4096×8192 (fp8)  → 单次 **0.0333 ms** × 94 层 = **3.131 ms** |
| Logits + Other | 1.235 | 2.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 2×151936×4096 (float16)  → 单次 **1.2354 ms** × 1 层 = **1.235 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 16,384B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.012 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 65,536B  → 单次 **0.0001 ms** × 94 层 = **0.006 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 65,536B  → 单次 **0.0001 ms** × 94 层 = **0.006 ms** |
| * GEMM | 0.099 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 2×128×4096 (float16)  → 单次 **0.0011 ms** × 94 层 = **0.099 ms** |
| * MoE Communication | 4.537 | 9.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=2·topk=8, H=4096, D+C=65,536+131,072B, intra on bw=28,000,000,000B/s  → 单次 **0.0483 ms** × 94 层 = **4.537 ms** |
| * MoE Compute | 28.181 | 60.1% | `generation_moe` (query_moe, memory): MoE tok=16·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.2998 ms** × 94 层 = **28.181 ms** |
| **总计** | **46.853** | **100%** | |

> 通信合计:4.54 ms(9.7%)  — 计算合计:42.32 ms(90.3%)  — 通信/计算 = 0.11×

## ISL=32000, `rtx_pro_5000` (SOL), BS=12, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.422 | 61.0% | `generation_attention` (query_generation_attention, memory): attn b=12 s=32176 n=64/n_kv=4 h=128  → 单次 **0.2937 ms** × 94 层 = **27.604 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 12×9216×4096 (nvfp4)  → 单次 **0.0159 ms** × 94 层 = **1.491 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 12×4096×8192 (nvfp4)  → 单次 **0.0141 ms** × 94 层 = **1.326 ms** |
| Logits + Other | 0.929 | 1.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 12×151936×4096 (float16)  → 单次 **0.9289 ms** × 1 层 = **0.929 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 98,304B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.055 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 393,216B  → 单次 **0.0003 ms** × 94 层 = **0.028 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 393,216B  → 单次 **0.0003 ms** × 94 层 = **0.028 ms** |
| * GEMM | 0.080 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 12×128×4096 (float16)  → 单次 **0.0009 ms** × 94 层 = **0.080 ms** |
| * MoE Communication | 6.478 | 13.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=12·topk=8, H=4096, D+C=393,216+786,432B, intra on bw=48,000,000,000B/s  → 单次 **0.0689 ms** × 94 层 = **6.478 ms** |
| * MoE Compute | 11.929 | 23.9% | `generation_moe` (query_moe, memory): MoE tok=96·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1269 ms** × 94 层 = **11.929 ms** |
| **总计** | **49.893** | **100%** | |

> 通信合计:6.48 ms(13.0%)  — 计算合计:43.42 ms(87.0%)  — 通信/计算 = 0.15×

## ISL=32000, `ppu_m890p` (SOL), BS=46, TPOT=48.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 42.956 | 88.3% | `generation_attention` (query_generation_attention, memory): attn b=46 s=32176 n=64/n_kv=4 h=128  → 单次 **0.4450 ms** × 94 层 = **41.829 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 46×9216×4096 (nvfp4)  → 单次 **0.0063 ms** × 94 层 = **0.597 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 46×4096×8192 (nvfp4)  → 单次 **0.0056 ms** × 94 层 = **0.531 ms** |
| Logits + Other | 0.370 | 0.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 46×151936×4096 (float16)  → 单次 **0.3703 ms** × 1 层 = **0.370 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 376,832B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.083 | 0.2% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,507,328B  → 单次 **0.0004 ms** × 94 层 = **0.042 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,507,328B  → 单次 **0.0004 ms** × 94 层 = **0.042 ms** |
| * GEMM | 0.040 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 46×128×4096 (float16)  → 单次 **0.0004 ms** × 94 层 = **0.040 ms** |
| * MoE Communication | 4.385 | 9.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=46·topk=8, H=4096, D+C=1,507,328+3,014,656B, intra on bw=800,000,000,000B/s  → 单次 **0.0466 ms** × 94 层 = **4.385 ms** |
| * MoE Compute | 0.787 | 1.6% | `generation_moe` (query_moe, compute): MoE tok=2944·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0084 ms** × 94 层 = **0.787 ms** |
| **总计** | **48.621** | **100%** | |

> 通信合计:4.39 ms(9.0%)  — 计算合计:44.24 ms(91.0%)  — 通信/计算 = 0.10×

## ISL=32000, `ppu_m530` (SOL), BS=18, TPOT=30.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.769 | 81.2% | `generation_attention` (query_generation_attention, memory): attn b=18 s=32176 n=64/n_kv=4 h=128  → 单次 **0.2467 ms** × 94 层 = **23.188 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 18×9216×4096 (nvfp4)  → 单次 **0.0089 ms** × 94 层 = **0.837 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 18×4096×8192 (nvfp4)  → 单次 **0.0079 ms** × 94 层 = **0.744 ms** |
| Logits + Other | 0.521 | 1.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 18×151936×4096 (float16)  → 单次 **0.5209 ms** × 1 层 = **0.521 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 147,456B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.046 | 0.2% | `generation_add_norm_1` (query_mem_op, memory): mem-op 589,824B  → 单次 **0.0002 ms** × 94 层 = **0.023 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 589,824B  → 单次 **0.0002 ms** × 94 层 = **0.023 ms** |
| * GEMM | 0.047 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 18×128×4096 (float16)  → 单次 **0.0005 ms** × 94 层 = **0.047 ms** |
| * MoE Communication | 4.249 | 13.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=18·topk=8, H=4096, D+C=589,824+1,179,648B, intra on bw=400,000,000,000B/s  → 单次 **0.0452 ms** × 94 层 = **4.249 ms** |
| * MoE Compute | 0.872 | 2.9% | `generation_moe` (query_moe, memory): MoE tok=1152·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0093 ms** × 94 层 = **0.872 ms** |
| **总计** | **30.504** | **100%** | |

> 通信合计:4.25 ms(13.9%)  — 计算合计:26.26 ms(86.1%)  — 通信/计算 = 0.16×

## ISL=32000, `ppu_m890l` (SOL), BS=29, TPOT=32.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.491 | 84.0% | `generation_attention` (query_generation_attention, memory): attn b=29 s=32176 n=64/n_kv=4 h=128  → 单次 **0.2805 ms** × 94 层 = **26.370 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 29×9216×4096 (nvfp4)  → 单次 **0.0063 ms** × 94 层 = **0.593 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 29×4096×8192 (nvfp4)  → 单次 **0.0056 ms** × 94 层 = **0.527 ms** |
| Logits + Other | 0.369 | 1.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 29×151936×4096 (float16)  → 单次 **0.3687 ms** × 1 层 = **0.369 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 237,568B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.053 | 0.2% | `generation_add_norm_1` (query_mem_op, memory): mem-op 950,272B  → 单次 **0.0003 ms** × 94 层 = **0.026 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 950,272B  → 单次 **0.0003 ms** × 94 层 = **0.026 ms** |
| * GEMM | 0.036 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 29×128×4096 (float16)  → 单次 **0.0004 ms** × 94 层 = **0.036 ms** |
| * MoE Communication | 4.154 | 12.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=29·topk=8, H=4096, D+C=950,272+1,900,544B, intra on bw=800,000,000,000B/s  → 单次 **0.0442 ms** × 94 层 = **4.154 ms** |
| * MoE Compute | 0.633 | 1.9% | `generation_moe` (query_moe, memory): MoE tok=1856·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0067 ms** × 94 层 = **0.633 ms** |
| **总计** | **32.735** | **100%** | |

> 通信合计:4.15 ms(12.7%)  — 计算合计:28.58 ms(87.3%)  — 通信/计算 = 0.15×

## ISL=32000, `mi355x` (SOL), BS=91, TPOT=44.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.655 | 81.1% | `generation_attention` (query_generation_attention, memory): attn b=91 s=32176 n=64/n_kv=4 h=128  → 单次 **0.3741 ms** × 94 层 = **35.168 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 91×9216×4096 (nvfp4)  → 单次 **0.0027 ms** × 94 层 = **0.258 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 91×4096×8192 (nvfp4)  → 单次 **0.0024 ms** × 94 层 = **0.229 ms** |
| Logits + Other | 0.159 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 91×151936×4096 (float16)  → 单次 **0.1591 ms** × 1 层 = **0.159 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 745,472B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.070 | 0.2% | `generation_add_norm_1` (query_mem_op, memory): mem-op 2,981,888B  → 单次 **0.0004 ms** × 94 层 = **0.035 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 2,981,888B  → 单次 **0.0004 ms** × 94 层 = **0.035 ms** |
| * GEMM | 0.021 | 0.0% | `generation_router_gemm` (query_gemm, memory): GEMM 91×128×4096 (float16)  → 单次 **0.0002 ms** × 94 层 = **0.021 ms** |
| * MoE Communication | 5.995 | 13.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=91·topk=8, H=4096, D+C=2,981,888+5,963,776B, intra on bw=5.375e+11B/s  → 单次 **0.0638 ms** × 94 层 = **5.995 ms** |
| * MoE Compute | 2.058 | 4.7% | `generation_moe` (query_moe, memory): MoE tok=728·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0219 ms** × 94 层 = **2.058 ms** |
| **总计** | **43.958** | **100%** | |

> 通信合计:5.99 ms(13.6%)  — 计算合计:37.96 ms(86.4%)  — 通信/计算 = 0.16×

## ISL=32000, `rtx_pro_6000` (SOL), BS=15, TPOT=49.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.413 | 63.4% | `generation_attention` (query_generation_attention, memory): attn b=15 s=32176 n=64/n_kv=4 h=128  → 单次 **0.3089 ms** × 94 层 = **29.039 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 15×9216×4096 (nvfp4)  → 单次 **0.0134 ms** × 94 层 = **1.256 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 15×4096×8192 (nvfp4)  → 单次 **0.0119 ms** × 94 层 = **1.117 ms** |
| Logits + Other | 0.782 | 1.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 15×151936×4096 (float16)  → 单次 **0.7823 ms** × 1 层 = **0.782 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 122,880B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.058 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 491,520B  → 单次 **0.0003 ms** × 94 层 = **0.029 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 491,520B  → 单次 **0.0003 ms** × 94 层 = **0.029 ms** |
| * GEMM | 0.069 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 15×128×4096 (float16)  → 单次 **0.0007 ms** × 94 层 = **0.069 ms** |
| * MoE Communication | 7.157 | 14.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=15·topk=8, H=4096, D+C=491,520+983,040B, intra on bw=48,000,000,000B/s  → 单次 **0.0761 ms** × 94 层 = **7.157 ms** |
| * MoE Compute | 10.049 | 20.3% | `generation_moe` (query_moe, memory): MoE tok=120·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1069 ms** × 94 层 = **10.049 ms** |
| **总计** | **49.529** | **100%** | |

> 通信合计:7.16 ms(14.5%)  — 计算合计:42.37 ms(85.5%)  — 通信/计算 = 0.17×

## ISL=32000, `rtx4090` (SOL), BS=1, TPOT=29.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9.720 | 33.2% | `generation_qkv_gemm` (query_gemm, memory): GEMM 1×9216×4096 (fp8)  → 单次 **0.0375 ms** × 94 层 = **3.521 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×4096×8192 (fp8)  → 单次 **0.0333 ms** × 94 层 = **3.130 ms**<br>`generation_attention` (query_generation_attention, memory): attn b=1 s=32193 n=64/n_kv=4 h=128  → 单次 **0.0326 ms** × 94 层 = **3.068 ms** |
| Logits + Other | 1.235 | 4.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×151936×4096 (float16)  → 单次 **1.2351 ms** × 1 层 = **1.235 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 8,192B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.006 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 32,768B  → 单次 **0.0000 ms** × 94 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 32,768B  → 单次 **0.0000 ms** × 94 层 = **0.003 ms** |
| * GEMM | 0.099 | 0.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×128×4096 (float16)  → 单次 **0.0010 ms** × 94 层 = **0.099 ms** |
| * MoE Communication | 4.148 | 14.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=4096, D+C=32,768+65,536B, intra on bw=28,000,000,000B/s  → 单次 **0.0441 ms** × 94 层 = **4.148 ms** |
| * MoE Compute | 14.090 | 48.1% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1499 ms** × 94 层 = **14.090 ms** |
| **总计** | **29.298** | **100%** | |

> 通信合计:4.15 ms(14.2%)  — 计算合计:25.15 ms(85.8%)  — 通信/计算 = 0.16×

## ISL=64000, `h20` (SOL), BS=17, TPOT=38.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.235 | 70.3% | `generation_attention` (query_generation_attention, memory): attn b=17 s=64176 n=64/n_kv=4 h=128  → 单次 **0.2722 ms** × 94 层 = **25.591 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 17×9216×4096 (fp8)  → 单次 **0.0093 ms** × 94 层 = **0.871 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 17×4096×8192 (fp8)  → 单次 **0.0082 ms** × 94 层 = **0.774 ms** |
| Logits + Other | 0.305 | 0.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 17×151936×4096 (float16)  → 单次 **0.3049 ms** × 1 层 = **0.305 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 139,264B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.026 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 557,056B  → 单次 **0.0001 ms** × 94 层 = **0.013 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 557,056B  → 单次 **0.0001 ms** × 94 层 = **0.013 ms** |
| * GEMM | 0.027 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 17×128×4096 (float16)  → 单次 **0.0003 ms** × 94 层 = **0.027 ms** |
| * MoE Communication | 4.171 | 10.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=17·topk=8, H=4096, D+C=557,056+1,114,112B, intra on bw=450,000,000,000B/s  → 单次 **0.0444 ms** × 94 层 = **4.171 ms** |
| * MoE Compute | 6.964 | 18.0% | `generation_moe` (query_moe, memory): MoE tok=136·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0741 ms** × 94 层 = **6.964 ms** |
| **总计** | **38.728** | **100%** | |

> 通信合计:4.17 ms(10.8%)  — 计算合计:34.56 ms(89.2%)  — 通信/计算 = 0.12×

## ISL=64000, `l20` (SOL), BS=1, TPOT=37.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.904 | 40.2% | `generation_attention` (query_generation_attention, memory): attn b=1 s=64176 n=64/n_kv=4 h=128  → 单次 **0.0760 ms** × 94 层 = **7.143 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 1×9216×4096 (fp8)  → 单次 **0.0437 ms** × 94 层 = **4.108 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×4096×8192 (fp8)  → 单次 **0.0389 ms** × 94 层 = **3.652 ms** |
| Logits + Other | 1.441 | 3.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×151936×4096 (float16)  → 单次 **1.4409 ms** × 1 层 = **1.441 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 8,192B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.007 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 32,768B  → 单次 **0.0000 ms** × 94 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 32,768B  → 单次 **0.0000 ms** × 94 层 = **0.004 ms** |
| * GEMM | 0.115 | 0.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×128×4096 (float16)  → 单次 **0.0012 ms** × 94 层 = **0.115 ms** |
| * MoE Communication | 4.195 | 11.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=4096, D+C=32,768+65,536B, intra on bw=25,000,000,000B/s  → 单次 **0.0446 ms** × 94 层 = **4.195 ms** |
| * MoE Compute | 16.439 | 44.3% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1749 ms** × 94 层 = **16.439 ms** |
| **总计** | **37.100** | **100%** | |

> 通信合计:4.19 ms(11.3%)  — 计算合计:32.91 ms(88.7%)  — 通信/计算 = 0.13×

## ISL=64000, `h800_sxm` (SOL), BS=7, TPOT=28.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.902 | 53.3% | `generation_attention` (query_generation_attention, memory): attn b=7 s=64176 n=64/n_kv=4 h=128  → 单次 **0.1372 ms** × 94 层 = **12.896 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 7×9216×4096 (fp8)  → 单次 **0.0113 ms** × 94 层 = **1.062 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 7×4096×8192 (fp8)  → 单次 **0.0100 ms** × 94 层 = **0.944 ms** |
| Logits + Other | 0.372 | 1.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 7×151936×4096 (float16)  → 单次 **0.3722 ms** × 1 层 = **0.372 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.013 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 229,376B  → 单次 **0.0001 ms** × 94 层 = **0.006 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 229,376B  → 单次 **0.0001 ms** × 94 层 = **0.006 ms** |
| * GEMM | 0.031 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 7×128×4096 (float16)  → 单次 **0.0003 ms** × 94 层 = **0.031 ms** |
| * MoE Communication | 4.140 | 14.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=7·topk=8, H=4096, D+C=229,376+458,752B, intra on bw=200,000,000,000B/s  → 单次 **0.0440 ms** × 94 层 = **4.140 ms** |
| * MoE Compute | 8.494 | 30.4% | `generation_moe` (query_moe, memory): MoE tok=56·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0904 ms** × 94 层 = **8.494 ms** |
| **总计** | **27.953** | **100%** | |

> 通信合计:4.14 ms(14.8%)  — 计算合计:23.81 ms(85.2%)  — 通信/计算 = 0.17×

## ISL=64000, `h20_96gb` (SOL), BS=10, TPOT=28.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.694 | 59.6% | `generation_attention` (query_generation_attention, memory): attn b=10 s=64176 n=64/n_kv=4 h=128  → 单次 **0.1601 ms** × 94 层 = **15.053 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 10×9216×4096 (fp8)  → 单次 **0.0092 ms** × 94 层 = **0.869 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 10×4096×8192 (fp8)  → 单次 **0.0082 ms** × 94 层 = **0.772 ms** |
| Logits + Other | 0.304 | 1.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 10×151936×4096 (float16)  → 单次 **0.3043 ms** × 1 层 = **0.304 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 81,920B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.015 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 327,680B  → 单次 **0.0001 ms** × 94 层 = **0.008 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 327,680B  → 单次 **0.0001 ms** × 94 层 = **0.008 ms** |
| * GEMM | 0.026 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 10×128×4096 (float16)  → 单次 **0.0003 ms** × 94 层 = **0.026 ms** |
| * MoE Communication | 4.002 | 14.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=10·topk=8, H=4096, D+C=327,680+655,360B, intra on bw=450,000,000,000B/s  → 单次 **0.0426 ms** × 94 层 = **4.002 ms** |
| * MoE Compute | 6.947 | 24.8% | `generation_moe` (query_moe, memory): MoE tok=80·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0739 ms** × 94 层 = **6.947 ms** |
| **总计** | **27.988** | **100%** | |

> 通信合计:4.00 ms(14.3%)  — 计算合计:23.99 ms(85.7%)  — 通信/计算 = 0.17×

## ISL=64000, `mi355x` (SOL), BS=45, TPOT=42.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.196 | 83.2% | `generation_attention` (query_generation_attention, memory): attn b=45 s=64176 n=64/n_kv=4 h=128  → 单次 **0.3693 ms** × 94 层 = **34.717 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 45×9216×4096 (nvfp4)  → 单次 **0.0027 ms** × 94 层 = **0.253 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 45×4096×8192 (nvfp4)  → 单次 **0.0024 ms** × 94 层 = **0.225 ms** |
| Logits + Other | 0.157 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 45×151936×4096 (float16)  → 单次 **0.1573 ms** × 1 层 = **0.157 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 368,640B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.035 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,474,560B  → 单次 **0.0002 ms** × 94 层 = **0.017 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,474,560B  → 单次 **0.0002 ms** × 94 层 = **0.017 ms** |
| * GEMM | 0.017 | 0.0% | `generation_router_gemm` (query_gemm, memory): GEMM 45×128×4096 (float16)  → 单次 **0.0002 ms** × 94 层 = **0.017 ms** |
| * MoE Communication | 4.865 | 11.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=45·topk=8, H=4096, D+C=1,474,560+2,949,120B, intra on bw=5.375e+11B/s  → 单次 **0.0518 ms** × 94 层 = **4.865 ms** |
| * MoE Compute | 2.026 | 4.8% | `generation_moe` (query_moe, memory): MoE tok=360·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0216 ms** × 94 层 = **2.026 ms** |
| **总计** | **42.296** | **100%** | |

> 通信合计:4.87 ms(11.5%)  — 计算合计:37.43 ms(88.5%)  — 通信/计算 = 0.13×

## ISL=64000, `b200_sxm` (SOL), BS=27, TPOT=27.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.306 | 77.2% | `generation_attention` (query_generation_attention, memory): attn b=27 s=64176 n=64/n_kv=4 h=128  → 单次 **0.2216 ms** × 94 层 = **20.830 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 27×9216×4096 (nvfp4)  → 单次 **0.0027 ms** × 94 层 = **0.252 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 27×4096×8192 (nvfp4)  → 单次 **0.0024 ms** × 94 层 = **0.224 ms** |
| Logits + Other | 0.157 | 0.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 27×151936×4096 (float16)  → 单次 **0.1566 ms** × 1 层 = **0.157 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 221,184B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.021 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 884,736B  → 单次 **0.0001 ms** × 94 层 = **0.010 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 884,736B  → 单次 **0.0001 ms** × 94 层 = **0.010 ms** |
| * GEMM | 0.015 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 27×128×4096 (float16)  → 单次 **0.0002 ms** × 94 层 = **0.015 ms** |
| * MoE Communication | 4.086 | 14.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=27·topk=8, H=4096, D+C=884,736+1,769,472B, intra on bw=900,000,000,000B/s  → 单次 **0.0435 ms** × 94 层 = **4.086 ms** |
| * MoE Compute | 2.014 | 7.3% | `generation_moe` (query_moe, memory): MoE tok=216·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0214 ms** × 94 层 = **2.014 ms** |
| **总计** | **27.599** | **100%** | |

> 通信合计:4.09 ms(14.8%)  — 计算合计:23.51 ms(85.2%)  — 通信/计算 = 0.17×

## ISL=64000, `gb200` (SOL), BS=30, TPOT=28.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.621 | 83.7% | `generation_attention` (query_generation_attention, memory): attn b=30 s=64176 n=64/n_kv=4 h=128  → 单次 **0.2462 ms** × 94 层 = **23.145 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 30×9216×4096 (nvfp4)  → 单次 **0.0027 ms** × 94 层 = **0.252 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 30×4096×8192 (nvfp4)  → 单次 **0.0024 ms** × 94 层 = **0.224 ms** |
| Logits + Other | 0.157 | 0.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 30×151936×4096 (float16)  → 单次 **0.1568 ms** × 1 层 = **0.157 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 245,760B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.023 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 983,040B  → 单次 **0.0001 ms** × 94 层 = **0.012 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 983,040B  → 单次 **0.0001 ms** × 94 层 = **0.012 ms** |
| * GEMM | 0.015 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 30×128×4096 (float16)  → 单次 **0.0002 ms** × 94 层 = **0.015 ms** |
| * MoE Communication | 4.122 | 14.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=30·topk=8, H=4096, D+C=983,040+1,966,080B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0439 ms** × 94 层 = **4.122 ms** |
| * MoE Compute | 0.270 | 1.0% | `generation_moe` (query_moe, memory): MoE tok=1920·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0029 ms** × 94 层 = **0.270 ms** |
| **总计** | **28.208** | **100%** | |

> 通信合计:4.12 ms(14.6%)  — 计算合计:24.09 ms(85.4%)  — 通信/计算 = 0.17×

## ISL=64000, `gb300` (SOL), BS=46, TPOT=40.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.967 | 88.2% | `generation_attention` (query_generation_attention, memory): attn b=46 s=64176 n=64/n_kv=4 h=128  → 单次 **0.3775 ms** × 94 层 = **35.488 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 46×9216×4096 (nvfp4)  → 单次 **0.0027 ms** × 94 层 = **0.254 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 46×4096×8192 (nvfp4)  → 单次 **0.0024 ms** × 94 层 = **0.226 ms** |
| Logits + Other | 0.157 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 46×151936×4096 (float16)  → 单次 **0.1574 ms** × 1 层 = **0.157 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 376,832B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.035 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,507,328B  → 单次 **0.0002 ms** × 94 层 = **0.018 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,507,328B  → 单次 **0.0002 ms** × 94 层 = **0.018 ms** |
| * GEMM | 0.017 | 0.0% | `generation_router_gemm` (query_gemm, memory): GEMM 46×128×4096 (float16)  → 单次 **0.0002 ms** × 94 层 = **0.017 ms** |
| * MoE Communication | 4.316 | 10.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=46·topk=8, H=4096, D+C=1,507,328+3,014,656B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0459 ms** × 94 层 = **4.316 ms** |
| * MoE Compute | 0.281 | 0.7% | `generation_moe` (query_moe, memory): MoE tok=2944·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0030 ms** × 94 层 = **0.281 ms** |
| **总计** | **40.773** | **100%** | |

> 通信合计:4.32 ms(10.6%)  — 计算合计:36.46 ms(89.4%)  — 通信/计算 = 0.12×

## ISL=64000, `h100_sxm` (SOL), BS=7, TPOT=27.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.902 | 53.7% | `generation_attention` (query_generation_attention, memory): attn b=7 s=64176 n=64/n_kv=4 h=128  → 单次 **0.1372 ms** × 94 层 = **12.896 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 7×9216×4096 (fp8)  → 单次 **0.0113 ms** × 94 层 = **1.062 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 7×4096×8192 (fp8)  → 单次 **0.0100 ms** × 94 层 = **0.944 ms** |
| Logits + Other | 0.372 | 1.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 7×151936×4096 (float16)  → 单次 **0.3722 ms** × 1 层 = **0.372 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.013 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 229,376B  → 单次 **0.0001 ms** × 94 层 = **0.006 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 229,376B  → 单次 **0.0001 ms** × 94 层 = **0.006 ms** |
| * GEMM | 0.031 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 7×128×4096 (float16)  → 单次 **0.0003 ms** × 94 层 = **0.031 ms** |
| * MoE Communication | 3.929 | 14.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=7·topk=8, H=4096, D+C=229,376+458,752B, intra on bw=450,000,000,000B/s  → 单次 **0.0418 ms** × 94 层 = **3.929 ms** |
| * MoE Compute | 8.494 | 30.6% | `generation_moe` (query_moe, memory): MoE tok=56·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0904 ms** × 94 层 = **8.494 ms** |
| **总计** | **27.741** | **100%** | |

> 通信合计:3.93 ms(14.2%)  — 计算合计:23.81 ms(85.8%)  — 通信/计算 = 0.17×

## ISL=64000, `b300_sxm` (SOL), BS=45, TPOT=41.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.196 | 84.3% | `generation_attention` (query_generation_attention, memory): attn b=45 s=64176 n=64/n_kv=4 h=128  → 单次 **0.3693 ms** × 94 层 = **34.717 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 45×9216×4096 (nvfp4)  → 单次 **0.0027 ms** × 94 层 = **0.253 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 45×4096×8192 (nvfp4)  → 单次 **0.0024 ms** × 94 层 = **0.225 ms** |
| Logits + Other | 0.157 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 45×151936×4096 (float16)  → 单次 **0.1573 ms** × 1 层 = **0.157 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 368,640B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.035 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,474,560B  → 单次 **0.0002 ms** × 94 层 = **0.017 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,474,560B  → 单次 **0.0002 ms** × 94 层 = **0.017 ms** |
| * GEMM | 0.017 | 0.0% | `generation_router_gemm` (query_gemm, memory): GEMM 45×128×4096 (float16)  → 单次 **0.0002 ms** × 94 层 = **0.017 ms** |
| * MoE Communication | 4.304 | 10.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=45·topk=8, H=4096, D+C=1,474,560+2,949,120B, intra on bw=900,000,000,000B/s  → 单次 **0.0458 ms** × 94 层 = **4.304 ms** |
| * MoE Compute | 2.026 | 4.9% | `generation_moe` (query_moe, memory): MoE tok=360·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0216 ms** × 94 层 = **2.026 ms** |
| **总计** | **41.735** | **100%** | |

> 通信合计:4.30 ms(10.3%)  — 计算合计:37.43 ms(89.7%)  — 通信/计算 = 0.11×

## ISL=64000, `rtx5090` (SOL), BS=1, TPOT=14.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.524 | 37.6% | `generation_attention` (query_generation_attention, memory): attn b=1 s=64176 n=64/n_kv=4 h=128  → 单次 **0.0365 ms** × 94 层 = **3.429 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 1×9216×4096 (nvfp4)  → 单次 **0.0118 ms** × 94 层 = **1.109 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×4096×8192 (nvfp4)  → 单次 **0.0105 ms** × 94 层 = **0.986 ms** |
| Logits + Other | 0.692 | 4.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×151936×4096 (float16)  → 单次 **0.6917 ms** × 1 层 = **0.692 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 8,192B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.003 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 32,768B  → 单次 **0.0000 ms** × 94 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 32,768B  → 单次 **0.0000 ms** × 94 层 = **0.002 ms** |
| * GEMM | 0.055 | 0.4% | `generation_router_gemm` (query_gemm, memory): GEMM 1×128×4096 (float16)  → 单次 **0.0006 ms** × 94 层 = **0.055 ms** |
| * MoE Communication | 3.986 | 27.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=4096, D+C=32,768+65,536B, intra on bw=48,000,000,000B/s  → 单次 **0.0424 ms** × 94 层 = **3.986 ms** |
| * MoE Compute | 4.438 | 30.2% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0472 ms** × 94 层 = **4.438 ms** |
| **总计** | **14.699** | **100%** | |

> 通信合计:3.99 ms(27.1%)  — 计算合计:10.71 ms(72.9%)  — 通信/计算 = 0.37×

## ISL=64000, `ascend_950pr` (SOL), BS=5, TPOT=46.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.648 | 46.4% | `generation_attention` (query_generation_attention, memory): attn b=5 s=64176 n=64/n_kv=4 h=128  → 单次 **0.2052 ms** × 94 层 = **19.287 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 5×9216×4096 (nvfp4)  → 单次 **0.0133 ms** × 94 层 = **1.250 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 5×4096×8192 (nvfp4)  → 单次 **0.0118 ms** × 94 层 = **1.111 ms** |
| Logits + Other | 0.779 | 1.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 5×151936×4096 (float16)  → 单次 **0.7789 ms** × 1 层 = **0.779 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 40,960B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.019 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 163,840B  → 单次 **0.0001 ms** × 94 层 = **0.010 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 163,840B  → 单次 **0.0001 ms** × 94 层 = **0.010 ms** |
| * GEMM | 0.064 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 5×128×4096 (float16)  → 单次 **0.0007 ms** × 94 层 = **0.064 ms** |
| * MoE Communication | 4.200 | 9.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=5·topk=8, H=4096, D+C=163,840+327,680B, intra on bw=1.500e+11B/s  → 单次 **0.0447 ms** × 94 层 = **4.200 ms** |
| * MoE Compute | 19.977 | 42.8% | `generation_moe` (query_moe, memory): MoE tok=20·topk=8, H=4096, I=1536, E=128/EP=4  → 单次 **0.2125 ms** × 94 层 = **19.977 ms** |
| **总计** | **46.687** | **100%** | |

> 通信合计:4.20 ms(9.0%)  — 计算合计:42.49 ms(91.0%)  — 通信/计算 = 0.10×

## ISL=64000, `ppu_m890p` (SOL), BS=23, TPOT=48.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 42.869 | 89.3% | `generation_attention` (query_generation_attention, memory): attn b=23 s=64176 n=64/n_kv=4 h=128  → 单次 **0.4442 ms** × 94 层 = **41.751 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 23×9216×4096 (nvfp4)  → 单次 **0.0063 ms** × 94 层 = **0.592 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 23×4096×8192 (nvfp4)  → 单次 **0.0056 ms** × 94 层 = **0.526 ms** |
| Logits + Other | 0.368 | 0.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 23×151936×4096 (float16)  → 单次 **0.3682 ms** × 1 层 = **0.368 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 188,416B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.042 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 753,664B  → 单次 **0.0002 ms** × 94 层 = **0.021 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 753,664B  → 单次 **0.0002 ms** × 94 层 = **0.021 ms** |
| * GEMM | 0.034 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 23×128×4096 (float16)  → 单次 **0.0004 ms** × 94 层 = **0.034 ms** |
| * MoE Communication | 4.073 | 8.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=23·topk=8, H=4096, D+C=753,664+1,507,328B, intra on bw=800,000,000,000B/s  → 单次 **0.0433 ms** × 94 层 = **4.073 ms** |
| * MoE Compute | 0.624 | 1.3% | `generation_moe` (query_moe, memory): MoE tok=1472·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0066 ms** × 94 层 = **0.624 ms** |
| **总计** | **48.010** | **100%** | |

> 通信合计:4.07 ms(8.5%)  — 计算合计:43.94 ms(91.5%)  — 通信/计算 = 0.09×

## ISL=64000, `h200_sxm` (SOL), BS=17, TPOT=33.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.264 | 69.1% | `generation_attention` (query_generation_attention, memory): attn b=17 s=64176 n=64/n_kv=4 h=128  → 单次 **0.2325 ms** × 94 层 = **21.859 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 17×9216×4096 (fp8)  → 单次 **0.0079 ms** × 94 层 = **0.744 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 17×4096×8192 (fp8)  → 单次 **0.0070 ms** × 94 层 = **0.661 ms** |
| Logits + Other | 0.260 | 0.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 17×151936×4096 (float16)  → 单次 **0.2604 ms** × 1 层 = **0.260 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 139,264B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.022 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 557,056B  → 单次 **0.0001 ms** × 94 层 = **0.011 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 557,056B  → 单次 **0.0001 ms** × 94 层 = **0.011 ms** |
| * GEMM | 0.023 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 17×128×4096 (float16)  → 单次 **0.0002 ms** × 94 层 = **0.023 ms** |
| * MoE Communication | 4.171 | 12.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=17·topk=8, H=4096, D+C=557,056+1,114,112B, intra on bw=450,000,000,000B/s  → 单次 **0.0444 ms** × 94 层 = **4.171 ms** |
| * MoE Compute | 5.948 | 17.7% | `generation_moe` (query_moe, memory): MoE tok=136·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0633 ms** × 94 层 = **5.948 ms** |
| **总计** | **33.688** | **100%** | |

> 通信合计:4.17 ms(12.4%)  — 计算合计:29.52 ms(87.6%)  — 通信/计算 = 0.14×

## ISL=64000, `rtx4090_48gb` (SOL), BS=1, TPOT=32.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 12.775 | 39.5% | `generation_attention` (query_generation_attention, memory): attn b=1 s=64176 n=64/n_kv=4 h=128  → 单次 **0.0651 ms** × 94 层 = **6.123 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 1×9216×4096 (fp8)  → 单次 **0.0375 ms** × 94 层 = **3.521 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×4096×8192 (fp8)  → 单次 **0.0333 ms** × 94 层 = **3.130 ms** |
| Logits + Other | 1.235 | 3.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×151936×4096 (float16)  → 单次 **1.2351 ms** × 1 层 = **1.235 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 8,192B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.006 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 32,768B  → 单次 **0.0000 ms** × 94 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 32,768B  → 单次 **0.0000 ms** × 94 层 = **0.003 ms** |
| * GEMM | 0.099 | 0.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×128×4096 (float16)  → 单次 **0.0010 ms** × 94 层 = **0.099 ms** |
| * MoE Communication | 4.148 | 12.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=4096, D+C=32,768+65,536B, intra on bw=28,000,000,000B/s  → 单次 **0.0441 ms** × 94 层 = **4.148 ms** |
| * MoE Compute | 14.090 | 43.6% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1499 ms** × 94 层 = **14.090 ms** |
| **总计** | **32.353** | **100%** | |

> 通信合计:4.15 ms(12.8%)  — 计算合计:28.20 ms(87.2%)  — 通信/计算 = 0.15×

## ISL=64000, `rtx4090` (SOL), BS=1, TPOT=32.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 12.775 | 39.5% | `generation_attention` (query_generation_attention, memory): attn b=1 s=64193 n=64/n_kv=4 h=128  → 单次 **0.0651 ms** × 94 层 = **6.124 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 1×9216×4096 (fp8)  → 单次 **0.0375 ms** × 94 层 = **3.521 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×4096×8192 (fp8)  → 单次 **0.0333 ms** × 94 层 = **3.130 ms** |
| Logits + Other | 1.235 | 3.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×151936×4096 (float16)  → 单次 **1.2351 ms** × 1 层 = **1.235 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 8,192B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.006 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 32,768B  → 单次 **0.0000 ms** × 94 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 32,768B  → 单次 **0.0000 ms** × 94 层 = **0.003 ms** |
| * GEMM | 0.099 | 0.3% | `generation_router_gemm` (query_gemm, memory): GEMM 1×128×4096 (float16)  → 单次 **0.0010 ms** × 94 层 = **0.099 ms** |
| * MoE Communication | 4.148 | 12.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=4096, D+C=32,768+65,536B, intra on bw=28,000,000,000B/s  → 单次 **0.0441 ms** × 94 层 = **4.148 ms** |
| * MoE Compute | 14.090 | 43.6% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1499 ms** × 94 层 = **14.090 ms** |
| **总计** | **32.354** | **100%** | |

> 通信合计:4.15 ms(12.8%)  — 计算合计:28.21 ms(87.2%)  — 通信/计算 = 0.15×

## ISL=64000, `ppu_m530` (SOL), BS=9, TPOT=30.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.721 | 82.0% | `generation_attention` (query_generation_attention, memory): attn b=9 s=64176 n=64/n_kv=4 h=128  → 单次 **0.2462 ms** × 94 层 = **23.145 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 9×9216×4096 (nvfp4)  → 单次 **0.0089 ms** × 94 层 = **0.834 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 9×4096×8192 (nvfp4)  → 单次 **0.0079 ms** × 94 层 = **0.742 ms** |
| Logits + Other | 0.520 | 1.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 9×151936×4096 (float16)  → 单次 **0.5198 ms** × 1 层 = **0.520 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 73,728B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.023 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 294,912B  → 单次 **0.0001 ms** × 94 层 = **0.012 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 294,912B  → 单次 **0.0001 ms** × 94 层 = **0.012 ms** |
| * GEMM | 0.044 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 9×128×4096 (float16)  → 单次 **0.0005 ms** × 94 层 = **0.044 ms** |
| * MoE Communication | 4.005 | 13.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=9·topk=8, H=4096, D+C=294,912+589,824B, intra on bw=400,000,000,000B/s  → 单次 **0.0426 ms** × 94 层 = **4.005 ms** |
| * MoE Compute | 0.852 | 2.8% | `generation_moe` (query_moe, memory): MoE tok=576·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0091 ms** × 94 层 = **0.852 ms** |
| **总计** | **30.164** | **100%** | |

> 通信合计:4.00 ms(13.3%)  — 计算合计:26.16 ms(86.7%)  — 通信/计算 = 0.15×

## ISL=64000, `rtx_pro_6000` (SOL), BS=8, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 33.285 | 66.9% | `generation_attention` (query_generation_attention, memory): attn b=8 s=64176 n=64/n_kv=4 h=128  → 单次 **0.3289 ms** × 94 层 = **30.917 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 8×9216×4096 (nvfp4)  → 单次 **0.0133 ms** × 94 层 = **1.253 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 8×4096×8192 (nvfp4)  → 单次 **0.0119 ms** × 94 层 = **1.114 ms** |
| Logits + Other | 0.781 | 1.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 8×151936×4096 (float16)  → 单次 **0.7809 ms** × 1 层 = **0.781 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 65,536B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.031 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 262,144B  → 单次 **0.0002 ms** × 94 层 = **0.015 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 262,144B  → 单次 **0.0002 ms** × 94 层 = **0.015 ms** |
| * GEMM | 0.066 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 8×128×4096 (float16)  → 单次 **0.0007 ms** × 94 层 = **0.066 ms** |
| * MoE Communication | 5.572 | 11.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=8·topk=8, H=4096, D+C=262,144+524,288B, intra on bw=48,000,000,000B/s  → 单次 **0.0593 ms** × 94 层 = **5.572 ms** |
| * MoE Compute | 10.026 | 20.1% | `generation_moe` (query_moe, memory): MoE tok=64·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1067 ms** × 94 层 = **10.026 ms** |
| **总计** | **49.760** | **100%** | |

> 通信合计:5.57 ms(11.2%)  — 计算合计:44.19 ms(88.8%)  — 通信/计算 = 0.13×

## ISL=64000, `mi308x` (SOL), BS=26, TPOT=41.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.554 | 75.5% | `generation_attention` (query_generation_attention, memory): attn b=26 s=64176 n=64/n_kv=4 h=128  → 单次 **0.3221 ms** × 94 层 = **30.277 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 26×9216×4096 (fp8)  → 单次 **0.0072 ms** × 94 层 = **0.676 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 26×4096×8192 (fp8)  → 单次 **0.0064 ms** × 94 层 = **0.601 ms** |
| Logits + Other | 0.236 | 0.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 26×151936×4096 (float16)  → 单次 **0.2364 ms** × 1 层 = **0.236 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 212,992B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.030 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 851,968B  → 单次 **0.0002 ms** × 94 层 = **0.015 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 851,968B  → 单次 **0.0002 ms** × 94 层 = **0.015 ms** |
| * GEMM | 0.022 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 26×128×4096 (float16)  → 单次 **0.0002 ms** × 94 层 = **0.022 ms** |
| * MoE Communication | 4.526 | 10.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=26·topk=8, H=4096, D+C=851,968+1,703,936B, intra on bw=4.480e+11B/s  → 单次 **0.0482 ms** × 94 层 = **4.526 ms** |
| * MoE Compute | 5.403 | 12.9% | `generation_moe` (query_moe, memory): MoE tok=208·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0575 ms** × 94 层 = **5.403 ms** |
| **总计** | **41.772** | **100%** | |

> 通信合计:4.53 ms(10.8%)  — 计算合计:37.25 ms(89.2%)  — 通信/计算 = 0.12×

## ISL=64000, `rtx_pro_5000` (SOL), BS=6, TPOT=48.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.364 | 62.7% | `generation_attention` (query_generation_attention, memory): attn b=6 s=64176 n=64/n_kv=4 h=128  → 单次 **0.2931 ms** × 94 层 = **27.553 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 6×9216×4096 (nvfp4)  → 单次 **0.0158 ms** × 94 层 = **1.488 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 6×4096×8192 (nvfp4)  → 单次 **0.0141 ms** × 94 层 = **1.323 ms** |
| Logits + Other | 0.928 | 1.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 6×151936×4096 (float16)  → 单次 **0.9275 ms** × 1 层 = **0.927 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.028 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 196,608B  → 单次 **0.0001 ms** × 94 层 = **0.014 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 196,608B  → 单次 **0.0001 ms** × 94 层 = **0.014 ms** |
| * GEMM | 0.077 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 6×128×4096 (float16)  → 单次 **0.0008 ms** × 94 层 = **0.077 ms** |
| * MoE Communication | 5.119 | 10.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=6·topk=8, H=4096, D+C=196,608+393,216B, intra on bw=48,000,000,000B/s  → 单次 **0.0545 ms** × 94 层 = **5.119 ms** |
| * MoE Compute | 11.905 | 24.6% | `generation_moe` (query_moe, memory): MoE tok=48·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1266 ms** × 94 层 = **11.905 ms** |
| **总计** | **48.420** | **100%** | |

> 通信合计:5.12 ms(10.6%)  — 计算合计:43.30 ms(89.4%)  — 通信/计算 = 0.12×

## ISL=64000, `ppu_m890l` (SOL), BS=14, TPOT=31.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.528 | 84.2% | `generation_attention` (query_generation_attention, memory): attn b=14 s=64176 n=64/n_kv=4 h=128  → 单次 **0.2704 ms** × 94 层 = **25.414 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 14×9216×4096 (nvfp4)  → 单次 **0.0063 ms** × 94 层 = **0.590 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 14×4096×8192 (nvfp4)  → 单次 **0.0056 ms** × 94 层 = **0.524 ms** |
| Logits + Other | 0.367 | 1.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 14×151936×4096 (float16)  → 单次 **0.3674 ms** × 1 层 = **0.367 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 114,688B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.025 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 458,752B  → 单次 **0.0001 ms** × 94 层 = **0.013 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 458,752B  → 单次 **0.0001 ms** × 94 层 = **0.013 ms** |
| * GEMM | 0.032 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 14×128×4096 (float16)  → 单次 **0.0003 ms** × 94 层 = **0.032 ms** |
| * MoE Communication | 3.950 | 12.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=14·topk=8, H=4096, D+C=458,752+917,504B, intra on bw=800,000,000,000B/s  → 单次 **0.0420 ms** × 94 层 = **3.950 ms** |
| * MoE Compute | 0.609 | 1.9% | `generation_moe` (query_moe, memory): MoE tok=896·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0065 ms** × 94 层 = **0.609 ms** |
| **总计** | **31.513** | **100%** | |

> 通信合计:3.95 ms(12.5%)  — 计算合计:27.56 ms(87.5%)  — 通信/计算 = 0.14×

## ISL=4000, `h20` (EMPIRICAL), BS=112, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.820 | 41.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=112 s=4176 n=64/n_kv=4 h=128  → 单次 **0.1440 ms** × 94 层 = **13.540 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112×9216×4096 (fp8)  → 单次 **0.0407 ms** × 94 层 = **3.827 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112×4096×8192 (fp8)  → 单次 **0.0367 ms** × 94 层 = **3.454 ms** |
| Logits + Other | 1.181 | 2.4% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112×151936×4096 (float16)  → 单次 **1.1774 ms** × 1 层 = **1.177 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.068): mem-op 917,504B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.774 | 1.6% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.22): mem-op 3,670,016B  → 单次 **0.0041 ms** × 94 层 = **0.387 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.22): mem-op 3,670,016B  → 单次 **0.0041 ms** × 94 层 = **0.387 ms** |
| * GEMM | 0.563 | 1.1% | `generation_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112×128×4096 (float16)  → 单次 **0.0060 ms** × 94 层 = **0.563 ms** |
| * MoE Communication | 12.931 | 26.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=112·topk=8, H=4096, D+C=3,670,016+7,340,032B, intra on bw=450,000,000,000B/s  → 单次 **0.1376 ms** × 94 层 = **12.931 ms** |
| * MoE Compute | 13.426 | 27.0% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=896·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1428 ms** × 94 层 = **13.426 ms** |
| **总计** | **49.696** | **100%** | |

> 通信合计:12.93 ms(26.0%)  — 计算合计:36.76 ms(74.0%)  — 通信/计算 = 0.35×

## ISL=4000, `h20_96gb` (EMPIRICAL), BS=112, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.820 | 41.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=112 s=4176 n=64/n_kv=4 h=128  → 单次 **0.1440 ms** × 94 层 = **13.540 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112×9216×4096 (fp8)  → 单次 **0.0407 ms** × 94 层 = **3.827 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112×4096×8192 (fp8)  → 单次 **0.0367 ms** × 94 层 = **3.454 ms** |
| Logits + Other | 1.181 | 2.4% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112×151936×4096 (float16)  → 单次 **1.1774 ms** × 1 层 = **1.177 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.068): mem-op 917,504B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.774 | 1.6% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.22): mem-op 3,670,016B  → 单次 **0.0041 ms** × 94 层 = **0.387 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.22): mem-op 3,670,016B  → 单次 **0.0041 ms** × 94 层 = **0.387 ms** |
| * GEMM | 0.563 | 1.1% | `generation_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112×128×4096 (float16)  → 单次 **0.0060 ms** × 94 层 = **0.563 ms** |
| * MoE Communication | 12.931 | 26.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=112·topk=8, H=4096, D+C=3,670,016+7,340,032B, intra on bw=450,000,000,000B/s  → 单次 **0.1376 ms** × 94 层 = **12.931 ms** |
| * MoE Compute | 13.426 | 27.0% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=896·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1428 ms** × 94 层 = **13.426 ms** |
| **总计** | **49.696** | **100%** | |

> 通信合计:12.93 ms(26.0%)  — 计算合计:36.76 ms(74.0%)  — 通信/计算 = 0.35×

## ISL=4000, `h100_sxm` (EMPIRICAL), BS=110, TPOT=45.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.815 | 43.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=110 s=4176 n=64/n_kv=4 h=128  → 单次 **0.1731 ms** × 94 层 = **16.275 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 110×9216×4096 (fp8)  → 单次 **0.0196 ms** × 94 层 = **1.845 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 110×4096×8192 (fp8)  → 单次 **0.0180 ms** × 94 层 = **1.694 ms** |
| Logits + Other | 0.481 | 1.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 110×151936×4096 (float16)  → 单次 **0.4772 ms** × 1 层 = **0.477 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.081): mem-op 901,120B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.817 | 1.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.25): mem-op 3,604,480B  → 单次 **0.0043 ms** × 94 层 = **0.408 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.25): mem-op 3,604,480B  → 单次 **0.0043 ms** × 94 层 = **0.408 ms** |
| * GEMM | 0.539 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 110×128×4096 (float16)  → 单次 **0.0057 ms** × 94 层 = **0.539 ms** |
| * MoE Communication | 12.835 | 28.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=110·topk=8, H=4096, D+C=3,604,480+7,208,960B, intra on bw=450,000,000,000B/s  → 单次 **0.1365 ms** × 94 层 = **12.835 ms** |
| * MoE Compute | 10.987 | 24.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=880·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1169 ms** × 94 层 = **10.987 ms** |
| **总计** | **45.474** | **100%** | |

> 通信合计:12.83 ms(28.2%)  — 计算合计:32.64 ms(71.8%)  — 通信/计算 = 0.39×

## ISL=4000, `ascend_950pr` (EMPIRICAL), BS=23, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11.035 | 22.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=23 s=4176 n=64/n_kv=4 h=128  → 单次 **0.0758 ms** × 94 层 = **7.125 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×9216×4096 (nvfp4)  → 单次 **0.0217 ms** × 94 层 = **2.042 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×4096×8192 (nvfp4)  → 单次 **0.0199 ms** × 94 层 = **1.868 ms** |
| Logits + Other | 0.981 | 2.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×151936×4096 (float16)  → 单次 **0.9780 ms** × 1 层 = **0.978 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.037): mem-op 188,416B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.675 | 1.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.13): mem-op 753,664B  → 单次 **0.0036 ms** × 94 层 = **0.337 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.13): mem-op 753,664B  → 单次 **0.0036 ms** × 94 层 = **0.337 ms** |
| * GEMM | 0.561 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×128×4096 (float16)  → 单次 **0.0060 ms** × 94 层 = **0.561 ms** |
| * MoE Communication | 11.568 | 23.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=23·topk=8, H=4096, D+C=753,664+1,507,328B, intra on bw=1.500e+11B/s  → 单次 **0.1231 ms** × 94 层 = **11.568 ms** |
| * MoE Compute | 25.047 | 50.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=92·topk=8, H=4096, I=1536, E=128/EP=4  → 单次 **0.2665 ms** × 94 层 = **25.047 ms** |
| **总计** | **49.867** | **100%** | |

> 通信合计:11.57 ms(23.2%)  — 计算合计:38.30 ms(76.8%)  — 通信/计算 = 0.30×

## ISL=4000, `gb200` (EMPIRICAL), BS=430, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 28.302 | 56.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=430 s=4176 n=64/n_kv=4 h=128  → 单次 **0.2834 ms** × 94 层 = **26.642 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 430×9216×4096 (nvfp4)  → 单次 **0.0091 ms** × 94 层 = **0.851 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 430×4096×8192 (nvfp4)  → 单次 **0.0086 ms** × 94 层 = **0.809 ms** |
| Logits + Other | 0.271 | 0.5% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 430×151936×4096 (float16)  → 单次 **0.2676 ms** × 1 层 = **0.268 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.12): mem-op 3,522,560B  → 单次 **0.0036 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 0.978 | 2.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.34): mem-op 14,090,240B  → 单次 **0.0052 ms** × 94 层 = **0.489 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.34): mem-op 14,090,240B  → 单次 **0.0052 ms** × 94 层 = **0.489 ms** |
| * GEMM | 0.539 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 430×128×4096 (float16)  → 单次 **0.0057 ms** × 94 层 = **0.539 ms** |
| * MoE Communication | 17.908 | 35.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=430·topk=8, H=4096, D+C=14,090,240+28,180,480B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.1905 ms** × 94 层 = **17.908 ms** |
| * MoE Compute | 1.996 | 4.0% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=27520·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0212 ms** × 94 层 = **1.996 ms** |
| **总计** | **49.994** | **100%** | |

> 通信合计:17.91 ms(35.8%)  — 计算合计:32.09 ms(64.2%)  — 通信/计算 = 0.56×

## ISL=4000, `rtx5090` (EMPIRICAL), BS=21, TPOT=39.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9.361 | 23.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=21 s=4176 n=64/n_kv=4 h=128  → 单次 **0.0615 ms** × 94 层 = **5.783 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×9216×4096 (nvfp4)  → 单次 **0.0199 ms** × 94 层 = **1.866 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×4096×8192 (nvfp4)  → 单次 **0.0182 ms** × 94 层 = **1.712 ms** |
| Logits + Other | 0.872 | 2.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×151936×4096 (float16)  → 单次 **0.8689 ms** × 1 层 = **0.869 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.031): mem-op 172,032B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.654 | 1.6% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.11): mem-op 688,128B  → 单次 **0.0035 ms** × 94 层 = **0.327 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.11): mem-op 688,128B  → 单次 **0.0035 ms** × 94 层 = **0.327 ms** |
| * GEMM | 0.550 | 1.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×128×4096 (float16)  → 单次 **0.0059 ms** × 94 层 = **0.550 ms** |
| * MoE Communication | 17.032 | 43.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=21·topk=8, H=4096, D+C=688,128+1,376,256B, intra on bw=48,000,000,000B/s  → 单次 **0.1812 ms** × 94 层 = **17.032 ms** |
| * MoE Compute | 11.168 | 28.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=168·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1188 ms** × 94 层 = **11.168 ms** |
| **总计** | **39.636** | **100%** | |

> 通信合计:17.03 ms(43.0%)  — 计算合计:22.60 ms(57.0%)  — 通信/计算 = 0.75×

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=415, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.329 | 54.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=415 s=4176 n=64/n_kv=4 h=128  → 单次 **0.2735 ms** × 94 层 = **25.712 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 415×9216×4096 (nvfp4)  → 单次 **0.0088 ms** × 94 层 = **0.828 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 415×4096×8192 (nvfp4)  → 单次 **0.0084 ms** × 94 层 = **0.789 ms** |
| Logits + Other | 0.290 | 0.6% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 415×151936×4096 (float16)  → 单次 **0.2870 ms** × 1 层 = **0.287 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.12): mem-op 3,399,680B  → 单次 **0.0035 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 0.963 | 1.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.33): mem-op 13,598,720B  → 单次 **0.0051 ms** × 94 层 = **0.482 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.33): mem-op 13,598,720B  → 单次 **0.0051 ms** × 94 层 = **0.482 ms** |
| * GEMM | 0.537 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 415×128×4096 (float16)  → 单次 **0.0057 ms** × 94 层 = **0.537 ms** |
| * MoE Communication | 17.546 | 35.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=415·topk=8, H=4096, D+C=13,598,720+27,197,440B, intra on bw=900,000,000,000B/s  → 单次 **0.1867 ms** × 94 层 = **17.546 ms** |
| * MoE Compute | 3.316 | 6.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=3320·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0353 ms** × 94 层 = **3.316 ms** |
| **总计** | **49.982** | **100%** | |

> 通信合计:17.55 ms(35.1%)  — 计算合计:32.44 ms(64.9%)  — 通信/计算 = 0.54×

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=414, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.361 | 54.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=414 s=4176 n=64/n_kv=4 h=128  → 单次 **0.2729 ms** × 94 层 = **25.650 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 414×9216×4096 (nvfp4)  → 单次 **0.0093 ms** × 94 层 = **0.878 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 414×4096×8192 (nvfp4)  → 单次 **0.0089 ms** × 94 层 = **0.833 ms** |
| Logits + Other | 0.290 | 0.6% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 414×151936×4096 (float16)  → 单次 **0.2863 ms** × 1 层 = **0.286 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.12): mem-op 3,391,488B  → 单次 **0.0035 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 0.962 | 1.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.33): mem-op 13,565,952B  → 单次 **0.0051 ms** × 94 层 = **0.481 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.33): mem-op 13,565,952B  → 单次 **0.0051 ms** × 94 层 = **0.481 ms** |
| * GEMM | 0.537 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 414×128×4096 (float16)  → 单次 **0.0057 ms** × 94 层 = **0.537 ms** |
| * MoE Communication | 17.522 | 35.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=414·topk=8, H=4096, D+C=13,565,952+27,131,904B, intra on bw=900,000,000,000B/s  → 单次 **0.1864 ms** × 94 层 = **17.522 ms** |
| * MoE Compute | 3.315 | 6.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=3312·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0353 ms** × 94 层 = **3.315 ms** |
| **总计** | **49.987** | **100%** | |

> 通信合计:17.52 ms(35.1%)  — 计算合计:32.47 ms(64.9%)  — 通信/计算 = 0.54×

## ISL=4000, `l20` (EMPIRICAL), BS=1, TPOT=43.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11.214 | 26.0% | `generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×9216×4096 (fp8)  → 单次 **0.0546 ms** × 94 层 = **5.135 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×8192 (fp8)  → 单次 **0.0536 ms** × 94 层 = **5.035 ms**<br>`generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=4176 n=64/n_kv=4 h=128  → 单次 **0.0111 ms** × 94 层 = **1.044 ms** |
| Logits + Other | 1.804 | 4.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×4096 (float16)  → 单次 **1.8012 ms** × 1 层 = **1.801 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0031): mem-op 8,192B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.573 | 1.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.012): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.012): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms** |
| * GEMM | 0.614 | 1.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×128×4096 (float16)  → 单次 **0.0065 ms** × 94 层 = **0.614 ms** |
| * MoE Communication | 8.390 | 19.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=4096, D+C=32,768+65,536B, intra on bw=25,000,000,000B/s  → 单次 **0.0893 ms** × 94 层 = **8.390 ms** |
| * MoE Compute | 20.549 | 47.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.2186 ms** × 94 层 = **20.549 ms** |
| **总计** | **43.143** | **100%** | |

> 通信合计:8.39 ms(19.4%)  — 计算合计:34.75 ms(80.6%)  — 通信/计算 = 0.24×

## ISL=4000, `rtx4090` (EMPIRICAL), BS=1, TPOT=38.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 10.217 | 26.3% | `generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×9216×4096 (fp8)  → 单次 **0.0518 ms** × 94 层 = **4.872 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×8192 (fp8)  → 单次 **0.0466 ms** × 94 层 = **4.383 ms**<br>`generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=4193 n=64/n_kv=4 h=128  → 单次 **0.0102 ms** × 94 层 = **0.963 ms** |
| Logits + Other | 1.547 | 4.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×4096 (float16)  → 单次 **1.5439 ms** × 1 层 = **1.544 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0027): mem-op 8,192B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.572 | 1.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.011): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.011): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms** |
| * GEMM | 0.593 | 1.5% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×128×4096 (float16)  → 单次 **0.0063 ms** × 94 层 = **0.593 ms** |
| * MoE Communication | 8.297 | 21.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=4096, D+C=32,768+65,536B, intra on bw=28,000,000,000B/s  → 单次 **0.0883 ms** × 94 层 = **8.297 ms** |
| * MoE Compute | 17.613 | 45.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1874 ms** × 94 层 = **17.613 ms** |
| **总计** | **38.839** | **100%** | |

> 通信合计:8.30 ms(21.4%)  — 计算合计:30.54 ms(78.6%)  — 通信/计算 = 0.27×

## ISL=4000, `h800_sxm` (EMPIRICAL), BS=101, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18.475 | 37.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=101 s=4176 n=64/n_kv=4 h=128  → 单次 **0.1590 ms** × 94 层 = **14.944 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 101×9216×4096 (fp8)  → 单次 **0.0196 ms** × 94 层 = **1.841 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 101×4096×8192 (fp8)  → 单次 **0.0180 ms** × 94 层 = **1.690 ms** |
| Logits + Other | 0.479 | 1.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 101×151936×4096 (float16)  → 单次 **0.4762 ms** × 1 层 = **0.476 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.075): mem-op 827,392B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.796 | 1.6% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.23): mem-op 3,309,568B  → 单次 **0.0042 ms** × 94 层 = **0.398 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.23): mem-op 3,309,568B  → 单次 **0.0042 ms** × 94 层 = **0.398 ms** |
| * GEMM | 0.537 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 101×128×4096 (float16)  → 单次 **0.0057 ms** × 94 层 = **0.537 ms** |
| * MoE Communication | 18.500 | 37.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=101·topk=8, H=4096, D+C=3,309,568+6,619,136B, intra on bw=200,000,000,000B/s  → 单次 **0.1968 ms** × 94 层 = **18.500 ms** |
| * MoE Compute | 10.955 | 22.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=808·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1165 ms** × 94 层 = **10.955 ms** |
| **总计** | **49.743** | **100%** | |

> 通信合计:18.50 ms(37.2%)  — 计算合计:31.24 ms(62.8%)  — 通信/计算 = 0.59×

## ISL=4000, `rtx_pro_5000` (EMPIRICAL), BS=25, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.698 | 27.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=25 s=4176 n=64/n_kv=4 h=128  → 单次 **0.0981 ms** × 94 层 = **9.220 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 25×9216×4096 (nvfp4)  → 单次 **0.0249 ms** × 94 层 = **2.343 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 25×4096×8192 (nvfp4)  → 单次 **0.0227 ms** × 94 层 = **2.135 ms** |
| Logits + Other | 1.168 | 2.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 25×151936×4096 (float16)  → 单次 **1.1649 ms** × 1 层 = **1.165 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.048): mem-op 204,800B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.707 | 1.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.16): mem-op 819,200B  → 单次 **0.0038 ms** × 94 层 = **0.354 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.16): mem-op 819,200B  → 单次 **0.0038 ms** × 94 层 = **0.354 ms** |
| * GEMM | 0.580 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 25×128×4096 (float16)  → 单次 **0.0062 ms** × 94 层 = **0.580 ms** |
| * MoE Communication | 18.844 | 37.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=25·topk=8, H=4096, D+C=819,200+1,638,400B, intra on bw=48,000,000,000B/s  → 单次 **0.2005 ms** × 94 层 = **18.844 ms** |
| * MoE Compute | 14.977 | 30.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=200·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1593 ms** × 94 层 = **14.977 ms** |
| **总计** | **49.974** | **100%** | |

> 通信合计:18.84 ms(37.7%)  — 计算合计:31.13 ms(62.3%)  — 通信/计算 = 0.61×

## ISL=4000, `gb300` (EMPIRICAL), BS=436, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 28.635 | 57.3% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=436 s=4176 n=64/n_kv=4 h=128  → 单次 **0.2874 ms** × 94 层 = **27.013 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 436×9216×4096 (nvfp4)  → 单次 **0.0088 ms** × 94 层 = **0.830 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 436×4096×8192 (nvfp4)  → 单次 **0.0084 ms** × 94 层 = **0.791 ms** |
| Logits + Other | 0.275 | 0.5% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 436×151936×4096 (float16)  → 单次 **0.2713 ms** × 1 层 = **0.271 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.13): mem-op 3,571,712B  → 单次 **0.0036 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 0.984 | 2.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.34): mem-op 14,286,848B  → 单次 **0.0052 ms** × 94 层 = **0.492 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.34): mem-op 14,286,848B  → 单次 **0.0052 ms** × 94 层 = **0.492 ms** |
| * GEMM | 0.539 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 436×128×4096 (float16)  → 单次 **0.0057 ms** × 94 层 = **0.539 ms** |
| * MoE Communication | 18.053 | 36.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=436·topk=8, H=4096, D+C=14,286,848+28,573,696B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.1921 ms** × 94 层 = **18.053 ms** |
| * MoE Compute | 1.501 | 3.0% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=27904·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0160 ms** × 94 层 = **1.501 ms** |
| **总计** | **49.987** | **100%** | |

> 通信合计:18.05 ms(36.1%)  — 计算合计:31.93 ms(63.9%)  — 通信/计算 = 0.57×

## ISL=4000, `rtx_pro_6000` (EMPIRICAL), BS=30, TPOT=49.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.234 | 26.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=30 s=4176 n=64/n_kv=4 h=128  → 单次 **0.0991 ms** × 94 层 = **9.311 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 30×9216×4096 (nvfp4)  → 单次 **0.0218 ms** × 94 层 = **2.049 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 30×4096×8192 (nvfp4)  → 单次 **0.0199 ms** × 94 层 = **1.874 ms** |
| Logits + Other | 0.985 | 2.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 30×151936×4096 (float16)  → 单次 **0.9815 ms** × 1 层 = **0.982 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.048): mem-op 245,760B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.709 | 1.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.16): mem-op 983,040B  → 单次 **0.0038 ms** × 94 层 = **0.354 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.16): mem-op 983,040B  → 单次 **0.0038 ms** × 94 层 = **0.354 ms** |
| * GEMM | 0.566 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 30×128×4096 (float16)  → 单次 **0.0060 ms** × 94 层 = **0.566 ms** |
| * MoE Communication | 21.109 | 42.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=30·topk=8, H=4096, D+C=983,040+1,966,080B, intra on bw=48,000,000,000B/s  → 单次 **0.2246 ms** × 94 层 = **21.109 ms** |
| * MoE Compute | 12.625 | 25.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=240·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1343 ms** × 94 层 = **12.625 ms** |
| **总计** | **49.227** | **100%** | |

> 通信合计:21.11 ms(42.9%)  — 计算合计:28.12 ms(57.1%)  — 通信/计算 = 0.75×

## ISL=4000, `ppu_m890p` (EMPIRICAL), BS=189, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.401 | 61.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=189 s=4176 n=64/n_kv=4 h=128  → 单次 **0.2931 ms** × 94 层 = **27.553 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 189×9216×4096 (nvfp4)  → 单次 **0.0157 ms** × 94 层 = **1.480 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 189×4096×8192 (nvfp4)  → 单次 **0.0146 ms** × 94 层 = **1.368 ms** |
| Logits + Other | 0.712 | 1.4% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 189×151936×4096 (float16)  → 单次 **0.7086 ms** × 1 层 = **0.709 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.13): mem-op 1,548,288B  → 单次 **0.0036 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 0.992 | 2.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.35): mem-op 6,193,152B  → 单次 **0.0053 ms** × 94 层 = **0.496 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.35): mem-op 6,193,152B  → 单次 **0.0053 ms** × 94 层 = **0.496 ms** |
| * GEMM | 0.561 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 189×128×4096 (float16)  → 单次 **0.0060 ms** × 94 层 = **0.561 ms** |
| * MoE Communication | 12.657 | 25.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=189·topk=8, H=4096, D+C=6,193,152+12,386,304B, intra on bw=800,000,000,000B/s  → 单次 **0.1346 ms** × 94 层 = **12.657 ms** |
| * MoE Compute | 4.510 | 9.1% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=12096·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0480 ms** × 94 层 = **4.510 ms** |
| **总计** | **49.833** | **100%** | |

> 通信合计:12.66 ms(25.4%)  — 计算合计:37.18 ms(74.6%)  — 通信/计算 = 0.34×

## ISL=4000, `ppu_m530` (EMPIRICAL), BS=123, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 28.441 | 57.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=123 s=4176 n=64/n_kv=4 h=128  → 单次 **0.2702 ms** × 94 层 = **25.402 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 123×9216×4096 (nvfp4)  → 单次 **0.0168 ms** × 94 层 = **1.581 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 123×4096×8192 (nvfp4)  → 单次 **0.0155 ms** × 94 层 = **1.458 ms** |
| Logits + Other | 0.781 | 1.6% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 123×151936×4096 (float16)  → 单次 **0.7779 ms** × 1 层 = **0.778 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.12): mem-op 1,007,616B  → 单次 **0.0035 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 0.959 | 1.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.33): mem-op 4,030,464B  → 单次 **0.0051 ms** × 94 层 = **0.479 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.33): mem-op 4,030,464B  → 单次 **0.0051 ms** × 94 层 = **0.479 ms** |
| * GEMM | 0.572 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 123×128×4096 (float16)  → 单次 **0.0061 ms** × 94 层 = **0.572 ms** |
| * MoE Communication | 14.206 | 28.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=123·topk=8, H=4096, D+C=4,030,464+8,060,928B, intra on bw=400,000,000,000B/s  → 单次 **0.1511 ms** × 94 层 = **14.206 ms** |
| * MoE Compute | 4.915 | 9.9% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=7872·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0523 ms** × 94 层 = **4.915 ms** |
| **总计** | **49.874** | **100%** | |

> 通信合计:14.21 ms(28.5%)  — 计算合计:35.67 ms(71.5%)  — 通信/计算 = 0.40×

## ISL=4000, `mi355x` (EMPIRICAL), BS=324, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.672 | 43.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=324 s=4176 n=64/n_kv=4 h=128  → 单次 **0.2136 ms** × 94 层 = **20.074 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 324×9216×4096 (nvfp4)  → 单次 **0.0087 ms** × 94 层 = **0.818 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 324×4096×8192 (nvfp4)  → 单次 **0.0083 ms** × 94 层 = **0.780 ms** |
| Logits + Other | 0.214 | 0.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 324×151936×4096 (float16)  → 单次 **0.2103 ms** × 1 层 = **0.210 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.097): mem-op 2,654,208B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.876 | 1.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.28): mem-op 10,616,832B  → 单次 **0.0047 ms** × 94 层 = **0.438 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.28): mem-op 10,616,832B  → 单次 **0.0047 ms** × 94 层 = **0.438 ms** |
| * GEMM | 0.526 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 324×128×4096 (float16)  → 单次 **0.0056 ms** × 94 层 = **0.526 ms** |
| * MoE Communication | 23.435 | 46.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=324·topk=8, H=4096, D+C=10,616,832+21,233,664B, intra on bw=5.375e+11B/s  → 单次 **0.2493 ms** × 94 层 = **23.435 ms** |
| * MoE Compute | 3.239 | 6.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2592·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0345 ms** × 94 层 = **3.239 ms** |
| **总计** | **49.961** | **100%** | |

> 通信合计:23.43 ms(46.9%)  — 计算合计:26.53 ms(53.1%)  — 通信/计算 = 0.88×

## ISL=4000, `h200_sxm` (EMPIRICAL), BS=198, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.255 | 46.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=198 s=4176 n=64/n_kv=4 h=128  → 单次 **0.2175 ms** × 94 层 = **20.446 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 198×9216×4096 (fp8)  → 单次 **0.0155 ms** × 94 层 = **1.459 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 198×4096×8192 (fp8)  → 单次 **0.0144 ms** × 94 层 = **1.351 ms** |
| Logits + Other | 0.344 | 0.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 198×151936×4096 (float16)  → 单次 **0.3402 ms** × 1 层 = **0.340 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.099): mem-op 1,622,016B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.882 | 1.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.29): mem-op 6,488,064B  → 单次 **0.0047 ms** × 94 层 = **0.441 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.29): mem-op 6,488,064B  → 单次 **0.0047 ms** × 94 层 = **0.441 ms** |
| * GEMM | 0.537 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 198×128×4096 (float16)  → 单次 **0.0057 ms** × 94 层 = **0.537 ms** |
| * MoE Communication | 17.087 | 34.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=198·topk=8, H=4096, D+C=6,488,064+12,976,128B, intra on bw=450,000,000,000B/s  → 单次 **0.1818 ms** × 94 层 = **17.087 ms** |
| * MoE Compute | 7.889 | 15.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1584·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0839 ms** × 94 层 = **7.889 ms** |
| **总计** | **49.993** | **100%** | |

> 通信合计:17.09 ms(34.2%)  — 计算合计:32.91 ms(65.8%)  — 通信/计算 = 0.52×

## ISL=4000, `mi308x` (EMPIRICAL), BS=139, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.676 | 39.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=139 s=4176 n=64/n_kv=4 h=128  → 单次 **0.1383 ms** × 94 层 = **12.999 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 139×9216×4096 (fp8)  → 单次 **0.0373 ms** × 94 层 = **3.507 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 139×4096×8192 (fp8)  → 单次 **0.0337 ms** × 94 层 = **3.170 ms** |
| Logits + Other | 1.069 | 2.1% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 139×151936×4096 (float16)  → 单次 **1.0653 ms** × 1 层 = **1.065 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.066): mem-op 1,138,688B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.766 | 1.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.21): mem-op 4,554,752B  → 单次 **0.0041 ms** × 94 层 = **0.383 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.21): mem-op 4,554,752B  → 单次 **0.0041 ms** × 94 层 = **0.383 ms** |
| * GEMM | 0.554 | 1.1% | `generation_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 139×128×4096 (float16)  → 单次 **0.0059 ms** × 94 层 = **0.554 ms** |
| * MoE Communication | 15.712 | 31.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=139·topk=8, H=4096, D+C=4,554,752+9,109,504B, intra on bw=4.480e+11B/s  → 单次 **0.1671 ms** × 94 层 = **15.712 ms** |
| * MoE Compute | 12.148 | 24.3% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1112·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1292 ms** × 94 层 = **12.148 ms** |
| **总计** | **49.925** | **100%** | |

> 通信合计:15.71 ms(31.5%)  — 计算合计:34.21 ms(68.5%)  — 通信/计算 = 0.46×

## ISL=4000, `rtx4090_48gb` (EMPIRICAL), BS=1, TPOT=38.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 10.216 | 26.3% | `generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×9216×4096 (fp8)  → 单次 **0.0518 ms** × 94 层 = **4.872 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×8192 (fp8)  → 单次 **0.0466 ms** × 94 层 = **4.383 ms**<br>`generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=4176 n=64/n_kv=4 h=128  → 单次 **0.0102 ms** × 94 层 = **0.962 ms** |
| Logits + Other | 1.547 | 4.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×4096 (float16)  → 单次 **1.5439 ms** × 1 层 = **1.544 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0027): mem-op 8,192B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.572 | 1.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.011): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.011): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms** |
| * GEMM | 0.593 | 1.5% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×128×4096 (float16)  → 单次 **0.0063 ms** × 94 层 = **0.593 ms** |
| * MoE Communication | 8.297 | 21.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=4096, D+C=32,768+65,536B, intra on bw=28,000,000,000B/s  → 单次 **0.0883 ms** × 94 层 = **8.297 ms** |
| * MoE Compute | 17.613 | 45.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1874 ms** × 94 层 = **17.613 ms** |
| **总计** | **38.838** | **100%** | |

> 通信合计:8.30 ms(21.4%)  — 计算合计:30.54 ms(78.6%)  — 通信/计算 = 0.27×

## ISL=4000, `ppu_m890l` (EMPIRICAL), BS=187, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.247 | 60.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=187 s=4176 n=64/n_kv=4 h=128  → 单次 **0.2900 ms** × 94 层 = **27.261 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 187×9216×4096 (nvfp4)  → 单次 **0.0165 ms** × 94 层 = **1.553 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 187×4096×8192 (nvfp4)  → 单次 **0.0152 ms** × 94 层 = **1.432 ms** |
| Logits + Other | 0.763 | 1.5% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 187×151936×4096 (float16)  → 单次 **0.7596 ms** × 1 层 = **0.760 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.13): mem-op 1,531,904B  → 单次 **0.0036 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 0.988 | 2.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.34): mem-op 6,127,616B  → 单次 **0.0053 ms** × 94 层 = **0.494 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.34): mem-op 6,127,616B  → 单次 **0.0053 ms** × 94 层 = **0.494 ms** |
| * GEMM | 0.561 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 187×128×4096 (float16)  → 单次 **0.0060 ms** × 94 层 = **0.561 ms** |
| * MoE Communication | 12.602 | 25.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=187·topk=8, H=4096, D+C=6,127,616+12,255,232B, intra on bw=800,000,000,000B/s  → 单次 **0.1341 ms** × 94 层 = **12.602 ms** |
| * MoE Compute | 4.801 | 9.6% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=11968·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0511 ms** × 94 层 = **4.801 ms** |
| **总计** | **49.962** | **100%** | |

> 通信合计:12.60 ms(25.2%)  — 计算合计:37.36 ms(74.8%)  — 通信/计算 = 0.34×

## ISL=32000, `h20` (EMPIRICAL), BS=29, TPOT=49.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.340 | 61.3% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=29 s=32176 n=64/n_kv=4 h=128  → 单次 **0.2908 ms** × 94 层 = **27.335 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 29×9216×4096 (fp8)  → 单次 **0.0166 ms** × 94 层 = **1.563 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 29×4096×8192 (fp8)  → 单次 **0.0153 ms** × 94 层 = **1.442 ms** |
| Logits + Other | 0.385 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 29×151936×4096 (float16)  → 单次 **0.3822 ms** × 1 层 = **0.382 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.019): mem-op 237,568B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.618 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.07): mem-op 950,272B  → 单次 **0.0033 ms** × 94 层 = **0.309 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.07): mem-op 950,272B  → 单次 **0.0033 ms** × 94 层 = **0.309 ms** |
| * GEMM | 0.507 | 1.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 29×128×4096 (float16)  → 单次 **0.0054 ms** × 94 层 = **0.507 ms** |
| * MoE Communication | 8.921 | 18.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=29·topk=8, H=4096, D+C=950,272+1,900,544B, intra on bw=450,000,000,000B/s  → 单次 **0.0949 ms** × 94 层 = **8.921 ms** |
| * MoE Compute | 8.740 | 17.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=232·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0930 ms** × 94 层 = **8.740 ms** |
| **总计** | **49.512** | **100%** | |

> 通信合计:8.92 ms(18.0%)  — 计算合计:40.59 ms(82.0%)  — 通信/计算 = 0.22×

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=54, TPOT=40.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.627 | 67.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=54 s=32176 n=64/n_kv=4 h=128  → 单次 **0.2775 ms** × 94 层 = **26.086 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 54×9216×4096 (nvfp4)  → 单次 **0.0084 ms** × 94 层 = **0.788 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 54×4096×8192 (nvfp4)  → 单次 **0.0080 ms** × 94 层 = **0.753 ms** |
| Logits + Other | 0.200 | 0.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 54×151936×4096 (float16)  → 单次 **0.1971 ms** × 1 层 = **0.197 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.018): mem-op 442,368B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.616 | 1.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.068): mem-op 1,769,472B  → 单次 **0.0033 ms** × 94 层 = **0.308 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.068): mem-op 1,769,472B  → 单次 **0.0033 ms** × 94 层 = **0.308 ms** |
| * GEMM | 0.492 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 54×128×4096 (float16)  → 单次 **0.0052 ms** × 94 层 = **0.492 ms** |
| * MoE Communication | 8.825 | 21.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=54·topk=8, H=4096, D+C=1,769,472+3,538,944B, intra on bw=900,000,000,000B/s  → 单次 **0.0939 ms** × 94 层 = **8.825 ms** |
| * MoE Compute | 3.011 | 7.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=432·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0320 ms** × 94 层 = **3.011 ms** |
| **总计** | **40.770** | **100%** | |

> 通信合计:8.82 ms(21.6%)  — 计算合计:31.95 ms(78.4%)  — 通信/计算 = 0.28×

## ISL=32000, `h20_96gb` (EMPIRICAL), BS=20, TPOT=40.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.850 | 53.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=20 s=32176 n=64/n_kv=4 h=128  → 单次 **0.2006 ms** × 94 层 = **18.852 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20×9216×4096 (fp8)  → 单次 **0.0166 ms** × 94 层 = **1.559 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20×4096×8192 (fp8)  → 单次 **0.0153 ms** × 94 层 = **1.439 ms** |
| Logits + Other | 0.384 | 0.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20×151936×4096 (float16)  → 单次 **0.3814 ms** × 1 层 = **0.381 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.013): mem-op 163,840B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.602 | 1.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.05): mem-op 655,360B  → 单次 **0.0032 ms** × 94 层 = **0.301 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.05): mem-op 655,360B  → 单次 **0.0032 ms** × 94 层 = **0.301 ms** |
| * GEMM | 0.505 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20×128×4096 (float16)  → 单次 **0.0054 ms** × 94 层 = **0.505 ms** |
| * MoE Communication | 8.486 | 20.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=20·topk=8, H=4096, D+C=655,360+1,310,720B, intra on bw=450,000,000,000B/s  → 单次 **0.0903 ms** × 94 层 = **8.486 ms** |
| * MoE Compute | 8.713 | 21.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=160·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0927 ms** × 94 层 = **8.713 ms** |
| **总计** | **40.540** | **100%** | |

> 通信合计:8.49 ms(20.9%)  — 计算合计:32.05 ms(79.1%)  — 通信/计算 = 0.26×

## ISL=32000, `h100_sxm` (EMPIRICAL), BS=14, TPOT=40.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.604 | 49.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=14 s=32176 n=64/n_kv=4 h=128  → 单次 **0.1718 ms** × 94 层 = **16.151 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×9216×4096 (fp8)  → 单次 **0.0192 ms** × 94 层 = **1.801 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×4096×8192 (fp8)  → 单次 **0.0176 ms** × 94 层 = **1.653 ms** |
| Logits + Other | 0.469 | 1.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×151936×4096 (float16)  → 单次 **0.4661 ms** × 1 层 = **0.466 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.011): mem-op 114,688B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.596 | 1.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.043): mem-op 458,752B  → 单次 **0.0032 ms** × 94 层 = **0.298 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.043): mem-op 458,752B  → 单次 **0.0032 ms** × 94 层 = **0.298 ms** |
| * GEMM | 0.511 | 1.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×128×4096 (float16)  → 单次 **0.0054 ms** × 94 层 = **0.511 ms** |
| * MoE Communication | 8.196 | 20.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=14·topk=8, H=4096, D+C=458,752+917,504B, intra on bw=450,000,000,000B/s  → 单次 **0.0872 ms** × 94 层 = **8.196 ms** |
| * MoE Compute | 10.642 | 26.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=112·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1132 ms** × 94 层 = **10.642 ms** |
| **总计** | **40.019** | **100%** | |

> 通信合计:8.20 ms(20.5%)  — 计算合计:31.82 ms(79.5%)  — 通信/计算 = 0.26×

## ISL=32000, `ascend_950pr` (EMPIRICAL), BS=4, TPOT=48.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.551 | 27.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=4 s=32176 n=64/n_kv=4 h=128  → 单次 **0.1028 ms** × 94 层 = **9.662 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×9216×4096 (nvfp4)  → 单次 **0.0216 ms** × 94 层 = **2.032 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×4096×8192 (nvfp4)  → 单次 **0.0198 ms** × 94 层 = **1.858 ms** |
| Logits + Other | 0.976 | 2.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×151936×4096 (float16)  → 单次 **0.9734 ms** × 1 层 = **0.973 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0068): mem-op 32,768B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.583 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.026): mem-op 131,072B  → 单次 **0.0031 ms** × 94 层 = **0.292 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.026): mem-op 131,072B  → 单次 **0.0031 ms** × 94 层 = **0.292 ms** |
| * GEMM | 0.549 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×128×4096 (float16)  → 单次 **0.0058 ms** × 94 层 = **0.549 ms** |
| * MoE Communication | 8.224 | 16.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=4·topk=8, H=4096, D+C=131,072+262,144B, intra on bw=1.500e+11B/s  → 单次 **0.0875 ms** × 94 层 = **8.224 ms** |
| * MoE Compute | 24.966 | 51.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=16·topk=8, H=4096, I=1536, E=128/EP=4  → 单次 **0.2656 ms** × 94 层 = **24.966 ms** |
| **总计** | **48.851** | **100%** | |

> 通信合计:8.22 ms(16.8%)  — 计算合计:40.63 ms(83.2%)  — 通信/计算 = 0.20×

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=72, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 36.326 | 72.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=72 s=32176 n=64/n_kv=4 h=128  → 单次 **0.3700 ms** × 94 层 = **34.782 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 72×9216×4096 (nvfp4)  → 单次 **0.0084 ms** × 94 层 = **0.790 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 72×4096×8192 (nvfp4)  → 单次 **0.0080 ms** × 94 层 = **0.755 ms** |
| Logits + Other | 0.201 | 0.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 72×151936×4096 (float16)  → 单次 **0.1980 ms** × 1 层 = **0.198 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.024): mem-op 589,824B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.633 | 1.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.088): mem-op 2,359,296B  → 单次 **0.0034 ms** × 94 层 = **0.317 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.088): mem-op 2,359,296B  → 单次 **0.0034 ms** × 94 层 = **0.317 ms** |
| * GEMM | 0.494 | 1.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 72×128×4096 (float16)  → 单次 **0.0053 ms** × 94 层 = **0.494 ms** |
| * MoE Communication | 9.259 | 18.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=72·topk=8, H=4096, D+C=2,359,296+4,718,592B, intra on bw=900,000,000,000B/s  → 单次 **0.0985 ms** × 94 层 = **9.259 ms** |
| * MoE Compute | 3.026 | 6.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=576·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0322 ms** × 94 层 = **3.026 ms** |
| **总计** | **49.940** | **100%** | |

> 通信合计:9.26 ms(18.5%)  — 计算合计:40.68 ms(81.5%)  — 通信/计算 = 0.23×

## ISL=32000, `h200_sxm` (EMPIRICAL), BS=35, TPOT=49.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.887 | 63.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=35 s=32176 n=64/n_kv=4 h=128  → 单次 **0.2998 ms** × 94 层 = **28.180 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 35×9216×4096 (fp8)  → 单次 **0.0150 ms** × 94 层 = **1.405 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 35×4096×8192 (fp8)  → 单次 **0.0139 ms** × 94 层 = **1.302 ms** |
| Logits + Other | 0.330 | 0.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 35×151936×4096 (float16)  → 单次 **0.3270 ms** × 1 层 = **0.327 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.019): mem-op 286,720B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.620 | 1.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.072): mem-op 1,146,880B  → 单次 **0.0033 ms** × 94 层 = **0.310 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.072): mem-op 1,146,880B  → 单次 **0.0033 ms** × 94 层 = **0.310 ms** |
| * GEMM | 0.503 | 1.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 35×128×4096 (float16)  → 单次 **0.0054 ms** × 94 层 = **0.503 ms** |
| * MoE Communication | 9.211 | 18.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=35·topk=8, H=4096, D+C=1,146,880+2,293,760B, intra on bw=450,000,000,000B/s  → 单次 **0.0980 ms** × 94 层 = **9.211 ms** |
| * MoE Compute | 7.480 | 15.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=280·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0796 ms** × 94 层 = **7.480 ms** |
| **总计** | **49.031** | **100%** | |

> 通信合计:9.21 ms(18.8%)  — 计算合计:39.82 ms(81.2%)  — 通信/计算 = 0.23×

## ISL=32000, `h800_sxm` (EMPIRICAL), BS=14, TPOT=40.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.604 | 48.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=14 s=32176 n=64/n_kv=4 h=128  → 单次 **0.1718 ms** × 94 层 = **16.151 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×9216×4096 (fp8)  → 单次 **0.0192 ms** × 94 层 = **1.801 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×4096×8192 (fp8)  → 单次 **0.0176 ms** × 94 层 = **1.653 ms** |
| Logits + Other | 0.469 | 1.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×151936×4096 (float16)  → 单次 **0.4661 ms** × 1 层 = **0.466 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.011): mem-op 114,688B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.596 | 1.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.043): mem-op 458,752B  → 单次 **0.0032 ms** × 94 层 = **0.298 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.043): mem-op 458,752B  → 单次 **0.0032 ms** × 94 层 = **0.298 ms** |
| * GEMM | 0.511 | 1.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×128×4096 (float16)  → 单次 **0.0054 ms** × 94 层 = **0.511 ms** |
| * MoE Communication | 9.042 | 22.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=14·topk=8, H=4096, D+C=458,752+917,504B, intra on bw=200,000,000,000B/s  → 单次 **0.0962 ms** × 94 层 = **9.042 ms** |
| * MoE Compute | 10.642 | 26.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=112·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1132 ms** × 94 层 = **10.642 ms** |
| **总计** | **40.865** | **100%** | |

> 通信合计:9.04 ms(22.1%)  — 计算合计:31.82 ms(77.9%)  — 通信/计算 = 0.28×

## ISL=32000, `gb200` (EMPIRICAL), BS=60, TPOT=41.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.526 | 73.3% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=60 s=32176 n=64/n_kv=4 h=128  → 单次 **0.3083 ms** × 94 层 = **28.985 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 60×9216×4096 (nvfp4)  → 单次 **0.0084 ms** × 94 层 = **0.788 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 60×4096×8192 (nvfp4)  → 单次 **0.0080 ms** × 94 层 = **0.753 ms** |
| Logits + Other | 0.200 | 0.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 60×151936×4096 (float16)  → 单次 **0.1974 ms** × 1 层 = **0.197 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.02): mem-op 491,520B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.622 | 1.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.074): mem-op 1,966,080B  → 单次 **0.0033 ms** × 94 层 = **0.311 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.074): mem-op 1,966,080B  → 单次 **0.0033 ms** × 94 层 = **0.311 ms** |
| * GEMM | 0.493 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 60×128×4096 (float16)  → 单次 **0.0052 ms** × 94 层 = **0.493 ms** |
| * MoE Communication | 8.970 | 21.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=60·topk=8, H=4096, D+C=1,966,080+3,932,160B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0954 ms** × 94 层 = **8.970 ms** |
| * MoE Compute | 0.833 | 2.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=3840·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0089 ms** × 94 层 = **0.833 ms** |
| **总计** | **41.644** | **100%** | |

> 通信合计:8.97 ms(21.5%)  — 计算合计:32.67 ms(78.5%)  — 通信/计算 = 0.27×

## ISL=32000, `gb300` (EMPIRICAL), BS=76, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38.259 | 76.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=76 s=32176 n=64/n_kv=4 h=128  → 单次 **0.3906 ms** × 94 层 = **36.714 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 76×9216×4096 (nvfp4)  → 单次 **0.0084 ms** × 94 层 = **0.790 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 76×4096×8192 (nvfp4)  → 单次 **0.0080 ms** × 94 层 = **0.755 ms** |
| Logits + Other | 0.201 | 0.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 76×151936×4096 (float16)  → 单次 **0.1982 ms** × 1 层 = **0.198 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.025): mem-op 622,592B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.637 | 1.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.092): mem-op 2,490,368B  → 单次 **0.0034 ms** × 94 层 = **0.319 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.092): mem-op 2,490,368B  → 单次 **0.0034 ms** × 94 层 = **0.319 ms** |
| * GEMM | 0.495 | 1.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 76×128×4096 (float16)  → 单次 **0.0053 ms** × 94 层 = **0.495 ms** |
| * MoE Communication | 9.356 | 18.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=76·topk=8, H=4096, D+C=2,490,368+4,980,736B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0995 ms** × 94 层 = **9.356 ms** |
| * MoE Compute | 0.846 | 1.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4864·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0090 ms** × 94 层 = **0.846 ms** |
| **总计** | **49.795** | **100%** | |

> 通信合计:9.36 ms(18.8%)  — 计算合计:40.44 ms(81.2%)  — 通信/计算 = 0.23×

## ISL=32000, `rtx_pro_5000` (EMPIRICAL), BS=6, TPOT=49.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.707 | 44.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=6 s=32176 n=64/n_kv=4 h=128  → 单次 **0.1835 ms** × 94 层 = **17.253 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×9216×4096 (nvfp4)  → 单次 **0.0248 ms** × 94 层 = **2.330 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×4096×8192 (nvfp4)  → 单次 **0.0226 ms** × 94 层 = **2.124 ms** |
| Logits + Other | 1.162 | 2.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×151936×4096 (float16)  → 单次 **1.1593 ms** × 1 层 = **1.159 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.012): mem-op 49,152B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.598 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.046): mem-op 196,608B  → 单次 **0.0032 ms** × 94 层 = **0.299 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.046): mem-op 196,608B  → 单次 **0.0032 ms** × 94 层 = **0.299 ms** |
| * GEMM | 0.566 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×128×4096 (float16)  → 单次 **0.0060 ms** × 94 层 = **0.566 ms** |
| * MoE Communication | 10.238 | 20.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=6·topk=8, H=4096, D+C=196,608+393,216B, intra on bw=48,000,000,000B/s  → 单次 **0.1089 ms** × 94 层 = **10.238 ms** |
| * MoE Compute | 14.881 | 30.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=48·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1583 ms** × 94 层 = **14.881 ms** |
| **总计** | **49.153** | **100%** | |

> 通信合计:10.24 ms(20.8%)  — 计算合计:38.91 ms(79.2%)  — 通信/计算 = 0.26×

## ISL=32000, `l20` (EMPIRICAL), BS=1, TPOT=47.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.113 | 32.1% | `generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×9216×4096 (fp8)  → 单次 **0.0546 ms** × 94 层 = **5.135 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×8192 (fp8)  → 单次 **0.0536 ms** × 94 层 = **5.035 ms**<br>`generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=32176 n=64/n_kv=4 h=128  → 单次 **0.0526 ms** × 94 层 = **4.943 ms** |
| Logits + Other | 1.804 | 3.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×4096 (float16)  → 单次 **1.8012 ms** × 1 层 = **1.801 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0031): mem-op 8,192B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.573 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.012): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.012): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms** |
| * GEMM | 0.614 | 1.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×128×4096 (float16)  → 单次 **0.0065 ms** × 94 层 = **0.614 ms** |
| * MoE Communication | 8.390 | 17.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=4096, D+C=32,768+65,536B, intra on bw=25,000,000,000B/s  → 单次 **0.0893 ms** × 94 层 = **8.390 ms** |
| * MoE Compute | 20.549 | 43.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.2186 ms** × 94 层 = **20.549 ms** |
| **总计** | **47.042** | **100%** | |

> 通信合计:8.39 ms(17.8%)  — 计算合计:38.65 ms(82.2%)  — 通信/计算 = 0.22×

## ISL=32000, `rtx5090` (EMPIRICAL), BS=2, TPOT=29.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.324 | 27.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=2 s=32176 n=64/n_kv=4 h=128  → 单次 **0.0507 ms** × 94 层 = **4.764 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×9216×4096 (nvfp4)  → 单次 **0.0198 ms** × 94 层 = **1.857 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×4096×8192 (nvfp4)  → 单次 **0.0181 ms** × 94 层 = **1.703 ms** |
| Logits + Other | 0.868 | 2.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×151936×4096 (float16)  → 单次 **0.8648 ms** × 1 层 = **0.865 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.003): mem-op 16,384B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.573 | 1.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.012): mem-op 65,536B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.012): mem-op 65,536B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms** |
| * GEMM | 0.540 | 1.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×128×4096 (float16)  → 单次 **0.0057 ms** × 94 层 = **0.540 ms** |
| * MoE Communication | 8.426 | 28.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=2·topk=8, H=4096, D+C=65,536+131,072B, intra on bw=48,000,000,000B/s  → 单次 **0.0896 ms** × 94 层 = **8.426 ms** |
| * MoE Compute | 11.096 | 37.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=16·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1180 ms** × 94 层 = **11.096 ms** |
| **总计** | **29.826** | **100%** | |

> 通信合计:8.43 ms(28.3%)  — 计算合计:21.40 ms(71.7%)  — 通信/计算 = 0.39×

## ISL=32000, `rtx4090_48gb` (EMPIRICAL), BS=1, TPOT=42.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.559 | 32.1% | `generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×9216×4096 (fp8)  → 单次 **0.0518 ms** × 94 层 = **4.872 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×8192 (fp8)  → 单次 **0.0466 ms** × 94 层 = **4.383 ms**<br>`generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=32176 n=64/n_kv=4 h=128  → 单次 **0.0458 ms** × 94 层 = **4.304 ms** |
| Logits + Other | 1.547 | 3.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×4096 (float16)  → 单次 **1.5439 ms** × 1 层 = **1.544 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0027): mem-op 8,192B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.572 | 1.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.011): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.011): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms** |
| * GEMM | 0.593 | 1.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×128×4096 (float16)  → 单次 **0.0063 ms** × 94 层 = **0.593 ms** |
| * MoE Communication | 8.297 | 19.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=4096, D+C=32,768+65,536B, intra on bw=28,000,000,000B/s  → 单次 **0.0883 ms** × 94 层 = **8.297 ms** |
| * MoE Compute | 17.613 | 41.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1874 ms** × 94 层 = **17.613 ms** |
| **总计** | **42.180** | **100%** | |

> 通信合计:8.30 ms(19.7%)  — 计算合计:33.88 ms(80.3%)  — 通信/计算 = 0.24×

## ISL=32000, `ppu_m890p` (EMPIRICAL), BS=32, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38.715 | 77.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=32 s=32176 n=64/n_kv=4 h=128  → 单次 **0.3869 ms** × 94 层 = **36.373 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32×9216×4096 (nvfp4)  → 单次 **0.0129 ms** × 94 层 = **1.212 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32×4096×8192 (nvfp4)  → 单次 **0.0120 ms** × 94 层 = **1.130 ms** |
| Logits + Other | 0.464 | 0.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32×151936×4096 (float16)  → 单次 **0.4613 ms** × 1 层 = **0.461 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.025): mem-op 262,144B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.636 | 1.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.091): mem-op 1,048,576B  → 单次 **0.0034 ms** × 94 层 = **0.318 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.091): mem-op 1,048,576B  → 单次 **0.0034 ms** × 94 层 = **0.318 ms** |
| * GEMM | 0.516 | 1.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 32×128×4096 (float16)  → 单次 **0.0055 ms** × 94 层 = **0.516 ms** |
| * MoE Communication | 8.390 | 16.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=32·topk=8, H=4096, D+C=1,048,576+2,097,152B, intra on bw=800,000,000,000B/s  → 单次 **0.0893 ms** × 94 层 = **8.390 ms** |
| * MoE Compute | 1.268 | 2.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2048·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0135 ms** × 94 层 = **1.268 ms** |
| **总计** | **49.989** | **100%** | |

> 通信合计:8.39 ms(16.8%)  — 计算合计:41.60 ms(83.2%)  — 通信/计算 = 0.20×

## ISL=32000, `mi308x` (EMPIRICAL), BS=40, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.758 | 63.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=40 s=32176 n=64/n_kv=4 h=128  → 单次 **0.3103 ms** × 94 层 = **29.167 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 40×9216×4096 (fp8)  → 单次 **0.0143 ms** × 94 层 = **1.344 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 40×4096×8192 (fp8)  → 单次 **0.0133 ms** × 94 层 = **1.247 ms** |
| Logits + Other | 0.310 | 0.6% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 40×151936×4096 (float16)  → 单次 **0.3066 ms** × 1 层 = **0.307 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.02): mem-op 327,680B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.622 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.075): mem-op 1,310,720B  → 单次 **0.0033 ms** × 94 层 = **0.311 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.075): mem-op 1,310,720B  → 单次 **0.0033 ms** × 94 层 = **0.311 ms** |
| * GEMM | 0.501 | 1.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 40×128×4096 (float16)  → 单次 **0.0053 ms** × 94 层 = **0.501 ms** |
| * MoE Communication | 9.877 | 19.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=40·topk=8, H=4096, D+C=1,310,720+2,621,440B, intra on bw=4.480e+11B/s  → 单次 **0.1051 ms** × 94 层 = **9.877 ms** |
| * MoE Compute | 6.786 | 13.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=320·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0722 ms** × 94 层 = **6.786 ms** |
| **总计** | **49.853** | **100%** | |

> 通信合计:9.88 ms(19.8%)  — 计算合计:39.98 ms(80.2%)  — 通信/计算 = 0.25×

## ISL=32000, `mi355x` (EMPIRICAL), BS=68, TPOT=49.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.393 | 69.3% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=68 s=32176 n=64/n_kv=4 h=128  → 单次 **0.3495 ms** × 94 层 = **32.849 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 68×9216×4096 (nvfp4)  → 单次 **0.0084 ms** × 94 层 = **0.789 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 68×4096×8192 (nvfp4)  → 单次 **0.0080 ms** × 94 层 = **0.754 ms** |
| Logits + Other | 0.201 | 0.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 68×151936×4096 (float16)  → 单次 **0.1978 ms** × 1 层 = **0.198 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.023): mem-op 557,056B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.629 | 1.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.083): mem-op 2,228,224B  → 单次 **0.0033 ms** × 94 层 = **0.315 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.083): mem-op 2,228,224B  → 单次 **0.0033 ms** × 94 层 = **0.315 ms** |
| * GEMM | 0.494 | 1.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 68×128×4096 (float16)  → 单次 **0.0053 ms** × 94 层 = **0.494 ms** |
| * MoE Communication | 10.860 | 21.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=68·topk=8, H=4096, D+C=2,228,224+4,456,448B, intra on bw=5.375e+11B/s  → 单次 **0.1155 ms** × 94 层 = **10.860 ms** |
| * MoE Compute | 3.022 | 6.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=544·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0322 ms** × 94 层 = **3.022 ms** |
| **总计** | **49.599** | **100%** | |

> 通信合计:10.86 ms(21.9%)  — 计算合计:38.74 ms(78.1%)  — 通信/计算 = 0.28×

## ISL=32000, `ppu_m890l` (EMPIRICAL), BS=29, TPOT=46.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.303 | 76.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=29 s=32176 n=64/n_kv=4 h=128  → 单次 **0.3507 ms** × 94 层 = **32.963 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 29×9216×4096 (nvfp4)  → 单次 **0.0129 ms** × 94 层 = **1.211 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 29×4096×8192 (nvfp4)  → 单次 **0.0120 ms** × 94 层 = **1.129 ms** |
| Logits + Other | 0.464 | 1.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 29×151936×4096 (float16)  → 单次 **0.4609 ms** × 1 层 = **0.461 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.023): mem-op 237,568B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.630 | 1.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.083): mem-op 950,272B  → 单次 **0.0033 ms** × 94 层 = **0.315 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.083): mem-op 950,272B  → 单次 **0.0033 ms** × 94 层 = **0.315 ms** |
| * GEMM | 0.515 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 29×128×4096 (float16)  → 单次 **0.0055 ms** × 94 层 = **0.515 ms** |
| * MoE Communication | 8.308 | 17.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=29·topk=8, H=4096, D+C=950,272+1,900,544B, intra on bw=800,000,000,000B/s  → 单次 **0.0884 ms** × 94 层 = **8.308 ms** |
| * MoE Compute | 1.262 | 2.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1856·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0134 ms** × 94 层 = **1.262 ms** |
| **总计** | **46.482** | **100%** | |

> 通信合计:8.31 ms(17.9%)  — 计算合计:38.17 ms(82.1%)  — 通信/计算 = 0.22×

## ISL=32000, `rtx4090` (EMPIRICAL), BS=1, TPOT=42.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.560 | 32.1% | `generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×9216×4096 (fp8)  → 单次 **0.0518 ms** × 94 层 = **4.872 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×8192 (fp8)  → 单次 **0.0466 ms** × 94 层 = **4.383 ms**<br>`generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=32193 n=64/n_kv=4 h=128  → 单次 **0.0458 ms** × 94 层 = **4.305 ms** |
| Logits + Other | 1.547 | 3.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×4096 (float16)  → 单次 **1.5439 ms** × 1 层 = **1.544 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0027): mem-op 8,192B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.572 | 1.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.011): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.011): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms** |
| * GEMM | 0.593 | 1.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×128×4096 (float16)  → 单次 **0.0063 ms** × 94 层 = **0.593 ms** |
| * MoE Communication | 8.297 | 19.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=4096, D+C=32,768+65,536B, intra on bw=28,000,000,000B/s  → 单次 **0.0883 ms** × 94 层 = **8.297 ms** |
| * MoE Compute | 17.613 | 41.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1874 ms** × 94 层 = **17.613 ms** |
| **总计** | **42.181** | **100%** | |

> 通信合计:8.30 ms(19.7%)  — 计算合计:33.88 ms(80.3%)  — 通信/计算 = 0.24×

## ISL=32000, `ppu_m530` (EMPIRICAL), BS=18, TPOT=43.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.901 | 72.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=18 s=32176 n=64/n_kv=4 h=128  → 单次 **0.3083 ms** × 94 层 = **28.985 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×9216×4096 (nvfp4)  → 单次 **0.0161 ms** × 94 层 = **1.516 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×4096×8192 (nvfp4)  → 单次 **0.0149 ms** × 94 层 = **1.400 ms** |
| Logits + Other | 0.654 | 1.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×151936×4096 (float16)  → 单次 **0.6512 ms** × 1 层 = **0.651 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.02): mem-op 147,456B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.622 | 1.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.074): mem-op 589,824B  → 单次 **0.0033 ms** × 94 层 = **0.311 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.074): mem-op 589,824B  → 单次 **0.0033 ms** × 94 层 = **0.311 ms** |
| * GEMM | 0.529 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×128×4096 (float16)  → 单次 **0.0056 ms** × 94 层 = **0.529 ms** |
| * MoE Communication | 8.498 | 19.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=18·topk=8, H=4096, D+C=589,824+1,179,648B, intra on bw=400,000,000,000B/s  → 单次 **0.0904 ms** × 94 层 = **8.498 ms** |
| * MoE Compute | 1.560 | 3.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1152·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0166 ms** × 94 层 = **1.560 ms** |
| **总计** | **43.764** | **100%** | |

> 通信合计:8.50 ms(19.4%)  — 计算合计:35.27 ms(80.6%)  — 通信/计算 = 0.24×

## ISL=32000, `rtx_pro_6000` (EMPIRICAL), BS=8, TPOT=49.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.259 | 47.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=8 s=32176 n=64/n_kv=4 h=128  → 单次 **0.2060 ms** × 94 层 = **19.359 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×9216×4096 (nvfp4)  → 单次 **0.0217 ms** × 94 层 = **2.037 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×4096×8192 (nvfp4)  → 单次 **0.0198 ms** × 94 层 = **1.863 ms** |
| Logits + Other | 0.979 | 2.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×151936×4096 (float16)  → 单次 **0.9762 ms** × 1 层 = **0.976 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.013): mem-op 65,536B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.603 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.051): mem-op 262,144B  → 单次 **0.0032 ms** × 94 层 = **0.301 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.051): mem-op 262,144B  → 单次 **0.0032 ms** × 94 层 = **0.301 ms** |
| * GEMM | 0.552 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×128×4096 (float16)  → 单次 **0.0059 ms** × 94 层 = **0.552 ms** |
| * MoE Communication | 11.144 | 22.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=8·topk=8, H=4096, D+C=262,144+524,288B, intra on bw=48,000,000,000B/s  → 单次 **0.1186 ms** × 94 层 = **11.144 ms** |
| * MoE Compute | 12.532 | 25.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=64·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1333 ms** × 94 层 = **12.532 ms** |
| **总计** | **49.069** | **100%** | |

> 通信合计:11.14 ms(22.7%)  — 计算合计:37.92 ms(77.3%)  — 通信/计算 = 0.29×

## ISL=64000, `h20` (EMPIRICAL), BS=15, TPOT=49.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.220 | 62.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=15 s=64176 n=64/n_kv=4 h=128  → 单次 **0.3003 ms** × 94 层 = **28.225 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×9216×4096 (fp8)  → 单次 **0.0166 ms** × 94 层 = **1.558 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×4096×8192 (fp8)  → 单次 **0.0153 ms** × 94 层 = **1.437 ms** |
| Logits + Other | 0.384 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×151936×4096 (float16)  → 单次 **0.3809 ms** × 1 层 = **0.381 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0099): mem-op 122,880B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.592 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.038): mem-op 491,520B  → 单次 **0.0031 ms** × 94 层 = **0.296 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.038): mem-op 491,520B  → 单次 **0.0031 ms** × 94 层 = **0.296 ms** |
| * GEMM | 0.504 | 1.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×128×4096 (float16)  → 单次 **0.0054 ms** × 94 层 = **0.504 ms** |
| * MoE Communication | 8.245 | 16.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=15·topk=8, H=4096, D+C=491,520+983,040B, intra on bw=450,000,000,000B/s  → 单次 **0.0877 ms** × 94 层 = **8.245 ms** |
| * MoE Compute | 8.699 | 17.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=120·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0925 ms** × 94 层 = **8.699 ms** |
| **总计** | **49.643** | **100%** | |

> 通信合计:8.24 ms(16.6%)  — 计算合计:41.40 ms(83.4%)  — 通信/计算 = 0.20×

## ISL=64000, `h20_96gb` (EMPIRICAL), BS=10, TPOT=40.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.808 | 54.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=10 s=64176 n=64/n_kv=4 h=128  → 单次 **0.2002 ms** × 94 层 = **18.817 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×9216×4096 (fp8)  → 单次 **0.0165 ms** × 94 层 = **1.556 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×4096×8192 (fp8)  → 单次 **0.0153 ms** × 94 层 = **1.435 ms** |
| Logits + Other | 0.383 | 1.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×151936×4096 (float16)  → 单次 **0.3804 ms** × 1 层 = **0.380 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0066): mem-op 81,920B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.583 | 1.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.026): mem-op 327,680B  → 单次 **0.0031 ms** × 94 层 = **0.291 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.026): mem-op 327,680B  → 单次 **0.0031 ms** × 94 层 = **0.291 ms** |
| * GEMM | 0.502 | 1.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×128×4096 (float16)  → 单次 **0.0053 ms** × 94 层 = **0.502 ms** |
| * MoE Communication | 8.003 | 20.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=10·topk=8, H=4096, D+C=327,680+655,360B, intra on bw=450,000,000,000B/s  → 单次 **0.0851 ms** × 94 层 = **8.003 ms** |
| * MoE Compute | 8.684 | 21.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=80·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0924 ms** × 94 层 = **8.684 ms** |
| **总计** | **39.963** | **100%** | |

> 通信合计:8.00 ms(20.0%)  — 计算合计:31.96 ms(80.0%)  — 通信/计算 = 0.25×

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=27, TPOT=40.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.572 | 68.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=27 s=64176 n=64/n_kv=4 h=128  → 单次 **0.2770 ms** × 94 层 = **26.038 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 27×9216×4096 (nvfp4)  → 单次 **0.0083 ms** × 94 层 = **0.785 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 27×4096×8192 (nvfp4)  → 单次 **0.0080 ms** × 94 层 = **0.750 ms** |
| Logits + Other | 0.199 | 0.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 27×151936×4096 (float16)  → 单次 **0.1958 ms** × 1 层 = **0.196 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0091): mem-op 221,184B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.590 | 1.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.035): mem-op 884,736B  → 单次 **0.0031 ms** × 94 层 = **0.295 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.035): mem-op 884,736B  → 单次 **0.0031 ms** × 94 层 = **0.295 ms** |
| * GEMM | 0.489 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 27×128×4096 (float16)  → 单次 **0.0052 ms** × 94 层 = **0.489 ms** |
| * MoE Communication | 8.172 | 20.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=27·topk=8, H=4096, D+C=884,736+1,769,472B, intra on bw=900,000,000,000B/s  → 单次 **0.0869 ms** × 94 层 = **8.172 ms** |
| * MoE Compute | 2.988 | 7.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=216·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0318 ms** × 94 层 = **2.988 ms** |
| **总计** | **40.010** | **100%** | |

> 通信合计:8.17 ms(20.4%)  — 计算合计:31.84 ms(79.6%)  — 通信/计算 = 0.26×

## ISL=64000, `gb300` (EMPIRICAL), BS=39, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 39.147 | 78.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=39 s=64176 n=64/n_kv=4 h=128  → 单次 **0.4001 ms** × 94 层 = **37.610 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 39×9216×4096 (nvfp4)  → 单次 **0.0084 ms** × 94 层 = **0.786 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 39×4096×8192 (nvfp4)  → 单次 **0.0080 ms** × 94 层 = **0.751 ms** |
| Logits + Other | 0.199 | 0.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 39×151936×4096 (float16)  → 单次 **0.1964 ms** × 1 层 = **0.196 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.013): mem-op 319,488B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.602 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.05): mem-op 1,277,952B  → 单次 **0.0032 ms** × 94 层 = **0.301 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.05): mem-op 1,277,952B  → 单次 **0.0032 ms** × 94 层 = **0.301 ms** |
| * GEMM | 0.490 | 1.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 39×128×4096 (float16)  → 单次 **0.0052 ms** × 94 层 = **0.490 ms** |
| * MoE Communication | 8.462 | 17.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=39·topk=8, H=4096, D+C=1,277,952+2,555,904B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0900 ms** × 94 层 = **8.462 ms** |
| * MoE Compute | 0.815 | 1.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2496·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0087 ms** × 94 层 = **0.815 ms** |
| **总计** | **49.716** | **100%** | |

> 通信合计:8.46 ms(17.0%)  — 计算合计:41.25 ms(83.0%)  — 通信/计算 = 0.21×

## ISL=64000, `h800_sxm` (EMPIRICAL), BS=7, TPOT=40.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.568 | 48.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=7 s=64176 n=64/n_kv=4 h=128  → 单次 **0.1715 ms** × 94 层 = **16.121 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×9216×4096 (fp8)  → 单次 **0.0191 ms** × 94 层 = **1.797 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×4096×8192 (fp8)  → 单次 **0.0176 ms** × 94 层 = **1.650 ms** |
| Logits + Other | 0.468 | 1.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×151936×4096 (float16)  → 单次 **0.4652 ms** × 1 层 = **0.465 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.580 | 1.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.022): mem-op 229,376B  → 单次 **0.0031 ms** × 94 层 = **0.290 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.022): mem-op 229,376B  → 单次 **0.0031 ms** × 94 层 = **0.290 ms** |
| * GEMM | 0.509 | 1.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×128×4096 (float16)  → 单次 **0.0054 ms** × 94 层 = **0.509 ms** |
| * MoE Communication | 8.281 | 20.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=7·topk=8, H=4096, D+C=229,376+458,752B, intra on bw=200,000,000,000B/s  → 单次 **0.0881 ms** × 94 层 = **8.281 ms** |
| * MoE Compute | 10.617 | 26.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=56·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1130 ms** × 94 层 = **10.617 ms** |
| **总计** | **40.023** | **100%** | |

> 通信合计:8.28 ms(20.7%)  — 计算合计:31.74 ms(79.3%)  — 通信/计算 = 0.26×

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=37, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.218 | 74.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=37 s=64176 n=64/n_kv=4 h=128  → 单次 **0.3796 ms** × 94 层 = **35.681 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 37×9216×4096 (nvfp4)  → 单次 **0.0084 ms** × 94 层 = **0.786 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 37×4096×8192 (nvfp4)  → 单次 **0.0080 ms** × 94 层 = **0.751 ms** |
| Logits + Other | 0.199 | 0.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 37×151936×4096 (float16)  → 单次 **0.1963 ms** × 1 层 = **0.196 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.012): mem-op 303,104B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.600 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.048): mem-op 1,212,416B  → 单次 **0.0032 ms** × 94 层 = **0.300 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.048): mem-op 1,212,416B  → 单次 **0.0032 ms** × 94 层 = **0.300 ms** |
| * GEMM | 0.490 | 1.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 37×128×4096 (float16)  → 单次 **0.0052 ms** × 94 层 = **0.490 ms** |
| * MoE Communication | 8.414 | 16.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=37·topk=8, H=4096, D+C=1,212,416+2,424,832B, intra on bw=900,000,000,000B/s  → 单次 **0.0895 ms** × 94 层 = **8.414 ms** |
| * MoE Compute | 2.996 | 6.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=296·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0319 ms** × 94 层 = **2.996 ms** |
| **总计** | **49.917** | **100%** | |

> 通信合计:8.41 ms(16.9%)  — 计算合计:41.50 ms(83.1%)  — 通信/计算 = 0.20×

## ISL=64000, `h100_sxm` (EMPIRICAL), BS=7, TPOT=39.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.568 | 49.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=7 s=64176 n=64/n_kv=4 h=128  → 单次 **0.1715 ms** × 94 层 = **16.121 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×9216×4096 (fp8)  → 单次 **0.0191 ms** × 94 层 = **1.797 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×4096×8192 (fp8)  → 单次 **0.0176 ms** × 94 层 = **1.650 ms** |
| Logits + Other | 0.468 | 1.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×151936×4096 (float16)  → 单次 **0.4652 ms** × 1 层 = **0.465 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.580 | 1.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.022): mem-op 229,376B  → 单次 **0.0031 ms** × 94 层 = **0.290 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.022): mem-op 229,376B  → 单次 **0.0031 ms** × 94 层 = **0.290 ms** |
| * GEMM | 0.509 | 1.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×128×4096 (float16)  → 单次 **0.0054 ms** × 94 层 = **0.509 ms** |
| * MoE Communication | 7.858 | 19.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=7·topk=8, H=4096, D+C=229,376+458,752B, intra on bw=450,000,000,000B/s  → 单次 **0.0836 ms** × 94 层 = **7.858 ms** |
| * MoE Compute | 10.617 | 26.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=56·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1130 ms** × 94 层 = **10.617 ms** |
| **总计** | **39.601** | **100%** | |

> 通信合计:7.86 ms(19.8%)  — 计算合计:31.74 ms(80.2%)  — 通信/计算 = 0.25×

## ISL=64000, `ascend_950pr` (EMPIRICAL), BS=3, TPOT=47.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18.354 | 38.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=3 s=64176 n=64/n_kv=4 h=128  → 单次 **0.1539 ms** × 94 层 = **14.465 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×9216×4096 (nvfp4)  → 单次 **0.0216 ms** × 94 层 = **2.031 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×4096×8192 (nvfp4)  → 单次 **0.0198 ms** × 94 层 = **1.858 ms** |
| Logits + Other | 0.976 | 2.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×151936×4096 (float16)  → 单次 **0.9731 ms** × 1 层 = **0.973 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0051): mem-op 24,576B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.578 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.02): mem-op 98,304B  → 单次 **0.0031 ms** × 94 层 = **0.289 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.02): mem-op 98,304B  → 单次 **0.0031 ms** × 94 层 = **0.289 ms** |
| * GEMM | 0.549 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×128×4096 (float16)  → 单次 **0.0058 ms** × 94 层 = **0.549 ms** |
| * MoE Communication | 8.048 | 17.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=3·topk=8, H=4096, D+C=98,304+196,608B, intra on bw=1.500e+11B/s  → 单次 **0.0856 ms** × 94 层 = **8.048 ms** |
| * MoE Compute | 18.725 | 39.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=12·topk=8, H=4096, I=1536, E=128/EP=4  → 单次 **0.1992 ms** × 94 层 = **18.725 ms** |
| **总计** | **47.230** | **100%** | |

> 通信合计:8.05 ms(17.0%)  — 计算合计:39.18 ms(83.0%)  — 通信/计算 = 0.21×

## ISL=64000, `h200_sxm` (EMPIRICAL), BS=17, TPOT=47.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.020 | 63.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=17 s=64176 n=64/n_kv=4 h=128  → 单次 **0.2907 ms** × 94 层 = **27.323 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 17×9216×4096 (fp8)  → 单次 **0.0149 ms** × 94 层 = **1.400 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 17×4096×8192 (fp8)  → 单次 **0.0138 ms** × 94 层 = **1.296 ms** |
| Logits + Other | 0.329 | 0.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 17×151936×4096 (float16)  → 单次 **0.3255 ms** × 1 层 = **0.326 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0096): mem-op 139,264B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.591 | 1.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.037): mem-op 557,056B  → 单次 **0.0031 ms** × 94 层 = **0.296 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.037): mem-op 557,056B  → 单次 **0.0031 ms** × 94 层 = **0.296 ms** |
| * GEMM | 0.499 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 17×128×4096 (float16)  → 单次 **0.0053 ms** × 94 层 = **0.499 ms** |
| * MoE Communication | 8.341 | 17.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=17·topk=8, H=4096, D+C=557,056+1,114,112B, intra on bw=450,000,000,000B/s  → 单次 **0.0887 ms** × 94 层 = **8.341 ms** |
| * MoE Compute | 7.435 | 15.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=136·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0791 ms** × 94 层 = **7.435 ms** |
| **总计** | **47.215** | **100%** | |

> 通信合计:8.34 ms(17.7%)  — 计算合计:38.87 ms(82.3%)  — 通信/计算 = 0.21×

## ISL=64000, `gb200` (EMPIRICAL), BS=30, TPOT=40.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.466 | 74.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=30 s=64176 n=64/n_kv=4 h=128  → 单次 **0.3078 ms** × 94 层 = **28.931 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 30×9216×4096 (nvfp4)  → 单次 **0.0084 ms** × 94 层 = **0.785 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 30×4096×8192 (nvfp4)  → 单次 **0.0080 ms** × 94 层 = **0.750 ms** |
| Logits + Other | 0.199 | 0.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 30×151936×4096 (float16)  → 单次 **0.1959 ms** × 1 层 = **0.196 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.01): mem-op 245,760B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.593 | 1.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.039): mem-op 983,040B  → 单次 **0.0032 ms** × 94 层 = **0.296 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.039): mem-op 983,040B  → 单次 **0.0032 ms** × 94 层 = **0.296 ms** |
| * GEMM | 0.489 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 30×128×4096 (float16)  → 单次 **0.0052 ms** × 94 层 = **0.489 ms** |
| * MoE Communication | 8.245 | 20.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=30·topk=8, H=4096, D+C=983,040+1,966,080B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0877 ms** × 94 层 = **8.245 ms** |
| * MoE Compute | 0.807 | 2.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1920·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0086 ms** × 94 层 = **0.807 ms** |
| **总计** | **40.799** | **100%** | |

> 通信合计:8.24 ms(20.2%)  — 计算合计:32.55 ms(79.8%)  — 通信/计算 = 0.25×

## ISL=64000, `rtx_pro_5000` (EMPIRICAL), BS=3, TPOT=47.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.671 | 45.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=3 s=64176 n=64/n_kv=4 h=128  → 单次 **0.1832 ms** × 94 层 = **17.221 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×9216×4096 (nvfp4)  → 单次 **0.0248 ms** × 94 层 = **2.328 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×4096×8192 (nvfp4)  → 单次 **0.0226 ms** × 94 层 = **2.122 ms** |
| Logits + Other | 1.162 | 2.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×151936×4096 (float16)  → 单次 **1.1585 ms** × 1 层 = **1.158 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.006): mem-op 24,576B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.581 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.024): mem-op 98,304B  → 单次 **0.0031 ms** × 94 层 = **0.291 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.024): mem-op 98,304B  → 单次 **0.0031 ms** × 94 层 = **0.291 ms** |
| * GEMM | 0.564 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×128×4096 (float16)  → 单次 **0.0060 ms** × 94 层 = **0.564 ms** |
| * MoE Communication | 8.879 | 18.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=3·topk=8, H=4096, D+C=98,304+196,608B, intra on bw=48,000,000,000B/s  → 单次 **0.0945 ms** × 94 层 = **8.879 ms** |
| * MoE Compute | 14.866 | 31.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=24·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1581 ms** × 94 层 = **14.866 ms** |
| **总计** | **47.722** | **100%** | |

> 通信合计:8.88 ms(18.6%)  — 计算合计:38.84 ms(81.4%)  — 通信/计算 = 0.23×

## ISL=64000, `l20` (EMPIRICAL), BS=1, TPOT=51.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.101 | 37.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=64193 n=64/n_kv=4 h=128  → 单次 **0.0950 ms** × 94 层 = **8.930 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×9216×4096 (fp8)  → 单次 **0.0546 ms** × 94 层 = **5.135 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×8192 (fp8)  → 单次 **0.0536 ms** × 94 层 = **5.035 ms** |
| Logits + Other | 1.804 | 3.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×4096 (float16)  → 单次 **1.8012 ms** × 1 层 = **1.801 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0031): mem-op 8,192B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.573 | 1.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.012): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.012): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms** |
| * GEMM | 0.614 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×128×4096 (float16)  → 单次 **0.0065 ms** × 94 层 = **0.614 ms** |
| * MoE Communication | 8.390 | 16.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=4096, D+C=32,768+65,536B, intra on bw=25,000,000,000B/s  → 单次 **0.0893 ms** × 94 层 = **8.390 ms** |
| * MoE Compute | 20.549 | 40.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.2186 ms** × 94 层 = **20.549 ms** |
| **总计** | **51.030** | **100%** | |

> 通信合计:8.39 ms(16.4%)  — 计算合计:42.64 ms(83.6%)  — 通信/计算 = 0.20×

## ISL=64000, `rtx5090` (EMPIRICAL), BS=1, TPOT=23.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.315 | 34.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=64176 n=64/n_kv=4 h=128  → 单次 **0.0506 ms** × 94 层 = **4.756 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×9216×4096 (nvfp4)  → 单次 **0.0198 ms** × 94 层 = **1.857 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×8192 (nvfp4)  → 单次 **0.0181 ms** × 94 层 = **1.703 ms** |
| Logits + Other | 0.868 | 3.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×4096 (float16)  → 单次 **0.8646 ms** × 1 层 = **0.865 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0015): mem-op 8,192B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.568 | 2.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.006): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.284 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.006): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.284 ms** |
| * GEMM | 0.539 | 2.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×128×4096 (float16)  → 单次 **0.0057 ms** × 94 层 = **0.539 ms** |
| * MoE Communication | 7.973 | 33.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=4096, D+C=32,768+65,536B, intra on bw=48,000,000,000B/s  → 单次 **0.0848 ms** × 94 层 = **7.973 ms** |
| * MoE Compute | 5.548 | 23.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0590 ms** × 94 层 = **5.548 ms** |
| **总计** | **23.811** | **100%** | |

> 通信合计:7.97 ms(33.5%)  — 计算合计:15.84 ms(66.5%)  — 通信/计算 = 0.50×

## ISL=64000, `rtx4090_48gb` (EMPIRICAL), BS=1, TPOT=45.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.908 | 37.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=64176 n=64/n_kv=4 h=128  → 单次 **0.0814 ms** × 94 层 = **7.654 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×9216×4096 (fp8)  → 单次 **0.0518 ms** × 94 层 = **4.872 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×8192 (fp8)  → 单次 **0.0466 ms** × 94 层 = **4.383 ms** |
| Logits + Other | 1.547 | 3.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×4096 (float16)  → 单次 **1.5439 ms** × 1 层 = **1.544 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0027): mem-op 8,192B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.572 | 1.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.011): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.011): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms** |
| * GEMM | 0.593 | 1.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×128×4096 (float16)  → 单次 **0.0063 ms** × 94 层 = **0.593 ms** |
| * MoE Communication | 8.297 | 18.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=4096, D+C=32,768+65,536B, intra on bw=28,000,000,000B/s  → 单次 **0.0883 ms** × 94 层 = **8.297 ms** |
| * MoE Compute | 17.613 | 38.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1874 ms** × 94 层 = **17.613 ms** |
| **总计** | **45.530** | **100%** | |

> 通信合计:8.30 ms(18.2%)  — 计算合计:37.23 ms(81.8%)  — 通信/计算 = 0.22×

## ISL=64000, `mi308x` (EMPIRICAL), BS=21, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 33.101 | 66.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=21 s=64176 n=64/n_kv=4 h=128  → 单次 **0.3252 ms** × 94 层 = **30.568 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×9216×4096 (fp8)  → 单次 **0.0140 ms** × 94 层 = **1.313 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×4096×8192 (fp8)  → 单次 **0.0130 ms** × 94 层 = **1.220 ms** |
| Logits + Other | 0.298 | 0.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×151936×4096 (float16)  → 单次 **0.2951 ms** × 1 层 = **0.295 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.011): mem-op 172,032B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.595 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.041): mem-op 688,128B  → 单次 **0.0032 ms** × 94 层 = **0.297 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.041): mem-op 688,128B  → 单次 **0.0032 ms** × 94 层 = **0.297 ms** |
| * GEMM | 0.497 | 1.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×128×4096 (float16)  → 单次 **0.0053 ms** × 94 层 = **0.497 ms** |
| * MoE Communication | 8.758 | 17.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=21·topk=8, H=4096, D+C=688,128+1,376,256B, intra on bw=4.480e+11B/s  → 单次 **0.0932 ms** × 94 层 = **8.758 ms** |
| * MoE Compute | 6.743 | 13.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=168·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0717 ms** × 94 层 = **6.743 ms** |
| **总计** | **49.991** | **100%** | |

> 通信合计:8.76 ms(17.5%)  — 计算合计:41.23 ms(82.5%)  — 通信/计算 = 0.21×

## ISL=64000, `rtx4090` (EMPIRICAL), BS=1, TPOT=45.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.909 | 37.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=64193 n=64/n_kv=4 h=128  → 单次 **0.0814 ms** × 94 层 = **7.655 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×9216×4096 (fp8)  → 单次 **0.0518 ms** × 94 层 = **4.872 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×4096×8192 (fp8)  → 单次 **0.0466 ms** × 94 层 = **4.383 ms** |
| Logits + Other | 1.547 | 3.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×151936×4096 (float16)  → 单次 **1.5439 ms** × 1 层 = **1.544 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0027): mem-op 8,192B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.572 | 1.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.011): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.011): mem-op 32,768B  → 单次 **0.0030 ms** × 94 层 = **0.286 ms** |
| * GEMM | 0.593 | 1.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×128×4096 (float16)  → 单次 **0.0063 ms** × 94 层 = **0.593 ms** |
| * MoE Communication | 8.297 | 18.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=4096, D+C=32,768+65,536B, intra on bw=28,000,000,000B/s  → 单次 **0.0883 ms** × 94 层 = **8.297 ms** |
| * MoE Compute | 17.613 | 38.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1874 ms** × 94 层 = **17.613 ms** |
| **总计** | **45.531** | **100%** | |

> 通信合计:8.30 ms(18.2%)  — 计算合计:37.23 ms(81.8%)  — 通信/计算 = 0.22×

## ISL=64000, `ppu_m530` (EMPIRICAL), BS=9, TPOT=43.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.841 | 73.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=9 s=64176 n=64/n_kv=4 h=128  → 单次 **0.3078 ms** × 94 层 = **28.931 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×9216×4096 (nvfp4)  → 单次 **0.0161 ms** × 94 层 = **1.513 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×4096×8192 (nvfp4)  → 单次 **0.0149 ms** × 94 层 = **1.397 ms** |
| Logits + Other | 0.653 | 1.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×151936×4096 (float16)  → 单次 **0.6497 ms** × 1 层 = **0.650 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.01): mem-op 73,728B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.593 | 1.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.039): mem-op 294,912B  → 单次 **0.0032 ms** × 94 层 = **0.296 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.039): mem-op 294,912B  → 单次 **0.0032 ms** × 94 层 = **0.296 ms** |
| * GEMM | 0.525 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×128×4096 (float16)  → 单次 **0.0056 ms** × 94 层 = **0.525 ms** |
| * MoE Communication | 8.009 | 18.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=9·topk=8, H=4096, D+C=294,912+589,824B, intra on bw=400,000,000,000B/s  → 单次 **0.0852 ms** × 94 层 = **8.009 ms** |
| * MoE Compute | 1.535 | 3.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=576·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0163 ms** × 94 层 = **1.535 ms** |
| **总计** | **43.156** | **100%** | |

> 通信合计:8.01 ms(18.6%)  — 计算合计:35.15 ms(81.4%)  — 通信/计算 = 0.23×

## ISL=64000, `mi355x` (EMPIRICAL), BS=36, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 36.254 | 72.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=36 s=64176 n=64/n_kv=4 h=128  → 单次 **0.3693 ms** × 94 层 = **34.717 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×9216×4096 (nvfp4)  → 单次 **0.0084 ms** × 94 层 = **0.786 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×4096×8192 (nvfp4)  → 单次 **0.0080 ms** × 94 层 = **0.751 ms** |
| Logits + Other | 0.199 | 0.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×151936×4096 (float16)  → 单次 **0.1962 ms** × 1 层 = **0.196 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.012): mem-op 294,912B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.599 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.046): mem-op 1,179,648B  → 单次 **0.0032 ms** × 94 层 = **0.299 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.046): mem-op 1,179,648B  → 单次 **0.0032 ms** × 94 层 = **0.299 ms** |
| * GEMM | 0.490 | 1.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×128×4096 (float16)  → 单次 **0.0052 ms** × 94 层 = **0.490 ms** |
| * MoE Communication | 9.288 | 18.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=36·topk=8, H=4096, D+C=1,179,648+2,359,296B, intra on bw=5.375e+11B/s  → 单次 **0.0988 ms** × 94 层 = **9.288 ms** |
| * MoE Compute | 2.995 | 6.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=288·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.0319 ms** × 94 层 = **2.995 ms** |
| **总计** | **49.825** | **100%** | |

> 通信合计:9.29 ms(18.6%)  — 计算合计:40.54 ms(81.4%)  — 通信/计算 = 0.23×

## ISL=64000, `ppu_m890p` (EMPIRICAL), BS=16, TPOT=49.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38.639 | 78.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=16 s=64176 n=64/n_kv=4 h=128  → 单次 **0.3862 ms** × 94 层 = **36.305 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×9216×4096 (nvfp4)  → 单次 **0.0129 ms** × 94 层 = **1.208 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×4096×8192 (nvfp4)  → 单次 **0.0120 ms** × 94 层 = **1.126 ms** |
| Logits + Other | 0.462 | 0.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×151936×4096 (float16)  → 单次 **0.4594 ms** × 1 层 = **0.459 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.013): mem-op 131,072B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.600 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.048): mem-op 524,288B  → 单次 **0.0032 ms** × 94 层 = **0.300 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.048): mem-op 524,288B  → 单次 **0.0032 ms** × 94 层 = **0.300 ms** |
| * GEMM | 0.511 | 1.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×128×4096 (float16)  → 单次 **0.0054 ms** × 94 层 = **0.511 ms** |
| * MoE Communication | 7.955 | 16.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=16·topk=8, H=4096, D+C=524,288+1,048,576B, intra on bw=800,000,000,000B/s  → 单次 **0.0846 ms** × 94 层 = **7.955 ms** |
| * MoE Compute | 1.236 | 2.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1024·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0131 ms** × 94 层 = **1.236 ms** |
| **总计** | **49.403** | **100%** | |

> 通信合计:7.95 ms(16.1%)  — 计算合计:41.45 ms(83.9%)  — 通信/计算 = 0.19×

## ISL=64000, `ppu_m890l` (EMPIRICAL), BS=14, TPOT=44.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.100 | 76.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=14 s=64176 n=64/n_kv=4 h=128  → 单次 **0.3379 ms** × 94 层 = **31.767 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×9216×4096 (nvfp4)  → 单次 **0.0128 ms** × 94 层 = **1.207 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×4096×8192 (nvfp4)  → 单次 **0.0120 ms** × 94 层 = **1.126 ms** |
| Logits + Other | 0.462 | 1.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×151936×4096 (float16)  → 单次 **0.4592 ms** × 1 层 = **0.459 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.011): mem-op 114,688B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.596 | 1.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.043): mem-op 458,752B  → 单次 **0.0032 ms** × 94 层 = **0.298 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.043): mem-op 458,752B  → 单次 **0.0032 ms** × 94 层 = **0.298 ms** |
| * GEMM | 0.510 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×128×4096 (float16)  → 单次 **0.0054 ms** × 94 层 = **0.510 ms** |
| * MoE Communication | 7.900 | 17.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=14·topk=8, H=4096, D+C=458,752+917,504B, intra on bw=800,000,000,000B/s  → 单次 **0.0840 ms** × 94 层 = **7.900 ms** |
| * MoE Compute | 1.232 | 2.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=896·topk=8, H=4096, I=1536, E=128/EP=64  → 单次 **0.0131 ms** × 94 层 = **1.232 ms** |
| **总计** | **44.801** | **100%** | |

> 通信合计:7.90 ms(17.6%)  — 计算合计:36.90 ms(82.4%)  — 通信/计算 = 0.21×

## ISL=64000, `rtx_pro_6000` (EMPIRICAL), BS=4, TPOT=47.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.219 | 49.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=4 s=64176 n=64/n_kv=4 h=128  → 单次 **0.2056 ms** × 94 层 = **19.323 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×9216×4096 (nvfp4)  → 单次 **0.0216 ms** × 94 层 = **2.034 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×4096×8192 (nvfp4)  → 单次 **0.0198 ms** × 94 层 = **1.861 ms** |
| Logits + Other | 0.978 | 2.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×151936×4096 (float16)  → 单次 **0.9752 ms** × 1 层 = **0.975 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0068): mem-op 32,768B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.583 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.026): mem-op 131,072B  → 单次 **0.0031 ms** × 94 层 = **0.292 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.026): mem-op 131,072B  → 单次 **0.0031 ms** × 94 层 = **0.292 ms** |
| * GEMM | 0.550 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×128×4096 (float16)  → 单次 **0.0058 ms** × 94 层 = **0.550 ms** |
| * MoE Communication | 9.332 | 19.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=4·topk=8, H=4096, D+C=131,072+262,144B, intra on bw=48,000,000,000B/s  → 单次 **0.0993 ms** × 94 层 = **9.332 ms** |
| * MoE Compute | 12.515 | 26.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=32·topk=8, H=4096, I=1536, E=128/EP=8  → 单次 **0.1331 ms** × 94 层 = **12.515 ms** |
| **总计** | **47.177** | **100%** | |

> 通信合计:9.33 ms(19.8%)  — 计算合计:37.84 ms(80.2%)  — 通信/计算 = 0.25×

## 通信 vs 计算汇总


**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 7.84 | 15.7% | 41.99 | 84.3% | 0.19× |
| 32000 | 4.61 | 11.5% | 35.44 | 88.5% | 0.13× |
| 64000 | 4.17 | 10.8% | 34.56 | 89.2% | 0.12× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 9.74 | 28.4% | 24.53 | 71.6% | 0.40× |
| 32000 | 4.52 | 15.9% | 23.88 | 84.1% | 0.19× |
| 64000 | 4.14 | 14.8% | 23.81 | 85.2% | 0.17× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 8.42 | 17.0% | 41.09 | 83.0% | 0.20× |
| 32000 | 4.54 | 9.7% | 42.32 | 90.3% | 0.11× |
| 64000 | 4.15 | 12.8% | 28.20 | 87.2% | 0.15× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 16.67 | 33.5% | 33.10 | 66.5% | 0.50× |
| 32000 | 6.48 | 13.0% | 43.42 | 87.0% | 0.15× |
| 64000 | 5.12 | 10.6% | 43.30 | 89.4% | 0.12× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 10.10 | 20.2% | 39.89 | 79.8% | 0.25× |
| 32000 | 5.32 | 12.1% | 38.53 | 87.9% | 0.14× |
| 64000 | 4.53 | 10.8% | 37.25 | 89.2% | 0.12× |

**`ppu_m890p` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 7.67 | 15.3% | 42.32 | 84.7% | 0.18× |
| 32000 | 4.39 | 9.0% | 44.24 | 91.0% | 0.10× |
| 64000 | 4.07 | 8.5% | 43.94 | 91.5% | 0.09× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 17.76 | 35.6% | 32.18 | 64.4% | 0.55× |
| 32000 | 5.99 | 13.6% | 37.96 | 86.4% | 0.16× |
| 64000 | 4.87 | 11.5% | 37.43 | 88.5% | 0.13× |

**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 9.57 | 19.3% | 40.09 | 80.7% | 0.24× |
| 32000 | 4.73 | 9.6% | 44.51 | 90.4% | 0.11× |
| 64000 | 4.20 | 9.0% | 42.49 | 91.0% | 0.10× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 8.52 | 34.0% | 16.50 | 66.0% | 0.52× |
| 32000 | 4.21 | 21.7% | 15.16 | 78.3% | 0.28× |
| 64000 | 3.99 | 27.1% | 10.71 | 72.9% | 0.37× |

**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 7.46 | 16.4% | 38.02 | 83.6% | 0.20× |
| 32000 | 4.24 | 15.0% | 24.06 | 85.0% | 0.18× |
| 64000 | 4.00 | 14.3% | 23.99 | 85.7% | 0.17× |

**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 12.01 | 24.0% | 37.99 | 76.0% | 0.32× |
| 32000 | 4.86 | 11.3% | 37.96 | 88.7% | 0.13× |
| 64000 | 4.30 | 10.3% | 37.43 | 89.7% | 0.11× |

**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 19.16 | 38.4% | 30.68 | 61.6% | 0.62× |
| 32000 | 7.16 | 14.5% | 42.37 | 85.5% | 0.17× |
| 64000 | 5.57 | 11.2% | 44.19 | 88.8% | 0.13× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.50 | 11.1% | 44.09 | 88.9% | 0.12× |
| 32000 | 4.19 | 12.5% | 29.34 | 87.5% | 0.14× |
| 64000 | 4.19 | 11.3% | 32.91 | 88.7% | 0.13× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4.15 | 15.6% | 22.48 | 84.4% | 0.18× |
| 32000 | 4.15 | 14.2% | 25.15 | 85.8% | 0.16× |
| 64000 | 4.15 | 12.8% | 28.21 | 87.2% | 0.15× |

**`ppu_m890l` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 6.82 | 16.9% | 33.60 | 83.1% | 0.20× |
| 32000 | 4.15 | 12.7% | 28.58 | 87.3% | 0.15× |
| 64000 | 3.95 | 12.5% | 27.56 | 87.5% | 0.14× |

**`ppu_m530` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 7.56 | 20.0% | 30.24 | 80.0% | 0.25× |
| 32000 | 4.25 | 13.9% | 26.26 | 86.1% | 0.16× |
| 64000 | 4.00 | 13.3% | 26.16 | 86.7% | 0.15× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 6.42 | 20.7% | 24.53 | 79.3% | 0.26× |
| 32000 | 4.10 | 14.6% | 23.88 | 85.4% | 0.17× |
| 64000 | 3.93 | 14.2% | 23.81 | 85.8% | 0.17× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 9.34 | 26.8% | 25.47 | 73.2% | 0.37× |
| 32000 | 4.48 | 15.6% | 24.18 | 84.4% | 0.19× |
| 64000 | 4.12 | 14.6% | 24.09 | 85.4% | 0.17× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 10.33 | 24.7% | 31.53 | 75.3% | 0.33× |
| 32000 | 4.61 | 13.2% | 30.27 | 86.8% | 0.15× |
| 64000 | 4.17 | 12.4% | 29.52 | 87.6% | 0.14× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 12.24 | 24.5% | 37.72 | 75.5% | 0.32× |
| 32000 | 4.87 | 11.7% | 36.60 | 88.3% | 0.13× |
| 64000 | 4.32 | 10.6% | 36.46 | 89.4% | 0.12× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 8.76 | 26.7% | 24.01 | 73.3% | 0.36× |
| 32000 | 4.41 | 15.8% | 23.60 | 84.2% | 0.19× |
| 64000 | 4.09 | 14.8% | 23.51 | 85.2% | 0.17× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 12.93 | 26.0% | 36.76 | 74.0% | 0.35× |
| 32000 | 8.92 | 18.0% | 40.59 | 82.0% | 0.22× |
| 64000 | 8.24 | 16.6% | 41.40 | 83.4% | 0.20× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 12.93 | 26.0% | 36.76 | 74.0% | 0.35× |
| 32000 | 8.49 | 20.9% | 32.05 | 79.1% | 0.26× |
| 64000 | 8.00 | 20.0% | 31.96 | 80.0% | 0.25× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 12.83 | 28.2% | 32.64 | 71.8% | 0.39× |
| 32000 | 8.20 | 20.5% | 31.82 | 79.5% | 0.26× |
| 64000 | 7.86 | 19.8% | 31.74 | 80.2% | 0.25× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 11.57 | 23.2% | 38.30 | 76.8% | 0.30× |
| 32000 | 8.22 | 16.8% | 40.63 | 83.2% | 0.20× |
| 64000 | 8.05 | 17.0% | 39.18 | 83.0% | 0.21× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 17.91 | 35.8% | 32.09 | 64.2% | 0.56× |
| 32000 | 8.97 | 21.5% | 32.67 | 78.5% | 0.27× |
| 64000 | 8.24 | 20.2% | 32.55 | 79.8% | 0.25× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 17.03 | 43.0% | 22.60 | 57.0% | 0.75× |
| 32000 | 8.43 | 28.3% | 21.40 | 71.7% | 0.39× |
| 64000 | 7.97 | 33.5% | 15.84 | 66.5% | 0.50× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 17.55 | 35.1% | 32.44 | 64.9% | 0.54× |
| 32000 | 9.26 | 18.5% | 40.68 | 81.5% | 0.23× |
| 64000 | 8.41 | 16.9% | 41.50 | 83.1% | 0.20× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 17.52 | 35.1% | 32.47 | 64.9% | 0.54× |
| 32000 | 8.82 | 21.6% | 31.95 | 78.4% | 0.28× |
| 64000 | 8.17 | 20.4% | 31.84 | 79.6% | 0.26× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 8.39 | 19.4% | 34.75 | 80.6% | 0.24× |
| 32000 | 8.39 | 17.8% | 38.65 | 82.2% | 0.22× |
| 64000 | 8.39 | 16.4% | 42.64 | 83.6% | 0.20× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 8.30 | 21.4% | 30.54 | 78.6% | 0.27× |
| 32000 | 8.30 | 19.7% | 33.88 | 80.3% | 0.24× |
| 64000 | 8.30 | 18.2% | 37.23 | 81.8% | 0.22× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 18.50 | 37.2% | 31.24 | 62.8% | 0.59× |
| 32000 | 9.04 | 22.1% | 31.82 | 77.9% | 0.28× |
| 64000 | 8.28 | 20.7% | 31.74 | 79.3% | 0.26× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 18.84 | 37.7% | 31.13 | 62.3% | 0.61× |
| 32000 | 10.24 | 20.8% | 38.91 | 79.2% | 0.26× |
| 64000 | 8.88 | 18.6% | 38.84 | 81.4% | 0.23× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 18.05 | 36.1% | 31.93 | 63.9% | 0.57× |
| 32000 | 9.36 | 18.8% | 40.44 | 81.2% | 0.23× |
| 64000 | 8.46 | 17.0% | 41.25 | 83.0% | 0.21× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 21.11 | 42.9% | 28.12 | 57.1% | 0.75× |
| 32000 | 11.14 | 22.7% | 37.92 | 77.3% | 0.29× |
| 64000 | 9.33 | 19.8% | 37.84 | 80.2% | 0.25× |

**`ppu_m890p` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 12.66 | 25.4% | 37.18 | 74.6% | 0.34× |
| 32000 | 8.39 | 16.8% | 41.60 | 83.2% | 0.20× |
| 64000 | 7.95 | 16.1% | 41.45 | 83.9% | 0.19× |

**`ppu_m530` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 14.21 | 28.5% | 35.67 | 71.5% | 0.40× |
| 32000 | 8.50 | 19.4% | 35.27 | 80.6% | 0.24× |
| 64000 | 8.01 | 18.6% | 35.15 | 81.4% | 0.23× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 23.43 | 46.9% | 26.53 | 53.1% | 0.88× |
| 32000 | 10.86 | 21.9% | 38.74 | 78.1% | 0.28× |
| 64000 | 9.29 | 18.6% | 40.54 | 81.4% | 0.23× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 17.09 | 34.2% | 32.91 | 65.8% | 0.52× |
| 32000 | 9.21 | 18.8% | 39.82 | 81.2% | 0.23× |
| 64000 | 8.34 | 17.7% | 38.87 | 82.3% | 0.21× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 15.71 | 31.5% | 34.21 | 68.5% | 0.46× |
| 32000 | 9.88 | 19.8% | 39.98 | 80.2% | 0.25× |
| 64000 | 8.76 | 17.5% | 41.23 | 82.5% | 0.21× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 8.30 | 21.4% | 30.54 | 78.6% | 0.27× |
| 32000 | 8.30 | 19.7% | 33.88 | 80.3% | 0.24× |
| 64000 | 8.30 | 18.2% | 37.23 | 81.8% | 0.22× |

**`ppu_m890l` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 12.60 | 25.2% | 37.36 | 74.8% | 0.34× |
| 32000 | 8.31 | 17.9% | 38.17 | 82.1% | 0.22× |
| 64000 | 7.90 | 17.6% | 36.90 | 82.4% | 0.21× |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h800_sxm | rtx4090_48gb | rtx_pro_5000 | mi308x | ppu_m890p | mi355x | ascend_950pr | rtx5090 | h20_96gb | b300_sxm | rtx_pro_6000 | l20 | rtx4090 | ppu_m890l | ppu_m530 | h100_sxm | gb200 | h200_sxm | gb300 | b200_sxm | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 80 GiB | 48 GiB | 72 GiB | 192 GiB | 144 GiB | 288 GiB | 128 GiB | 32 GiB | 96 GiB | 288 GiB | 96 GiB | 48 GiB | 24 GiB | 96 GiB | 64 GiB | 80 GiB | 185 GiB | 141 GiB | 278 GiB | 180 GiB | h800_sxm=0.57×, rtx4090_48gb=0.34×, rtx_pro_5000=0.51×, mi308x=1.36×, ppu_m890p=1.02×, mi355x=2.04×, ascend_950pr=0.91×, rtx5090=0.23×, h20_96gb=0.68×, b300_sxm=2.04×, rtx_pro_6000=0.68×, l20=0.34×, rtx4090=0.17×, ppu_m890l=0.68×, ppu_m530=0.45×, h100_sxm=0.57×, gb200=1.31×, h200_sxm=1.00×, gb300=1.97×, b200_sxm=1.28× |
| HBM 带宽 | 4.1 TB/s | 3.4 TB/s | 1.0 TB/s | 1.3 TB/s | 5.3 TB/s | 3.4 TB/s | 8.0 TB/s | 1.6 TB/s | 1.8 TB/s | 4.1 TB/s | 8.0 TB/s | 1.6 TB/s | 0.9 TB/s | 1.0 TB/s | 3.4 TB/s | 2.4 TB/s | 3.4 TB/s | 8.0 TB/s | 4.8 TB/s | 8.0 TB/s | 8.0 TB/s | h800_sxm=0.82×, rtx4090_48gb=0.25×, rtx_pro_5000=0.33×, mi308x=1.29×, ppu_m890p=0.83×, mi355x=1.95×, ascend_950pr=0.39×, rtx5090=0.44×, h20_96gb=1.00×, b300_sxm=1.95×, rtx_pro_6000=0.39×, l20=0.21×, rtx4090=0.25×, ppu_m890l=0.83×, ppu_m530=0.59×, h100_sxm=0.82×, gb200=1.95×, h200_sxm=1.17×, gb300=1.95×, b200_sxm=1.95× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 989 TFLOPS | 330 TFLOPS | 274 TFLOPS | 203 TFLOPS | 415 TFLOPS | 2517 TFLOPS | 425 TFLOPS | 419 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 468 TFLOPS | 239 TFLOPS | 330 TFLOPS | 383 TFLOPS | 246 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | h800_sxm=6.68×, rtx4090_48gb=2.23×, rtx_pro_5000=1.85×, mi308x=1.37×, ppu_m890p=2.80×, mi355x=17.00×, ascend_950pr=2.87×, rtx5090=2.83×, h20_96gb=1.00×, b300_sxm=15.20×, rtx_pro_6000=3.16×, l20=1.61×, rtx4090=2.23×, ppu_m890l=2.59×, ppu_m530=1.66×, h100_sxm=6.68×, gb200=16.89×, h200_sxm=6.68×, gb300=16.89×, b200_sxm=15.20× |
| FP8 TFLOPS | 296 TFLOPS | 1979 TFLOPS | 661 TFLOPS | 549 TFLOPS | 406 TFLOPS | 830 TFLOPS | 5033 TFLOPS | 800 TFLOPS | 838 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 1000 TFLOPS | 478 TFLOPS | 661 TFLOPS | 766 TFLOPS | 491 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | h800_sxm=6.69×, rtx4090_48gb=2.23×, rtx_pro_5000=1.85×, mi308x=1.37×, ppu_m890p=2.80×, mi355x=17.00×, ascend_950pr=2.70×, rtx5090=2.83×, h20_96gb=1.00×, b300_sxm=15.20×, rtx_pro_6000=3.38×, l20=1.61×, rtx4090=2.23×, ppu_m890l=2.59×, ppu_m530=1.66×, h100_sxm=6.68×, gb200=16.89×, h200_sxm=6.68×, gb300=16.89×, b200_sxm=15.20× |
| FP4 TFLOPS | — | — | — | 1098 TFLOPS | — | 1660 TFLOPS | 10066 TFLOPS | 1600 TFLOPS | 1678 TFLOPS | — | 13125 TFLOPS | 2000 TFLOPS | — | — | 1532 TFLOPS | 982 TFLOPS | — | 10000 TFLOPS | — | 15000 TFLOPS | 9000 TFLOPS | h800_sxm=—, rtx4090_48gb=—, rtx_pro_5000=—, mi308x=—, ppu_m890p=—, mi355x=—, ascend_950pr=—, rtx5090=—, h20_96gb=—, b300_sxm=—, rtx_pro_6000=—, l20=—, rtx4090=—, ppu_m890l=—, ppu_m530=—, h100_sxm=—, gb200=—, h200_sxm=—, gb300=—, b200_sxm=— |
| TDP | 400 W | 700 W | 450 W | 250 W | 650 W | 1000 W | 750 W | 600 W | 575 W | 500 W | 1400 W | 600 W | 275 W | 450 W | 850 W | 450 W | 700 W | 1200 W | 700 W | 1400 W | 1000 W | h800_sxm=1.75×, rtx4090_48gb=1.12×, rtx_pro_5000=0.62×, mi308x=1.62×, ppu_m890p=2.50×, mi355x=1.88×, ascend_950pr=1.50×, rtx5090=1.44×, h20_96gb=1.25×, b300_sxm=3.50×, rtx_pro_6000=1.50×, l20=0.69×, rtx4090=1.12×, ppu_m890l=2.12×, ppu_m530=1.12×, h100_sxm=1.75×, gb200=3.00×, h200_sxm=1.75×, gb300=3.50×, b200_sxm=2.50× |
| SM 架构版本 | 90 | 90 | 89 | 100 | 0 | 0 | 0 | 0 | 100 | 90 | 103 | 100 | 89 | 89 | 0 | 0 | 90 | 100 | 90 | 103 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 8 | 4 | 8 | 4 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 200 GB/s | 28 GB/s | 48 GB/s | 448 GB/s | 800 GB/s | 538 GB/s | 150 GB/s | 48 GB/s | 450 GB/s | 900 GB/s | 48 GB/s | 25 GB/s | 28 GB/s | 800 GB/s | 400 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | h800_sxm=0.44×, rtx4090_48gb=0.06×, rtx_pro_5000=0.11×, mi308x=1.00×, ppu_m890p=1.78×, mi355x=1.19×, ascend_950pr=0.33×, rtx5090=0.11×, h20_96gb=1.00×, b300_sxm=2.00×, rtx_pro_6000=0.11×, l20=0.06×, rtx4090=0.06×, ppu_m890l=1.78×, ppu_m530=0.89×, h100_sxm=1.00×, gb200=2.00×, h200_sxm=1.00×, gb300=2.00×, b200_sxm=2.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 400 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 900 GB/s | 100 GB/s | h800_sxm=1.00×, rtx4090_48gb=1.00×, rtx_pro_5000=1.00×, mi308x=1.00×, ppu_m890p=16.00×, mi355x=1.00×, ascend_950pr=1.00×, rtx5090=1.00×, h20_96gb=1.00×, b300_sxm=2.00×, rtx_pro_6000=1.00×, l20=1.00×, rtx4090=1.00×, ppu_m890l=16.00×, ppu_m530=8.00×, h100_sxm=1.00×, gb200=18.00×, h200_sxm=1.00×, gb300=18.00×, b200_sxm=2.00× |
| 互联拓扑 | nvswitch | nvswitch | pcie | pcie | fullmesh | icn_switch | fullmesh | fullmesh | pcie | nvswitch | nvswitch | pcie | pcie | pcie | icn_switch | icn_switch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | h800_sxm=1.00×, rtx4090_48gb=0.50×, rtx_pro_5000=1.00×, mi308x=1.00×, ppu_m890p=2.00×, mi355x=1.00×, ascend_950pr=1.00×, rtx5090=1.00×, h20_96gb=1.00×, b300_sxm=2.00×, rtx_pro_6000=1.00×, l20=0.50×, rtx4090=0.50×, ppu_m890l=2.00×, ppu_m530=2.00×, h100_sxm=1.00×, gb200=1.00×, h200_sxm=1.00×, gb300=1.00×, b200_sxm=2.00× |

## 端到端对比

| 指标 | h20 | h800_sxm | rtx4090_48gb | rtx_pro_5000 | mi308x | ppu_m890p | mi355x | ascend_950pr | rtx5090 | h20_96gb | b300_sxm | rtx_pro_6000 | l20 | rtx4090 | ppu_m890l | ppu_m530 | h100_sxm | gb200 | h200_sxm | gb300 | b200_sxm | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **169** | **110** | **12** | **57** | **215** | **288** | **570** | **66** | **21** | **153** | **683** | **68** | **4** | **1** | **225** | **140** | **110** | **462** | **272** | **702** | **414** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 1352 | 880 | 96 | 456 | 1720 | 18432 | 4560 | 264 | 168 | 1224 | 5464 | 544 | 32 | 8 | 14400 | 8960 | 880 | 29568 | 2176 | 44928 | 3312 | — |
| 单 decode step 延时(= TPOT) | 49.835 ms | 34.267 ms | 49.513 ms | 49.766 ms | 49.983 ms | 49.991 ms | 49.940 ms | 49.658 ms | 25.017 ms | 45.473 ms | 50.000 ms | 49.842 ms | 49.592 ms | 26.623 ms | 40.414 ms | 37.807 ms | 30.946 ms | 34.813 ms | 41.859 ms | 49.960 ms | 32.773 ms | h800_sxm=0.69×, rtx4090_48gb=0.99×, rtx_pro_5000=1.00×, mi308x=1.00×, ppu_m890p=1.00×, mi355x=1.00×, ascend_950pr=1.00×, rtx5090=0.50×, h20_96gb=0.91×, b300_sxm=1.00×, rtx_pro_6000=1.00×, l20=1.00×, rtx4090=0.53×, ppu_m890l=0.81×, ppu_m530=0.76×, h100_sxm=0.62×, gb200=0.70×, h200_sxm=0.84×, gb300=1.00×, b200_sxm=0.66×  (越低越好) |
| tokens/s/gpu | 3391.209 | 3210.040 | 242.362 | 1145.367 | 4301.451 | 5760.990 | 11413.775 | 1329.088 | 839.416 | 3364.661 | 13659.918 | 1364.323 | 80.658 | 37.561 | 5567.337 | 3703.028 | 3554.612 | 13270.992 | 6498.053 | 14051.312 | 12632.238 | h800_sxm=0.95×, rtx4090_48gb=0.07×, rtx_pro_5000=0.34×, mi308x=1.27×, ppu_m890p=1.70×, mi355x=3.37×, ascend_950pr=0.39×, rtx5090=0.25×, h20_96gb=0.99×, b300_sxm=4.03×, rtx_pro_6000=0.40×, l20=0.02×, rtx4090=0.01×, ppu_m890l=1.64×, ppu_m530=1.09×, h100_sxm=1.05×, gb200=3.91×, h200_sxm=1.92×, gb300=4.14×, b200_sxm=3.72×  (越高越好) |
| Σ sol_math(SDK 口径) | 40.426 ms | 12.911 ms | 9.455 ms | 20.426 ms | 40.316 ms | 20.225 ms | 21.856 ms | 12.540 ms | 9.422 ms | 36.955 ms | 16.504 ms | 21.633 ms | 5.977 ms | 4.235 ms | 17.443 ms | 17.877 ms | 9.591 ms | 12.683 ms | 18.179 ms | 16.340 ms | 12.089 ms | h800_sxm=0.32×, rtx4090_48gb=0.23×, rtx_pro_5000=0.51×, mi308x=1.00×, ppu_m890p=0.50×, mi355x=0.54×, ascend_950pr=0.31×, rtx5090=0.23×, h20_96gb=0.91×, b300_sxm=0.41×, rtx_pro_6000=0.54×, l20=0.15×, rtx4090=0.10×, ppu_m890l=0.43×, ppu_m530=0.44×, h100_sxm=0.24×, gb200=0.31×, h200_sxm=0.45×, gb300=0.40×, b200_sxm=0.30×  (越低越好) |
| Σ sol_mem(SDK 口径) | 26.026 ms | 24.530 ms | 41.094 ms | 33.098 ms | 23.743 ms | 36.869 ms | 31.888 ms | 40.091 ms | 16.502 ms | 24.404 ms | 37.687 ms | 30.682 ms | 44.093 ms | 22.476 ms | 29.261 ms | 26.912 ms | 24.530 ms | 24.599 ms | 31.154 ms | 36.916 ms | 23.882 ms | h800_sxm=0.94×, rtx4090_48gb=1.58×, rtx_pro_5000=1.27×, mi308x=0.91×, ppu_m890p=1.42×, mi355x=1.23×, ascend_950pr=1.54×, rtx5090=0.63×, h20_96gb=0.94×, b300_sxm=1.45×, rtx_pro_6000=1.18×, l20=1.69×, rtx4090=0.86×, ppu_m890l=1.12×, ppu_m530=1.03×, h100_sxm=0.94×, gb200=0.95×, h200_sxm=1.20×, gb300=1.42×, b200_sxm=0.92×  (越低越好) |
| MFU | 81.12 % | 37.68 % | 19.10 % | 41.04 % | 80.66 % | 40.45 % | 43.76 % | 25.25 % | 37.66 % | 81.27 % | 33.00 % | 43.40 % | 12.05 % | 15.91 % | 43.16 % | 47.28 % | 30.99 % | 36.43 % | 43.43 % | 32.70 % | 36.88 % | h800_sxm=0.46×, rtx4090_48gb=0.24×, rtx_pro_5000=0.51×, mi308x=0.99×, ppu_m890p=0.50×, mi355x=0.54×, ascend_950pr=0.31×, rtx5090=0.46×, h20_96gb=1.00×, b300_sxm=0.41×, rtx_pro_6000=0.54×, l20=0.15×, rtx4090=0.20×, ppu_m890l=0.53×, ppu_m530=0.58×, h100_sxm=0.38×, gb200=0.45×, h200_sxm=0.54×, gb300=0.40×, b200_sxm=0.45×  (越高越好) |
| MBU | 52.22 % | 71.58 % | 83.00 % | 66.50 % | 47.50 % | 73.74 % | 63.85 % | 80.73 % | 65.96 % | 53.66 % | 75.37 % | 61.56 % | 88.91 % | 84.42 % | 72.40 % | 71.18 % | 79.26 % | 70.66 % | 74.42 % | 73.89 % | 72.87 % | h800_sxm=1.37×, rtx4090_48gb=1.59×, rtx_pro_5000=1.27×, mi308x=0.91×, ppu_m890p=1.41×, mi355x=1.22×, ascend_950pr=1.55×, rtx5090=1.26×, h20_96gb=1.03×, b300_sxm=1.44×, rtx_pro_6000=1.18×, l20=1.70×, rtx4090=1.62×, ppu_m890l=1.39×, ppu_m530=1.36×, h100_sxm=1.52×, gb200=1.35×, h200_sxm=1.43×, gb300=1.41×, b200_sxm=1.40×  (越高越好) |
| 显存合计 / 容量 | 101.9 / 141 GiB (✅) | 79.6 / 80 GiB (✅) | 42.7 / 48 GiB (✅) | 45.4 / 72 GiB (✅) | 119.2 / 192 GiB (✅) | 119.4 / 144 GiB (✅) | 238.7 / 288 GiB (✅) | 63.7 / 128 GiB (✅) | 31.8 / 32 GiB (✅) | 95.8 / 96 GiB (✅) | 281.3 / 288 GiB (✅) | 49.5 / 96 GiB (✅) | 39.7 / 48 GiB (✅) | 38.6 / 24 GiB (❌ OOM) | 95.6 / 96 GiB (✅) | 63.6 / 64 GiB (✅) | 79.6 / 80 GiB (✅) | 185.0 / 185 GiB (✅) | 140.7 / 141 GiB (✅) | 275.5 / 278 GiB (✅) | 179.9 / 180 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h800_sxm | rtx4090_48gb | rtx_pro_5000 | mi308x | ppu_m890p | mi355x | ascend_950pr | rtx5090 | h20_96gb | b300_sxm | rtx_pro_6000 | l20 | rtx4090 | ppu_m890l | ppu_m530 | h100_sxm | gb200 | h200_sxm | gb300 | b200_sxm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | max_bs=169  TPOT=49.84ms  tok/s/gpu=3391.2 | max_bs=110  TPOT=34.27ms  tok/s/gpu=3210.0 | — | max_bs=12  TPOT=49.51ms  tok/s/gpu=242.4 | — | max_bs=57  TPOT=49.77ms  tok/s/gpu=1145.4 | max_bs=215  TPOT=49.98ms  tok/s/gpu=4301.5 | max_bs=288  TPOT=49.99ms  tok/s/gpu=5761.0 | max_bs=570  TPOT=49.94ms  tok/s/gpu=11413.8 | max_bs=66  TPOT=49.66ms  tok/s/gpu=1329.1 | max_bs=21  TPOT=25.02ms  tok/s/gpu=839.4 | max_bs=153  TPOT=45.47ms  tok/s/gpu=3364.7 | max_bs=683  TPOT=50.00ms  tok/s/gpu=13659.9 | max_bs=68  TPOT=49.84ms  tok/s/gpu=1364.3 | max_bs=4  TPOT=49.59ms  tok/s/gpu=80.7 | — | max_bs=225  TPOT=40.41ms  tok/s/gpu=5567.3 | max_bs=140  TPOT=37.81ms  tok/s/gpu=3703.0 | — | max_bs=110  TPOT=30.95ms  tok/s/gpu=3554.6 | max_bs=462  TPOT=34.81ms  tok/s/gpu=13271.0 | max_bs=272  TPOT=41.86ms  tok/s/gpu=6498.1 | max_bs=702  TPOT=49.96ms  tok/s/gpu=14051.3 | max_bs=414  TPOT=32.77ms  tok/s/gpu=12632.2 |

## 大类耗时对比

| 算子大类 | h20 | h800_sxm | rtx4090_48gb | rtx_pro_5000 | mi308x | ppu_m890p | mi355x | ascend_950pr | rtx5090 | h20_96gb | b300_sxm | rtx_pro_6000 | l20 | rtx4090 | ppu_m890l | ppu_m530 | h100_sxm | gb200 | h200_sxm | gb300 | b200_sxm | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 16.345 ms | 13.020 ms | 4.721 ms | 16.817 ms | 16.086 ms | 33.588 ms | 28.253 ms | 16.357 ms | 4.626 ms | 14.797 ms | 33.853 ms | 16.884 ms | 1.836 ms | 0.394 ms | 26.241 ms | 23.131 ms | 13.020 ms | 22.899 ms | 22.470 ms | 34.795 ms | 20.520 ms | -3.324 ms | 0.80× |
| MoE 计算 | 16.207 ms | 8.790 ms | 28.276 ms | 12.110 ms | 15.033 ms | 4.925 ms | 2.382 ms | 20.183 ms | 8.934 ms | 14.673 ms | 2.458 ms | 10.229 ms | 32.900 ms | 14.090 ms | 4.169 ms | 4.047 ms | 8.790 ms | 1.311 ms | 6.459 ms | 1.329 ms | 2.276 ms | -7.418 ms | 0.54× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.843 ms | 9.739 ms | 8.419 ms | 16.670 ms | 10.095 ms | 7.674 ms | 17.759 ms | 9.568 ms | 8.516 ms | 7.456 ms | 12.010 ms | 19.161 ms | 5.499 ms | 4.148 ms | 6.818 ms | 7.565 ms | 6.417 ms | 9.341 ms | 10.331 ms | 12.240 ms | 8.761 ms | +1.896 ms | 1.24× |
| GEMM | 9.187 ms | 2.517 ms | 8.024 ms | 3.909 ms | 8.521 ms | 3.286 ms | 1.110 ms | 3.297 ms | 2.869 ms | 8.318 ms | 1.156 ms | 3.307 ms | 9.328 ms | 7.985 ms | 2.781 ms | 2.707 ms | 2.517 ms | 0.908 ms | 2.251 ms | 1.059 ms | 0.899 ms | -6.670 ms | 0.27× |
| Elementwise / Norm | 0.254 ms | 0.203 ms | 0.073 ms | 0.262 ms | 0.250 ms | 0.523 ms | 0.440 ms | 0.254 ms | 0.072 ms | 0.230 ms | 0.527 ms | 0.263 ms | 0.029 ms | 0.006 ms | 0.408 ms | 0.360 ms | 0.203 ms | 0.356 ms | 0.350 ms | 0.541 ms | 0.319 ms | -0.052 ms | 0.80× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h800_sxm` 单卡吞吐(tokens/s/gpu)= **3210.0**,`h20` = **3391.2**,后者高 **1.06×**。问:为什么 `h800_sxm` 吞吐更低?

### 第一步:`h800_sxm` 的 max batch 受什么限制?

- **TPOT SLO 限制**:在 bs=110 时 TPOT 已 = **34.27 ms**,逼近 SLO,再加 batch 会超标。  此时显存只占 79.6 / 80 GiB,HBM 还有富余 → **瓶颈不在显存,而在延时**。

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h800_sxm` 的 TPOT?

| 算子大类 | `h800_sxm` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 13.020  (38.0%) | 16.345  (32.8%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 9.739  (28.4%) | 7.843  (15.7%) |
| MoE 计算 | 8.790  (25.6%) | 16.207  (32.5%) |
| GEMM | 2.517  (7.3%) | 9.187  (18.4%) |

### 第三步:根因 —— 哪个硬件轴让 `h800_sxm` 受限?

- **Attention**(`h800_sxm` 耗 **13.02 ms**,占 38%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h800_sxm` 此轴 = 4.100e+12,`h20` = 3.350e+12(差 **0.82×**)。  若 `h800_sxm` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 15.94 ms(省 -2.91 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h800_sxm` 耗 **9.74 ms**,占 28%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h800_sxm` 此轴 = 2.960e+14,`h20` = 1.979e+15(差 **6.69×**)。  若 `h800_sxm` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 1.46 ms(省 8.28 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 计算**(`h800_sxm` 耗 **8.79 ms**,占 26%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h800_sxm` 此轴 = 4.100e+12,`h20` = 3.350e+12(差 **0.82×**)。  若 `h800_sxm` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 10.76 ms(省 -1.97 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**169**
- **全局 batch**(DP=1 × per-DP):**169**

### 在 max_bs=169 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.835 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.07 |
| **tokens/s/gpu(单卡吞吐)** | **3391.2** |
| tokens/s(整集群 / 单 decode worker) | 27129.7 |
| seq/s(请求速率) | 136.330 |
| seq/s/gpu | 17.0410 |

### 在 max_bs=169 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 63.63 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **101.86** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=169 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=169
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
| 单 decode step 延时(= TPOT) | **49.835 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.836 ms |
| TPOT(decode 平均每 token) | 49.835 ms |
| tokens/s/gpu | 3391.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 40.426 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.026 ms |
| MFU(Σ sol_math / 每步实测) | 81.12% |
| MBU(Σ sol_mem / 每步实测)  | 52.22% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 63.63 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.86** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 16.345 | 32.8% | 8 |
| MoE 计算 | 16.207 | 32.5% | 8 |
| GEMM | 9.187 | 18.4% | 32 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.843 | 15.7% | 8 |
| Elementwise / Norm | 0.254 | 0.5% | 24 |
| **合计** | **49.836** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**110**
- **全局 batch**(DP=1 × per-DP):**110**

### 在 max_bs=110 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 34.267 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 29.18 |
| **tokens/s/gpu(单卡吞吐)** | **3210.0** |
| tokens/s(整集群 / 单 decode worker) | 25680.3 |
| seq/s(请求速率) | 129.047 |
| seq/s/gpu | 16.1310 |

### 在 max_bs=110 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 41.42 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.65** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=110 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=110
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
| 单 decode step 延时(= TPOT) | **34.267 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 34.269 ms |
| TPOT(decode 平均每 token) | 34.267 ms |
| tokens/s/gpu | 3210.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12.911 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.530 ms |
| MFU(Σ sol_math / 每步实测) | 37.68% |
| MBU(Σ sol_mem / 每步实测)  | 71.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 41.42 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.65** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13.020 | 38.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 9.739 | 28.4% | 8 |
| MoE 计算 | 8.790 | 25.6% | 8 |
| GEMM | 2.517 | 7.3% | 32 |
| Elementwise / Norm | 0.203 | 0.6% | 24 |
| **合计** | **34.269** | 100.0% | 80 |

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

# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**12**
- **全局 batch**(DP=1 × per-DP):**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.513 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.20 |
| **tokens/s/gpu(单卡吞吐)** | **242.4** |
| tokens/s(整集群 / 单 decode worker) | 1938.9 |
| seq/s(请求速率) | 9.743 |
| seq/s/gpu | 1.2180 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 4.52 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **42.75** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=12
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
| 单 decode step 延时(= TPOT) | **49.513 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.513 ms |
| TPOT(decode 平均每 token) | 49.513 ms |
| tokens/s/gpu | 242.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9.455 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 41.094 ms |
| MFU(Σ sol_math / 每步实测) | 19.10% |
| MBU(Σ sol_mem / 每步实测)  | 83.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 4.52 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **42.75** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 28.276 | 57.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.419 | 17.0% | 8 |
| GEMM | 8.024 | 16.2% | 32 |
| Attention | 4.721 | 9.5% | 8 |
| Elementwise / Norm | 0.073 | 0.1% | 24 |
| **合计** | **49.513** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**57**
- **全局 batch**(DP=1 × per-DP):**57**

### 在 max_bs=57 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.766 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.09 |
| **tokens/s/gpu(单卡吞吐)** | **1145.4** |
| tokens/s(整集群 / 单 decode worker) | 9162.9 |
| seq/s(请求速率) | 46.045 |
| seq/s/gpu | 5.7560 |

### 在 max_bs=57 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 21.46 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **45.40** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=57 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=57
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
| 单 decode step 延时(= TPOT) | **49.766 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.768 ms |
| TPOT(decode 平均每 token) | 49.766 ms |
| tokens/s/gpu | 1145.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 20.426 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.098 ms |
| MFU(Σ sol_math / 每步实测) | 41.04% |
| MBU(Σ sol_mem / 每步实测)  | 66.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 21.46 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **45.40** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 16.817 | 33.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 16.670 | 33.5% | 8 |
| MoE 计算 | 12.110 | 24.3% | 8 |
| GEMM | 3.909 | 7.9% | 32 |
| Elementwise / Norm | 0.262 | 0.5% | 24 |
| **合计** | **49.768** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**215**
- **全局 batch**(DP=1 × per-DP):**215**

### 在 max_bs=215 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.983 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.01 |
| **tokens/s/gpu(单卡吞吐)** | **4301.5** |
| tokens/s(整集群 / 单 decode worker) | 34411.6 |
| seq/s(请求速率) | 172.923 |
| seq/s/gpu | 21.6150 |

### 在 max_bs=215 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 80.95 |
| 激活 activations | 0.11 |
| NCCL / 其他       | 4.20 |
| **合计**          | **119.19** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=215 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=215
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
| 单 decode step 延时(= TPOT) | **49.983 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.985 ms |
| TPOT(decode 平均每 token) | 49.983 ms |
| tokens/s/gpu | 4301.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 40.316 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.743 ms |
| MFU(Σ sol_math / 每步实测) | 80.66% |
| MBU(Σ sol_mem / 每步实测)  | 47.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 80.95 |
| 激活 activations  | 0.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **119.19** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 16.086 | 32.2% | 8 |
| MoE 计算 | 15.033 | 30.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 10.095 | 20.2% | 8 |
| GEMM | 8.521 | 17.0% | 32 |
| Elementwise / Norm | 0.250 | 0.5% | 24 |
| **合计** | **49.985** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**288**
- **全局 batch**(DP=1 × per-DP):**288**

### 在 max_bs=288 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.991 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **5761.0** |
| tokens/s(整集群 / 单 decode worker) | 368703.4 |
| seq/s(请求速率) | 1852.781 |
| seq/s/gpu | 28.9500 |

### 在 max_bs=288 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 108.44 |
| 激活 activations | 0.14 |
| NCCL / 其他       | 4.20 |
| **合计**          | **119.40** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=288 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=288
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
| 单 decode step 延时(= TPOT) | **49.991 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.995 ms |
| TPOT(decode 平均每 token) | 49.991 ms |
| tokens/s/gpu | 5761.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 20.225 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.869 ms |
| MFU(Σ sol_math / 每步实测) | 40.45% |
| MBU(Σ sol_mem / 每步实测)  | 73.74% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 108.44 |
| 激活 activations  | 0.14 |
| NCCL / 其他        | 4.20 |
| **合计**           | **119.40** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 33.588 | 67.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.674 | 15.3% | 8 |
| MoE 计算 | 4.925 | 9.9% | 8 |
| GEMM | 3.286 | 6.6% | 32 |
| Elementwise / Norm | 0.523 | 1.0% | 24 |
| **合计** | **49.995** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**570**
- **全局 batch**(DP=1 × per-DP):**570**

### 在 max_bs=570 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.940 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.02 |
| **tokens/s/gpu(单卡吞吐)** | **11413.8** |
| tokens/s(整集群 / 单 decode worker) | 91310.2 |
| seq/s(请求速率) | 458.845 |
| seq/s/gpu | 57.3560 |

### 在 max_bs=570 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 214.61 |
| 激活 activations | 0.28 |
| NCCL / 其他       | 4.20 |
| **合计**          | **238.72** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=570 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=570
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
| 单 decode step 延时(= TPOT) | **49.940 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.943 ms |
| TPOT(decode 平均每 token) | 49.940 ms |
| tokens/s/gpu | 11413.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 21.856 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.888 ms |
| MFU(Σ sol_math / 每步实测) | 43.76% |
| MBU(Σ sol_mem / 每步实测)  | 63.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 214.61 |
| 激活 activations  | 0.28 |
| NCCL / 其他        | 4.20 |
| **合计**           | **238.72** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 28.253 | 56.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 17.759 | 35.6% | 8 |
| MoE 计算 | 2.382 | 4.8% | 8 |
| GEMM | 1.110 | 2.2% | 32 |
| Elementwise / Norm | 0.440 | 0.9% | 24 |
| **合计** | **49.943** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**66**
- **全局 batch**(DP=1 × per-DP):**66**

### 在 max_bs=66 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.658 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.14 |
| **tokens/s/gpu(单卡吞吐)** | **1329.1** |
| tokens/s(整集群 / 单 decode worker) | 5316.4 |
| seq/s(请求速率) | 26.715 |
| seq/s/gpu | 6.6790 |

### 在 max_bs=66 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.50 |
| KV cache         | 24.85 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **63.66** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=66 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=200, BS=66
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
| 单 decode step 延时(= TPOT) | **49.658 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.660 ms |
| TPOT(decode 平均每 token) | 49.658 ms |
| tokens/s/gpu | 1329.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12.540 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 40.091 ms |
| MFU(Σ sol_math / 每步实测) | 25.25% |
| MBU(Σ sol_mem / 每步实测)  | 80.73% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.50 |
| KV cache          | 24.85 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.66** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 20.183 | 40.6% | 8 |
| Attention | 16.357 | 32.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 9.568 | 19.3% | 8 |
| GEMM | 3.297 | 6.6% | 32 |
| Elementwise / Norm | 0.254 | 0.5% | 24 |
| **合计** | **49.660** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**21**
- **全局 batch**(DP=1 × per-DP):**21**

### 在 max_bs=21 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 25.017 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 39.97 |
| **tokens/s/gpu(单卡吞吐)** | **839.4** |
| tokens/s(整集群 / 单 decode worker) | 6715.3 |
| seq/s(请求速率) | 33.745 |
| seq/s/gpu | 4.2180 |

### 在 max_bs=21 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 7.91 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **31.84** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=21 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=21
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
| 单 decode step 延时(= TPOT) | **25.017 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 25.018 ms |
| TPOT(decode 平均每 token) | 25.017 ms |
| tokens/s/gpu | 839.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9.422 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16.502 ms |
| MFU(Σ sol_math / 每步实测) | 37.66% |
| MBU(Σ sol_mem / 每步实测)  | 65.96% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 7.91 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **31.84** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.934 | 35.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.516 | 34.0% | 8 |
| Attention | 4.626 | 18.5% | 8 |
| GEMM | 2.869 | 11.5% | 32 |
| Elementwise / Norm | 0.072 | 0.3% | 24 |
| **合计** | **25.018** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**153**
- **全局 batch**(DP=1 × per-DP):**153**

### 在 max_bs=153 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 45.473 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.99 |
| **tokens/s/gpu(单卡吞吐)** | **3364.7** |
| tokens/s(整集群 / 单 decode worker) | 26917.3 |
| seq/s(请求速率) | 135.263 |
| seq/s/gpu | 16.9080 |

### 在 max_bs=153 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 57.61 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.84** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=153 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=153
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
| 单 decode step 延时(= TPOT) | **45.473 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 45.474 ms |
| TPOT(decode 平均每 token) | 45.473 ms |
| tokens/s/gpu | 3364.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 36.955 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.404 ms |
| MFU(Σ sol_math / 每步实测) | 81.27% |
| MBU(Σ sol_mem / 每步实测)  | 53.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 57.61 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.84** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 14.797 | 32.5% | 8 |
| MoE 计算 | 14.673 | 32.3% | 8 |
| GEMM | 8.318 | 18.3% | 32 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.456 | 16.4% | 8 |
| Elementwise / Norm | 0.230 | 0.5% | 24 |
| **合计** | **45.474** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**683**
- **全局 batch**(DP=1 × per-DP):**683**

### 在 max_bs=683 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 50.000 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **13659.9** |
| tokens/s(整集群 / 单 decode worker) | 109279.3 |
| seq/s(请求速率) | 549.142 |
| seq/s/gpu | 68.6430 |

### 在 max_bs=683 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 257.16 |
| 激活 activations | 0.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **281.33** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=683 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=683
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
| 单 decode step 延时(= TPOT) | **50.000 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 50.004 ms |
| TPOT(decode 平均每 token) | 50.000 ms |
| tokens/s/gpu | 13659.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 16.504 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.687 ms |
| MFU(Σ sol_math / 每步实测) | 33.00% |
| MBU(Σ sol_mem / 每步实测)  | 75.37% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 257.16 |
| 激活 activations  | 0.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **281.33** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 33.853 | 67.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12.010 | 24.0% | 8 |
| MoE 计算 | 2.458 | 4.9% | 8 |
| GEMM | 1.156 | 2.3% | 32 |
| Elementwise / Norm | 0.527 | 1.1% | 24 |
| **合计** | **50.004** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**68**
- **全局 batch**(DP=1 × per-DP):**68**

### 在 max_bs=68 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.842 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.06 |
| **tokens/s/gpu(单卡吞吐)** | **1364.3** |
| tokens/s(整集群 / 单 decode worker) | 10914.6 |
| seq/s(请求速率) | 54.847 |
| seq/s/gpu | 6.8560 |

### 在 max_bs=68 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 25.60 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **49.54** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=68 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=68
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
| 单 decode step 延时(= TPOT) | **49.842 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.843 ms |
| TPOT(decode 平均每 token) | 49.842 ms |
| tokens/s/gpu | 1364.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 21.633 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.682 ms |
| MFU(Σ sol_math / 每步实测) | 43.40% |
| MBU(Σ sol_mem / 每步实测)  | 61.56% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 25.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **49.54** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 19.161 | 38.4% | 8 |
| Attention | 16.884 | 33.9% | 8 |
| MoE 计算 | 10.229 | 20.5% | 8 |
| GEMM | 3.307 | 6.6% | 32 |
| Elementwise / Norm | 0.263 | 0.5% | 24 |
| **合计** | **49.843** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**4**
- **全局 batch**(DP=1 × per-DP):**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.592 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.16 |
| **tokens/s/gpu(单卡吞吐)** | **80.7** |
| tokens/s(整集群 / 单 decode worker) | 645.3 |
| seq/s(请求速率) | 3.243 |
| seq/s/gpu | 0.4050 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 1.51 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **39.74** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=4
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
| 单 decode step 延时(= TPOT) | **49.592 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.592 ms |
| TPOT(decode 平均每 token) | 49.592 ms |
| tokens/s/gpu | 80.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.977 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 44.093 ms |
| MFU(Σ sol_math / 每步实测) | 12.05% |
| MBU(Σ sol_mem / 每步实测)  | 88.91% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 1.51 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **39.74** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 32.900 | 66.3% | 8 |
| GEMM | 9.328 | 18.8% | 32 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.499 | 11.1% | 8 |
| Attention | 1.836 | 3.7% | 8 |
| Elementwise / Norm | 0.029 | 0.1% | 24 |
| **合计** | **49.592** | 100.0% | 80 |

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
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **26.623 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.624 ms |
| TPOT(decode 平均每 token) | 26.623 ms |
| tokens/s/gpu | 37.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.235 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.476 ms |
| MFU(Σ sol_math / 每步实测) | 15.91% |
| MBU(Σ sol_mem / 每步实测)  | 84.42% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 0.38 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **38.61** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 14.090 | 52.9% | 7 |
| GEMM | 7.985 | 30.0% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.148 | 15.6% | 7 |
| Attention | 0.394 | 1.5% | 7 |
| Elementwise / Norm | 0.006 | 0.0% | 21 |
| **合计** | **26.624** | 100.0% | 70 |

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

- **每个 DP rank 最大 batch**:**225**
- **全局 batch**(DP=1 × per-DP):**225**

### 在 max_bs=225 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.414 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.74 |
| **tokens/s/gpu(单卡吞吐)** | **5567.3** |
| tokens/s(整集群 / 单 decode worker) | 356309.6 |
| seq/s(请求速率) | 1790.500 |
| seq/s/gpu | 27.9770 |

### 在 max_bs=225 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 84.71 |
| 激活 activations | 0.11 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.65** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=225 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=225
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
| 单 decode step 延时(= TPOT) | **40.414 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.417 ms |
| TPOT(decode 平均每 token) | 40.414 ms |
| tokens/s/gpu | 5567.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17.443 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.261 ms |
| MFU(Σ sol_math / 每步实测) | 43.16% |
| MBU(Σ sol_mem / 每步实测)  | 72.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 84.71 |
| 激活 activations  | 0.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.65** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26.241 | 64.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.818 | 16.9% | 8 |
| MoE 计算 | 4.169 | 10.3% | 8 |
| GEMM | 2.781 | 6.9% | 32 |
| Elementwise / Norm | 0.408 | 1.0% | 24 |
| **合计** | **40.417** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**140**
- **全局 batch**(DP=1 × per-DP):**140**

### 在 max_bs=140 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 37.807 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.45 |
| **tokens/s/gpu(单卡吞吐)** | **3703.0** |
| tokens/s(整集群 / 单 decode worker) | 236993.8 |
| seq/s(请求速率) | 1190.924 |
| seq/s/gpu | 18.6080 |

### 在 max_bs=140 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 52.71 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **63.63** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=140 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=140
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
| 单 decode step 延时(= TPOT) | **37.807 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.809 ms |
| TPOT(decode 平均每 token) | 37.807 ms |
| tokens/s/gpu | 3703.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 17.877 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.912 ms |
| MFU(Σ sol_math / 每步实测) | 47.28% |
| MBU(Σ sol_mem / 每步实测)  | 71.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 52.71 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.63** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.131 | 61.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.565 | 20.0% | 8 |
| MoE 计算 | 4.047 | 10.7% | 8 |
| GEMM | 2.707 | 7.2% | 32 |
| Elementwise / Norm | 0.360 | 1.0% | 24 |
| **合计** | **37.809** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**110**
- **全局 batch**(DP=1 × per-DP):**110**

### 在 max_bs=110 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.946 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.31 |
| **tokens/s/gpu(单卡吞吐)** | **3554.6** |
| tokens/s(整集群 / 单 decode worker) | 28436.9 |
| seq/s(请求速率) | 142.899 |
| seq/s/gpu | 17.8620 |

### 在 max_bs=110 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 41.42 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.65** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=110 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=110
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
| 单 decode step 延时(= TPOT) | **30.946 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.947 ms |
| TPOT(decode 平均每 token) | 30.946 ms |
| tokens/s/gpu | 3554.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9.591 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.530 ms |
| MFU(Σ sol_math / 每步实测) | 30.99% |
| MBU(Σ sol_mem / 每步实测)  | 79.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 41.42 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.65** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13.020 | 42.1% | 8 |
| MoE 计算 | 8.790 | 28.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.417 | 20.7% | 8 |
| GEMM | 2.517 | 8.1% | 32 |
| Elementwise / Norm | 0.203 | 0.7% | 24 |
| **合计** | **30.947** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**462**
- **全局 batch**(DP=1 × per-DP):**462**

### 在 max_bs=462 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 34.813 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 28.73 |
| **tokens/s/gpu(单卡吞吐)** | **13271.0** |
| tokens/s(整集群 / 单 decode worker) | 849343.5 |
| seq/s(请求速率) | 4268.058 |
| seq/s/gpu | 66.6880 |

### 在 max_bs=462 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 173.95 |
| 激活 activations | 0.23 |
| NCCL / 其他       | 4.20 |
| **合计**          | **185.00** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=462 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=462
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
| 单 decode step 延时(= TPOT) | **34.813 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 34.815 ms |
| TPOT(decode 平均每 token) | 34.813 ms |
| tokens/s/gpu | 13271.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12.683 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.599 ms |
| MFU(Σ sol_math / 每步实测) | 36.43% |
| MBU(Σ sol_mem / 每步实测)  | 70.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 173.95 |
| 激活 activations  | 0.23 |
| NCCL / 其他        | 4.20 |
| **合计**           | **185.00** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.899 | 65.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 9.341 | 26.8% | 8 |
| MoE 计算 | 1.311 | 3.8% | 8 |
| GEMM | 0.908 | 2.6% | 32 |
| Elementwise / Norm | 0.356 | 1.0% | 24 |
| **合计** | **34.815** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**272**
- **全局 batch**(DP=1 × per-DP):**272**

### 在 max_bs=272 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 41.859 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.89 |
| **tokens/s/gpu(单卡吞吐)** | **6498.1** |
| tokens/s(整集群 / 单 decode worker) | 51984.4 |
| seq/s(请求速率) | 261.228 |
| seq/s/gpu | 32.6540 |

### 在 max_bs=272 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 102.41 |
| 激活 activations | 0.13 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.68** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=272 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=272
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
| 单 decode step 延时(= TPOT) | **41.859 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 41.861 ms |
| TPOT(decode 平均每 token) | 41.859 ms |
| tokens/s/gpu | 6498.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 18.179 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.154 ms |
| MFU(Σ sol_math / 每步实测) | 43.43% |
| MBU(Σ sol_mem / 每步实测)  | 74.42% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 102.41 |
| 激活 activations  | 0.13 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.68** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.470 | 53.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 10.331 | 24.7% | 8 |
| MoE 计算 | 6.459 | 15.4% | 8 |
| GEMM | 2.251 | 5.4% | 32 |
| Elementwise / Norm | 0.350 | 0.8% | 24 |
| **合计** | **41.861** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**702**
- **全局 batch**(DP=1 × per-DP):**702**

### 在 max_bs=702 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.960 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.02 |
| **tokens/s/gpu(单卡吞吐)** | **14051.3** |
| tokens/s(整集群 / 单 decode worker) | 899284.0 |
| seq/s(请求速率) | 4519.015 |
| seq/s/gpu | 70.6100 |

### 在 max_bs=702 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 264.31 |
| 激活 activations | 0.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **275.48** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=702 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=702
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
| 单 decode step 延时(= TPOT) | **49.960 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.963 ms |
| TPOT(decode 平均每 token) | 49.960 ms |
| tokens/s/gpu | 14051.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 16.340 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.916 ms |
| MFU(Σ sol_math / 每步实测) | 32.70% |
| MBU(Σ sol_mem / 每步实测)  | 73.89% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 264.31 |
| 激活 activations  | 0.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **275.48** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.795 | 69.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12.240 | 24.5% | 8 |
| MoE 计算 | 1.329 | 2.7% | 8 |
| GEMM | 1.059 | 2.1% | 32 |
| Elementwise / Norm | 0.541 | 1.1% | 24 |
| **合计** | **49.963** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**414**
- **全局 batch**(DP=1 × per-DP):**414**

### 在 max_bs=414 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 32.773 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 30.51 |
| **tokens/s/gpu(单卡吞吐)** | **12632.2** |
| tokens/s(整集群 / 单 decode worker) | 101057.9 |
| seq/s(请求速率) | 507.829 |
| seq/s/gpu | 63.4790 |

### 在 max_bs=414 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 155.88 |
| 激活 activations | 0.20 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.91** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=414 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=414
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
| 单 decode step 延时(= TPOT) | **32.773 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 32.775 ms |
| TPOT(decode 平均每 token) | 32.773 ms |
| tokens/s/gpu | 12632.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12.089 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.882 ms |
| MFU(Σ sol_math / 每步实测) | 36.88% |
| MBU(Σ sol_mem / 每步实测)  | 72.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 155.88 |
| 激活 activations  | 0.20 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.91** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 20.520 | 62.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.761 | 26.7% | 8 |
| MoE 计算 | 2.276 | 6.9% | 8 |
| GEMM | 0.899 | 2.7% | 32 |
| Elementwise / Norm | 0.319 | 1.0% | 24 |
| **合计** | **32.775** | 100.0% | 80 |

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

| 指标 | h20 | h800_sxm | b200_sxm | h20_96gb | h200_sxm | rtx5090 | ascend_950pr | l20 | gb300 | gb200 | b300_sxm | mi308x | h100_sxm | rtx4090_48gb | rtx_pro_5000 | ppu_m890p | ppu_m530 | ppu_m890l | mi355x | rtx_pro_6000 | rtx4090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 80 GiB | 180 GiB | 96 GiB | 141 GiB | 32 GiB | 128 GiB | 48 GiB | 278 GiB | 185 GiB | 288 GiB | 192 GiB | 80 GiB | 48 GiB | 72 GiB | 144 GiB | 64 GiB | 96 GiB | 288 GiB | 96 GiB | 24 GiB | h800_sxm=0.57×, b200_sxm=1.28×, h20_96gb=0.68×, h200_sxm=1.00×, rtx5090=0.23×, ascend_950pr=0.91×, l20=0.34×, gb300=1.97×, gb200=1.31×, b300_sxm=2.04×, mi308x=1.36×, h100_sxm=0.57×, rtx4090_48gb=0.34×, rtx_pro_5000=0.51×, ppu_m890p=1.02×, ppu_m530=0.45×, ppu_m890l=0.68×, mi355x=2.04×, rtx_pro_6000=0.68×, rtx4090=0.17× |
| HBM 带宽 | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 4.1 TB/s | 4.8 TB/s | 1.8 TB/s | 1.6 TB/s | 0.9 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 5.3 TB/s | 3.4 TB/s | 1.0 TB/s | 1.3 TB/s | 3.4 TB/s | 2.4 TB/s | 3.4 TB/s | 8.0 TB/s | 1.6 TB/s | 1.0 TB/s | h800_sxm=0.82×, b200_sxm=1.95×, h20_96gb=1.00×, h200_sxm=1.17×, rtx5090=0.44×, ascend_950pr=0.39×, l20=0.21×, gb300=1.95×, gb200=1.95×, b300_sxm=1.95×, mi308x=1.29×, h100_sxm=0.82×, rtx4090_48gb=0.25×, rtx_pro_5000=0.33×, ppu_m890p=0.83×, ppu_m530=0.59×, ppu_m890l=0.83×, mi355x=1.95×, rtx_pro_6000=0.39×, rtx4090=0.25× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 989 TFLOPS | 419 TFLOPS | 425 TFLOPS | 239 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 203 TFLOPS | 989 TFLOPS | 330 TFLOPS | 274 TFLOPS | 415 TFLOPS | 246 TFLOPS | 383 TFLOPS | 2517 TFLOPS | 468 TFLOPS | 330 TFLOPS | h800_sxm=6.68×, b200_sxm=15.20×, h20_96gb=1.00×, h200_sxm=6.68×, rtx5090=2.83×, ascend_950pr=2.87×, l20=1.61×, gb300=16.89×, gb200=16.89×, b300_sxm=15.20×, mi308x=1.37×, h100_sxm=6.68×, rtx4090_48gb=2.23×, rtx_pro_5000=1.85×, ppu_m890p=2.80×, ppu_m530=1.66×, ppu_m890l=2.59×, mi355x=17.00×, rtx_pro_6000=3.16×, rtx4090=2.23× |
| FP8 TFLOPS | 296 TFLOPS | 1979 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 838 TFLOPS | 800 TFLOPS | 478 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 406 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 549 TFLOPS | 830 TFLOPS | 491 TFLOPS | 766 TFLOPS | 5033 TFLOPS | 1000 TFLOPS | 661 TFLOPS | h800_sxm=6.69×, b200_sxm=15.20×, h20_96gb=1.00×, h200_sxm=6.68×, rtx5090=2.83×, ascend_950pr=2.70×, l20=1.61×, gb300=16.89×, gb200=16.89×, b300_sxm=15.20×, mi308x=1.37×, h100_sxm=6.68×, rtx4090_48gb=2.23×, rtx_pro_5000=1.85×, ppu_m890p=2.80×, ppu_m530=1.66×, ppu_m890l=2.59×, mi355x=17.00×, rtx_pro_6000=3.38×, rtx4090=2.23× |
| FP4 TFLOPS | — | — | 9000 TFLOPS | — | — | 1678 TFLOPS | 1600 TFLOPS | — | 15000 TFLOPS | 10000 TFLOPS | 13125 TFLOPS | — | — | — | 1098 TFLOPS | 1660 TFLOPS | 982 TFLOPS | 1532 TFLOPS | 10066 TFLOPS | 2000 TFLOPS | — | h800_sxm=—, b200_sxm=—, h20_96gb=—, h200_sxm=—, rtx5090=—, ascend_950pr=—, l20=—, gb300=—, gb200=—, b300_sxm=—, mi308x=—, h100_sxm=—, rtx4090_48gb=—, rtx_pro_5000=—, ppu_m890p=—, ppu_m530=—, ppu_m890l=—, mi355x=—, rtx_pro_6000=—, rtx4090=— |
| TDP | 400 W | 700 W | 1000 W | 500 W | 700 W | 575 W | 600 W | 275 W | 1400 W | 1200 W | 1400 W | 650 W | 700 W | 450 W | 250 W | 1000 W | 450 W | 850 W | 750 W | 600 W | 450 W | h800_sxm=1.75×, b200_sxm=2.50×, h20_96gb=1.25×, h200_sxm=1.75×, rtx5090=1.44×, ascend_950pr=1.50×, l20=0.69×, gb300=3.50×, gb200=3.00×, b300_sxm=3.50×, mi308x=1.62×, h100_sxm=1.75×, rtx4090_48gb=1.12×, rtx_pro_5000=0.62×, ppu_m890p=2.50×, ppu_m530=1.12×, ppu_m890l=2.12×, mi355x=1.88×, rtx_pro_6000=1.50×, rtx4090=1.12× |
| SM 架构版本 | 90 | 90 | 100 | 90 | 90 | 100 | 0 | 89 | 103 | 100 | 103 | 0 | 90 | 89 | 100 | 0 | 0 | 0 | 0 | 100 | 89 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 64 | 8 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 200 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 48 GB/s | 150 GB/s | 25 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 448 GB/s | 450 GB/s | 28 GB/s | 48 GB/s | 800 GB/s | 400 GB/s | 800 GB/s | 538 GB/s | 48 GB/s | 28 GB/s | h800_sxm=0.44×, b200_sxm=2.00×, h20_96gb=1.00×, h200_sxm=1.00×, rtx5090=0.11×, ascend_950pr=0.33×, l20=0.06×, gb300=2.00×, gb200=2.00×, b300_sxm=2.00×, mi308x=1.00×, h100_sxm=1.00×, rtx4090_48gb=0.06×, rtx_pro_5000=0.11×, ppu_m890p=1.78×, ppu_m530=0.89×, ppu_m890l=1.78×, mi355x=1.19×, rtx_pro_6000=0.11×, rtx4090=0.06× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 400 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | h800_sxm=1.00×, b200_sxm=2.00×, h20_96gb=1.00×, h200_sxm=1.00×, rtx5090=1.00×, ascend_950pr=1.00×, l20=1.00×, gb300=18.00×, gb200=18.00×, b300_sxm=2.00×, mi308x=1.00×, h100_sxm=1.00×, rtx4090_48gb=1.00×, rtx_pro_5000=1.00×, ppu_m890p=16.00×, ppu_m530=8.00×, ppu_m890l=16.00×, mi355x=1.00×, rtx_pro_6000=1.00×, rtx4090=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | fullmesh | pcie | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | pcie | icn_switch | icn_switch | icn_switch | fullmesh | pcie | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | h800_sxm=1.00×, b200_sxm=2.00×, h20_96gb=1.00×, h200_sxm=1.00×, rtx5090=1.00×, ascend_950pr=1.00×, l20=0.50×, gb300=1.00×, gb200=1.00×, b300_sxm=2.00×, mi308x=1.00×, h100_sxm=1.00×, rtx4090_48gb=0.50×, rtx_pro_5000=1.00×, ppu_m890p=2.00×, ppu_m530=2.00×, ppu_m890l=2.00×, mi355x=1.00×, rtx_pro_6000=1.00×, rtx4090=0.50× |

## 端到端对比

| 指标 | h20 | h800_sxm | b200_sxm | h20_96gb | h200_sxm | rtx5090 | ascend_950pr | l20 | gb300 | gb200 | b300_sxm | mi308x | h100_sxm | rtx4090_48gb | rtx_pro_5000 | ppu_m890p | ppu_m530 | ppu_m890l | mi355x | rtx_pro_6000 | rtx4090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **35** | **14** | **54** | **20** | **35** | **2** | **11** | **1** | **92** | **60** | **91** | **53** | **14** | **2** | **12** | **46** | **18** | **29** | **91** | **15** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 280 | 112 | 432 | 160 | 280 | 16 | 44 | 8 | 5888 | 3840 | 728 | 424 | 112 | 16 | 96 | 2944 | 1152 | 1856 | 728 | 120 | 8 | — |
| 单 decode step 延时(= TPOT) | 40.049 ms | 28.397 ms | 28.011 ms | 28.305 ms | 34.880 ms | 19.375 ms | 49.235 ms | 33.535 ms | 41.475 ms | 28.666 ms | 42.822 ms | 43.854 ms | 27.975 ms | 46.853 ms | 49.893 ms | 48.621 ms | 30.504 ms | 32.735 ms | 43.957 ms | 49.528 ms | 29.297 ms | h800_sxm=0.71×, b200_sxm=0.70×, h20_96gb=0.71×, h200_sxm=0.87×, rtx5090=0.48×, ascend_950pr=1.23×, l20=0.84×, gb300=1.04×, gb200=0.72×, b300_sxm=1.07×, mi308x=1.10×, h100_sxm=0.70×, rtx4090_48gb=1.17×, rtx_pro_5000=1.25×, ppu_m890p=1.21×, ppu_m530=0.76×, ppu_m890l=0.82×, mi355x=1.10×, rtx_pro_6000=1.24×, rtx4090=0.73×  (越低越好) |
| tokens/s/gpu | 873.939 | 493.002 | 1927.824 | 706.598 | 1003.447 | 103.223 | 223.417 | 29.819 | 2218.180 | 2093.062 | 2125.095 | 1208.566 | 500.452 | 42.687 | 240.517 | 946.100 | 590.084 | 885.907 | 2070.189 | 302.857 | 34.133 | h800_sxm=0.56×, b200_sxm=2.21×, h20_96gb=0.81×, h200_sxm=1.15×, rtx5090=0.12×, ascend_950pr=0.26×, l20=0.03×, gb300=2.54×, gb200=2.39×, b300_sxm=2.43×, mi308x=1.38×, h100_sxm=0.57×, rtx4090_48gb=0.05×, rtx_pro_5000=0.28×, ppu_m890p=1.08×, ppu_m530=0.68×, ppu_m890l=1.01×, mi355x=2.37×, rtx_pro_6000=0.35×, rtx4090=0.04×  (越高越好) |
| Σ sol_math(SDK 口径) | 21.551 ms | 5.535 ms | 5.881 ms | 13.927 ms | 7.141 ms | 4.505 ms | 6.409 ms | 4.495 ms | 6.996 ms | 5.954 ms | 7.202 ms | 24.030 ms | 5.113 ms | 4.970 ms | 9.154 ms | 11.170 ms | 8.737 ms | 8.789 ms | 8.208 ms | 8.996 ms | 4.365 ms | h800_sxm=0.26×, b200_sxm=0.27×, h20_96gb=0.65×, h200_sxm=0.33×, rtx5090=0.21×, ascend_950pr=0.30×, l20=0.21×, gb300=0.32×, gb200=0.28×, b300_sxm=0.33×, mi308x=1.12×, h100_sxm=0.24×, rtx4090_48gb=0.23×, rtx_pro_5000=0.42×, ppu_m890p=0.52×, ppu_m530=0.41×, ppu_m890l=0.41×, mi355x=0.38×, rtx_pro_6000=0.42×, rtx4090=0.20×  (越低越好) |
| Σ sol_mem(SDK 口径) | 35.443 ms | 23.877 ms | 23.599 ms | 24.062 ms | 30.275 ms | 15.163 ms | 44.507 ms | 29.341 ms | 36.605 ms | 24.182 ms | 37.963 ms | 37.984 ms | 23.877 ms | 42.316 ms | 43.415 ms | 44.110 ms | 26.255 ms | 28.581 ms | 37.963 ms | 42.371 ms | 25.150 ms | h800_sxm=0.67×, b200_sxm=0.67×, h20_96gb=0.68×, h200_sxm=0.85×, rtx5090=0.43×, ascend_950pr=1.26×, l20=0.83×, gb300=1.03×, gb200=0.68×, b300_sxm=1.07×, mi308x=1.07×, h100_sxm=0.67×, rtx4090_48gb=1.19×, rtx_pro_5000=1.22×, ppu_m890p=1.24×, ppu_m530=0.74×, ppu_m890l=0.81×, mi355x=1.07×, rtx_pro_6000=1.20×, rtx4090=0.71×  (越低越好) |
| MFU | 53.81 % | 19.49 % | 21.00 % | 49.20 % | 20.47 % | 23.25 % | 13.02 % | 13.40 % | 16.87 % | 20.77 % | 16.82 % | 54.80 % | 18.28 % | 10.61 % | 18.35 % | 22.97 % | 28.64 % | 26.85 % | 18.67 % | 18.16 % | 14.90 % | h800_sxm=0.36×, b200_sxm=0.39×, h20_96gb=0.91×, h200_sxm=0.38×, rtx5090=0.43×, ascend_950pr=0.24×, l20=0.25×, gb300=0.31×, gb200=0.39×, b300_sxm=0.31×, mi308x=1.02×, h100_sxm=0.34×, rtx4090_48gb=0.20×, rtx_pro_5000=0.34×, ppu_m890p=0.43×, ppu_m530=0.53×, ppu_m890l=0.50×, mi355x=0.35×, rtx_pro_6000=0.34×, rtx4090=0.28×  (越高越好) |
| MBU | 88.50 % | 84.08 % | 84.25 % | 85.01 % | 86.80 % | 78.26 % | 90.40 % | 87.49 % | 88.26 % | 84.36 % | 88.65 % | 86.61 % | 85.35 % | 90.32 % | 87.02 % | 90.72 % | 86.07 % | 87.31 % | 86.36 % | 85.55 % | 85.84 % | h800_sxm=0.95×, b200_sxm=0.95×, h20_96gb=0.96×, h200_sxm=0.98×, rtx5090=0.88×, ascend_950pr=1.02×, l20=0.99×, gb300=1.00×, gb200=0.95×, b300_sxm=1.00×, mi308x=0.98×, h100_sxm=0.96×, rtx4090_48gb=1.02×, rtx_pro_5000=0.98×, ppu_m890p=1.03×, ppu_m530=0.97×, ppu_m890l=0.99×, mi355x=0.98×, rtx_pro_6000=0.97×, rtx4090=0.97×  (越高越好) |
| 显存合计 / 容量 | 139.3 / 141 GiB (✅) | 78.6 / 80 GiB (✅) | 179.8 / 180 GiB (✅) | 96.0 / 96 GiB (✅) | 139.3 / 141 GiB (✅) | 29.7 / 32 GiB (✅) | 70.6 / 128 GiB (✅) | 41.1 / 48 GiB (✅) | 276.5 / 278 GiB (✅) | 184.1 / 185 GiB (✅) | 286.6 / 288 GiB (✅) | 191.2 / 192 GiB (✅) | 78.6 / 80 GiB (✅) | 44.0 / 48 GiB (✅) | 58.6 / 72 GiB (✅) | 143.7 / 144 GiB (✅) | 62.9 / 64 GiB (✅) | 94.6 / 96 GiB (✅) | 286.6 / 288 GiB (✅) | 67.2 / 96 GiB (✅) | 41.1 / 24 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | h20 | h800_sxm | b200_sxm | h20_96gb | h200_sxm | rtx5090 | ascend_950pr | l20 | gb300 | gb200 | b300_sxm | mi308x | h100_sxm | rtx4090_48gb | rtx_pro_5000 | ppu_m890p | ppu_m530 | ppu_m890l | mi355x | rtx_pro_6000 | rtx4090 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=35  TPOT=40.05ms  tok/s/gpu=873.9 | max_bs=14  TPOT=28.40ms  tok/s/gpu=493.0 | max_bs=54  TPOT=28.01ms  tok/s/gpu=1927.8 | max_bs=20  TPOT=28.30ms  tok/s/gpu=706.6 | max_bs=35  TPOT=34.88ms  tok/s/gpu=1003.4 | max_bs=2  TPOT=19.38ms  tok/s/gpu=103.2 | max_bs=11  TPOT=49.23ms  tok/s/gpu=223.4 | max_bs=1  TPOT=33.53ms  tok/s/gpu=29.8 | max_bs=92  TPOT=41.48ms  tok/s/gpu=2218.2 | max_bs=60  TPOT=28.67ms  tok/s/gpu=2093.1 | max_bs=91  TPOT=42.82ms  tok/s/gpu=2125.1 | max_bs=53  TPOT=43.85ms  tok/s/gpu=1208.6 | max_bs=14  TPOT=27.98ms  tok/s/gpu=500.5 | max_bs=2  TPOT=46.85ms  tok/s/gpu=42.7 | max_bs=12  TPOT=49.89ms  tok/s/gpu=240.5 | max_bs=46  TPOT=48.62ms  tok/s/gpu=946.1 | max_bs=18  TPOT=30.50ms  tok/s/gpu=590.1 | max_bs=29  TPOT=32.73ms  tok/s/gpu=885.9 | max_bs=91  TPOT=43.96ms  tok/s/gpu=2070.2 | max_bs=15  TPOT=49.53ms  tok/s/gpu=302.9 | — |

## 大类耗时对比

| 算子大类 | h20 | h800_sxm | b200_sxm | h20_96gb | h200_sxm | rtx5090 | ascend_950pr | l20 | gb300 | gb200 | b300_sxm | mi308x | h100_sxm | rtx4090_48gb | rtx_pro_5000 | ppu_m890p | ppu_m530 | ppu_m890l | mi355x | rtx_pro_6000 | rtx4090 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 26.393 ms | 12.921 ms | 20.869 ms | 15.081 ms | 22.544 ms | 3.435 ms | 21.255 ms | 3.578 ms | 35.554 ms | 23.188 ms | 35.168 ms | 30.917 ms | 12.921 ms | 6.134 ms | 27.604 ms | 41.829 ms | 23.188 ms | 26.370 ms | 35.168 ms | 29.039 ms | 3.068 ms | -13.472 ms | 0.49× |
| MoE 计算 | 7.006 ms | 8.514 ms | 2.033 ms | 6.971 ms | 5.984 ms | 8.877 ms | 19.997 ms | 16.439 ms | 0.312 ms | 0.290 ms | 2.058 ms | 5.452 ms | 8.514 ms | 28.181 ms | 11.929 ms | 0.787 ms | 0.872 ms | 0.633 ms | 2.058 ms | 10.049 ms | 14.090 ms | +1.508 ms | 1.22× |
| GEMM | 1.992 ms | 2.416 ms | 0.656 ms | 1.980 ms | 1.702 ms | 2.844 ms | 3.213 ms | 9.316 ms | 0.667 ms | 0.658 ms | 0.667 ms | 2.101 ms | 2.416 ms | 7.989 ms | 3.827 ms | 1.537 ms | 2.149 ms | 1.525 ms | 0.667 ms | 3.225 ms | 7.985 ms | +0.424 ms | 1.21× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.606 ms | 4.521 ms | 4.412 ms | 4.243 ms | 4.606 ms | 4.213 ms | 4.728 ms | 4.195 ms | 4.871 ms | 4.485 ms | 4.859 ms | 5.322 ms | 4.098 ms | 4.537 ms | 6.478 ms | 4.385 ms | 4.249 ms | 4.154 ms | 5.995 ms | 7.157 ms | 4.148 ms | -0.085 ms | 0.98× |
| Elementwise / Norm | 0.053 ms | 0.026 ms | 0.042 ms | 0.030 ms | 0.045 ms | 0.007 ms | 0.042 ms | 0.007 ms | 0.071 ms | 0.046 ms | 0.070 ms | 0.062 ms | 0.026 ms | 0.012 ms | 0.055 ms | 0.083 ms | 0.046 ms | 0.053 ms | 0.070 ms | 0.058 ms | 0.006 ms | -0.027 ms | 0.49× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h800_sxm` 单卡吞吐(tokens/s/gpu)= **493.0**,`h20` = **873.9**,后者高 **1.77×**。问:为什么 `h800_sxm` 吞吐更低?

### 第一步:`h800_sxm` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h800_sxm` 的 TPOT?

| 算子大类 | `h800_sxm` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 12.921  (45.5%) | 26.393  (65.9%) |
| MoE 计算 | 8.514  (30.0%) | 7.006  (17.5%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.521  (15.9%) | 4.606  (11.5%) |
| GEMM | 2.416  (8.5%) | 1.992  (5.0%) |

### 第三步:根因 —— 哪个硬件轴让 `h800_sxm` 受限?

- **Attention**(`h800_sxm` 耗 **12.92 ms**,占 45%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h800_sxm` 此轴 = 4.100e+12,`h20` = 3.350e+12(差 **0.82×**)。  若 `h800_sxm` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 15.81 ms(省 -2.89 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 计算**(`h800_sxm` 耗 **8.51 ms**,占 30%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h800_sxm` 此轴 = 4.100e+12,`h20` = 3.350e+12(差 **0.82×**)。  若 `h800_sxm` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 10.42 ms(省 -1.91 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h800_sxm` 耗 **4.52 ms**,占 16%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h800_sxm` 此轴 = 2.960e+14,`h20` = 1.979e+15(差 **6.69×**)。  若 `h800_sxm` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 0.68 ms(省 3.84 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**35**
- **全局 batch**(DP=1 × per-DP):**35**

### 在 max_bs=35 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.049 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.97 |
| **tokens/s/gpu(单卡吞吐)** | **873.9** |
| tokens/s(整集群 / 单 decode worker) | 6991.5 |
| seq/s(请求速率) | 35.133 |
| seq/s/gpu | 4.3920 |

### 在 max_bs=35 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 101.03 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **139.26** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=35 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=35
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
| 单 decode step 延时(= TPOT) | **40.049 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.049 ms |
| TPOT(decode 平均每 token) | 40.049 ms |
| tokens/s/gpu | 873.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 21.551 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 35.443 ms |
| MFU(Σ sol_math / 每步实测) | 53.81% |
| MBU(Σ sol_mem / 每步实测)  | 88.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 101.03 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **139.26** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26.393 | 65.9% | 8 |
| MoE 计算 | 7.006 | 17.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.606 | 11.5% | 8 |
| GEMM | 1.992 | 5.0% | 32 |
| Elementwise / Norm | 0.053 | 0.1% | 24 |
| **合计** | **40.049** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**14**
- **全局 batch**(DP=1 × per-DP):**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 28.397 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 35.21 |
| **tokens/s/gpu(单卡吞吐)** | **493.0** |
| tokens/s(整集群 / 单 decode worker) | 3944.0 |
| seq/s(请求速率) | 19.819 |
| seq/s/gpu | 2.4770 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 40.41 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **78.64** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=14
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
| 单 decode step 延时(= TPOT) | **28.397 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 28.398 ms |
| TPOT(decode 平均每 token) | 28.397 ms |
| tokens/s/gpu | 493.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.535 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.877 ms |
| MFU(Σ sol_math / 每步实测) | 19.49% |
| MBU(Σ sol_mem / 每步实测)  | 84.08% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 40.41 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **78.64** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 12.921 | 45.5% | 8 |
| MoE 计算 | 8.514 | 30.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.521 | 15.9% | 8 |
| GEMM | 2.416 | 8.5% | 32 |
| Elementwise / Norm | 0.026 | 0.1% | 24 |
| **合计** | **28.398** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**54**
- **全局 batch**(DP=1 × per-DP):**54**

### 在 max_bs=54 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 28.011 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 35.70 |
| **tokens/s/gpu(单卡吞吐)** | **1927.8** |
| tokens/s(整集群 / 单 decode worker) | 15422.6 |
| seq/s(请求速率) | 77.500 |
| seq/s/gpu | 9.6880 |

### 在 max_bs=54 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 155.88 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.81** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=54 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=54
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
| 单 decode step 延时(= TPOT) | **28.011 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 28.011 ms |
| TPOT(decode 平均每 token) | 28.011 ms |
| tokens/s/gpu | 1927.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.881 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.599 ms |
| MFU(Σ sol_math / 每步实测) | 21.00% |
| MBU(Σ sol_mem / 每步实测)  | 84.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 155.88 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.81** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 20.869 | 74.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.412 | 15.8% | 8 |
| MoE 计算 | 2.033 | 7.3% | 8 |
| GEMM | 0.656 | 2.3% | 32 |
| Elementwise / Norm | 0.042 | 0.1% | 24 |
| **合计** | **28.011** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**20**
- **全局 batch**(DP=1 × per-DP):**20**

### 在 max_bs=20 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 28.305 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 35.33 |
| **tokens/s/gpu(单卡吞吐)** | **706.6** |
| tokens/s(整集群 / 单 decode worker) | 5652.8 |
| seq/s(请求速率) | 28.406 |
| seq/s/gpu | 3.5510 |

### 在 max_bs=20 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 57.73 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.96** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=20 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=20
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
| 单 decode step 延时(= TPOT) | **28.305 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 28.305 ms |
| TPOT(decode 平均每 token) | 28.305 ms |
| tokens/s/gpu | 706.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13.927 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.062 ms |
| MFU(Σ sol_math / 每步实测) | 49.20% |
| MBU(Σ sol_mem / 每步实测)  | 85.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 57.73 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.96** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 15.081 | 53.3% | 8 |
| MoE 计算 | 6.971 | 24.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.243 | 15.0% | 8 |
| GEMM | 1.980 | 7.0% | 32 |
| Elementwise / Norm | 0.030 | 0.1% | 24 |
| **合计** | **28.305** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**35**
- **全局 batch**(DP=1 × per-DP):**35**

### 在 max_bs=35 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 34.880 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 28.67 |
| **tokens/s/gpu(单卡吞吐)** | **1003.4** |
| tokens/s(整集群 / 单 decode worker) | 8027.6 |
| seq/s(请求速率) | 40.340 |
| seq/s/gpu | 5.0420 |

### 在 max_bs=35 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 101.03 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **139.26** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=35 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=35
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
| 单 decode step 延时(= TPOT) | **34.880 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 34.880 ms |
| TPOT(decode 平均每 token) | 34.880 ms |
| tokens/s/gpu | 1003.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.141 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.275 ms |
| MFU(Σ sol_math / 每步实测) | 20.47% |
| MBU(Σ sol_mem / 每步实测)  | 86.80% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 101.03 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **139.26** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.544 | 64.6% | 8 |
| MoE 计算 | 5.984 | 17.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.606 | 13.2% | 8 |
| GEMM | 1.702 | 4.9% | 32 |
| Elementwise / Norm | 0.045 | 0.1% | 24 |
| **合计** | **34.880** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 19.375 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 51.61 |
| **tokens/s/gpu(单卡吞吐)** | **103.2** |
| tokens/s(整集群 / 单 decode worker) | 825.8 |
| seq/s(请求速率) | 4.150 |
| seq/s/gpu | 0.5190 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 5.77 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **29.71** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **19.375 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 19.376 ms |
| TPOT(decode 平均每 token) | 19.375 ms |
| tokens/s/gpu | 103.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.505 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.163 ms |
| MFU(Σ sol_math / 每步实测) | 23.25% |
| MBU(Σ sol_mem / 每步实测)  | 78.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 5.77 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **29.71** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.877 | 45.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.213 | 21.7% | 8 |
| Attention | 3.435 | 17.7% | 8 |
| GEMM | 2.844 | 14.7% | 32 |
| Elementwise / Norm | 0.007 | 0.0% | 24 |
| **合计** | **19.376** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**11**
- **全局 batch**(DP=1 × per-DP):**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.235 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.31 |
| **tokens/s/gpu(单卡吞吐)** | **223.4** |
| tokens/s(整集群 / 单 decode worker) | 893.7 |
| seq/s(请求速率) | 4.491 |
| seq/s/gpu | 1.1230 |

### 在 max_bs=11 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.50 |
| KV cache         | 31.75 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **70.56** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=11 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=32000, OSL=200, BS=11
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
| 单 decode step 延时(= TPOT) | **49.235 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.236 ms |
| TPOT(decode 平均每 token) | 49.235 ms |
| tokens/s/gpu | 223.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.409 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 44.507 ms |
| MFU(Σ sol_math / 每步实测) | 13.02% |
| MBU(Σ sol_mem / 每步实测)  | 90.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.50 |
| KV cache          | 31.75 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **70.56** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 21.255 | 43.2% | 8 |
| MoE 计算 | 19.997 | 40.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.728 | 9.6% | 8 |
| GEMM | 3.213 | 6.5% | 32 |
| Elementwise / Norm | 0.042 | 0.1% | 24 |
| **合计** | **49.236** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 33.535 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 29.82 |
| **tokens/s/gpu(单卡吞吐)** | **29.8** |
| tokens/s(整集群 / 单 decode worker) | 238.6 |
| seq/s(请求速率) | 1.199 |
| seq/s/gpu | 0.1500 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 2.89 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **41.12** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **33.535 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 33.535 ms |
| TPOT(decode 平均每 token) | 33.535 ms |
| tokens/s/gpu | 29.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.495 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.341 ms |
| MFU(Σ sol_math / 每步实测) | 13.40% |
| MBU(Σ sol_mem / 每步实测)  | 87.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.89 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.12** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 16.439 | 49.0% | 8 |
| GEMM | 9.316 | 27.8% | 32 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.195 | 12.5% | 8 |
| Attention | 3.578 | 10.7% | 8 |
| Elementwise / Norm | 0.007 | 0.0% | 24 |
| **合计** | **33.535** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**92**
- **全局 batch**(DP=1 × per-DP):**92**

### 在 max_bs=92 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 41.475 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.11 |
| **tokens/s/gpu(单卡吞吐)** | **2218.2** |
| tokens/s(整集群 / 单 decode worker) | 141963.5 |
| seq/s(请求速率) | 713.384 |
| seq/s/gpu | 11.1470 |

### 在 max_bs=92 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 265.57 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **276.49** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=92 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=92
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
| 单 decode step 延时(= TPOT) | **41.475 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 41.476 ms |
| TPOT(decode 平均每 token) | 41.475 ms |
| tokens/s/gpu | 2218.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.996 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.605 ms |
| MFU(Σ sol_math / 每步实测) | 16.87% |
| MBU(Σ sol_mem / 每步实测)  | 88.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 265.57 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **276.49** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.554 | 85.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.871 | 11.7% | 8 |
| GEMM | 0.667 | 1.6% | 32 |
| MoE 计算 | 0.312 | 0.8% | 8 |
| Elementwise / Norm | 0.071 | 0.2% | 24 |
| **合计** | **41.476** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**60**
- **全局 batch**(DP=1 × per-DP):**60**

### 在 max_bs=60 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 28.666 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 34.88 |
| **tokens/s/gpu(单卡吞吐)** | **2093.1** |
| tokens/s(整集群 / 单 decode worker) | 133956.0 |
| seq/s(请求速率) | 673.146 |
| seq/s/gpu | 10.5180 |

### 在 max_bs=60 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 173.19 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **184.12** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=60 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=60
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
| 单 decode step 延时(= TPOT) | **28.666 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 28.666 ms |
| TPOT(decode 平均每 token) | 28.666 ms |
| tokens/s/gpu | 2093.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.954 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.182 ms |
| MFU(Σ sol_math / 每步实测) | 20.77% |
| MBU(Σ sol_mem / 每步实测)  | 84.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 173.19 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **184.12** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.188 | 80.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.485 | 15.6% | 8 |
| GEMM | 0.658 | 2.3% | 32 |
| MoE 计算 | 0.290 | 1.0% | 8 |
| Elementwise / Norm | 0.046 | 0.2% | 24 |
| **合计** | **28.666** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**91**
- **全局 batch**(DP=1 × per-DP):**91**

### 在 max_bs=91 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 42.822 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.35 |
| **tokens/s/gpu(单卡吞吐)** | **2125.1** |
| tokens/s(整集群 / 单 decode worker) | 17000.8 |
| seq/s(请求速率) | 85.431 |
| seq/s/gpu | 10.6790 |

### 在 max_bs=91 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 262.68 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **286.61** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=91 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=91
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
| 单 decode step 延时(= TPOT) | **42.822 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 42.822 ms |
| TPOT(decode 平均每 token) | 42.822 ms |
| tokens/s/gpu | 2125.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.202 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.963 ms |
| MFU(Σ sol_math / 每步实测) | 16.82% |
| MBU(Σ sol_mem / 每步实测)  | 88.65% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 262.68 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **286.61** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.168 | 82.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.859 | 11.3% | 8 |
| MoE 计算 | 2.058 | 4.8% | 8 |
| GEMM | 0.667 | 1.6% | 32 |
| Elementwise / Norm | 0.070 | 0.2% | 24 |
| **合计** | **42.822** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**53**
- **全局 batch**(DP=1 × per-DP):**53**

### 在 max_bs=53 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 43.854 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.80 |
| **tokens/s/gpu(单卡吞吐)** | **1208.6** |
| tokens/s(整集群 / 单 decode worker) | 9668.5 |
| seq/s(请求速率) | 48.586 |
| seq/s/gpu | 6.0730 |

### 在 max_bs=53 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 152.99 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **191.22** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=53 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=53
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
| 单 decode step 延时(= TPOT) | **43.854 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 43.854 ms |
| TPOT(decode 平均每 token) | 43.854 ms |
| tokens/s/gpu | 1208.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 24.030 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.984 ms |
| MFU(Σ sol_math / 每步实测) | 54.80% |
| MBU(Σ sol_mem / 每步实测)  | 86.61% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 152.99 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.22** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30.917 | 70.5% | 8 |
| MoE 计算 | 5.452 | 12.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.322 | 12.1% | 8 |
| GEMM | 2.101 | 4.8% | 32 |
| Elementwise / Norm | 0.062 | 0.1% | 24 |
| **合计** | **43.854** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**14**
- **全局 batch**(DP=1 × per-DP):**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 27.975 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 35.75 |
| **tokens/s/gpu(单卡吞吐)** | **500.5** |
| tokens/s(整集群 / 单 decode worker) | 4003.6 |
| seq/s(请求速率) | 20.119 |
| seq/s/gpu | 2.5150 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 40.41 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **78.64** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=14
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
| 单 decode step 延时(= TPOT) | **27.975 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 27.975 ms |
| TPOT(decode 平均每 token) | 27.975 ms |
| tokens/s/gpu | 500.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.113 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.877 ms |
| MFU(Σ sol_math / 每步实测) | 18.28% |
| MBU(Σ sol_mem / 每步实测)  | 85.35% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 40.41 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **78.64** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 12.921 | 46.2% | 8 |
| MoE 计算 | 8.514 | 30.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.098 | 14.6% | 8 |
| GEMM | 2.416 | 8.6% | 32 |
| Elementwise / Norm | 0.026 | 0.1% | 24 |
| **合计** | **27.975** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 46.853 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.34 |
| **tokens/s/gpu(单卡吞吐)** | **42.7** |
| tokens/s(整集群 / 单 decode worker) | 341.5 |
| seq/s(请求速率) | 1.716 |
| seq/s/gpu | 0.2150 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 5.77 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **44.00** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **46.853 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 46.853 ms |
| TPOT(decode 平均每 token) | 46.853 ms |
| tokens/s/gpu | 42.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.970 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 42.316 ms |
| MFU(Σ sol_math / 每步实测) | 10.61% |
| MBU(Σ sol_mem / 每步实测)  | 90.32% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.77 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.00** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 28.181 | 60.1% | 8 |
| GEMM | 7.989 | 17.1% | 32 |
| Attention | 6.134 | 13.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.537 | 9.7% | 8 |
| Elementwise / Norm | 0.012 | 0.0% | 24 |
| **合计** | **46.853** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**12**
- **全局 batch**(DP=1 × per-DP):**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.893 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.04 |
| **tokens/s/gpu(单卡吞吐)** | **240.5** |
| tokens/s(整集群 / 单 decode worker) | 1924.1 |
| seq/s(请求速率) | 9.669 |
| seq/s/gpu | 1.2090 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 34.64 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **58.57** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=12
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
| 单 decode step 延时(= TPOT) | **49.893 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.893 ms |
| TPOT(decode 平均每 token) | 49.893 ms |
| tokens/s/gpu | 240.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9.154 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 43.415 ms |
| MFU(Σ sol_math / 每步实测) | 18.35% |
| MBU(Σ sol_mem / 每步实测)  | 87.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 34.64 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **58.57** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.604 | 55.3% | 8 |
| MoE 计算 | 11.929 | 23.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.478 | 13.0% | 8 |
| GEMM | 3.827 | 7.7% | 32 |
| Elementwise / Norm | 0.055 | 0.1% | 24 |
| **合计** | **49.893** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**46**
- **全局 batch**(DP=1 × per-DP):**46**

### 在 max_bs=46 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.621 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.57 |
| **tokens/s/gpu(单卡吞吐)** | **946.1** |
| tokens/s(整集群 / 单 decode worker) | 60550.4 |
| seq/s(请求速率) | 304.273 |
| seq/s/gpu | 4.7540 |

### 在 max_bs=46 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 132.78 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **143.70** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=46 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=46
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
| 单 decode step 延时(= TPOT) | **48.621 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.621 ms |
| TPOT(decode 平均每 token) | 48.621 ms |
| tokens/s/gpu | 946.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11.170 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 44.110 ms |
| MFU(Σ sol_math / 每步实测) | 22.97% |
| MBU(Σ sol_mem / 每步实测)  | 90.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 132.78 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.70** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 41.829 | 86.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.385 | 9.0% | 8 |
| GEMM | 1.537 | 3.2% | 32 |
| MoE 计算 | 0.787 | 1.6% | 8 |
| Elementwise / Norm | 0.083 | 0.2% | 24 |
| **合计** | **48.621** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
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
| 实测 TPOT | 30.504 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.78 |
| **tokens/s/gpu(单卡吞吐)** | **590.1** |
| tokens/s(整集群 / 单 decode worker) | 37765.4 |
| seq/s(请求速率) | 189.776 |
| seq/s/gpu | 2.9650 |

### 在 max_bs=18 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 51.96 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **62.88** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=18 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **30.504 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.504 ms |
| TPOT(decode 平均每 token) | 30.504 ms |
| tokens/s/gpu | 590.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.737 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.255 ms |
| MFU(Σ sol_math / 每步实测) | 28.64% |
| MBU(Σ sol_mem / 每步实测)  | 86.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 51.96 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **62.88** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.188 | 76.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.249 | 13.9% | 8 |
| GEMM | 2.149 | 7.0% | 32 |
| MoE 计算 | 0.872 | 2.9% | 8 |
| Elementwise / Norm | 0.046 | 0.2% | 24 |
| **合计** | **30.504** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**29**
- **全局 batch**(DP=1 × per-DP):**29**

### 在 max_bs=29 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 32.735 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 30.55 |
| **tokens/s/gpu(单卡吞吐)** | **885.9** |
| tokens/s(整集群 / 单 decode worker) | 56698.0 |
| seq/s(请求速率) | 284.915 |
| seq/s/gpu | 4.4520 |

### 在 max_bs=29 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 83.71 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.63** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=29 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=29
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
| 单 decode step 延时(= TPOT) | **32.735 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 32.735 ms |
| TPOT(decode 平均每 token) | 32.735 ms |
| tokens/s/gpu | 885.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.789 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.581 ms |
| MFU(Σ sol_math / 每步实测) | 26.85% |
| MBU(Σ sol_mem / 每步实测)  | 87.31% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 83.71 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.63** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26.370 | 80.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.154 | 12.7% | 8 |
| GEMM | 1.525 | 4.7% | 32 |
| MoE 计算 | 0.633 | 1.9% | 8 |
| Elementwise / Norm | 0.053 | 0.2% | 24 |
| **合计** | **32.735** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**91**
- **全局 batch**(DP=1 × per-DP):**91**

### 在 max_bs=91 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 43.957 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.75 |
| **tokens/s/gpu(单卡吞吐)** | **2070.2** |
| tokens/s(整集群 / 单 decode worker) | 16561.5 |
| seq/s(请求速率) | 83.224 |
| seq/s/gpu | 10.4030 |

### 在 max_bs=91 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 262.68 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **286.61** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=91 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=91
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
| 单 decode step 延时(= TPOT) | **43.957 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 43.958 ms |
| TPOT(decode 平均每 token) | 43.957 ms |
| tokens/s/gpu | 2070.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.208 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.963 ms |
| MFU(Σ sol_math / 每步实测) | 18.67% |
| MBU(Σ sol_mem / 每步实测)  | 86.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 262.68 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **286.61** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.168 | 80.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.995 | 13.6% | 8 |
| MoE 计算 | 2.058 | 4.7% | 8 |
| GEMM | 0.667 | 1.5% | 32 |
| Elementwise / Norm | 0.070 | 0.2% | 24 |
| **合计** | **43.958** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**15**
- **全局 batch**(DP=1 × per-DP):**15**

### 在 max_bs=15 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.528 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.19 |
| **tokens/s/gpu(单卡吞吐)** | **302.9** |
| tokens/s(整集群 / 单 decode worker) | 2422.9 |
| seq/s(请求速率) | 12.175 |
| seq/s/gpu | 1.5220 |

### 在 max_bs=15 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 43.30 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **67.23** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=15 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=15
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
| 单 decode step 延时(= TPOT) | **49.528 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.529 ms |
| TPOT(decode 平均每 token) | 49.528 ms |
| tokens/s/gpu | 302.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.996 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 42.371 ms |
| MFU(Σ sol_math / 每步实测) | 18.16% |
| MBU(Σ sol_mem / 每步实测)  | 85.55% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 43.30 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **67.23** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.039 | 58.6% | 8 |
| MoE 计算 | 10.049 | 20.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.157 | 14.5% | 8 |
| GEMM | 3.225 | 6.5% | 32 |
| Elementwise / Norm | 0.058 | 0.1% | 24 |
| **合计** | **49.529** | 100.0% | 80 |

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
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **29.297 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 29.298 ms |
| TPOT(decode 平均每 token) | 29.297 ms |
| tokens/s/gpu | 34.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.365 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 25.150 ms |
| MFU(Σ sol_math / 每步实测) | 14.90% |
| MBU(Σ sol_mem / 每步实测)  | 85.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.89 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.12** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 14.090 | 48.1% | 7 |
| GEMM | 7.985 | 27.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.148 | 14.2% | 7 |
| Attention | 3.068 | 10.5% | 7 |
| Elementwise / Norm | 0.006 | 0.0% | 21 |
| **合计** | **29.298** | 100.0% | 70 |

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

| 指标 | h20 | l20 | h800_sxm | h20_96gb | mi355x | b200_sxm | gb200 | gb300 | h100_sxm | b300_sxm | rtx5090 | ascend_950pr | ppu_m890p | h200_sxm | rtx4090_48gb | rtx4090 | ppu_m530 | rtx_pro_6000 | mi308x | rtx_pro_5000 | ppu_m890l | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 48 GiB | 80 GiB | 96 GiB | 288 GiB | 180 GiB | 185 GiB | 278 GiB | 80 GiB | 288 GiB | 32 GiB | 128 GiB | 144 GiB | 141 GiB | 48 GiB | 24 GiB | 64 GiB | 96 GiB | 192 GiB | 72 GiB | 96 GiB | l20=0.34×, h800_sxm=0.57×, h20_96gb=0.68×, mi355x=2.04×, b200_sxm=1.28×, gb200=1.31×, gb300=1.97×, h100_sxm=0.57×, b300_sxm=2.04×, rtx5090=0.23×, ascend_950pr=0.91×, ppu_m890p=1.02×, h200_sxm=1.00×, rtx4090_48gb=0.34×, rtx4090=0.17×, ppu_m530=0.45×, rtx_pro_6000=0.68×, mi308x=1.36×, rtx_pro_5000=0.51×, ppu_m890l=0.68× |
| HBM 带宽 | 4.1 TB/s | 0.9 TB/s | 3.4 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 1.8 TB/s | 1.6 TB/s | 3.4 TB/s | 4.8 TB/s | 1.0 TB/s | 1.0 TB/s | 2.4 TB/s | 1.6 TB/s | 5.3 TB/s | 1.3 TB/s | 3.4 TB/s | l20=0.21×, h800_sxm=0.82×, h20_96gb=1.00×, mi355x=1.95×, b200_sxm=1.95×, gb200=1.95×, gb300=1.95×, h100_sxm=0.82×, b300_sxm=1.95×, rtx5090=0.44×, ascend_950pr=0.39×, ppu_m890p=0.83×, h200_sxm=1.17×, rtx4090_48gb=0.25×, rtx4090=0.25×, ppu_m530=0.59×, rtx_pro_6000=0.39×, mi308x=1.29×, rtx_pro_5000=0.33×, ppu_m890l=0.83× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 239 TFLOPS | 989 TFLOPS | 148 TFLOPS | 2517 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 419 TFLOPS | 425 TFLOPS | 415 TFLOPS | 989 TFLOPS | 330 TFLOPS | 330 TFLOPS | 246 TFLOPS | 468 TFLOPS | 203 TFLOPS | 274 TFLOPS | 383 TFLOPS | l20=1.61×, h800_sxm=6.68×, h20_96gb=1.00×, mi355x=17.00×, b200_sxm=15.20×, gb200=16.89×, gb300=16.89×, h100_sxm=6.68×, b300_sxm=15.20×, rtx5090=2.83×, ascend_950pr=2.87×, ppu_m890p=2.80×, h200_sxm=6.68×, rtx4090_48gb=2.23×, rtx4090=2.23×, ppu_m530=1.66×, rtx_pro_6000=3.16×, mi308x=1.37×, rtx_pro_5000=1.85×, ppu_m890l=2.59× |
| FP8 TFLOPS | 296 TFLOPS | 478 TFLOPS | 1979 TFLOPS | 296 TFLOPS | 5033 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 838 TFLOPS | 800 TFLOPS | 830 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 661 TFLOPS | 491 TFLOPS | 1000 TFLOPS | 406 TFLOPS | 549 TFLOPS | 766 TFLOPS | l20=1.61×, h800_sxm=6.69×, h20_96gb=1.00×, mi355x=17.00×, b200_sxm=15.20×, gb200=16.89×, gb300=16.89×, h100_sxm=6.68×, b300_sxm=15.20×, rtx5090=2.83×, ascend_950pr=2.70×, ppu_m890p=2.80×, h200_sxm=6.68×, rtx4090_48gb=2.23×, rtx4090=2.23×, ppu_m530=1.66×, rtx_pro_6000=3.38×, mi308x=1.37×, rtx_pro_5000=1.85×, ppu_m890l=2.59× |
| FP4 TFLOPS | — | — | — | — | 10066 TFLOPS | 9000 TFLOPS | 10000 TFLOPS | 15000 TFLOPS | — | 13125 TFLOPS | 1678 TFLOPS | 1600 TFLOPS | 1660 TFLOPS | — | — | — | 982 TFLOPS | 2000 TFLOPS | — | 1098 TFLOPS | 1532 TFLOPS | l20=—, h800_sxm=—, h20_96gb=—, mi355x=—, b200_sxm=—, gb200=—, gb300=—, h100_sxm=—, b300_sxm=—, rtx5090=—, ascend_950pr=—, ppu_m890p=—, h200_sxm=—, rtx4090_48gb=—, rtx4090=—, ppu_m530=—, rtx_pro_6000=—, mi308x=—, rtx_pro_5000=—, ppu_m890l=— |
| TDP | 400 W | 275 W | 700 W | 500 W | 750 W | 1000 W | 1200 W | 1400 W | 700 W | 1400 W | 575 W | 600 W | 1000 W | 700 W | 450 W | 450 W | 450 W | 600 W | 650 W | 250 W | 850 W | l20=0.69×, h800_sxm=1.75×, h20_96gb=1.25×, mi355x=1.88×, b200_sxm=2.50×, gb200=3.00×, gb300=3.50×, h100_sxm=1.75×, b300_sxm=3.50×, rtx5090=1.44×, ascend_950pr=1.50×, ppu_m890p=2.50×, h200_sxm=1.75×, rtx4090_48gb=1.12×, rtx4090=1.12×, ppu_m530=1.12×, rtx_pro_6000=1.50×, mi308x=1.62×, rtx_pro_5000=0.62×, ppu_m890l=2.12× |
| SM 架构版本 | 90 | 89 | 90 | 90 | 0 | 100 | 100 | 103 | 90 | 103 | 100 | 0 | 0 | 90 | 89 | 89 | 0 | 100 | 0 | 100 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 4 | 64 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 25 GB/s | 200 GB/s | 450 GB/s | 538 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 48 GB/s | 150 GB/s | 800 GB/s | 450 GB/s | 28 GB/s | 28 GB/s | 400 GB/s | 48 GB/s | 448 GB/s | 48 GB/s | 800 GB/s | l20=0.06×, h800_sxm=0.44×, h20_96gb=1.00×, mi355x=1.19×, b200_sxm=2.00×, gb200=2.00×, gb300=2.00×, h100_sxm=1.00×, b300_sxm=2.00×, rtx5090=0.11×, ascend_950pr=0.33×, ppu_m890p=1.78×, h200_sxm=1.00×, rtx4090_48gb=0.06×, rtx4090=0.06×, ppu_m530=0.89×, rtx_pro_6000=0.11×, mi308x=1.00×, rtx_pro_5000=0.11×, ppu_m890l=1.78× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | l20=1.00×, h800_sxm=1.00×, h20_96gb=1.00×, mi355x=1.00×, b200_sxm=2.00×, gb200=18.00×, gb300=18.00×, h100_sxm=1.00×, b300_sxm=2.00×, rtx5090=1.00×, ascend_950pr=1.00×, ppu_m890p=16.00×, h200_sxm=1.00×, rtx4090_48gb=1.00×, rtx4090=1.00×, ppu_m530=8.00×, rtx_pro_6000=1.00×, mi308x=1.00×, rtx_pro_5000=1.00×, ppu_m890l=16.00× |
| 互联拓扑 | nvswitch | pcie | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | fullmesh | icn_switch | nvswitch | pcie | pcie | icn_switch | pcie | fullmesh | pcie | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | l20=0.50×, h800_sxm=1.00×, h20_96gb=1.00×, mi355x=1.00×, b200_sxm=2.00×, gb200=1.00×, gb300=1.00×, h100_sxm=1.00×, b300_sxm=2.00×, rtx5090=1.00×, ascend_950pr=1.00×, ppu_m890p=2.00×, h200_sxm=1.00×, rtx4090_48gb=0.50×, rtx4090=0.50×, ppu_m530=2.00×, rtx_pro_6000=1.00×, mi308x=1.00×, rtx_pro_5000=1.00×, ppu_m890l=2.00× |

## 端到端对比

| 指标 | h20 | l20 | h800_sxm | h20_96gb | mi355x | b200_sxm | gb200 | gb300 | h100_sxm | b300_sxm | rtx5090 | ascend_950pr | ppu_m890p | h200_sxm | rtx4090_48gb | rtx4090 | ppu_m530 | rtx_pro_6000 | mi308x | rtx_pro_5000 | ppu_m890l | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **17** | **1** | **7** | **10** | **45** | **27** | **30** | **46** | **7** | **45** | **1** | **5** | **23** | **17** | **1** | **1** | **9** | **8** | **26** | **6** | **14** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 136 | 8 | 56 | 80 | 360 | 216 | 1920 | 2944 | 56 | 360 | 8 | 20 | 1472 | 136 | 8 | 8 | 576 | 64 | 208 | 48 | 896 | — |
| 单 decode step 延时(= TPOT) | 38.727 ms | 37.100 ms | 27.953 ms | 27.988 ms | 42.296 ms | 27.599 ms | 28.208 ms | 40.773 ms | 27.741 ms | 41.734 ms | 14.699 ms | 46.686 ms | 48.009 ms | 33.688 ms | 32.353 ms | 32.353 ms | 30.164 ms | 49.760 ms | 41.772 ms | 48.420 ms | 31.513 ms | l20=0.96×, h800_sxm=0.72×, h20_96gb=0.72×, mi355x=1.09×, b200_sxm=0.71×, gb200=0.73×, gb300=1.05×, h100_sxm=0.72×, b300_sxm=1.08×, rtx5090=0.38×, ascend_950pr=1.21×, ppu_m890p=1.24×, h200_sxm=0.87×, rtx4090_48gb=0.84×, rtx4090=0.84×, ppu_m530=0.78×, rtx_pro_6000=1.28×, mi308x=1.08×, rtx_pro_5000=1.25×, ppu_m890l=0.81×  (越低越好) |
| tokens/s/gpu | 438.966 | 26.954 | 250.423 | 357.296 | 1063.932 | 978.309 | 1063.524 | 1128.193 | 252.331 | 1078.249 | 68.030 | 107.097 | 479.074 | 504.633 | 30.909 | 30.909 | 298.370 | 160.772 | 622.428 | 123.916 | 444.268 | l20=0.06×, h800_sxm=0.57×, h20_96gb=0.81×, mi355x=2.42×, b200_sxm=2.23×, gb200=2.42×, gb300=2.57×, h100_sxm=0.57×, b300_sxm=2.46×, rtx5090=0.15×, ascend_950pr=0.24×, ppu_m890p=1.09×, h200_sxm=1.15×, rtx4090_48gb=0.07×, rtx4090=0.07×, ppu_m530=0.68×, rtx_pro_6000=0.37×, mi308x=1.42×, rtx_pro_5000=0.28×, ppu_m890l=1.01×  (越高越好) |
| Σ sol_math(SDK 口径) | 18.062 ms | 4.701 ms | 4.996 ms | 12.173 ms | 6.841 ms | 5.412 ms | 5.448 ms | 6.285 ms | 4.785 ms | 6.448 ms | 4.250 ms | 5.580 ms | 10.196 ms | 6.250 ms | 4.514 ms | 4.514 ms | 8.055 ms | 7.341 ms | 20.016 ms | 7.534 ms | 7.989 ms | l20=0.26×, h800_sxm=0.28×, h20_96gb=0.67×, mi355x=0.38×, b200_sxm=0.30×, gb200=0.30×, gb300=0.35×, h100_sxm=0.26×, b300_sxm=0.36×, rtx5090=0.24×, ascend_950pr=0.31×, ppu_m890p=0.56×, h200_sxm=0.35×, rtx4090_48gb=0.25×, rtx4090=0.25×, ppu_m530=0.45×, rtx_pro_6000=0.41×, mi308x=1.11×, rtx_pro_5000=0.42×, ppu_m890l=0.44×  (越低越好) |
| Σ sol_mem(SDK 口径) | 34.557 ms | 32.906 ms | 23.812 ms | 23.987 ms | 37.431 ms | 23.513 ms | 24.086 ms | 36.458 ms | 23.812 ms | 37.431 ms | 10.713 ms | 42.487 ms | 43.937 ms | 29.517 ms | 28.205 ms | 28.206 ms | 26.159 ms | 44.188 ms | 37.246 ms | 43.301 ms | 27.562 ms | l20=0.95×, h800_sxm=0.69×, h20_96gb=0.69×, mi355x=1.08×, b200_sxm=0.68×, gb200=0.70×, gb300=1.06×, h100_sxm=0.69×, b300_sxm=1.08×, rtx5090=0.31×, ascend_950pr=1.23×, ppu_m890p=1.27×, h200_sxm=0.85×, rtx4090_48gb=0.82×, rtx4090=0.82×, ppu_m530=0.76×, rtx_pro_6000=1.28×, mi308x=1.08×, rtx_pro_5000=1.25×, ppu_m890l=0.80×  (越低越好) |
| MFU | 46.64 % | 12.67 % | 17.87 % | 43.49 % | 16.17 % | 19.61 % | 19.31 % | 15.41 % | 17.25 % | 15.45 % | 28.91 % | 11.95 % | 21.24 % | 18.55 % | 13.95 % | 13.95 % | 26.70 % | 14.75 % | 47.92 % | 15.56 % | 25.35 % | l20=0.27×, h800_sxm=0.38×, h20_96gb=0.93×, mi355x=0.35×, b200_sxm=0.42×, gb200=0.41×, gb300=0.33×, h100_sxm=0.37×, b300_sxm=0.33×, rtx5090=0.62×, ascend_950pr=0.26×, ppu_m890p=0.46×, h200_sxm=0.40×, rtx4090_48gb=0.30×, rtx4090=0.30×, ppu_m530=0.57×, rtx_pro_6000=0.32×, mi308x=1.03×, rtx_pro_5000=0.33×, ppu_m890l=0.54×  (越高越好) |
| MBU | 89.23 % | 88.69 % | 85.19 % | 85.70 % | 88.50 % | 85.19 % | 85.39 % | 89.42 % | 85.84 % | 89.69 % | 72.88 % | 91.00 % | 91.52 % | 87.62 % | 87.18 % | 87.18 % | 86.72 % | 88.80 % | 89.16 % | 89.43 % | 87.46 % | l20=0.99×, h800_sxm=0.95×, h20_96gb=0.96×, mi355x=0.99×, b200_sxm=0.95×, gb200=0.96×, gb300=1.00×, h100_sxm=0.96×, b300_sxm=1.01×, rtx5090=0.82×, ascend_950pr=1.02×, ppu_m890p=1.03×, h200_sxm=0.98×, rtx4090_48gb=0.98×, rtx4090=0.98×, ppu_m530=0.97×, rtx_pro_6000=1.00×, mi308x=1.00×, rtx_pro_5000=1.00×, ppu_m890l=0.98×  (越高越好) |
| 显存合计 / 容量 | 136.1 / 141 GiB (✅) | 44.0 / 48 GiB (✅) | 78.5 / 80 GiB (✅) | 95.8 / 96 GiB (✅) | 282.9 / 288 GiB (✅) | 179.3 / 180 GiB (✅) | 183.6 / 185 GiB (✅) | 275.7 / 278 GiB (✅) | 78.5 / 80 GiB (✅) | 282.9 / 288 GiB (✅) | 29.7 / 32 GiB (✅) | 67.6 / 128 GiB (✅) | 143.3 / 144 GiB (✅) | 136.1 / 141 GiB (✅) | 44.0 / 48 GiB (✅) | 44.0 / 24 GiB (❌ OOM) | 62.7 / 64 GiB (✅) | 70.0 / 96 GiB (✅) | 187.9 / 192 GiB (✅) | 58.5 / 72 GiB (✅) | 91.5 / 96 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | l20 | h800_sxm | h20_96gb | mi355x | b200_sxm | gb200 | gb300 | h100_sxm | b300_sxm | rtx5090 | ascend_950pr | ppu_m890p | h200_sxm | rtx4090_48gb | rtx4090 | ppu_m530 | rtx_pro_6000 | mi308x | rtx_pro_5000 | ppu_m890l |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=17  TPOT=38.73ms  tok/s/gpu=439.0 | max_bs=1  TPOT=37.10ms  tok/s/gpu=27.0 | max_bs=7  TPOT=27.95ms  tok/s/gpu=250.4 | max_bs=10  TPOT=27.99ms  tok/s/gpu=357.3 | max_bs=45  TPOT=42.30ms  tok/s/gpu=1063.9 | max_bs=27  TPOT=27.60ms  tok/s/gpu=978.3 | max_bs=30  TPOT=28.21ms  tok/s/gpu=1063.5 | max_bs=46  TPOT=40.77ms  tok/s/gpu=1128.2 | max_bs=7  TPOT=27.74ms  tok/s/gpu=252.3 | max_bs=45  TPOT=41.73ms  tok/s/gpu=1078.2 | max_bs=1  TPOT=14.70ms  tok/s/gpu=68.0 | max_bs=5  TPOT=46.69ms  tok/s/gpu=107.1 | max_bs=23  TPOT=48.01ms  tok/s/gpu=479.1 | max_bs=17  TPOT=33.69ms  tok/s/gpu=504.6 | max_bs=1  TPOT=32.35ms  tok/s/gpu=30.9 | — | max_bs=9  TPOT=30.16ms  tok/s/gpu=298.4 | max_bs=8  TPOT=49.76ms  tok/s/gpu=160.8 | max_bs=26  TPOT=41.77ms  tok/s/gpu=622.4 | max_bs=6  TPOT=48.42ms  tok/s/gpu=123.9 | max_bs=14  TPOT=31.51ms  tok/s/gpu=444.3 |

## 大类耗时对比

| 算子大类 | h20 | l20 | h800_sxm | h20_96gb | mi355x | b200_sxm | gb200 | gb300 | h100_sxm | b300_sxm | rtx5090 | ascend_950pr | ppu_m890p | h200_sxm | rtx4090_48gb | rtx4090 | ppu_m530 | rtx_pro_6000 | mi308x | rtx_pro_5000 | ppu_m890l | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 25.591 ms | 7.143 ms | 12.896 ms | 15.053 ms | 34.717 ms | 20.830 ms | 23.145 ms | 35.488 ms | 12.896 ms | 34.717 ms | 3.429 ms | 19.287 ms | 41.751 ms | 21.859 ms | 6.123 ms | 6.124 ms | 23.145 ms | 30.917 ms | 30.277 ms | 27.553 ms | 25.414 ms | -18.447 ms | 0.28× |
| MoE 计算 | 6.964 ms | 16.439 ms | 8.494 ms | 6.947 ms | 2.026 ms | 2.014 ms | 0.270 ms | 0.281 ms | 8.494 ms | 2.026 ms | 4.438 ms | 19.977 ms | 0.624 ms | 5.948 ms | 14.090 ms | 14.090 ms | 0.852 ms | 10.026 ms | 5.403 ms | 11.905 ms | 0.609 ms | +9.475 ms | 2.36× |
| GEMM | 1.977 ms | 9.316 ms | 2.409 ms | 1.971 ms | 0.653 ms | 0.647 ms | 0.648 ms | 0.653 ms | 2.409 ms | 0.653 ms | 2.842 ms | 3.204 ms | 1.521 ms | 1.689 ms | 7.985 ms | 7.985 ms | 2.140 ms | 3.214 ms | 1.535 ms | 3.816 ms | 1.514 ms | +7.339 ms | 4.71× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.171 ms | 4.195 ms | 4.140 ms | 4.002 ms | 4.865 ms | 4.086 ms | 4.122 ms | 4.316 ms | 3.929 ms | 4.304 ms | 3.986 ms | 4.200 ms | 4.073 ms | 4.171 ms | 4.148 ms | 4.148 ms | 4.005 ms | 5.572 ms | 4.526 ms | 5.119 ms | 3.950 ms | +0.024 ms | 1.01× |
| Elementwise / Norm | 0.026 ms | 0.007 ms | 0.013 ms | 0.015 ms | 0.035 ms | 0.021 ms | 0.023 ms | 0.035 ms | 0.013 ms | 0.035 ms | 0.003 ms | 0.019 ms | 0.042 ms | 0.022 ms | 0.006 ms | 0.006 ms | 0.023 ms | 0.031 ms | 0.030 ms | 0.028 ms | 0.025 ms | -0.018 ms | 0.28× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`l20` 单卡吞吐(tokens/s/gpu)= **27.0**,`h20` = **439.0**,后者高 **16.29×**。问:为什么 `l20` 吞吐更低?

### 第一步:`l20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `l20` 的 TPOT?

| 算子大类 | `l20` ms(占比) | `h20` ms(占比) |
|---|---|---|
| MoE 计算 | 16.439  (44.3%) | 6.964  (18.0%) |
| GEMM | 9.316  (25.1%) | 1.977  (5.1%) |
| Attention | 7.143  (19.3%) | 25.591  (66.1%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.195  (11.3%) | 4.171  (10.8%) |

### 第三步:根因 —— 哪个硬件轴让 `l20` 受限?

- **MoE 计算**(`l20` 耗 **16.44 ms**,占 44%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `l20` 此轴 = 4.100e+12,`h20` = 8.640e+11(差 **0.21×**)。  若 `l20` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 78.01 ms(省 -61.57 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`l20` 耗 **9.32 ms**,占 25%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `l20` 此轴 = 4.100e+12,`h20` = 8.640e+11(差 **0.21×**)。  若 `l20` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 44.21 ms(省 -34.89 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`l20` 耗 **7.14 ms**,占 19%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `l20` 此轴 = 4.100e+12,`h20` = 8.640e+11(差 **0.21×**)。  若 `l20` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 33.90 ms(省 -26.75 ms),TPOT 放松后 max batch 才能拉大。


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

- **每个 DP rank 最大 batch**:**17**
- **全局 batch**(DP=1 × per-DP):**17**

### 在 max_bs=17 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 38.727 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.82 |
| **tokens/s/gpu(单卡吞吐)** | **439.0** |
| tokens/s(整集群 / 单 decode worker) | 3511.7 |
| seq/s(请求速率) | 17.647 |
| seq/s/gpu | 2.2060 |

### 在 max_bs=17 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 97.84 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **136.07** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=17 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=17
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
| 单 decode step 延时(= TPOT) | **38.727 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.728 ms |
| TPOT(decode 平均每 token) | 38.727 ms |
| tokens/s/gpu | 439.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 18.062 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 34.557 ms |
| MFU(Σ sol_math / 每步实测) | 46.64% |
| MBU(Σ sol_mem / 每步实测)  | 89.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 97.84 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **136.07** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25.591 | 66.1% | 8 |
| MoE 计算 | 6.964 | 18.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.171 | 10.8% | 8 |
| GEMM | 1.977 | 5.1% | 32 |
| Elementwise / Norm | 0.026 | 0.1% | 24 |
| **合计** | **38.728** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 37.100 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.95 |
| **tokens/s/gpu(单卡吞吐)** | **27.0** |
| tokens/s(整集群 / 单 decode worker) | 215.6 |
| seq/s(请求速率) | 1.084 |
| seq/s/gpu | 0.1350 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 5.76 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **43.99** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **37.100 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.100 ms |
| TPOT(decode 平均每 token) | 37.100 ms |
| tokens/s/gpu | 27.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.701 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 32.906 ms |
| MFU(Σ sol_math / 每步实测) | 12.67% |
| MBU(Σ sol_mem / 每步实测)  | 88.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.76 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.99** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 16.439 | 44.3% | 8 |
| GEMM | 9.316 | 25.1% | 32 |
| Attention | 7.143 | 19.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.195 | 11.3% | 8 |
| Elementwise / Norm | 0.007 | 0.0% | 24 |
| **合计** | **37.100** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**7**
- **全局 batch**(DP=1 × per-DP):**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 27.953 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 35.77 |
| **tokens/s/gpu(单卡吞吐)** | **250.4** |
| tokens/s(整集群 / 单 decode worker) | 2003.4 |
| seq/s(请求速率) | 10.067 |
| seq/s/gpu | 1.2580 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 40.29 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **78.52** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=7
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
| 单 decode step 延时(= TPOT) | **27.953 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 27.953 ms |
| TPOT(decode 平均每 token) | 27.953 ms |
| tokens/s/gpu | 250.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.996 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.812 ms |
| MFU(Σ sol_math / 每步实测) | 17.87% |
| MBU(Σ sol_mem / 每步实测)  | 85.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 40.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **78.52** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 12.896 | 46.1% | 8 |
| MoE 计算 | 8.494 | 30.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.140 | 14.8% | 8 |
| GEMM | 2.409 | 8.6% | 32 |
| Elementwise / Norm | 0.013 | 0.0% | 24 |
| **合计** | **27.953** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**10**
- **全局 batch**(DP=1 × per-DP):**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 27.988 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 35.73 |
| **tokens/s/gpu(单卡吞吐)** | **357.3** |
| tokens/s(整集群 / 单 decode worker) | 2858.4 |
| seq/s(请求速率) | 14.364 |
| seq/s/gpu | 1.7950 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 57.55 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.78** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=10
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
| 单 decode step 延时(= TPOT) | **27.988 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 27.988 ms |
| TPOT(decode 平均每 token) | 27.988 ms |
| tokens/s/gpu | 357.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12.173 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.987 ms |
| MFU(Σ sol_math / 每步实测) | 43.49% |
| MBU(Σ sol_mem / 每步实测)  | 85.70% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 57.55 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.78** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 15.053 | 53.8% | 8 |
| MoE 计算 | 6.947 | 24.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.002 | 14.3% | 8 |
| GEMM | 1.971 | 7.0% | 32 |
| Elementwise / Norm | 0.015 | 0.1% | 24 |
| **合计** | **27.988** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**45**
- **全局 batch**(DP=1 × per-DP):**45**

### 在 max_bs=45 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 42.296 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.64 |
| **tokens/s/gpu(单卡吞吐)** | **1063.9** |
| tokens/s(整集群 / 单 decode worker) | 8511.5 |
| seq/s(请求速率) | 42.771 |
| seq/s/gpu | 5.3460 |

### 在 max_bs=45 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 258.99 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **282.92** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=45 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=45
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
| 单 decode step 延时(= TPOT) | **42.296 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 42.296 ms |
| TPOT(decode 平均每 token) | 42.296 ms |
| tokens/s/gpu | 1063.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.841 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.431 ms |
| MFU(Σ sol_math / 每步实测) | 16.17% |
| MBU(Σ sol_mem / 每步实测)  | 88.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 258.99 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **282.92** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.717 | 82.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.865 | 11.5% | 8 |
| MoE 计算 | 2.026 | 4.8% | 8 |
| GEMM | 0.653 | 1.5% | 32 |
| Elementwise / Norm | 0.035 | 0.1% | 24 |
| **合计** | **42.296** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**27**
- **全局 batch**(DP=1 × per-DP):**27**

### 在 max_bs=27 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 27.599 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 36.23 |
| **tokens/s/gpu(单卡吞吐)** | **978.3** |
| tokens/s(整集群 / 单 decode worker) | 7826.5 |
| seq/s(请求速率) | 39.329 |
| seq/s/gpu | 4.9160 |

### 在 max_bs=27 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 155.39 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.33** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=27 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=27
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
| 单 decode step 延时(= TPOT) | **27.599 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 27.599 ms |
| TPOT(decode 平均每 token) | 27.599 ms |
| tokens/s/gpu | 978.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.412 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.513 ms |
| MFU(Σ sol_math / 每步实测) | 19.61% |
| MBU(Σ sol_mem / 每步实测)  | 85.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 155.39 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.33** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 20.830 | 75.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.086 | 14.8% | 8 |
| MoE 计算 | 2.014 | 7.3% | 8 |
| GEMM | 0.647 | 2.3% | 32 |
| Elementwise / Norm | 0.021 | 0.1% | 24 |
| **合计** | **27.599** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**30**
- **全局 batch**(DP=1 × per-DP):**30**

### 在 max_bs=30 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 28.208 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 35.45 |
| **tokens/s/gpu(单卡吞吐)** | **1063.5** |
| tokens/s(整集群 / 单 decode worker) | 68065.5 |
| seq/s(请求速率) | 342.038 |
| seq/s/gpu | 5.3440 |

### 在 max_bs=30 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 172.66 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **183.58** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=30 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=30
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
| 单 decode step 延时(= TPOT) | **28.208 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 28.208 ms |
| TPOT(decode 平均每 token) | 28.208 ms |
| tokens/s/gpu | 1063.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.448 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.086 ms |
| MFU(Σ sol_math / 每步实测) | 19.31% |
| MBU(Σ sol_mem / 每步实测)  | 85.39% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 172.66 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **183.58** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.145 | 82.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.122 | 14.6% | 8 |
| GEMM | 0.648 | 2.3% | 32 |
| MoE 计算 | 0.270 | 1.0% | 8 |
| Elementwise / Norm | 0.023 | 0.1% | 24 |
| **合计** | **28.208** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**46**
- **全局 batch**(DP=1 × per-DP):**46**

### 在 max_bs=46 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.773 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.53 |
| **tokens/s/gpu(单卡吞吐)** | **1128.2** |
| tokens/s(整集群 / 单 decode worker) | 72204.4 |
| seq/s(请求速率) | 362.836 |
| seq/s/gpu | 5.6690 |

### 在 max_bs=46 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 264.74 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **275.66** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=46 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=46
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
| 单 decode step 延时(= TPOT) | **40.773 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.773 ms |
| TPOT(decode 平均每 token) | 40.773 ms |
| tokens/s/gpu | 1128.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.285 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.458 ms |
| MFU(Σ sol_math / 每步实测) | 15.41% |
| MBU(Σ sol_mem / 每步实测)  | 89.42% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 264.74 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **275.66** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.488 | 87.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.316 | 10.6% | 8 |
| GEMM | 0.653 | 1.6% | 32 |
| MoE 计算 | 0.281 | 0.7% | 8 |
| Elementwise / Norm | 0.035 | 0.1% | 24 |
| **合计** | **40.773** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**7**
- **全局 batch**(DP=1 × per-DP):**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 27.741 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 36.05 |
| **tokens/s/gpu(单卡吞吐)** | **252.3** |
| tokens/s(整集群 / 单 decode worker) | 2018.7 |
| seq/s(请求速率) | 10.144 |
| seq/s/gpu | 1.2680 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 40.29 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **78.52** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=7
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
| 单 decode step 延时(= TPOT) | **27.741 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 27.741 ms |
| TPOT(decode 平均每 token) | 27.741 ms |
| tokens/s/gpu | 252.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.785 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.812 ms |
| MFU(Σ sol_math / 每步实测) | 17.25% |
| MBU(Σ sol_mem / 每步实测)  | 85.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 40.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **78.52** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 12.896 | 46.5% | 8 |
| MoE 计算 | 8.494 | 30.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.929 | 14.2% | 8 |
| GEMM | 2.409 | 8.7% | 32 |
| Elementwise / Norm | 0.013 | 0.0% | 24 |
| **合计** | **27.741** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**45**
- **全局 batch**(DP=1 × per-DP):**45**

### 在 max_bs=45 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 41.734 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.96 |
| **tokens/s/gpu(单卡吞吐)** | **1078.2** |
| tokens/s(整集群 / 单 decode worker) | 8626.0 |
| seq/s(请求速率) | 43.347 |
| seq/s/gpu | 5.4180 |

### 在 max_bs=45 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 258.99 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **282.92** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=45 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=45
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
| 单 decode step 延时(= TPOT) | **41.734 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 41.735 ms |
| TPOT(decode 平均每 token) | 41.734 ms |
| tokens/s/gpu | 1078.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.448 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.431 ms |
| MFU(Σ sol_math / 每步实测) | 15.45% |
| MBU(Σ sol_mem / 每步实测)  | 89.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 258.99 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **282.92** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.717 | 83.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.304 | 10.3% | 8 |
| MoE 计算 | 2.026 | 4.9% | 8 |
| GEMM | 0.653 | 1.6% | 32 |
| Elementwise / Norm | 0.035 | 0.1% | 24 |
| **合计** | **41.735** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 14.699 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 68.03 |
| **tokens/s/gpu(单卡吞吐)** | **68.0** |
| tokens/s(整集群 / 单 decode worker) | 544.2 |
| seq/s(请求速率) | 2.735 |
| seq/s/gpu | 0.3420 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 5.76 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **29.69** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **14.699 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.699 ms |
| TPOT(decode 平均每 token) | 14.699 ms |
| tokens/s/gpu | 68.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.250 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.713 ms |
| MFU(Σ sol_math / 每步实测) | 28.91% |
| MBU(Σ sol_mem / 每步实测)  | 72.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 5.76 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **29.69** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 4.438 | 30.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.986 | 27.1% | 8 |
| Attention | 3.429 | 23.3% | 8 |
| GEMM | 2.842 | 19.3% | 32 |
| Elementwise / Norm | 0.003 | 0.0% | 24 |
| **合计** | **14.699** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**5**
- **全局 batch**(DP=1 × per-DP):**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 46.686 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.42 |
| **tokens/s/gpu(单卡吞吐)** | **107.1** |
| tokens/s(整集群 / 单 decode worker) | 428.4 |
| seq/s(请求速率) | 2.153 |
| seq/s/gpu | 0.5380 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.50 |
| KV cache         | 28.78 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **67.58** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=64000, OSL=200, BS=5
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
| 单 decode step 延时(= TPOT) | **46.686 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 46.687 ms |
| TPOT(decode 平均每 token) | 46.686 ms |
| tokens/s/gpu | 107.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.580 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 42.487 ms |
| MFU(Σ sol_math / 每步实测) | 11.95% |
| MBU(Σ sol_mem / 每步实测)  | 91.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.50 |
| KV cache          | 28.78 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **67.58** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 19.977 | 42.8% | 8 |
| Attention | 19.287 | 41.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.200 | 9.0% | 8 |
| GEMM | 3.204 | 6.9% | 32 |
| Elementwise / Norm | 0.019 | 0.0% | 24 |
| **合计** | **46.687** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**23**
- **全局 batch**(DP=1 × per-DP):**23**

### 在 max_bs=23 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.009 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.83 |
| **tokens/s/gpu(单卡吞吐)** | **479.1** |
| tokens/s(整集群 / 单 decode worker) | 30660.8 |
| seq/s(请求速率) | 154.074 |
| seq/s/gpu | 2.4070 |

### 在 max_bs=23 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 132.37 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **143.29** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=23 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=23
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
| 单 decode step 延时(= TPOT) | **48.009 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.010 ms |
| TPOT(decode 平均每 token) | 48.009 ms |
| tokens/s/gpu | 479.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 10.196 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 43.937 ms |
| MFU(Σ sol_math / 每步实测) | 21.24% |
| MBU(Σ sol_mem / 每步实测)  | 91.52% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 132.37 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.29** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 41.751 | 87.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.073 | 8.5% | 8 |
| GEMM | 1.521 | 3.2% | 32 |
| MoE 计算 | 0.624 | 1.3% | 8 |
| Elementwise / Norm | 0.042 | 0.1% | 24 |
| **合计** | **48.010** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**17**
- **全局 batch**(DP=1 × per-DP):**17**

### 在 max_bs=17 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 33.688 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 29.68 |
| **tokens/s/gpu(单卡吞吐)** | **504.6** |
| tokens/s(整集群 / 单 decode worker) | 4037.1 |
| seq/s(请求速率) | 20.287 |
| seq/s/gpu | 2.5360 |

### 在 max_bs=17 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 97.84 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **136.07** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=17 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=17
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
| 单 decode step 延时(= TPOT) | **33.688 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 33.688 ms |
| TPOT(decode 平均每 token) | 33.688 ms |
| tokens/s/gpu | 504.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.250 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.517 ms |
| MFU(Σ sol_math / 每步实测) | 18.55% |
| MBU(Σ sol_mem / 每步实测)  | 87.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 97.84 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **136.07** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 21.859 | 64.9% | 8 |
| MoE 计算 | 5.948 | 17.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.171 | 12.4% | 8 |
| GEMM | 1.689 | 5.0% | 32 |
| Elementwise / Norm | 0.022 | 0.1% | 24 |
| **合计** | **33.688** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 32.353 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 30.91 |
| **tokens/s/gpu(单卡吞吐)** | **30.9** |
| tokens/s(整集群 / 单 decode worker) | 247.3 |
| seq/s(请求速率) | 1.243 |
| seq/s/gpu | 0.1550 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 5.76 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **43.99** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **32.353 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 32.353 ms |
| TPOT(decode 平均每 token) | 32.353 ms |
| tokens/s/gpu | 30.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.514 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.205 ms |
| MFU(Σ sol_math / 每步实测) | 13.95% |
| MBU(Σ sol_mem / 每步实测)  | 87.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.76 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.99** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 14.090 | 43.6% | 8 |
| GEMM | 7.985 | 24.7% | 32 |
| Attention | 6.123 | 18.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.148 | 12.8% | 8 |
| Elementwise / Norm | 0.006 | 0.0% | 24 |
| **合计** | **32.353** | 100.0% | 80 |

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
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **32.353 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 32.354 ms |
| TPOT(decode 平均每 token) | 32.353 ms |
| tokens/s/gpu | 30.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.514 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.206 ms |
| MFU(Σ sol_math / 每步实测) | 13.95% |
| MBU(Σ sol_mem / 每步实测)  | 87.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.76 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.99** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 14.090 | 43.6% | 7 |
| GEMM | 7.985 | 24.7% | 28 |
| Attention | 6.124 | 18.9% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.148 | 12.8% | 7 |
| Elementwise / Norm | 0.006 | 0.0% | 21 |
| **合计** | **32.354** | 100.0% | 70 |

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
| 实测 TPOT | 30.164 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 33.15 |
| **tokens/s/gpu(单卡吞吐)** | **298.4** |
| tokens/s(整集群 / 单 decode worker) | 19095.7 |
| seq/s(请求速率) | 95.958 |
| seq/s/gpu | 1.4990 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 51.80 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **62.72** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **30.164 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.164 ms |
| TPOT(decode 平均每 token) | 30.164 ms |
| tokens/s/gpu | 298.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.055 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.159 ms |
| MFU(Σ sol_math / 每步实测) | 26.70% |
| MBU(Σ sol_mem / 每步实测)  | 86.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 51.80 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **62.72** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.145 | 76.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.005 | 13.3% | 8 |
| GEMM | 2.140 | 7.1% | 32 |
| MoE 计算 | 0.852 | 2.8% | 8 |
| Elementwise / Norm | 0.023 | 0.1% | 24 |
| **合计** | **30.164** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**8**
- **全局 batch**(DP=1 × per-DP):**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.760 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.10 |
| **tokens/s/gpu(单卡吞吐)** | **160.8** |
| tokens/s(整集群 / 单 decode worker) | 1286.2 |
| seq/s(请求速率) | 6.463 |
| seq/s/gpu | 0.8080 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 46.04 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **69.98** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=8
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
| 单 decode step 延时(= TPOT) | **49.760 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.760 ms |
| TPOT(decode 平均每 token) | 49.760 ms |
| tokens/s/gpu | 160.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.341 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 44.188 ms |
| MFU(Σ sol_math / 每步实测) | 14.75% |
| MBU(Σ sol_mem / 每步实测)  | 88.80% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 46.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **69.98** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30.917 | 62.1% | 8 |
| MoE 计算 | 10.026 | 20.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.572 | 11.2% | 8 |
| GEMM | 3.214 | 6.5% | 32 |
| Elementwise / Norm | 0.031 | 0.1% | 24 |
| **合计** | **49.760** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**26**
- **全局 batch**(DP=1 × per-DP):**26**

### 在 max_bs=26 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 41.772 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.94 |
| **tokens/s/gpu(单卡吞吐)** | **622.4** |
| tokens/s(整集群 / 单 decode worker) | 4979.4 |
| seq/s(请求速率) | 25.022 |
| seq/s/gpu | 3.1280 |

### 在 max_bs=26 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 149.64 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **187.87** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=26 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=26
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
| 单 decode step 延时(= TPOT) | **41.772 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 41.772 ms |
| TPOT(decode 平均每 token) | 41.772 ms |
| tokens/s/gpu | 622.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 20.016 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.246 ms |
| MFU(Σ sol_math / 每步实测) | 47.92% |
| MBU(Σ sol_mem / 每步实测)  | 89.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 149.64 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **187.87** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30.277 | 72.5% | 8 |
| MoE 计算 | 5.403 | 12.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.526 | 10.8% | 8 |
| GEMM | 1.535 | 3.7% | 32 |
| Elementwise / Norm | 0.030 | 0.1% | 24 |
| **合计** | **41.772** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**6**
- **全局 batch**(DP=1 × per-DP):**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.420 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.65 |
| **tokens/s/gpu(单卡吞吐)** | **123.9** |
| tokens/s(整集群 / 单 decode worker) | 991.3 |
| seq/s(请求速率) | 4.982 |
| seq/s/gpu | 0.6230 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 34.53 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **58.47** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=6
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
| 单 decode step 延时(= TPOT) | **48.420 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.420 ms |
| TPOT(decode 平均每 token) | 48.420 ms |
| tokens/s/gpu | 123.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.534 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 43.301 ms |
| MFU(Σ sol_math / 每步实测) | 15.56% |
| MBU(Σ sol_mem / 每步实测)  | 89.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 34.53 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **58.47** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.553 | 56.9% | 8 |
| MoE 计算 | 11.905 | 24.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.119 | 10.6% | 8 |
| GEMM | 3.816 | 7.9% | 32 |
| Elementwise / Norm | 0.028 | 0.1% | 24 |
| **合计** | **48.420** | 100.0% | 80 |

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
| 实测 TPOT | 31.513 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 31.73 |
| **tokens/s/gpu(单卡吞吐)** | **444.3** |
| tokens/s(整集群 / 单 decode worker) | 28433.1 |
| seq/s(请求速率) | 142.880 |
| seq/s/gpu | 2.2330 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 80.57 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **91.50** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **31.513 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 31.513 ms |
| TPOT(decode 平均每 token) | 31.513 ms |
| tokens/s/gpu | 444.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.989 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 27.562 ms |
| MFU(Σ sol_math / 每步实测) | 25.35% |
| MBU(Σ sol_mem / 每步实测)  | 87.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 80.57 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **91.50** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25.414 | 80.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.950 | 12.5% | 8 |
| GEMM | 1.514 | 4.8% | 32 |
| MoE 计算 | 0.609 | 1.9% | 8 |
| Elementwise / Norm | 0.025 | 0.1% | 24 |
| **合计** | **31.513** | 100.0% | 80 |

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

| 指标 | h20 | h20_96gb | h100_sxm | ascend_950pr | gb200 | rtx5090 | b300_sxm | b200_sxm | l20 | rtx4090 | h800_sxm | rtx_pro_5000 | gb300 | rtx_pro_6000 | ppu_m890p | ppu_m530 | mi355x | h200_sxm | mi308x | rtx4090_48gb | ppu_m890l | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 80 GiB | 128 GiB | 185 GiB | 32 GiB | 288 GiB | 180 GiB | 48 GiB | 24 GiB | 80 GiB | 72 GiB | 278 GiB | 96 GiB | 144 GiB | 64 GiB | 288 GiB | 141 GiB | 192 GiB | 48 GiB | 96 GiB | h20_96gb=0.68×, h100_sxm=0.57×, ascend_950pr=0.91×, gb200=1.31×, rtx5090=0.23×, b300_sxm=2.04×, b200_sxm=1.28×, l20=0.34×, rtx4090=0.17×, h800_sxm=0.57×, rtx_pro_5000=0.51×, gb300=1.97×, rtx_pro_6000=0.68×, ppu_m890p=1.02×, ppu_m530=0.45×, mi355x=2.04×, h200_sxm=1.00×, mi308x=1.36×, rtx4090_48gb=0.34×, ppu_m890l=0.68× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 3.4 TB/s | 1.6 TB/s | 8.0 TB/s | 1.8 TB/s | 8.0 TB/s | 8.0 TB/s | 0.9 TB/s | 1.0 TB/s | 3.4 TB/s | 1.3 TB/s | 8.0 TB/s | 1.6 TB/s | 3.4 TB/s | 2.4 TB/s | 8.0 TB/s | 4.8 TB/s | 5.3 TB/s | 1.0 TB/s | 3.4 TB/s | h20_96gb=1.00×, h100_sxm=0.82×, ascend_950pr=0.39×, gb200=1.95×, rtx5090=0.44×, b300_sxm=1.95×, b200_sxm=1.95×, l20=0.21×, rtx4090=0.25×, h800_sxm=0.82×, rtx_pro_5000=0.33×, gb300=1.95×, rtx_pro_6000=0.39×, ppu_m890p=0.83×, ppu_m530=0.59×, mi355x=1.95×, h200_sxm=1.17×, mi308x=1.29×, rtx4090_48gb=0.25×, ppu_m890l=0.83× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 989 TFLOPS | 425 TFLOPS | 2500 TFLOPS | 419 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 239 TFLOPS | 330 TFLOPS | 989 TFLOPS | 274 TFLOPS | 2500 TFLOPS | 468 TFLOPS | 415 TFLOPS | 246 TFLOPS | 2517 TFLOPS | 989 TFLOPS | 203 TFLOPS | 330 TFLOPS | 383 TFLOPS | h20_96gb=1.00×, h100_sxm=6.68×, ascend_950pr=2.87×, gb200=16.89×, rtx5090=2.83×, b300_sxm=15.20×, b200_sxm=15.20×, l20=1.61×, rtx4090=2.23×, h800_sxm=6.68×, rtx_pro_5000=1.85×, gb300=16.89×, rtx_pro_6000=3.16×, ppu_m890p=2.80×, ppu_m530=1.66×, mi355x=17.00×, h200_sxm=6.68×, mi308x=1.37×, rtx4090_48gb=2.23×, ppu_m890l=2.59× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 5000 TFLOPS | 838 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 478 TFLOPS | 661 TFLOPS | 1979 TFLOPS | 549 TFLOPS | 5000 TFLOPS | 1000 TFLOPS | 830 TFLOPS | 491 TFLOPS | 5033 TFLOPS | 1978 TFLOPS | 406 TFLOPS | 661 TFLOPS | 766 TFLOPS | h20_96gb=1.00×, h100_sxm=6.68×, ascend_950pr=2.70×, gb200=16.89×, rtx5090=2.83×, b300_sxm=15.20×, b200_sxm=15.20×, l20=1.61×, rtx4090=2.23×, h800_sxm=6.69×, rtx_pro_5000=1.85×, gb300=16.89×, rtx_pro_6000=3.38×, ppu_m890p=2.80×, ppu_m530=1.66×, mi355x=17.00×, h200_sxm=6.68×, mi308x=1.37×, rtx4090_48gb=2.23×, ppu_m890l=2.59× |
| FP4 TFLOPS | — | — | — | 1600 TFLOPS | 10000 TFLOPS | 1678 TFLOPS | 13125 TFLOPS | 9000 TFLOPS | — | — | — | 1098 TFLOPS | 15000 TFLOPS | 2000 TFLOPS | 1660 TFLOPS | 982 TFLOPS | 10066 TFLOPS | — | — | — | 1532 TFLOPS | h20_96gb=—, h100_sxm=—, ascend_950pr=—, gb200=—, rtx5090=—, b300_sxm=—, b200_sxm=—, l20=—, rtx4090=—, h800_sxm=—, rtx_pro_5000=—, gb300=—, rtx_pro_6000=—, ppu_m890p=—, ppu_m530=—, mi355x=—, h200_sxm=—, mi308x=—, rtx4090_48gb=—, ppu_m890l=— |
| TDP | 400 W | 500 W | 700 W | 600 W | 1200 W | 575 W | 1400 W | 1000 W | 275 W | 450 W | 700 W | 250 W | 1400 W | 600 W | 1000 W | 450 W | 750 W | 700 W | 650 W | 450 W | 850 W | h20_96gb=1.25×, h100_sxm=1.75×, ascend_950pr=1.50×, gb200=3.00×, rtx5090=1.44×, b300_sxm=3.50×, b200_sxm=2.50×, l20=0.69×, rtx4090=1.12×, h800_sxm=1.75×, rtx_pro_5000=0.62×, gb300=3.50×, rtx_pro_6000=1.50×, ppu_m890p=2.50×, ppu_m530=1.12×, mi355x=1.88×, h200_sxm=1.75×, mi308x=1.62×, rtx4090_48gb=1.12×, ppu_m890l=2.12× |
| SM 架构版本 | 90 | 90 | 90 | 0 | 100 | 100 | 103 | 100 | 89 | 89 | 90 | 100 | 103 | 100 | 0 | 0 | 0 | 90 | 0 | 89 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 64 | 64 | 8 | 8 | 8 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 450 GB/s | 150 GB/s | 900 GB/s | 48 GB/s | 900 GB/s | 900 GB/s | 25 GB/s | 28 GB/s | 200 GB/s | 48 GB/s | 900 GB/s | 48 GB/s | 800 GB/s | 400 GB/s | 538 GB/s | 450 GB/s | 448 GB/s | 28 GB/s | 800 GB/s | h20_96gb=1.00×, h100_sxm=1.00×, ascend_950pr=0.33×, gb200=2.00×, rtx5090=0.11×, b300_sxm=2.00×, b200_sxm=2.00×, l20=0.06×, rtx4090=0.06×, h800_sxm=0.44×, rtx_pro_5000=0.11×, gb300=2.00×, rtx_pro_6000=0.11×, ppu_m890p=1.78×, ppu_m530=0.89×, mi355x=1.19×, h200_sxm=1.00×, mi308x=1.00×, rtx4090_48gb=0.06×, ppu_m890l=1.78× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 800 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | h20_96gb=1.00×, h100_sxm=1.00×, ascend_950pr=1.00×, gb200=18.00×, rtx5090=1.00×, b300_sxm=2.00×, b200_sxm=2.00×, l20=1.00×, rtx4090=1.00×, h800_sxm=1.00×, rtx_pro_5000=1.00×, gb300=18.00×, rtx_pro_6000=1.00×, ppu_m890p=16.00×, ppu_m530=8.00×, mi355x=1.00×, h200_sxm=1.00×, mi308x=1.00×, rtx4090_48gb=1.00×, ppu_m890l=16.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | nvswitch | nvswitch | pcie | pcie | nvswitch | pcie | nvswitch | pcie | icn_switch | icn_switch | fullmesh | nvswitch | fullmesh | pcie | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | h20_96gb=1.00×, h100_sxm=1.00×, ascend_950pr=1.00×, gb200=1.00×, rtx5090=1.00×, b300_sxm=2.00×, b200_sxm=2.00×, l20=0.50×, rtx4090=0.50×, h800_sxm=1.00×, rtx_pro_5000=1.00×, gb300=1.00×, rtx_pro_6000=1.00×, ppu_m890p=2.00×, ppu_m530=2.00×, mi355x=1.00×, h200_sxm=1.00×, mi308x=1.00×, rtx4090_48gb=0.50×, ppu_m890l=2.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | h100_sxm | ascend_950pr | gb200 | rtx5090 | b300_sxm | b200_sxm | l20 | rtx4090 | h800_sxm | rtx_pro_5000 | gb300 | rtx_pro_6000 | ppu_m890p | ppu_m530 | mi355x | h200_sxm | mi308x | rtx4090_48gb | ppu_m890l | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **112** | **112** | **110** | **23** | **430** | **21** | **415** | **414** | **1** | **1** | **101** | **25** | **436** | **30** | **189** | **123** | **324** | **198** | **139** | **1** | **187** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 896 | 896 | 880 | 92 | 27520 | 168 | 3320 | 3312 | 8 | 8 | 808 | 200 | 27904 | 240 | 12096 | 7872 | 2592 | 1584 | 1112 | 8 | 11968 | — |
| 单 decode step 延时(= TPOT) | 49.695 ms | 49.695 ms | 45.472 ms | 49.866 ms | 49.991 ms | 39.636 ms | 49.979 ms | 49.984 ms | 43.143 ms | 38.837 ms | 49.741 ms | 49.973 ms | 49.984 ms | 49.226 ms | 49.830 ms | 49.871 ms | 49.959 ms | 49.991 ms | 49.924 ms | 38.838 ms | 49.959 ms | h20_96gb=1.00×, h100_sxm=0.92×, ascend_950pr=1.00×, gb200=1.01×, rtx5090=0.80×, b300_sxm=1.01×, b200_sxm=1.01×, l20=0.87×, rtx4090=0.78×, h800_sxm=1.00×, rtx_pro_5000=1.01×, gb300=1.01×, rtx_pro_6000=0.99×, ppu_m890p=1.00×, ppu_m530=1.00×, mi355x=1.01×, h200_sxm=1.01×, mi308x=1.00×, rtx4090_48gb=0.78×, ppu_m890l=1.01×  (越低越好) |
| tokens/s/gpu | 2253.760 | 2253.760 | 2419.060 | 461.233 | 8601.546 | 529.823 | 8303.487 | 8282.617 | 23.179 | 25.749 | 2030.517 | 500.267 | 8722.738 | 609.429 | 3792.903 | 2466.353 | 6485.381 | 3960.741 | 2784.255 | 25.748 | 3743.090 | h20_96gb=1.00×, h100_sxm=1.07×, ascend_950pr=0.20×, gb200=3.82×, rtx5090=0.24×, b300_sxm=3.68×, b200_sxm=3.68×, l20=0.01×, rtx4090=0.01×, h800_sxm=0.90×, rtx_pro_5000=0.22×, gb300=3.87×, rtx_pro_6000=0.27×, ppu_m890p=1.68×, ppu_m530=1.09×, mi355x=2.88×, h200_sxm=1.76×, mi308x=1.24×, rtx4090_48gb=0.01×, ppu_m890l=1.66×  (越高越好) |
| Σ sol_math(SDK 口径) | 28.059 ms | 28.059 ms | 9.591 ms | 6.820 ms | 12.065 ms | 9.422 ms | 11.503 ms | 12.089 ms | 4.314 ms | 4.235 ms | 12.163 ms | 11.070 ms | 11.573 ms | 11.645 ms | 14.565 ms | 16.163 ms | 14.046 ms | 14.256 ms | 27.394 ms | 4.235 ms | 15.132 ms | h20_96gb=1.00×, h100_sxm=0.34×, ascend_950pr=0.24×, gb200=0.43×, rtx5090=0.34×, b300_sxm=0.41×, b200_sxm=0.43×, l20=0.15×, rtx4090=0.15×, h800_sxm=0.43×, rtx_pro_5000=0.39×, gb300=0.41×, rtx_pro_6000=0.42×, ppu_m890p=0.52×, ppu_m530=0.58×, mi355x=0.50×, h200_sxm=0.51×, mi308x=0.98×, rtx4090_48gb=0.15×, ppu_m890l=0.54×  (越低越好) |
| Σ sol_mem(SDK 口径) | 20.245 ms | 20.245 ms | 24.530 ms | 29.057 ms | 22.957 ms | 16.502 ms | 23.933 ms | 23.882 ms | 26.221 ms | 22.476 ms | 23.413 ms | 23.322 ms | 23.265 ms | 20.913 ms | 24.914 ms | 24.004 ms | 19.263 ms | 24.743 ms | 17.780 ms | 22.475 ms | 24.672 ms | h20_96gb=1.00×, h100_sxm=1.21×, ascend_950pr=1.44×, gb200=1.13×, rtx5090=0.82×, b300_sxm=1.18×, b200_sxm=1.18×, l20=1.30×, rtx4090=1.11×, h800_sxm=1.16×, rtx_pro_5000=1.15×, gb300=1.15×, rtx_pro_6000=1.03×, ppu_m890p=1.23×, ppu_m530=1.19×, mi355x=0.95×, h200_sxm=1.22×, mi308x=0.88×, rtx4090_48gb=1.11×, ppu_m890l=1.22×  (越低越好) |
| MFU | 56.46 % | 56.46 % | 21.09 % | 13.68 % | 24.13 % | 23.77 % | 23.01 % | 24.18 % | 10.00 % | 10.90 % | 24.45 % | 22.15 % | 23.15 % | 23.66 % | 29.23 % | 32.41 % | 28.11 % | 28.52 % | 54.87 % | 10.90 % | 30.29 % | h20_96gb=1.00×, h100_sxm=0.37×, ascend_950pr=0.24×, gb200=0.43×, rtx5090=0.42×, b300_sxm=0.41×, b200_sxm=0.43×, l20=0.18×, rtx4090=0.19×, h800_sxm=0.43×, rtx_pro_5000=0.39×, gb300=0.41×, rtx_pro_6000=0.42×, ppu_m890p=0.52×, ppu_m530=0.57×, mi355x=0.50×, h200_sxm=0.51×, mi308x=0.97×, rtx4090_48gb=0.19×, ppu_m890l=0.54×  (越高越好) |
| MBU | 40.74 % | 40.74 % | 53.94 % | 58.27 % | 45.92 % | 41.63 % | 47.88 % | 47.78 % | 60.78 % | 57.87 % | 47.07 % | 46.67 % | 46.54 % | 42.48 % | 49.99 % | 48.13 % | 38.56 % | 49.49 % | 35.61 % | 57.87 % | 49.38 % | h20_96gb=1.00×, h100_sxm=1.32×, ascend_950pr=1.43×, gb200=1.13×, rtx5090=1.02×, b300_sxm=1.18×, b200_sxm=1.17×, l20=1.49×, rtx4090=1.42×, h800_sxm=1.16×, rtx_pro_5000=1.15×, gb300=1.14×, rtx_pro_6000=1.04×, ppu_m890p=1.23×, ppu_m530=1.18×, mi355x=0.95×, h200_sxm=1.21×, mi308x=0.87×, rtx4090_48gb=1.42×, ppu_m890l=1.21×  (越高越好) |
| 显存合计 / 容量 | 80.4 / 141 GiB (✅) | 80.4 / 96 GiB (✅) | 79.6 / 80 GiB (✅) | 47.5 / 128 GiB (✅) | 172.9 / 185 GiB (✅) | 31.8 / 32 GiB (✅) | 180.3 / 288 GiB (✅) | 179.9 / 180 GiB (✅) | 38.6 / 48 GiB (✅) | 38.6 / 24 GiB (❌ OOM) | 76.3 / 80 GiB (✅) | 33.3 / 72 GiB (✅) | 175.2 / 278 GiB (✅) | 35.2 / 96 GiB (✅) | 82.1 / 144 GiB (✅) | 57.2 / 64 GiB (✅) | 146.0 / 288 GiB (✅) | 112.8 / 141 GiB (✅) | 90.6 / 192 GiB (✅) | 38.6 / 48 GiB (✅) | 81.3 / 96 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | h100_sxm | ascend_950pr | gb200 | rtx5090 | b300_sxm | b200_sxm | l20 | rtx4090 | h800_sxm | rtx_pro_5000 | gb300 | rtx_pro_6000 | ppu_m890p | ppu_m530 | mi355x | h200_sxm | mi308x | rtx4090_48gb | ppu_m890l |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=112  TPOT=49.70ms  tok/s/gpu=2253.8 | max_bs=112  TPOT=49.70ms  tok/s/gpu=2253.8 | max_bs=110  TPOT=45.47ms  tok/s/gpu=2419.1 | max_bs=23  TPOT=49.87ms  tok/s/gpu=461.2 | max_bs=430  TPOT=49.99ms  tok/s/gpu=8601.5 | max_bs=21  TPOT=39.64ms  tok/s/gpu=529.8 | max_bs=415  TPOT=49.98ms  tok/s/gpu=8303.5 | max_bs=414  TPOT=49.98ms  tok/s/gpu=8282.6 | max_bs=1  TPOT=43.14ms  tok/s/gpu=23.2 | — | max_bs=101  TPOT=49.74ms  tok/s/gpu=2030.5 | max_bs=25  TPOT=49.97ms  tok/s/gpu=500.3 | max_bs=436  TPOT=49.98ms  tok/s/gpu=8722.7 | max_bs=30  TPOT=49.23ms  tok/s/gpu=609.4 | max_bs=189  TPOT=49.83ms  tok/s/gpu=3792.9 | max_bs=123  TPOT=49.87ms  tok/s/gpu=2466.4 | max_bs=324  TPOT=49.96ms  tok/s/gpu=6485.4 | max_bs=198  TPOT=49.99ms  tok/s/gpu=3960.7 | max_bs=139  TPOT=49.92ms  tok/s/gpu=2784.3 | max_bs=1  TPOT=38.84ms  tok/s/gpu=25.7 | max_bs=187  TPOT=49.96ms  tok/s/gpu=3743.1 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | h100_sxm | ascend_950pr | gb200 | rtx5090 | b300_sxm | b200_sxm | l20 | rtx4090 | h800_sxm | rtx_pro_5000 | gb300 | rtx_pro_6000 | ppu_m890p | ppu_m530 | mi355x | h200_sxm | mi308x | rtx4090_48gb | ppu_m890l | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 13.540 ms | 13.540 ms | 16.275 ms | 7.125 ms | 26.642 ms | 5.783 ms | 25.712 ms | 25.650 ms | 1.044 ms | 0.963 ms | 14.944 ms | 9.220 ms | 27.013 ms | 9.311 ms | 27.553 ms | 25.402 ms | 20.074 ms | 20.446 ms | 12.999 ms | 0.962 ms | 27.261 ms | 0.000 ms | 1.00× |
| MoE 计算 | 13.426 ms | 13.426 ms | 10.987 ms | 25.047 ms | 1.996 ms | 11.168 ms | 3.316 ms | 3.315 ms | 20.549 ms | 17.613 ms | 10.955 ms | 14.977 ms | 1.501 ms | 12.625 ms | 4.510 ms | 4.915 ms | 3.239 ms | 7.889 ms | 12.148 ms | 17.613 ms | 4.801 ms | 0.000 ms | 1.00× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12.931 ms | 12.931 ms | 12.835 ms | 11.568 ms | 17.908 ms | 17.032 ms | 17.546 ms | 17.522 ms | 8.390 ms | 8.297 ms | 18.500 ms | 18.844 ms | 18.053 ms | 21.109 ms | 12.657 ms | 14.206 ms | 23.435 ms | 17.087 ms | 15.712 ms | 8.297 ms | 12.602 ms | 0.000 ms | 1.00× |
| GEMM | 9.021 ms | 9.021 ms | 4.556 ms | 5.449 ms | 2.467 ms | 4.997 ms | 2.441 ms | 2.534 ms | 12.585 ms | 11.392 ms | 4.545 ms | 6.223 ms | 2.432 ms | 5.470 ms | 4.118 ms | 4.389 ms | 2.333 ms | 3.686 ms | 8.296 ms | 11.392 ms | 4.306 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 0.778 ms | 0.778 ms | 0.820 ms | 0.678 ms | 0.981 ms | 0.657 ms | 0.967 ms | 0.966 ms | 0.576 ms | 0.575 ms | 0.799 ms | 0.710 ms | 0.987 ms | 0.712 ms | 0.996 ms | 0.962 ms | 0.879 ms | 0.885 ms | 0.769 ms | 0.575 ms | 0.991 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **2253.8**,`h20_96gb` = **2253.8**,后者高 **1.00×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| Attention | 13.540  (27.2%) | 13.540  (27.2%) |
| MoE 计算 | 13.426  (27.0%) | 13.426  (27.0%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12.931  (26.0%) | 12.931  (26.0%) |
| GEMM | 9.021  (18.2%) | 9.021  (18.2%) |
| Elementwise / Norm | 0.778  (1.6%) | 0.778  (1.6%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **13.54 ms**,占 27%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 13.54 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **13.43 ms**,占 27%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 13.43 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **12.93 ms**,占 26%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 12.93 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**112**
- **全局 batch**(DP=1 × per-DP):**112**

### 在 max_bs=112 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.695 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.12 |
| **tokens/s/gpu(单卡吞吐)** | **2253.8** |
| tokens/s(整集群 / 单 decode worker) | 18030.1 |
| seq/s(请求速率) | 90.603 |
| seq/s/gpu | 11.3250 |

### 在 max_bs=112 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 42.17 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **80.40** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=112 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=112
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
| 单 decode step 延时(= TPOT) | **49.695 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.696 ms |
| TPOT(decode 平均每 token) | 49.695 ms |
| tokens/s/gpu | 2253.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 28.059 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 20.245 ms |
| MFU(Σ sol_math / 每步实测) | 56.46% |
| MBU(Σ sol_mem / 每步实测)  | 40.74% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 42.17 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **80.40** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13.540 | 27.2% | 8 |
| MoE 计算 | 13.426 | 27.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12.931 | 26.0% | 8 |
| GEMM | 9.021 | 18.2% | 32 |
| Elementwise / Norm | 0.778 | 1.6% | 24 |
| **合计** | **49.696** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0682317` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.217321` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.217321` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**112**
- **全局 batch**(DP=1 × per-DP):**112**

### 在 max_bs=112 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.695 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.12 |
| **tokens/s/gpu(单卡吞吐)** | **2253.8** |
| tokens/s(整集群 / 单 decode worker) | 18030.1 |
| seq/s(请求速率) | 90.603 |
| seq/s/gpu | 11.3250 |

### 在 max_bs=112 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 42.17 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **80.40** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=112 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=112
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
| 单 decode step 延时(= TPOT) | **49.695 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.696 ms |
| TPOT(decode 平均每 token) | 49.695 ms |
| tokens/s/gpu | 2253.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 28.059 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 20.245 ms |
| MFU(Σ sol_math / 每步实测) | 56.46% |
| MBU(Σ sol_mem / 每步实测)  | 40.74% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 42.17 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **80.40** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13.540 | 27.2% | 8 |
| MoE 计算 | 13.426 | 27.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12.931 | 26.0% | 8 |
| GEMM | 9.021 | 18.2% | 32 |
| Elementwise / Norm | 0.778 | 1.6% | 24 |
| **合计** | **49.696** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0682317` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.217321` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.217321` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**110**
- **全局 batch**(DP=1 × per-DP):**110**

### 在 max_bs=110 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 45.472 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.99 |
| **tokens/s/gpu(单卡吞吐)** | **2419.1** |
| tokens/s(整集群 / 单 decode worker) | 19352.5 |
| seq/s(请求速率) | 97.249 |
| seq/s/gpu | 12.1560 |

### 在 max_bs=110 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 41.42 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.65** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=110 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=110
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
| 单 decode step 延时(= TPOT) | **45.472 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 45.474 ms |
| TPOT(decode 平均每 token) | 45.472 ms |
| tokens/s/gpu | 2419.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9.591 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.530 ms |
| MFU(Σ sol_math / 每步实测) | 21.09% |
| MBU(Σ sol_mem / 每步实测)  | 53.94% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 41.42 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.65** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 16.275 | 35.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12.835 | 28.2% | 8 |
| MoE 计算 | 10.987 | 24.2% | 8 |
| GEMM | 4.556 | 10.0% | 32 |
| Elementwise / Norm | 0.820 | 1.8% | 24 |
| **合计** | **45.474** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.080627` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.247635` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.247635` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**23**
- **全局 batch**(DP=1 × per-DP):**23**

### 在 max_bs=23 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.866 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.05 |
| **tokens/s/gpu(单卡吞吐)** | **461.2** |
| tokens/s(整集群 / 单 decode worker) | 1844.9 |
| seq/s(请求速率) | 9.271 |
| seq/s/gpu | 2.3180 |

### 在 max_bs=23 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.50 |
| KV cache         | 8.66 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **47.47** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=23 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=200, BS=23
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
| 单 decode step 延时(= TPOT) | **49.866 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.867 ms |
| TPOT(decode 平均每 token) | 49.866 ms |
| tokens/s/gpu | 461.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.820 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.057 ms |
| MFU(Σ sol_math / 每步实测) | 13.68% |
| MBU(Σ sol_mem / 每步实测)  | 58.27% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.50 |
| KV cache          | 8.66 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.47** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 25.047 | 50.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 11.568 | 23.2% | 8 |
| Attention | 7.125 | 14.3% | 8 |
| GEMM | 5.449 | 10.9% | 32 |
| Elementwise / Norm | 0.678 | 1.4% | 24 |
| **合计** | **49.867** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0374174` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.131253` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.131253` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**430**
- **全局 batch**(DP=1 × per-DP):**430**

### 在 max_bs=430 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.991 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **8601.5** |
| tokens/s(整集群 / 单 decode worker) | 550498.9 |
| seq/s(请求速率) | 2766.326 |
| seq/s/gpu | 43.2240 |

### 在 max_bs=430 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 161.90 |
| 激活 activations | 0.21 |
| NCCL / 其他       | 4.20 |
| **合计**          | **172.93** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=430 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=430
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
| 单 decode step 延时(= TPOT) | **49.991 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.994 ms |
| TPOT(decode 平均每 token) | 49.991 ms |
| tokens/s/gpu | 8601.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12.065 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.957 ms |
| MFU(Σ sol_math / 每步实测) | 24.13% |
| MBU(Σ sol_mem / 每步实测)  | 45.92% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 161.90 |
| 激活 activations  | 0.21 |
| NCCL / 其他        | 4.20 |
| **合计**           | **172.93** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26.642 | 53.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 17.908 | 35.8% | 8 |
| GEMM | 2.467 | 4.9% | 32 |
| MoE 计算 | 1.996 | 4.0% | 8 |
| Elementwise / Norm | 0.981 | 2.0% | 24 |
| **合计** | **49.994** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.12402` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.338604` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.338604` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**21**
- **全局 batch**(DP=1 × per-DP):**21**

### 在 max_bs=21 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 39.636 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.23 |
| **tokens/s/gpu(单卡吞吐)** | **529.8** |
| tokens/s(整集群 / 单 decode worker) | 4238.6 |
| seq/s(请求速率) | 21.299 |
| seq/s/gpu | 2.6620 |

### 在 max_bs=21 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 7.91 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **31.84** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=21 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=21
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
| 单 decode step 延时(= TPOT) | **39.636 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 39.636 ms |
| TPOT(decode 平均每 token) | 39.636 ms |
| tokens/s/gpu | 529.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9.422 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16.502 ms |
| MFU(Σ sol_math / 每步实测) | 23.77% |
| MBU(Σ sol_mem / 每步实测)  | 41.63% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 7.91 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **31.84** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 17.032 | 43.0% | 8 |
| MoE 计算 | 11.168 | 28.2% | 8 |
| Attention | 5.783 | 14.6% | 8 |
| GEMM | 4.997 | 12.6% | 32 |
| Elementwise / Norm | 0.657 | 1.7% | 24 |
| **合计** | **39.636** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0306377` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.109922` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.109922` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**415**
- **全局 batch**(DP=1 × per-DP):**415**

### 在 max_bs=415 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.979 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.01 |
| **tokens/s/gpu(单卡吞吐)** | **8303.5** |
| tokens/s(整集群 / 单 decode worker) | 66427.9 |
| seq/s(请求速率) | 333.809 |
| seq/s/gpu | 41.7260 |

### 在 max_bs=415 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 156.25 |
| 激活 activations | 0.20 |
| NCCL / 其他       | 4.20 |
| **合计**          | **180.29** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=415 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=415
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
| 单 decode step 延时(= TPOT) | **49.979 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.982 ms |
| TPOT(decode 平均每 token) | 49.979 ms |
| tokens/s/gpu | 8303.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11.503 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.933 ms |
| MFU(Σ sol_math / 每步实测) | 23.01% |
| MBU(Σ sol_mem / 每步实测)  | 47.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 156.25 |
| 激活 activations  | 0.20 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.29** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25.712 | 51.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 17.546 | 35.1% | 8 |
| MoE 计算 | 3.316 | 6.6% | 8 |
| GEMM | 2.441 | 4.9% | 32 |
| Elementwise / Norm | 0.967 | 1.9% | 24 |
| **合计** | **49.982** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.120344` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.331689` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.331689` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**414**
- **全局 batch**(DP=1 × per-DP):**414**

### 在 max_bs=414 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.984 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.01 |
| **tokens/s/gpu(单卡吞吐)** | **8282.6** |
| tokens/s(整集群 / 单 decode worker) | 66260.9 |
| seq/s(请求速率) | 332.970 |
| seq/s/gpu | 41.6210 |

### 在 max_bs=414 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 155.88 |
| 激活 activations | 0.20 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.91** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=414 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=414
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
| 单 decode step 延时(= TPOT) | **49.984 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.987 ms |
| TPOT(decode 平均每 token) | 49.984 ms |
| tokens/s/gpu | 8282.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12.089 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.882 ms |
| MFU(Σ sol_math / 每步实测) | 24.18% |
| MBU(Σ sol_mem / 每步实测)  | 47.78% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 155.88 |
| 激活 activations  | 0.20 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.91** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25.650 | 51.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 17.522 | 35.1% | 8 |
| MoE 计算 | 3.315 | 6.6% | 8 |
| GEMM | 2.534 | 5.1% | 32 |
| Elementwise / Norm | 0.966 | 1.9% | 24 |
| **合计** | **49.987** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.120098` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.331221` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.331221` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 43.143 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.18 |
| **tokens/s/gpu(单卡吞吐)** | **23.2** |
| tokens/s(整集群 / 单 decode worker) | 185.4 |
| seq/s(请求速率) | 0.932 |
| seq/s/gpu | 0.1160 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 0.38 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **38.61** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **43.143 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 43.143 ms |
| TPOT(decode 平均每 token) | 43.143 ms |
| tokens/s/gpu | 23.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.314 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.221 ms |
| MFU(Σ sol_math / 每步实测) | 10.00% |
| MBU(Σ sol_mem / 每步实测)  | 60.78% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 0.38 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **38.61** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 20.549 | 47.6% | 8 |
| GEMM | 12.585 | 29.2% | 32 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.390 | 19.4% | 8 |
| Attention | 1.044 | 2.4% | 8 |
| Elementwise / Norm | 0.576 | 1.3% | 24 |
| **合计** | **43.143** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00314806` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0124453` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0124453` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **38.837 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.839 ms |
| TPOT(decode 平均每 token) | 38.837 ms |
| tokens/s/gpu | 25.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.235 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.476 ms |
| MFU(Σ sol_math / 每步实测) | 10.90% |
| MBU(Σ sol_mem / 每步实测)  | 57.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 0.38 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **38.61** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 17.613 | 45.3% | 7 |
| GEMM | 11.392 | 29.3% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.297 | 21.4% | 7 |
| Attention | 0.963 | 2.5% | 7 |
| Elementwise / Norm | 0.575 | 1.5% | 21 |
| **合计** | **38.839** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00269985` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0106912` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0106912` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**101**
- **全局 batch**(DP=1 × per-DP):**101**

### 在 max_bs=101 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.741 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.10 |
| **tokens/s/gpu(单卡吞吐)** | **2030.5** |
| tokens/s(整集群 / 单 decode worker) | 16244.1 |
| seq/s(请求速率) | 81.629 |
| seq/s/gpu | 10.2040 |

### 在 max_bs=101 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 38.03 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **76.26** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=101 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=101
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
| 单 decode step 延时(= TPOT) | **49.741 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.743 ms |
| TPOT(decode 平均每 token) | 49.741 ms |
| tokens/s/gpu | 2030.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12.163 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.413 ms |
| MFU(Σ sol_math / 每步实测) | 24.45% |
| MBU(Σ sol_mem / 每步实测)  | 47.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 38.03 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **76.26** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 18.500 | 37.2% | 8 |
| Attention | 14.944 | 30.0% | 8 |
| MoE 计算 | 10.955 | 22.0% | 8 |
| GEMM | 4.545 | 9.1% | 32 |
| Elementwise / Norm | 0.799 | 1.6% | 24 |
| **合计** | **49.743** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0746458` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.233282` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.233282` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**25**
- **全局 batch**(DP=1 × per-DP):**25**

### 在 max_bs=25 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.973 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.01 |
| **tokens/s/gpu(单卡吞吐)** | **500.3** |
| tokens/s(整集群 / 单 decode worker) | 4002.1 |
| seq/s(请求速率) | 20.111 |
| seq/s/gpu | 2.5140 |

### 在 max_bs=25 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 9.41 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **33.35** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=25 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=25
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
| 单 decode step 延时(= TPOT) | **49.973 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.974 ms |
| TPOT(decode 平均每 token) | 49.973 ms |
| tokens/s/gpu | 500.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11.070 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.322 ms |
| MFU(Σ sol_math / 每步实测) | 22.15% |
| MBU(Σ sol_mem / 每步实测)  | 46.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 9.41 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **33.35** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 18.844 | 37.7% | 8 |
| MoE 计算 | 14.977 | 30.0% | 8 |
| Attention | 9.220 | 18.4% | 8 |
| GEMM | 6.223 | 12.5% | 32 |
| Elementwise / Norm | 0.710 | 1.4% | 24 |
| **合计** | **49.974** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0477612` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.162025` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.162025` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**436**
- **全局 batch**(DP=1 × per-DP):**436**

### 在 max_bs=436 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.984 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.01 |
| **tokens/s/gpu(单卡吞吐)** | **8722.7** |
| tokens/s(整集群 / 单 decode worker) | 558255.2 |
| seq/s(请求速率) | 2805.303 |
| seq/s/gpu | 43.8330 |

### 在 max_bs=436 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 164.16 |
| 激活 activations | 0.21 |
| NCCL / 其他       | 4.20 |
| **合计**          | **175.19** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=436 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=436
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
| 单 decode step 延时(= TPOT) | **49.984 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.987 ms |
| TPOT(decode 平均每 token) | 49.984 ms |
| tokens/s/gpu | 8722.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11.573 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.265 ms |
| MFU(Σ sol_math / 每步实测) | 23.15% |
| MBU(Σ sol_mem / 每步实测)  | 46.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 164.16 |
| 激活 activations  | 0.21 |
| NCCL / 其他        | 4.20 |
| **合计**           | **175.19** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.013 | 54.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 18.053 | 36.1% | 8 |
| GEMM | 2.432 | 4.9% | 32 |
| MoE 计算 | 1.501 | 3.0% | 8 |
| Elementwise / Norm | 0.987 | 2.0% | 24 |
| **合计** | **49.987** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.125479` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.341312` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.341312` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**30**
- **全局 batch**(DP=1 × per-DP):**30**

### 在 max_bs=30 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.226 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.31 |
| **tokens/s/gpu(单卡吞吐)** | **609.4** |
| tokens/s(整集群 / 单 decode worker) | 4875.4 |
| seq/s(请求速率) | 24.500 |
| seq/s/gpu | 3.0620 |

### 在 max_bs=30 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 11.30 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **35.23** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=30 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=30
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
| 单 decode step 延时(= TPOT) | **49.226 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.227 ms |
| TPOT(decode 平均每 token) | 49.226 ms |
| tokens/s/gpu | 609.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11.645 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 20.913 ms |
| MFU(Σ sol_math / 每步实测) | 23.66% |
| MBU(Σ sol_mem / 每步实测)  | 42.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 11.30 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **35.23** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 21.109 | 42.9% | 8 |
| MoE 计算 | 12.625 | 25.6% | 8 |
| Attention | 9.311 | 18.9% | 8 |
| GEMM | 5.470 | 11.1% | 32 |
| Elementwise / Norm | 0.712 | 1.4% | 24 |
| **合计** | **49.227** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0482052` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.163301` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.163301` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**189**
- **全局 batch**(DP=1 × per-DP):**189**

### 在 max_bs=189 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.830 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.07 |
| **tokens/s/gpu(单卡吞吐)** | **3792.9** |
| tokens/s(整集群 / 单 decode worker) | 242745.8 |
| seq/s(请求速率) | 1219.828 |
| seq/s/gpu | 19.0600 |

### 在 max_bs=189 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 71.16 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **82.08** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=189 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=189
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
| 单 decode step 延时(= TPOT) | **49.830 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.833 ms |
| TPOT(decode 平均每 token) | 49.830 ms |
| tokens/s/gpu | 3792.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 14.565 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.914 ms |
| MFU(Σ sol_math / 每步实测) | 29.23% |
| MBU(Σ sol_mem / 每步实测)  | 49.99% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 71.16 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **82.08** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.553 | 55.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12.657 | 25.4% | 8 |
| MoE 计算 | 4.510 | 9.1% | 8 |
| GEMM | 4.118 | 8.3% | 32 |
| Elementwise / Norm | 0.996 | 2.0% | 24 |
| **合计** | **49.833** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.127585` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.345187` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.345187` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**123**
- **全局 batch**(DP=1 × per-DP):**123**

### 在 max_bs=123 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.871 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.05 |
| **tokens/s/gpu(单卡吞吐)** | **2466.4** |
| tokens/s(整集群 / 单 decode worker) | 157846.6 |
| seq/s(请求速率) | 793.199 |
| seq/s/gpu | 12.3940 |

### 在 max_bs=123 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 46.31 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **57.23** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=123 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=123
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
| 单 decode step 延时(= TPOT) | **49.871 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.874 ms |
| TPOT(decode 平均每 token) | 49.871 ms |
| tokens/s/gpu | 2466.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 16.163 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.004 ms |
| MFU(Σ sol_math / 每步实测) | 32.41% |
| MBU(Σ sol_mem / 每步实测)  | 48.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 46.31 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **57.23** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25.402 | 50.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14.206 | 28.5% | 8 |
| MoE 计算 | 4.915 | 9.9% | 8 |
| GEMM | 4.389 | 8.8% | 32 |
| Elementwise / Norm | 0.962 | 1.9% | 24 |
| **合计** | **49.874** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.11911` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.329338` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.329338` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**324**
- **全局 batch**(DP=1 × per-DP):**324**

### 在 max_bs=324 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.959 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.02 |
| **tokens/s/gpu(单卡吞吐)** | **6485.4** |
| tokens/s(整集群 / 单 decode worker) | 51883.0 |
| seq/s(请求速率) | 260.719 |
| seq/s/gpu | 32.5900 |

### 在 max_bs=324 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 121.99 |
| 激活 activations | 0.16 |
| NCCL / 其他       | 4.20 |
| **合计**          | **145.98** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=324 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=324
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
| 单 decode step 延时(= TPOT) | **49.959 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.961 ms |
| TPOT(decode 平均每 token) | 49.959 ms |
| tokens/s/gpu | 6485.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 14.046 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 19.263 ms |
| MFU(Σ sol_math / 每步实测) | 28.11% |
| MBU(Σ sol_mem / 每步实测)  | 38.56% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 121.99 |
| 激活 activations  | 0.16 |
| NCCL / 其他        | 4.20 |
| **合计**           | **145.98** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 23.435 | 46.9% | 8 |
| Attention | 20.074 | 40.2% | 8 |
| MoE 计算 | 3.239 | 6.5% | 8 |
| GEMM | 2.333 | 4.7% | 32 |
| Elementwise / Norm | 0.879 | 1.8% | 24 |
| **合计** | **49.961** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0971605` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.284855` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.284855` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**198**
- **全局 batch**(DP=1 × per-DP):**198**

### 在 max_bs=198 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.991 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **3960.7** |
| tokens/s(整集群 / 单 decode worker) | 31685.9 |
| seq/s(请求速率) | 159.226 |
| seq/s/gpu | 19.9030 |

### 在 max_bs=198 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 74.55 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **112.78** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=198 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=198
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
| 单 decode step 延时(= TPOT) | **49.991 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.993 ms |
| TPOT(decode 平均每 token) | 49.991 ms |
| tokens/s/gpu | 3960.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 14.256 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.743 ms |
| MFU(Σ sol_math / 每步实测) | 28.52% |
| MBU(Σ sol_mem / 每步实测)  | 49.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 74.55 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **112.78** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 20.446 | 40.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 17.087 | 34.2% | 8 |
| MoE 计算 | 7.889 | 15.8% | 8 |
| GEMM | 3.686 | 7.4% | 32 |
| Elementwise / Norm | 0.885 | 1.8% | 24 |
| **合计** | **49.993** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0987377` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.288229` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.288229` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**139**
- **全局 batch**(DP=1 × per-DP):**139**

### 在 max_bs=139 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.924 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.03 |
| **tokens/s/gpu(单卡吞吐)** | **2784.3** |
| tokens/s(整集群 / 单 decode worker) | 22274.0 |
| seq/s(请求速率) | 111.930 |
| seq/s/gpu | 13.9910 |

### 在 max_bs=139 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 52.33 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **90.57** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=139 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=139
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
| 单 decode step 延时(= TPOT) | **49.924 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.925 ms |
| TPOT(decode 平均每 token) | 49.924 ms |
| tokens/s/gpu | 2784.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 27.394 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 17.780 ms |
| MFU(Σ sol_math / 每步实测) | 54.87% |
| MBU(Σ sol_mem / 每步实测)  | 35.61% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 52.33 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **90.57** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 15.712 | 31.5% | 8 |
| Attention | 12.999 | 26.0% | 8 |
| MoE 计算 | 12.148 | 24.3% | 8 |
| GEMM | 8.296 | 16.6% | 32 |
| Elementwise / Norm | 0.769 | 1.5% | 24 |
| **合计** | **49.925** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0657314` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.210932` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.210932` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 38.838 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.75 |
| **tokens/s/gpu(单卡吞吐)** | **25.7** |
| tokens/s(整集群 / 单 decode worker) | 206.0 |
| seq/s(请求速率) | 1.035 |
| seq/s/gpu | 0.1290 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 0.38 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **38.61** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **38.838 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.838 ms |
| TPOT(decode 平均每 token) | 38.838 ms |
| tokens/s/gpu | 25.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.235 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.475 ms |
| MFU(Σ sol_math / 每步实测) | 10.90% |
| MBU(Σ sol_mem / 每步实测)  | 57.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 0.38 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **38.61** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 17.613 | 45.4% | 8 |
| GEMM | 11.392 | 29.3% | 32 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.297 | 21.4% | 8 |
| Attention | 0.962 | 2.5% | 8 |
| Elementwise / Norm | 0.575 | 1.5% | 24 |
| **合计** | **38.838** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00269985` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0106912` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0106912` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**187**
- **全局 batch**(DP=1 × per-DP):**187**

### 在 max_bs=187 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.959 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.02 |
| **tokens/s/gpu(单卡吞吐)** | **3743.1** |
| tokens/s(整集群 / 单 decode worker) | 239557.8 |
| seq/s(请求速率) | 1203.808 |
| seq/s/gpu | 18.8090 |

### 在 max_bs=187 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 70.41 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **81.33** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=187 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=187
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
| 单 decode step 延时(= TPOT) | **49.959 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.962 ms |
| TPOT(decode 平均每 token) | 49.959 ms |
| tokens/s/gpu | 3743.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15.132 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.672 ms |
| MFU(Σ sol_math / 每步实测) | 30.29% |
| MBU(Σ sol_mem / 每步实测)  | 49.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 70.41 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **81.33** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.261 | 54.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12.602 | 25.2% | 8 |
| MoE 计算 | 4.801 | 9.6% | 8 |
| GEMM | 4.306 | 8.6% | 32 |
| Elementwise / Norm | 0.991 | 2.0% | 24 |
| **合计** | **49.962** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.126448` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.343101` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.343101` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b200_sxm | h20_96gb | h100_sxm | ascend_950pr | b300_sxm | h200_sxm | h800_sxm | gb200 | gb300 | rtx_pro_5000 | l20 | rtx5090 | rtx4090_48gb | ppu_m890p | mi308x | mi355x | ppu_m890l | rtx4090 | ppu_m530 | rtx_pro_6000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 180 GiB | 96 GiB | 80 GiB | 128 GiB | 288 GiB | 141 GiB | 80 GiB | 185 GiB | 278 GiB | 72 GiB | 48 GiB | 32 GiB | 48 GiB | 144 GiB | 192 GiB | 288 GiB | 96 GiB | 24 GiB | 64 GiB | 96 GiB | b200_sxm=1.28×, h20_96gb=0.68×, h100_sxm=0.57×, ascend_950pr=0.91×, b300_sxm=2.04×, h200_sxm=1.00×, h800_sxm=0.57×, gb200=1.31×, gb300=1.97×, rtx_pro_5000=0.51×, l20=0.34×, rtx5090=0.23×, rtx4090_48gb=0.34×, ppu_m890p=1.02×, mi308x=1.36×, mi355x=2.04×, ppu_m890l=0.68×, rtx4090=0.17×, ppu_m530=0.45×, rtx_pro_6000=0.68× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 4.1 TB/s | 3.4 TB/s | 1.6 TB/s | 8.0 TB/s | 4.8 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 1.3 TB/s | 0.9 TB/s | 1.8 TB/s | 1.0 TB/s | 3.4 TB/s | 5.3 TB/s | 8.0 TB/s | 3.4 TB/s | 1.0 TB/s | 2.4 TB/s | 1.6 TB/s | b200_sxm=1.95×, h20_96gb=1.00×, h100_sxm=0.82×, ascend_950pr=0.39×, b300_sxm=1.95×, h200_sxm=1.17×, h800_sxm=0.82×, gb200=1.95×, gb300=1.95×, rtx_pro_5000=0.33×, l20=0.21×, rtx5090=0.44×, rtx4090_48gb=0.25×, ppu_m890p=0.83×, mi308x=1.29×, mi355x=1.95×, ppu_m890l=0.83×, rtx4090=0.25×, ppu_m530=0.59×, rtx_pro_6000=0.39× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 989 TFLOPS | 425 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 274 TFLOPS | 239 TFLOPS | 419 TFLOPS | 330 TFLOPS | 415 TFLOPS | 203 TFLOPS | 2517 TFLOPS | 383 TFLOPS | 330 TFLOPS | 246 TFLOPS | 468 TFLOPS | b200_sxm=15.20×, h20_96gb=1.00×, h100_sxm=6.68×, ascend_950pr=2.87×, b300_sxm=15.20×, h200_sxm=6.68×, h800_sxm=6.68×, gb200=16.89×, gb300=16.89×, rtx_pro_5000=1.85×, l20=1.61×, rtx5090=2.83×, rtx4090_48gb=2.23×, ppu_m890p=2.80×, mi308x=1.37×, mi355x=17.00×, ppu_m890l=2.59×, rtx4090=2.23×, ppu_m530=1.66×, rtx_pro_6000=3.16× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 1979 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 549 TFLOPS | 478 TFLOPS | 838 TFLOPS | 661 TFLOPS | 830 TFLOPS | 406 TFLOPS | 5033 TFLOPS | 766 TFLOPS | 661 TFLOPS | 491 TFLOPS | 1000 TFLOPS | b200_sxm=15.20×, h20_96gb=1.00×, h100_sxm=6.68×, ascend_950pr=2.70×, b300_sxm=15.20×, h200_sxm=6.68×, h800_sxm=6.69×, gb200=16.89×, gb300=16.89×, rtx_pro_5000=1.85×, l20=1.61×, rtx5090=2.83×, rtx4090_48gb=2.23×, ppu_m890p=2.80×, mi308x=1.37×, mi355x=17.00×, ppu_m890l=2.59×, rtx4090=2.23×, ppu_m530=1.66×, rtx_pro_6000=3.38× |
| FP4 TFLOPS | — | 9000 TFLOPS | — | — | 1600 TFLOPS | 13125 TFLOPS | — | — | 10000 TFLOPS | 15000 TFLOPS | 1098 TFLOPS | — | 1678 TFLOPS | — | 1660 TFLOPS | — | 10066 TFLOPS | 1532 TFLOPS | — | 982 TFLOPS | 2000 TFLOPS | b200_sxm=—, h20_96gb=—, h100_sxm=—, ascend_950pr=—, b300_sxm=—, h200_sxm=—, h800_sxm=—, gb200=—, gb300=—, rtx_pro_5000=—, l20=—, rtx5090=—, rtx4090_48gb=—, ppu_m890p=—, mi308x=—, mi355x=—, ppu_m890l=—, rtx4090=—, ppu_m530=—, rtx_pro_6000=— |
| TDP | 400 W | 1000 W | 500 W | 700 W | 600 W | 1400 W | 700 W | 700 W | 1200 W | 1400 W | 250 W | 275 W | 575 W | 450 W | 1000 W | 650 W | 750 W | 850 W | 450 W | 450 W | 600 W | b200_sxm=2.50×, h20_96gb=1.25×, h100_sxm=1.75×, ascend_950pr=1.50×, b300_sxm=3.50×, h200_sxm=1.75×, h800_sxm=1.75×, gb200=3.00×, gb300=3.50×, rtx_pro_5000=0.62×, l20=0.69×, rtx5090=1.44×, rtx4090_48gb=1.12×, ppu_m890p=2.50×, mi308x=1.62×, mi355x=1.88×, ppu_m890l=2.12×, rtx4090=1.12×, ppu_m530=1.12×, rtx_pro_6000=1.50× |
| SM 架构版本 | 90 | 100 | 90 | 90 | 0 | 103 | 90 | 90 | 100 | 103 | 100 | 89 | 100 | 89 | 0 | 0 | 0 | 0 | 89 | 0 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 64 | 8 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 150 GB/s | 900 GB/s | 450 GB/s | 200 GB/s | 900 GB/s | 900 GB/s | 48 GB/s | 25 GB/s | 48 GB/s | 28 GB/s | 800 GB/s | 448 GB/s | 538 GB/s | 800 GB/s | 28 GB/s | 400 GB/s | 48 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, h100_sxm=1.00×, ascend_950pr=0.33×, b300_sxm=2.00×, h200_sxm=1.00×, h800_sxm=0.44×, gb200=2.00×, gb300=2.00×, rtx_pro_5000=0.11×, l20=0.06×, rtx5090=0.11×, rtx4090_48gb=0.06×, ppu_m890p=1.78×, mi308x=1.00×, mi355x=1.19×, ppu_m890l=1.78×, rtx4090=0.06×, ppu_m530=0.89×, rtx_pro_6000=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, h100_sxm=1.00×, ascend_950pr=1.00×, b300_sxm=2.00×, h200_sxm=1.00×, h800_sxm=1.00×, gb200=18.00×, gb300=18.00×, rtx_pro_5000=1.00×, l20=1.00×, rtx5090=1.00×, rtx4090_48gb=1.00×, ppu_m890p=16.00×, mi308x=1.00×, mi355x=1.00×, ppu_m890l=16.00×, rtx4090=1.00×, ppu_m530=8.00×, rtx_pro_6000=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | pcie | pcie | pcie | icn_switch | fullmesh | fullmesh | icn_switch | pcie | icn_switch | pcie | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, h100_sxm=1.00×, ascend_950pr=1.00×, b300_sxm=2.00×, h200_sxm=1.00×, h800_sxm=1.00×, gb200=1.00×, gb300=1.00×, rtx_pro_5000=1.00×, l20=0.50×, rtx5090=1.00×, rtx4090_48gb=0.50×, ppu_m890p=2.00×, mi308x=1.00×, mi355x=1.00×, ppu_m890l=2.00×, rtx4090=0.50×, ppu_m530=2.00×, rtx_pro_6000=1.00× |

## 端到端对比

| 指标 | h20 | b200_sxm | h20_96gb | h100_sxm | ascend_950pr | b300_sxm | h200_sxm | h800_sxm | gb200 | gb300 | rtx_pro_5000 | l20 | rtx5090 | rtx4090_48gb | ppu_m890p | mi308x | mi355x | ppu_m890l | rtx4090 | ppu_m530 | rtx_pro_6000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **29** | **54** | **20** | **14** | **4** | **72** | **35** | **14** | **60** | **76** | **6** | **1** | **2** | **1** | **32** | **40** | **68** | **29** | **1** | **18** | **8** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 232 | 432 | 160 | 112 | 16 | 576 | 280 | 112 | 3840 | 4864 | 48 | 8 | 16 | 8 | 2048 | 320 | 544 | 1856 | 8 | 1152 | 64 | — |
| 单 decode step 延时(= TPOT) | 49.511 ms | 40.770 ms | 40.540 ms | 40.019 ms | 48.851 ms | 49.939 ms | 49.031 ms | 40.865 ms | 41.643 ms | 49.794 ms | 49.152 ms | 47.042 ms | 29.826 ms | 42.180 ms | 49.988 ms | 49.853 ms | 49.599 ms | 46.481 ms | 42.179 ms | 43.764 ms | 49.068 ms | b200_sxm=0.82×, h20_96gb=0.82×, h100_sxm=0.81×, ascend_950pr=0.99×, b300_sxm=1.01×, h200_sxm=0.99×, h800_sxm=0.83×, gb200=0.84×, gb300=1.01×, rtx_pro_5000=0.99×, l20=0.95×, rtx5090=0.60×, rtx4090_48gb=0.85×, ppu_m890p=1.01×, mi308x=1.01×, mi355x=1.00×, ppu_m890l=0.94×, rtx4090=0.85×, ppu_m530=0.88×, rtx_pro_6000=0.99×  (越低越好) |
| tokens/s/gpu | 585.726 | 1324.511 | 493.338 | 349.834 | 81.882 | 1441.748 | 713.836 | 342.595 | 1440.810 | 1526.288 | 122.069 | 21.257 | 67.055 | 23.708 | 640.153 | 802.358 | 1370.994 | 623.910 | 23.708 | 411.296 | 163.038 | b200_sxm=2.26×, h20_96gb=0.84×, h100_sxm=0.60×, ascend_950pr=0.14×, b300_sxm=2.46×, h200_sxm=1.22×, h800_sxm=0.58×, gb200=2.46×, gb300=2.61×, rtx_pro_5000=0.21×, l20=0.04×, rtx5090=0.11×, rtx4090_48gb=0.04×, ppu_m890p=1.09×, mi308x=1.37×, mi355x=2.34×, ppu_m890l=1.07×, rtx4090=0.04×, ppu_m530=0.70×, rtx_pro_6000=0.28×  (越高越好) |
| Σ sol_math(SDK 口径) | 18.502 ms | 5.881 ms | 13.927 ms | 5.113 ms | 4.723 ms | 6.483 ms | 7.141 ms | 5.535 ms | 5.954 ms | 6.433 ms | 6.457 ms | 4.495 ms | 4.505 ms | 4.365 ms | 8.915 ms | 19.058 ms | 7.084 ms | 8.789 ms | 4.365 ms | 8.737 ms | 6.553 ms | b200_sxm=0.32×, h20_96gb=0.75×, h100_sxm=0.28×, ascend_950pr=0.26×, b300_sxm=0.35×, h200_sxm=0.39×, h800_sxm=0.30×, gb200=0.32×, gb300=0.35×, rtx_pro_5000=0.35×, l20=0.24×, rtx5090=0.24×, rtx4090_48gb=0.24×, ppu_m890p=0.48×, mi308x=1.03×, mi355x=0.38×, ppu_m890l=0.48×, rtx4090=0.24×, ppu_m530=0.47×, rtx_pro_6000=0.35×  (越低越好) |
| Σ sol_mem(SDK 口径) | 30.891 ms | 23.599 ms | 24.062 ms | 23.877 ms | 30.920 ms | 30.587 ms | 30.275 ms | 23.877 ms | 24.182 ms | 30.393 ms | 29.550 ms | 29.341 ms | 15.163 ms | 25.149 ms | 31.321 ms | 30.353 ms | 29.034 ms | 28.581 ms | 25.150 ms | 26.255 ms | 28.758 ms | b200_sxm=0.76×, h20_96gb=0.78×, h100_sxm=0.77×, ascend_950pr=1.00×, b300_sxm=0.99×, h200_sxm=0.98×, h800_sxm=0.77×, gb200=0.78×, gb300=0.98×, rtx_pro_5000=0.96×, l20=0.95×, rtx5090=0.49×, rtx4090_48gb=0.81×, ppu_m890p=1.01×, mi308x=0.98×, mi355x=0.94×, ppu_m890l=0.93×, rtx4090=0.81×, ppu_m530=0.85×, rtx_pro_6000=0.93×  (越低越好) |
| MFU | 37.37 % | 14.43 % | 34.35 % | 12.78 % | 9.67 % | 12.98 % | 14.57 % | 13.54 % | 14.30 % | 12.92 % | 13.14 % | 9.55 % | 15.10 % | 10.35 % | 17.83 % | 38.23 % | 14.28 % | 18.91 % | 10.35 % | 19.96 % | 13.35 % | b200_sxm=0.39×, h20_96gb=0.92×, h100_sxm=0.34×, ascend_950pr=0.26×, b300_sxm=0.35×, h200_sxm=0.39×, h800_sxm=0.36×, gb200=0.38×, gb300=0.35×, rtx_pro_5000=0.35×, l20=0.26×, rtx5090=0.40×, rtx4090_48gb=0.28×, ppu_m890p=0.48×, mi308x=1.02×, mi355x=0.38×, ppu_m890l=0.51×, rtx4090=0.28×, ppu_m530=0.53×, rtx_pro_6000=0.36×  (越高越好) |
| MBU | 62.39 % | 57.88 % | 59.35 % | 59.66 % | 63.29 % | 61.25 % | 61.75 % | 58.43 % | 58.07 % | 61.04 % | 60.12 % | 62.37 % | 50.84 % | 59.62 % | 62.66 % | 60.89 % | 58.54 % | 61.49 % | 59.62 % | 59.99 % | 58.61 % | b200_sxm=0.93×, h20_96gb=0.95×, h100_sxm=0.96×, ascend_950pr=1.01×, b300_sxm=0.98×, h200_sxm=0.99×, h800_sxm=0.94×, gb200=0.93×, gb300=0.98×, rtx_pro_5000=0.96×, l20=1.00×, rtx5090=0.81×, rtx4090_48gb=0.96×, ppu_m890p=1.00×, mi308x=0.98×, mi355x=0.94×, ppu_m890l=0.99×, rtx4090=0.96×, ppu_m530=0.96×, rtx_pro_6000=0.94×  (越高越好) |
| 显存合计 / 容量 | 121.9 / 141 GiB (✅) | 179.8 / 180 GiB (✅) | 96.0 / 96 GiB (✅) | 78.6 / 80 GiB (✅) | 50.4 / 128 GiB (✅) | 231.8 / 288 GiB (✅) | 139.3 / 141 GiB (✅) | 78.6 / 80 GiB (✅) | 184.1 / 185 GiB (✅) | 230.3 / 278 GiB (✅) | 41.3 / 72 GiB (✅) | 41.1 / 48 GiB (✅) | 29.7 / 32 GiB (✅) | 41.1 / 48 GiB (✅) | 103.3 / 144 GiB (✅) | 153.7 / 192 GiB (✅) | 220.2 / 288 GiB (✅) | 94.6 / 96 GiB (✅) | 41.1 / 24 GiB (❌ OOM) | 62.9 / 64 GiB (✅) | 47.0 / 96 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | b200_sxm | h20_96gb | h100_sxm | ascend_950pr | b300_sxm | h200_sxm | h800_sxm | gb200 | gb300 | rtx_pro_5000 | l20 | rtx5090 | rtx4090_48gb | ppu_m890p | mi308x | mi355x | ppu_m890l | rtx4090 | ppu_m530 | rtx_pro_6000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=29  TPOT=49.51ms  tok/s/gpu=585.7 | max_bs=54  TPOT=40.77ms  tok/s/gpu=1324.5 | max_bs=20  TPOT=40.54ms  tok/s/gpu=493.3 | max_bs=14  TPOT=40.02ms  tok/s/gpu=349.8 | max_bs=4  TPOT=48.85ms  tok/s/gpu=81.9 | max_bs=72  TPOT=49.94ms  tok/s/gpu=1441.7 | max_bs=35  TPOT=49.03ms  tok/s/gpu=713.8 | max_bs=14  TPOT=40.87ms  tok/s/gpu=342.6 | max_bs=60  TPOT=41.64ms  tok/s/gpu=1440.8 | max_bs=76  TPOT=49.79ms  tok/s/gpu=1526.3 | max_bs=6  TPOT=49.15ms  tok/s/gpu=122.1 | max_bs=1  TPOT=47.04ms  tok/s/gpu=21.3 | max_bs=2  TPOT=29.83ms  tok/s/gpu=67.1 | max_bs=1  TPOT=42.18ms  tok/s/gpu=23.7 | max_bs=32  TPOT=49.99ms  tok/s/gpu=640.2 | max_bs=40  TPOT=49.85ms  tok/s/gpu=802.4 | max_bs=68  TPOT=49.60ms  tok/s/gpu=1371.0 | max_bs=29  TPOT=46.48ms  tok/s/gpu=623.9 | — | max_bs=18  TPOT=43.76ms  tok/s/gpu=411.3 | max_bs=8  TPOT=49.07ms  tok/s/gpu=163.0 |

## 大类耗时对比

| 算子大类 | h20 | b200_sxm | h20_96gb | h100_sxm | ascend_950pr | b300_sxm | h200_sxm | h800_sxm | gb200 | gb300 | rtx_pro_5000 | l20 | rtx5090 | rtx4090_48gb | ppu_m890p | mi308x | mi355x | ppu_m890l | rtx4090 | ppu_m530 | rtx_pro_6000 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 27.335 ms | 26.086 ms | 18.852 ms | 16.151 ms | 9.662 ms | 34.782 ms | 28.180 ms | 16.151 ms | 28.985 ms | 36.714 ms | 17.253 ms | 4.943 ms | 4.764 ms | 4.304 ms | 36.373 ms | 29.167 ms | 32.849 ms | 32.963 ms | 4.305 ms | 28.985 ms | 19.359 ms | -1.249 ms | 0.95× |
| MoE 计算 | 8.740 ms | 3.011 ms | 8.713 ms | 10.642 ms | 24.966 ms | 3.026 ms | 7.480 ms | 10.642 ms | 0.833 ms | 0.846 ms | 14.881 ms | 20.549 ms | 11.096 ms | 17.613 ms | 1.268 ms | 6.786 ms | 3.022 ms | 1.262 ms | 17.613 ms | 1.560 ms | 12.532 ms | -5.729 ms | 0.34× |
| GEMM | 3.894 ms | 2.230 ms | 3.884 ms | 4.430 ms | 5.413 ms | 2.237 ms | 3.537 ms | 4.430 ms | 2.232 ms | 2.238 ms | 6.179 ms | 12.585 ms | 4.964 ms | 11.392 ms | 3.319 ms | 3.398 ms | 2.235 ms | 3.316 ms | 11.392 ms | 4.096 ms | 5.428 ms | -1.664 ms | 0.57× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.921 ms | 8.825 ms | 8.486 ms | 8.196 ms | 8.224 ms | 9.259 ms | 9.211 ms | 9.042 ms | 8.970 ms | 9.356 ms | 10.238 ms | 8.390 ms | 8.426 ms | 8.297 ms | 8.390 ms | 9.877 ms | 10.860 ms | 8.308 ms | 8.297 ms | 8.498 ms | 11.144 ms | -0.097 ms | 0.99× |
| Elementwise / Norm | 0.622 ms | 0.619 ms | 0.605 ms | 0.599 ms | 0.586 ms | 0.636 ms | 0.623 ms | 0.599 ms | 0.625 ms | 0.640 ms | 0.601 ms | 0.576 ms | 0.576 ms | 0.575 ms | 0.640 ms | 0.625 ms | 0.633 ms | 0.633 ms | 0.575 ms | 0.625 ms | 0.606 ms | -0.002 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **585.7**,`b200_sxm` = **1324.5**,后者高 **2.26×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| Attention | 27.335  (55.2%) | 26.086  (64.0%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.921  (18.0%) | 8.825  (21.6%) |
| MoE 计算 | 8.740  (17.7%) | 3.011  (7.4%) |
| GEMM | 3.894  (7.9%) | 2.230  (5.5%) |
| Elementwise / Norm | 0.622  (1.3%) | 0.619  (1.5%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **27.34 ms**,占 55%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 14.01 ms(省 13.33 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **8.92 ms**,占 18%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 0.59 ms(省 8.33 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **8.74 ms**,占 18%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 4.48 ms(省 4.26 ms),TPOT 放松后 max batch 才能拉大。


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

- **每个 DP rank 最大 batch**:**29**
- **全局 batch**(DP=1 × per-DP):**29**

### 在 max_bs=29 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.511 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.20 |
| **tokens/s/gpu(单卡吞吐)** | **585.7** |
| tokens/s(整集群 / 单 decode worker) | 4685.8 |
| seq/s(请求速率) | 23.547 |
| seq/s/gpu | 2.9430 |

### 在 max_bs=29 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 83.71 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **121.94** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=29 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=29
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
| 单 decode step 延时(= TPOT) | **49.511 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.512 ms |
| TPOT(decode 平均每 token) | 49.511 ms |
| tokens/s/gpu | 585.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 18.502 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.891 ms |
| MFU(Σ sol_math / 每步实测) | 37.37% |
| MBU(Σ sol_mem / 每步实测)  | 62.39% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 83.71 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **121.94** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.335 | 55.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.921 | 18.0% | 8 |
| MoE 计算 | 8.740 | 17.7% | 8 |
| GEMM | 3.894 | 7.9% | 32 |
| Elementwise / Norm | 0.622 | 1.3% | 24 |
| **合计** | **49.512** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0188592` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.070454` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.070454` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**54**
- **全局 batch**(DP=1 × per-DP):**54**

### 在 max_bs=54 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.770 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.53 |
| **tokens/s/gpu(单卡吞吐)** | **1324.5** |
| tokens/s(整集群 / 单 decode worker) | 10596.1 |
| seq/s(请求速率) | 53.247 |
| seq/s/gpu | 6.6560 |

### 在 max_bs=54 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 155.88 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.81** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=54 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=54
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
| 单 decode step 延时(= TPOT) | **40.770 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.770 ms |
| TPOT(decode 平均每 token) | 40.770 ms |
| tokens/s/gpu | 1324.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.881 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.599 ms |
| MFU(Σ sol_math / 每步实测) | 14.43% |
| MBU(Σ sol_mem / 每步实测)  | 57.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 155.88 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.81** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26.086 | 64.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.825 | 21.6% | 8 |
| MoE 计算 | 3.011 | 7.4% | 8 |
| GEMM | 2.230 | 5.5% | 32 |
| Elementwise / Norm | 0.619 | 1.5% | 24 |
| **合计** | **40.770** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0180169` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0675066` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0675066` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**20**
- **全局 batch**(DP=1 × per-DP):**20**

### 在 max_bs=20 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.540 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.67 |
| **tokens/s/gpu(单卡吞吐)** | **493.3** |
| tokens/s(整集群 / 单 decode worker) | 3946.7 |
| seq/s(请求速率) | 19.833 |
| seq/s/gpu | 2.4790 |

### 在 max_bs=20 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 57.73 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.96** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=20 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=20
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
| 单 decode step 延时(= TPOT) | **40.540 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.540 ms |
| TPOT(decode 平均每 token) | 40.540 ms |
| tokens/s/gpu | 493.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13.927 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.062 ms |
| MFU(Σ sol_math / 每步实测) | 34.35% |
| MBU(Σ sol_mem / 每步实测)  | 59.35% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 57.73 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.96** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 18.852 | 46.5% | 8 |
| MoE 计算 | 8.713 | 21.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.486 | 20.9% | 8 |
| GEMM | 3.884 | 9.6% | 32 |
| Elementwise / Norm | 0.605 | 1.5% | 24 |
| **合计** | **40.540** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0131022` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0499543` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0499543` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**14**
- **全局 batch**(DP=1 × per-DP):**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.019 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.99 |
| **tokens/s/gpu(单卡吞吐)** | **349.8** |
| tokens/s(整集群 / 单 decode worker) | 2798.7 |
| seq/s(请求速率) | 14.064 |
| seq/s/gpu | 1.7580 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 40.41 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **78.64** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=14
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
| 单 decode step 延时(= TPOT) | **40.019 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.019 ms |
| TPOT(decode 平均每 token) | 40.019 ms |
| tokens/s/gpu | 349.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.113 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.877 ms |
| MFU(Σ sol_math / 每步实测) | 12.78% |
| MBU(Σ sol_mem / 每步实测)  | 59.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 40.41 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **78.64** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 16.151 | 40.4% | 8 |
| MoE 计算 | 10.642 | 26.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.196 | 20.5% | 8 |
| GEMM | 4.430 | 11.1% | 32 |
| Elementwise / Norm | 0.599 | 1.5% | 24 |
| **合计** | **40.019** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0112512` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.043183` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.043183` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**4**
- **全局 batch**(DP=1 × per-DP):**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.851 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.47 |
| **tokens/s/gpu(单卡吞吐)** | **81.9** |
| tokens/s(整集群 / 单 decode worker) | 327.5 |
| seq/s(请求速率) | 1.646 |
| seq/s/gpu | 0.4110 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.50 |
| KV cache         | 11.55 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **50.35** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=32000, OSL=200, BS=4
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
| 单 decode step 延时(= TPOT) | **48.851 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.851 ms |
| TPOT(decode 平均每 token) | 48.851 ms |
| tokens/s/gpu | 81.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.723 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.920 ms |
| MFU(Σ sol_math / 每步实测) | 9.67% |
| MBU(Σ sol_mem / 每步实测)  | 63.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.50 |
| KV cache          | 11.55 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **50.35** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 24.966 | 51.1% | 8 |
| Attention | 9.662 | 19.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.224 | 16.8% | 8 |
| GEMM | 5.413 | 11.1% | 32 |
| Elementwise / Norm | 0.586 | 1.2% | 24 |
| **合计** | **48.851** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00676891` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0264054` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0264054` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**72**
- **全局 batch**(DP=1 × per-DP):**72**

### 在 max_bs=72 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.939 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.02 |
| **tokens/s/gpu(单卡吞吐)** | **1441.7** |
| tokens/s(整集群 / 单 decode worker) | 11534.0 |
| seq/s(请求速率) | 57.960 |
| seq/s/gpu | 7.2450 |

### 在 max_bs=72 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 207.83 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **231.77** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=72 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=72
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
| 单 decode step 延时(= TPOT) | **49.939 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.940 ms |
| TPOT(decode 平均每 token) | 49.939 ms |
| tokens/s/gpu | 1441.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.483 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.587 ms |
| MFU(Σ sol_math / 每步实测) | 12.98% |
| MBU(Σ sol_mem / 每步实测)  | 61.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 207.83 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **231.77** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.782 | 69.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 9.259 | 18.5% | 8 |
| MoE 计算 | 3.026 | 6.1% | 8 |
| GEMM | 2.237 | 4.5% | 32 |
| Elementwise / Norm | 0.636 | 1.3% | 24 |
| **合计** | **49.940** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0238435` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0875463` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0875463` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**35**
- **全局 batch**(DP=1 × per-DP):**35**

### 在 max_bs=35 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.031 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.39 |
| **tokens/s/gpu(单卡吞吐)** | **713.8** |
| tokens/s(整集群 / 单 decode worker) | 5710.7 |
| seq/s(请求速率) | 28.697 |
| seq/s/gpu | 3.5870 |

### 在 max_bs=35 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 101.03 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **139.26** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=35 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=35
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
| 单 decode step 延时(= TPOT) | **49.031 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.031 ms |
| TPOT(decode 平均每 token) | 49.031 ms |
| tokens/s/gpu | 713.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.141 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.275 ms |
| MFU(Σ sol_math / 每步实测) | 14.57% |
| MBU(Σ sol_mem / 每步实测)  | 61.75% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 101.03 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **139.26** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 28.180 | 57.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 9.211 | 18.8% | 8 |
| MoE 计算 | 7.480 | 15.3% | 8 |
| GEMM | 3.537 | 7.2% | 32 |
| Elementwise / Norm | 0.623 | 1.3% | 24 |
| **合计** | **49.031** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0194276` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0724333` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0724333` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**14**
- **全局 batch**(DP=1 × per-DP):**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.865 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.47 |
| **tokens/s/gpu(单卡吞吐)** | **342.6** |
| tokens/s(整集群 / 单 decode worker) | 2740.8 |
| seq/s(请求速率) | 13.773 |
| seq/s/gpu | 1.7220 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 40.41 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **78.64** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=14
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
| 单 decode step 延时(= TPOT) | **40.865 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.865 ms |
| TPOT(decode 平均每 token) | 40.865 ms |
| tokens/s/gpu | 342.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.535 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.877 ms |
| MFU(Σ sol_math / 每步实测) | 13.54% |
| MBU(Σ sol_mem / 每步实测)  | 58.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 40.41 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **78.64** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 16.151 | 39.5% | 8 |
| MoE 计算 | 10.642 | 26.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 9.042 | 22.1% | 8 |
| GEMM | 4.430 | 10.8% | 32 |
| Elementwise / Norm | 0.599 | 1.5% | 24 |
| **合计** | **40.865** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0112512` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.043183` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.043183` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**60**
- **全局 batch**(DP=1 × per-DP):**60**

### 在 max_bs=60 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 41.643 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.01 |
| **tokens/s/gpu(单卡吞吐)** | **1440.8** |
| tokens/s(整集群 / 单 decode worker) | 92211.9 |
| seq/s(请求速率) | 463.376 |
| seq/s/gpu | 7.2400 |

### 在 max_bs=60 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 173.19 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **184.12** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=60 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=60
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
| 单 decode step 延时(= TPOT) | **41.643 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 41.644 ms |
| TPOT(decode 平均每 token) | 41.643 ms |
| tokens/s/gpu | 1440.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.954 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.182 ms |
| MFU(Σ sol_math / 每步实测) | 14.30% |
| MBU(Σ sol_mem / 每步实测)  | 58.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 173.19 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **184.12** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 28.985 | 69.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.970 | 21.5% | 8 |
| GEMM | 2.232 | 5.4% | 32 |
| MoE 计算 | 0.833 | 2.0% | 8 |
| Elementwise / Norm | 0.625 | 1.5% | 24 |
| **合计** | **41.644** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0199688` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0743106` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0743106` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**76**
- **全局 batch**(DP=1 × per-DP):**76**

### 在 max_bs=76 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.794 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.08 |
| **tokens/s/gpu(单卡吞吐)** | **1526.3** |
| tokens/s(整集群 / 单 decode worker) | 97682.5 |
| seq/s(请求速率) | 490.867 |
| seq/s/gpu | 7.6700 |

### 在 max_bs=76 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 219.38 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **230.30** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=76 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=76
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
| 单 decode step 延时(= TPOT) | **49.794 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.795 ms |
| TPOT(decode 平均每 token) | 49.794 ms |
| tokens/s/gpu | 1526.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.433 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.393 ms |
| MFU(Σ sol_math / 每步实测) | 12.92% |
| MBU(Σ sol_mem / 每步实测)  | 61.04% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 219.38 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **230.30** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.714 | 73.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 9.356 | 18.8% | 8 |
| GEMM | 2.238 | 4.5% | 32 |
| MoE 计算 | 0.846 | 1.7% | 8 |
| Elementwise / Norm | 0.640 | 1.3% | 24 |
| **合计** | **49.795** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0251266` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0918516` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0918516` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**6**
- **全局 batch**(DP=1 × per-DP):**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.152 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.34 |
| **tokens/s/gpu(单卡吞吐)** | **122.1** |
| tokens/s(整集群 / 单 decode worker) | 976.6 |
| seq/s(请求速率) | 4.907 |
| seq/s/gpu | 0.6130 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 17.32 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **41.25** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=6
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
| 单 decode step 延时(= TPOT) | **49.152 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.153 ms |
| TPOT(decode 平均每 token) | 49.152 ms |
| tokens/s/gpu | 122.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.457 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.550 ms |
| MFU(Σ sol_math / 每步实测) | 13.14% |
| MBU(Σ sol_mem / 每步实测)  | 60.12% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 17.32 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.25** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17.253 | 35.1% | 8 |
| MoE 计算 | 14.881 | 30.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 10.238 | 20.8% | 8 |
| GEMM | 6.179 | 12.6% | 32 |
| Elementwise / Norm | 0.601 | 1.2% | 24 |
| **合计** | **49.153** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0120075` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0459605` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0459605` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.042 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.26 |
| **tokens/s/gpu(单卡吞吐)** | **21.3** |
| tokens/s(整集群 / 单 decode worker) | 170.1 |
| seq/s(请求速率) | 0.855 |
| seq/s/gpu | 0.1070 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 2.89 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **41.12** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **47.042 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.042 ms |
| TPOT(decode 平均每 token) | 47.042 ms |
| tokens/s/gpu | 21.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.495 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.341 ms |
| MFU(Σ sol_math / 每步实测) | 9.55% |
| MBU(Σ sol_mem / 每步实测)  | 62.37% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.89 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.12** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 20.549 | 43.7% | 8 |
| GEMM | 12.585 | 26.8% | 32 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.390 | 17.8% | 8 |
| Attention | 4.943 | 10.5% | 8 |
| Elementwise / Norm | 0.576 | 1.2% | 24 |
| **合计** | **47.042** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00314806` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0124453` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0124453` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 29.826 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 33.53 |
| **tokens/s/gpu(单卡吞吐)** | **67.1** |
| tokens/s(整集群 / 单 decode worker) | 536.4 |
| seq/s(请求速率) | 2.696 |
| seq/s/gpu | 0.3370 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 5.77 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **29.71** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **29.826 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 29.826 ms |
| TPOT(decode 平均每 token) | 29.826 ms |
| tokens/s/gpu | 67.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.505 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.163 ms |
| MFU(Σ sol_math / 每步实测) | 15.10% |
| MBU(Σ sol_mem / 每步实测)  | 50.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 5.77 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **29.71** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 11.096 | 37.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.426 | 28.3% | 8 |
| GEMM | 4.964 | 16.6% | 32 |
| Attention | 4.764 | 16.0% | 8 |
| Elementwise / Norm | 0.576 | 1.9% | 24 |
| **合计** | **29.826** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00302261` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0119549` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0119549` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 42.180 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.71 |
| **tokens/s/gpu(单卡吞吐)** | **23.7** |
| tokens/s(整集群 / 单 decode worker) | 189.7 |
| seq/s(请求速率) | 0.953 |
| seq/s/gpu | 0.1190 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 2.89 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **41.12** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **42.180 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 42.180 ms |
| TPOT(decode 平均每 token) | 42.180 ms |
| tokens/s/gpu | 23.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.365 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 25.149 ms |
| MFU(Σ sol_math / 每步实测) | 10.35% |
| MBU(Σ sol_mem / 每步实测)  | 59.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.89 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.12** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 17.613 | 41.8% | 8 |
| GEMM | 11.392 | 27.0% | 32 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.297 | 19.7% | 8 |
| Attention | 4.304 | 10.2% | 8 |
| Elementwise / Norm | 0.575 | 1.4% | 24 |
| **合计** | **42.180** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00269985` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0106912` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0106912` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**32**
- **全局 batch**(DP=1 × per-DP):**32**

### 在 max_bs=32 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.988 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **640.2** |
| tokens/s(整集群 / 单 decode worker) | 40969.8 |
| seq/s(请求速率) | 205.878 |
| seq/s/gpu | 3.2170 |

### 在 max_bs=32 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 92.37 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **103.29** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=32 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=32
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
| 单 decode step 延时(= TPOT) | **49.988 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.989 ms |
| TPOT(decode 平均每 token) | 49.988 ms |
| tokens/s/gpu | 640.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.915 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.321 ms |
| MFU(Σ sol_math / 每步实测) | 17.83% |
| MBU(Σ sol_mem / 每步实测)  | 62.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 92.37 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **103.29** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.373 | 72.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.390 | 16.8% | 8 |
| GEMM | 3.319 | 6.6% | 32 |
| MoE 计算 | 1.268 | 2.5% | 8 |
| Elementwise / Norm | 0.640 | 1.3% | 24 |
| **合计** | **49.989** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0249005` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0910956` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0910956` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**40**
- **全局 batch**(DP=1 × per-DP):**40**

### 在 max_bs=40 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.853 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.06 |
| **tokens/s/gpu(单卡吞吐)** | **802.4** |
| tokens/s(整集群 / 单 decode worker) | 6418.9 |
| seq/s(请求速率) | 32.256 |
| seq/s/gpu | 4.0320 |

### 在 max_bs=40 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 115.46 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **153.69** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=40 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=40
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
| 单 decode step 延时(= TPOT) | **49.853 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.853 ms |
| TPOT(decode 平均每 token) | 49.853 ms |
| tokens/s/gpu | 802.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 19.058 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.353 ms |
| MFU(Σ sol_math / 每步实测) | 38.23% |
| MBU(Σ sol_mem / 每步实测)  | 60.89% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 115.46 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **153.69** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.167 | 58.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 9.877 | 19.8% | 8 |
| MoE 计算 | 6.786 | 13.6% | 8 |
| GEMM | 3.398 | 6.8% | 32 |
| Elementwise / Norm | 0.625 | 1.3% | 24 |
| **合计** | **49.853** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0200912` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0747343` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0747343` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**68**
- **全局 batch**(DP=1 × per-DP):**68**

### 在 max_bs=68 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.599 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.16 |
| **tokens/s/gpu(单卡吞吐)** | **1371.0** |
| tokens/s(整集群 / 单 decode worker) | 10968.0 |
| seq/s(请求速率) | 55.115 |
| seq/s/gpu | 6.8890 |

### 在 max_bs=68 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 196.29 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **220.22** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=68 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=68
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
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.599 ms |
| TPOT(decode 平均每 token) | 49.599 ms |
| tokens/s/gpu | 1371.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.084 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.034 ms |
| MFU(Σ sol_math / 每步实测) | 14.28% |
| MBU(Σ sol_mem / 每步实测)  | 58.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 196.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **220.22** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 32.849 | 66.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 10.860 | 21.9% | 8 |
| MoE 计算 | 3.022 | 6.1% | 8 |
| GEMM | 2.235 | 4.5% | 32 |
| Elementwise / Norm | 0.633 | 1.3% | 24 |
| **合计** | **49.599** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0225562` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0831884` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0831884` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**29**
- **全局 batch**(DP=1 × per-DP):**29**

### 在 max_bs=29 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 46.481 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.51 |
| **tokens/s/gpu(单卡吞吐)** | **623.9** |
| tokens/s(整集群 / 单 decode worker) | 39930.2 |
| seq/s(请求速率) | 200.654 |
| seq/s/gpu | 3.1350 |

### 在 max_bs=29 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 83.71 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.63** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=29 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=29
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
| 单 decode step 延时(= TPOT) | **46.481 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 46.482 ms |
| TPOT(decode 平均每 token) | 46.481 ms |
| tokens/s/gpu | 623.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.789 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.581 ms |
| MFU(Σ sol_math / 每步实测) | 18.91% |
| MBU(Σ sol_mem / 每步实测)  | 61.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 83.71 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.63** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 32.963 | 70.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.308 | 17.9% | 8 |
| GEMM | 3.316 | 7.1% | 32 |
| MoE 计算 | 1.262 | 2.7% | 8 |
| Elementwise / Norm | 0.633 | 1.4% | 24 |
| **合计** | **46.482** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0226321` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0834462` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0834462` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **42.179 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 42.181 ms |
| TPOT(decode 平均每 token) | 42.179 ms |
| tokens/s/gpu | 23.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.365 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 25.150 ms |
| MFU(Σ sol_math / 每步实测) | 10.35% |
| MBU(Σ sol_mem / 每步实测)  | 59.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 2.89 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.12** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 17.613 | 41.8% | 7 |
| GEMM | 11.392 | 27.0% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.297 | 19.7% | 7 |
| Attention | 4.305 | 10.2% | 7 |
| Elementwise / Norm | 0.575 | 1.4% | 21 |
| **合计** | **42.181** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00269985` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0106912` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0106912` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**18**
- **全局 batch**(DP=1 × per-DP):**18**

### 在 max_bs=18 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 43.764 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.85 |
| **tokens/s/gpu(单卡吞吐)** | **411.3** |
| tokens/s(整集群 / 单 decode worker) | 26323.0 |
| seq/s(请求速率) | 132.276 |
| seq/s/gpu | 2.0670 |

### 在 max_bs=18 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 51.96 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **62.88** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=18 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=18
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
| 单 decode step 延时(= TPOT) | **43.764 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 43.764 ms |
| TPOT(decode 平均每 token) | 43.764 ms |
| tokens/s/gpu | 411.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.737 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.255 ms |
| MFU(Σ sol_math / 每步实测) | 19.96% |
| MBU(Σ sol_mem / 每步实测)  | 59.99% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 51.96 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **62.88** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 28.985 | 66.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.498 | 19.4% | 8 |
| GEMM | 4.096 | 9.4% | 32 |
| MoE 计算 | 1.560 | 3.6% | 8 |
| Elementwise / Norm | 0.625 | 1.4% | 24 |
| **合计** | **43.764** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0199688` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0743106` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0743106` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**8**
- **全局 batch**(DP=1 × per-DP):**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.068 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.38 |
| **tokens/s/gpu(单卡吞吐)** | **163.0** |
| tokens/s(整集群 / 单 decode worker) | 1304.3 |
| seq/s(请求速率) | 6.554 |
| seq/s/gpu | 0.8190 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 23.09 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **47.03** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=8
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
| 单 decode step 延时(= TPOT) | **49.068 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.069 ms |
| TPOT(decode 平均每 token) | 49.068 ms |
| tokens/s/gpu | 163.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.553 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.758 ms |
| MFU(Σ sol_math / 每步实测) | 13.35% |
| MBU(Σ sol_mem / 每步实测)  | 58.61% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 23.09 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.03** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19.359 | 39.5% | 8 |
| MoE 计算 | 12.532 | 25.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 11.144 | 22.7% | 8 |
| GEMM | 5.428 | 11.1% | 32 |
| Elementwise / Norm | 0.606 | 1.2% | 24 |
| **合计** | **49.069** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.013449` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0512132` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0512132` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | b200_sxm | gb300 | h800_sxm | b300_sxm | h100_sxm | ascend_950pr | h200_sxm | gb200 | rtx_pro_5000 | l20 | rtx5090 | rtx4090_48gb | mi308x | rtx4090 | ppu_m530 | mi355x | ppu_m890p | ppu_m890l | rtx_pro_6000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 180 GiB | 278 GiB | 80 GiB | 288 GiB | 80 GiB | 128 GiB | 141 GiB | 185 GiB | 72 GiB | 48 GiB | 32 GiB | 48 GiB | 192 GiB | 24 GiB | 64 GiB | 288 GiB | 144 GiB | 96 GiB | 96 GiB | h20_96gb=0.68×, b200_sxm=1.28×, gb300=1.97×, h800_sxm=0.57×, b300_sxm=2.04×, h100_sxm=0.57×, ascend_950pr=0.91×, h200_sxm=1.00×, gb200=1.31×, rtx_pro_5000=0.51×, l20=0.34×, rtx5090=0.23×, rtx4090_48gb=0.34×, mi308x=1.36×, rtx4090=0.17×, ppu_m530=0.45×, mi355x=2.04×, ppu_m890p=1.02×, ppu_m890l=0.68×, rtx_pro_6000=0.68× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 3.4 TB/s | 1.6 TB/s | 4.8 TB/s | 8.0 TB/s | 1.3 TB/s | 0.9 TB/s | 1.8 TB/s | 1.0 TB/s | 5.3 TB/s | 1.0 TB/s | 2.4 TB/s | 8.0 TB/s | 3.4 TB/s | 3.4 TB/s | 1.6 TB/s | h20_96gb=1.00×, b200_sxm=1.95×, gb300=1.95×, h800_sxm=0.82×, b300_sxm=1.95×, h100_sxm=0.82×, ascend_950pr=0.39×, h200_sxm=1.17×, gb200=1.95×, rtx_pro_5000=0.33×, l20=0.21×, rtx5090=0.44×, rtx4090_48gb=0.25×, mi308x=1.29×, rtx4090=0.25×, ppu_m530=0.59×, mi355x=1.95×, ppu_m890p=0.83×, ppu_m890l=0.83×, rtx_pro_6000=0.39× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 425 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 274 TFLOPS | 239 TFLOPS | 419 TFLOPS | 330 TFLOPS | 203 TFLOPS | 330 TFLOPS | 246 TFLOPS | 2517 TFLOPS | 415 TFLOPS | 383 TFLOPS | 468 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, gb300=16.89×, h800_sxm=6.68×, b300_sxm=15.20×, h100_sxm=6.68×, ascend_950pr=2.87×, h200_sxm=6.68×, gb200=16.89×, rtx_pro_5000=1.85×, l20=1.61×, rtx5090=2.83×, rtx4090_48gb=2.23×, mi308x=1.37×, rtx4090=2.23×, ppu_m530=1.66×, mi355x=17.00×, ppu_m890p=2.80×, ppu_m890l=2.59×, rtx_pro_6000=3.16× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 1979 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 549 TFLOPS | 478 TFLOPS | 838 TFLOPS | 661 TFLOPS | 406 TFLOPS | 661 TFLOPS | 491 TFLOPS | 5033 TFLOPS | 830 TFLOPS | 766 TFLOPS | 1000 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, gb300=16.89×, h800_sxm=6.69×, b300_sxm=15.20×, h100_sxm=6.68×, ascend_950pr=2.70×, h200_sxm=6.68×, gb200=16.89×, rtx_pro_5000=1.85×, l20=1.61×, rtx5090=2.83×, rtx4090_48gb=2.23×, mi308x=1.37×, rtx4090=2.23×, ppu_m530=1.66×, mi355x=17.00×, ppu_m890p=2.80×, ppu_m890l=2.59×, rtx_pro_6000=3.38× |
| FP4 TFLOPS | — | — | 9000 TFLOPS | 15000 TFLOPS | — | 13125 TFLOPS | — | 1600 TFLOPS | — | 10000 TFLOPS | 1098 TFLOPS | — | 1678 TFLOPS | — | — | — | 982 TFLOPS | 10066 TFLOPS | 1660 TFLOPS | 1532 TFLOPS | 2000 TFLOPS | h20_96gb=—, b200_sxm=—, gb300=—, h800_sxm=—, b300_sxm=—, h100_sxm=—, ascend_950pr=—, h200_sxm=—, gb200=—, rtx_pro_5000=—, l20=—, rtx5090=—, rtx4090_48gb=—, mi308x=—, rtx4090=—, ppu_m530=—, mi355x=—, ppu_m890p=—, ppu_m890l=—, rtx_pro_6000=— |
| TDP | 400 W | 500 W | 1000 W | 1400 W | 700 W | 1400 W | 700 W | 600 W | 700 W | 1200 W | 250 W | 275 W | 575 W | 450 W | 650 W | 450 W | 450 W | 750 W | 1000 W | 850 W | 600 W | h20_96gb=1.25×, b200_sxm=2.50×, gb300=3.50×, h800_sxm=1.75×, b300_sxm=3.50×, h100_sxm=1.75×, ascend_950pr=1.50×, h200_sxm=1.75×, gb200=3.00×, rtx_pro_5000=0.62×, l20=0.69×, rtx5090=1.44×, rtx4090_48gb=1.12×, mi308x=1.62×, rtx4090=1.12×, ppu_m530=1.12×, mi355x=1.88×, ppu_m890p=2.50×, ppu_m890l=2.12×, rtx_pro_6000=1.50× |
| SM 架构版本 | 90 | 90 | 100 | 103 | 90 | 103 | 90 | 0 | 90 | 100 | 100 | 89 | 100 | 89 | 0 | 89 | 0 | 0 | 0 | 0 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 64 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 200 GB/s | 900 GB/s | 450 GB/s | 150 GB/s | 450 GB/s | 900 GB/s | 48 GB/s | 25 GB/s | 48 GB/s | 28 GB/s | 448 GB/s | 28 GB/s | 400 GB/s | 538 GB/s | 800 GB/s | 800 GB/s | 48 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, gb300=2.00×, h800_sxm=0.44×, b300_sxm=2.00×, h100_sxm=1.00×, ascend_950pr=0.33×, h200_sxm=1.00×, gb200=2.00×, rtx_pro_5000=0.11×, l20=0.06×, rtx5090=0.11×, rtx4090_48gb=0.06×, mi308x=1.00×, rtx4090=0.06×, ppu_m530=0.89×, mi355x=1.19×, ppu_m890p=1.78×, ppu_m890l=1.78×, rtx_pro_6000=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 800 GB/s | 800 GB/s | 50 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, gb300=18.00×, h800_sxm=1.00×, b300_sxm=2.00×, h100_sxm=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, gb200=18.00×, rtx_pro_5000=1.00×, l20=1.00×, rtx5090=1.00×, rtx4090_48gb=1.00×, mi308x=1.00×, rtx4090=1.00×, ppu_m530=8.00×, mi355x=1.00×, ppu_m890p=16.00×, ppu_m890l=16.00×, rtx_pro_6000=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | pcie | pcie | pcie | pcie | fullmesh | pcie | icn_switch | fullmesh | icn_switch | icn_switch | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, gb300=1.00×, h800_sxm=1.00×, b300_sxm=2.00×, h100_sxm=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, gb200=1.00×, rtx_pro_5000=1.00×, l20=0.50×, rtx5090=1.00×, rtx4090_48gb=0.50×, mi308x=1.00×, rtx4090=0.50×, ppu_m530=2.00×, mi355x=1.00×, ppu_m890p=2.00×, ppu_m890l=2.00×, rtx_pro_6000=1.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | b200_sxm | gb300 | h800_sxm | b300_sxm | h100_sxm | ascend_950pr | h200_sxm | gb200 | rtx_pro_5000 | l20 | rtx5090 | rtx4090_48gb | mi308x | rtx4090 | ppu_m530 | mi355x | ppu_m890p | ppu_m890l | rtx_pro_6000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **15** | **10** | **27** | **39** | **7** | **37** | **7** | **3** | **17** | **30** | **3** | **1** | **1** | **1** | **21** | **1** | **9** | **36** | **16** | **14** | **4** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 120 | 80 | 216 | 2496 | 56 | 296 | 56 | 12 | 136 | 1920 | 24 | 8 | 8 | 8 | 168 | 8 | 576 | 288 | 1024 | 896 | 32 | — |
| 单 decode step 延时(= TPOT) | 49.642 ms | 39.963 ms | 40.010 ms | 49.715 ms | 40.023 ms | 49.917 ms | 39.600 ms | 47.230 ms | 47.215 ms | 40.799 ms | 47.722 ms | 51.028 ms | 23.811 ms | 45.529 ms | 49.991 ms | 45.529 ms | 43.155 ms | 49.825 ms | 49.403 ms | 44.800 ms | 47.177 ms | h20_96gb=0.81×, b200_sxm=0.81×, gb300=1.00×, h800_sxm=0.81×, b300_sxm=1.01×, h100_sxm=0.80×, ascend_950pr=0.95×, h200_sxm=0.95×, gb200=0.82×, rtx_pro_5000=0.96×, l20=1.03×, rtx5090=0.48×, rtx4090_48gb=0.92×, mi308x=1.01×, rtx4090=0.92×, ppu_m530=0.87×, mi355x=1.00×, ppu_m890p=1.00×, ppu_m890l=0.90×, rtx_pro_6000=0.95×  (越低越好) |
| tokens/s/gpu | 302.160 | 250.230 | 674.833 | 784.467 | 174.898 | 741.231 | 176.766 | 63.519 | 360.056 | 735.313 | 62.864 | 19.597 | 41.997 | 21.964 | 420.076 | 21.964 | 208.549 | 722.531 | 323.866 | 312.498 | 84.788 | h20_96gb=0.83×, b200_sxm=2.23×, gb300=2.60×, h800_sxm=0.58×, b300_sxm=2.45×, h100_sxm=0.59×, ascend_950pr=0.21×, h200_sxm=1.19×, gb200=2.43×, rtx_pro_5000=0.21×, l20=0.06×, rtx5090=0.14×, rtx4090_48gb=0.07×, mi308x=1.39×, rtx4090=0.07×, ppu_m530=0.69×, mi355x=2.39×, ppu_m890p=1.07×, ppu_m890l=1.03×, rtx_pro_6000=0.28×  (越高越好) |
| Σ sol_math(SDK 口径) | 16.380 ms | 12.173 ms | 5.412 ms | 5.900 ms | 4.996 ms | 5.970 ms | 4.785 ms | 4.852 ms | 6.250 ms | 5.448 ms | 5.647 ms | 4.701 ms | 4.250 ms | 4.514 ms | 16.890 ms | 4.514 ms | 8.055 ms | 6.225 ms | 8.237 ms | 7.989 ms | 5.551 ms | h20_96gb=0.74×, b200_sxm=0.33×, gb300=0.36×, h800_sxm=0.31×, b300_sxm=0.36×, h100_sxm=0.29×, ascend_950pr=0.30×, h200_sxm=0.38×, gb200=0.33×, rtx_pro_5000=0.34×, l20=0.29×, rtx5090=0.26×, rtx4090_48gb=0.28×, mi308x=1.03×, rtx4090=0.28×, ppu_m530=0.49×, mi355x=0.38×, ppu_m890p=0.50×, ppu_m890l=0.49×, rtx_pro_6000=0.34×  (越低越好) |
| Σ sol_mem(SDK 口径) | 31.537 ms | 23.987 ms | 23.513 ms | 31.045 ms | 23.812 ms | 31.245 ms | 23.812 ms | 29.764 ms | 29.517 ms | 24.086 ms | 29.493 ms | 32.907 ms | 10.713 ms | 28.205 ms | 31.405 ms | 28.206 ms | 26.159 ms | 30.472 ms | 31.201 ms | 27.562 ms | 28.694 ms | h20_96gb=0.76×, b200_sxm=0.75×, gb300=0.98×, h800_sxm=0.76×, b300_sxm=0.99×, h100_sxm=0.76×, ascend_950pr=0.94×, h200_sxm=0.94×, gb200=0.76×, rtx_pro_5000=0.94×, l20=1.04×, rtx5090=0.34×, rtx4090_48gb=0.89×, mi308x=1.00×, rtx4090=0.89×, ppu_m530=0.83×, mi355x=0.97×, ppu_m890p=0.99×, ppu_m890l=0.87×, rtx_pro_6000=0.91×  (越低越好) |
| MFU | 33.00 % | 30.46 % | 13.53 % | 11.87 % | 12.48 % | 11.96 % | 12.08 % | 10.27 % | 13.24 % | 13.35 % | 11.83 % | 9.21 % | 17.85 % | 9.91 % | 33.79 % | 9.91 % | 18.67 % | 12.49 % | 16.67 % | 17.83 % | 11.77 % | h20_96gb=0.92×, b200_sxm=0.41×, gb300=0.36×, h800_sxm=0.38×, b300_sxm=0.36×, h100_sxm=0.37×, ascend_950pr=0.31×, h200_sxm=0.40×, gb200=0.40×, rtx_pro_5000=0.36×, l20=0.28×, rtx5090=0.54×, rtx4090_48gb=0.30×, mi308x=1.02×, rtx4090=0.30×, ppu_m530=0.57×, mi355x=0.38×, ppu_m890p=0.51×, ppu_m890l=0.54×, rtx_pro_6000=0.36×  (越高越好) |
| MBU | 63.53 % | 60.02 % | 58.77 % | 62.45 % | 59.50 % | 62.59 % | 60.13 % | 63.02 % | 62.52 % | 59.04 % | 61.80 % | 64.48 % | 44.99 % | 61.95 % | 62.82 % | 61.95 % | 60.62 % | 61.16 % | 63.16 % | 61.52 % | 60.82 % | h20_96gb=0.94×, b200_sxm=0.93×, gb300=0.98×, h800_sxm=0.94×, b300_sxm=0.99×, h100_sxm=0.95×, ascend_950pr=0.99×, h200_sxm=0.98×, gb200=0.93×, rtx_pro_5000=0.97×, l20=1.02×, rtx5090=0.71×, rtx4090_48gb=0.98×, mi308x=0.99×, rtx4090=0.98×, ppu_m530=0.95×, mi355x=0.96×, ppu_m890p=0.99×, ppu_m890l=0.97×, rtx_pro_6000=0.96×  (越高越好) |
| 显存合计 / 容量 | 124.6 / 141 GiB (✅) | 95.8 / 96 GiB (✅) | 179.3 / 180 GiB (✅) | 235.4 / 278 GiB (✅) | 78.5 / 80 GiB (✅) | 236.9 / 288 GiB (✅) | 78.5 / 80 GiB (✅) | 56.1 / 128 GiB (✅) | 136.1 / 141 GiB (✅) | 183.6 / 185 GiB (✅) | 41.2 / 72 GiB (✅) | 44.0 / 48 GiB (✅) | 29.7 / 32 GiB (✅) | 44.0 / 48 GiB (✅) | 159.1 / 192 GiB (✅) | 44.0 / 24 GiB (❌ OOM) | 62.7 / 64 GiB (✅) | 231.1 / 288 GiB (✅) | 103.0 / 144 GiB (✅) | 91.5 / 96 GiB (✅) | 47.0 / 96 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | b200_sxm | gb300 | h800_sxm | b300_sxm | h100_sxm | ascend_950pr | h200_sxm | gb200 | rtx_pro_5000 | l20 | rtx5090 | rtx4090_48gb | mi308x | rtx4090 | ppu_m530 | mi355x | ppu_m890p | ppu_m890l | rtx_pro_6000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=15  TPOT=49.64ms  tok/s/gpu=302.2 | max_bs=10  TPOT=39.96ms  tok/s/gpu=250.2 | max_bs=27  TPOT=40.01ms  tok/s/gpu=674.8 | max_bs=39  TPOT=49.72ms  tok/s/gpu=784.5 | max_bs=7  TPOT=40.02ms  tok/s/gpu=174.9 | max_bs=37  TPOT=49.92ms  tok/s/gpu=741.2 | max_bs=7  TPOT=39.60ms  tok/s/gpu=176.8 | max_bs=3  TPOT=47.23ms  tok/s/gpu=63.5 | max_bs=17  TPOT=47.22ms  tok/s/gpu=360.1 | max_bs=30  TPOT=40.80ms  tok/s/gpu=735.3 | max_bs=3  TPOT=47.72ms  tok/s/gpu=62.9 | — | max_bs=1  TPOT=23.81ms  tok/s/gpu=42.0 | max_bs=1  TPOT=45.53ms  tok/s/gpu=22.0 | max_bs=21  TPOT=49.99ms  tok/s/gpu=420.1 | — | max_bs=9  TPOT=43.16ms  tok/s/gpu=208.5 | max_bs=36  TPOT=49.83ms  tok/s/gpu=722.5 | max_bs=16  TPOT=49.40ms  tok/s/gpu=323.9 | max_bs=14  TPOT=44.80ms  tok/s/gpu=312.5 | max_bs=4  TPOT=47.18ms  tok/s/gpu=84.8 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b200_sxm | gb300 | h800_sxm | b300_sxm | h100_sxm | ascend_950pr | h200_sxm | gb200 | rtx_pro_5000 | l20 | rtx5090 | rtx4090_48gb | mi308x | rtx4090 | ppu_m530 | mi355x | ppu_m890p | ppu_m890l | rtx_pro_6000 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 28.225 ms | 18.817 ms | 26.038 ms | 37.610 ms | 16.121 ms | 35.681 ms | 16.121 ms | 14.465 ms | 27.323 ms | 28.931 ms | 17.221 ms | 8.930 ms | 4.756 ms | 7.654 ms | 30.568 ms | 7.655 ms | 28.931 ms | 34.717 ms | 36.305 ms | 31.767 ms | 19.323 ms | -9.408 ms | 0.67× |
| MoE 计算 | 8.699 ms | 8.684 ms | 2.988 ms | 0.815 ms | 10.617 ms | 2.996 ms | 10.617 ms | 18.725 ms | 7.435 ms | 0.807 ms | 14.866 ms | 20.549 ms | 5.548 ms | 17.613 ms | 6.743 ms | 17.613 ms | 1.535 ms | 2.995 ms | 1.236 ms | 1.232 ms | 12.515 ms | -0.015 ms | 1.00× |
| GEMM | 3.879 ms | 3.874 ms | 2.219 ms | 2.224 ms | 4.421 ms | 2.223 ms | 4.421 ms | 5.411 ms | 3.521 ms | 2.220 ms | 6.173 ms | 12.585 ms | 4.963 ms | 11.392 ms | 3.325 ms | 11.392 ms | 4.085 ms | 2.223 ms | 3.304 ms | 3.303 ms | 5.420 ms | -0.005 ms | 1.00× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.245 ms | 8.003 ms | 8.172 ms | 8.462 ms | 8.281 ms | 8.414 ms | 7.858 ms | 8.048 ms | 8.341 ms | 8.245 ms | 8.879 ms | 8.390 ms | 7.973 ms | 8.297 ms | 8.758 ms | 8.297 ms | 8.009 ms | 9.288 ms | 7.955 ms | 7.900 ms | 9.332 ms | -0.242 ms | 0.97× |
| Elementwise / Norm | 0.595 ms | 0.586 ms | 0.593 ms | 0.605 ms | 0.583 ms | 0.603 ms | 0.583 ms | 0.581 ms | 0.594 ms | 0.596 ms | 0.584 ms | 0.576 ms | 0.571 ms | 0.575 ms | 0.598 ms | 0.575 ms | 0.596 ms | 0.602 ms | 0.603 ms | 0.599 ms | 0.586 ms | -0.009 ms | 0.98× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **250.2**,`h20` = **302.2**,后者高 **1.21×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TPOT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 18.817  (47.1%) | 28.225  (56.9%) |
| MoE 计算 | 8.684  (21.7%) | 8.699  (17.5%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.003  (20.0%) | 8.245  (16.6%) |
| GEMM | 3.874  (9.7%) | 3.879  (7.8%) |
| Elementwise / Norm | 0.586  (1.5%) | 0.595  (1.2%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **18.82 ms**,占 47%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 18.82 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **8.68 ms**,占 22%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 8.68 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20_96gb` 耗 **8.00 ms**,占 20%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 8.00 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**15**
- **全局 batch**(DP=1 × per-DP):**15**

### 在 max_bs=15 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.642 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.14 |
| **tokens/s/gpu(单卡吞吐)** | **302.2** |
| tokens/s(整集群 / 单 decode worker) | 2417.3 |
| seq/s(请求速率) | 12.147 |
| seq/s/gpu | 1.5180 |

### 在 max_bs=15 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 86.33 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **124.56** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=15 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=15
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
| 单 decode step 延时(= TPOT) | **49.642 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.643 ms |
| TPOT(decode 平均每 token) | 49.642 ms |
| tokens/s/gpu | 302.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 16.380 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.537 ms |
| MFU(Σ sol_math / 每步实测) | 33.00% |
| MBU(Σ sol_mem / 每步实测)  | 63.53% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 86.33 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **124.56** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 28.225 | 56.9% | 8 |
| MoE 计算 | 8.699 | 17.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.245 | 16.6% | 8 |
| GEMM | 3.879 | 7.8% | 32 |
| Elementwise / Norm | 0.595 | 1.2% | 24 |
| **合计** | **49.643** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00986703` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0380598` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0380598` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**10**
- **全局 batch**(DP=1 × per-DP):**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 39.963 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.02 |
| **tokens/s/gpu(单卡吞吐)** | **250.2** |
| tokens/s(整集群 / 单 decode worker) | 2001.8 |
| seq/s(请求速率) | 10.060 |
| seq/s/gpu | 1.2570 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 57.55 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.78** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=10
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
| 单 decode step 延时(= TPOT) | **39.963 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 39.963 ms |
| TPOT(decode 平均每 token) | 39.963 ms |
| tokens/s/gpu | 250.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12.173 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.987 ms |
| MFU(Σ sol_math / 每步实测) | 30.46% |
| MBU(Σ sol_mem / 每步实测)  | 60.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 57.55 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.78** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 18.817 | 47.1% | 8 |
| MoE 计算 | 8.684 | 21.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.003 | 20.0% | 8 |
| GEMM | 3.874 | 9.7% | 32 |
| Elementwise / Norm | 0.586 | 1.5% | 24 |
| **合计** | **39.963** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00660517` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0257821` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0257821` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**27**
- **全局 batch**(DP=1 × per-DP):**27**

### 在 max_bs=27 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.010 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.99 |
| **tokens/s/gpu(单卡吞吐)** | **674.8** |
| tokens/s(整集群 / 单 decode worker) | 5398.7 |
| seq/s(请求速率) | 27.129 |
| seq/s/gpu | 3.3910 |

### 在 max_bs=27 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 155.39 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.33** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=27 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=27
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
| 单 decode step 延时(= TPOT) | **40.010 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.010 ms |
| TPOT(decode 平均每 token) | 40.010 ms |
| tokens/s/gpu | 674.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.412 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.513 ms |
| MFU(Σ sol_math / 每步实测) | 13.53% |
| MBU(Σ sol_mem / 每步实测)  | 58.77% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 155.39 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.33** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26.038 | 65.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.172 | 20.4% | 8 |
| MoE 计算 | 2.988 | 7.5% | 8 |
| GEMM | 2.219 | 5.5% | 32 |
| Elementwise / Norm | 0.593 | 1.5% | 24 |
| **合计** | **40.010** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00911104` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0352401` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0352401` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**39**
- **全局 batch**(DP=1 × per-DP):**39**

### 在 max_bs=39 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.715 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.11 |
| **tokens/s/gpu(单卡吞吐)** | **784.5** |
| tokens/s(整集群 / 单 decode worker) | 50205.9 |
| seq/s(请求速率) | 252.291 |
| seq/s/gpu | 3.9420 |

### 在 max_bs=39 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 224.45 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **235.38** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=39 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=39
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
| 单 decode step 延时(= TPOT) | **49.715 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.716 ms |
| TPOT(decode 平均每 token) | 49.715 ms |
| tokens/s/gpu | 784.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.900 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.045 ms |
| MFU(Σ sol_math / 每步实测) | 11.87% |
| MBU(Σ sol_mem / 每步实测)  | 62.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 224.45 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **235.38** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.610 | 75.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.462 | 17.0% | 8 |
| GEMM | 2.224 | 4.5% | 32 |
| MoE 计算 | 0.815 | 1.6% | 8 |
| Elementwise / Norm | 0.605 | 1.2% | 24 |
| **合计** | **49.716** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0130941` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.049925` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.049925` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**7**
- **全局 batch**(DP=1 × per-DP):**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.023 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.98 |
| **tokens/s/gpu(单卡吞吐)** | **174.9** |
| tokens/s(整集群 / 单 decode worker) | 1399.2 |
| seq/s(请求速率) | 7.031 |
| seq/s/gpu | 0.8790 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 40.29 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **78.52** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=7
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
| 单 decode step 延时(= TPOT) | **40.023 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.023 ms |
| TPOT(decode 平均每 token) | 40.023 ms |
| tokens/s/gpu | 174.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.996 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.812 ms |
| MFU(Σ sol_math / 每步实测) | 12.48% |
| MBU(Σ sol_mem / 每步实测)  | 59.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 40.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **78.52** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 16.121 | 40.3% | 8 |
| MoE 计算 | 10.617 | 26.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.281 | 20.7% | 8 |
| GEMM | 4.421 | 11.0% | 32 |
| Elementwise / Norm | 0.583 | 1.5% | 24 |
| **合计** | **40.023** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0221904` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0221904` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**37**
- **全局 batch**(DP=1 × per-DP):**37**

### 在 max_bs=37 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.917 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.03 |
| **tokens/s/gpu(单卡吞吐)** | **741.2** |
| tokens/s(整集群 / 单 decode worker) | 5929.9 |
| seq/s(请求速率) | 29.798 |
| seq/s/gpu | 3.7250 |

### 在 max_bs=37 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 212.94 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **236.88** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=37 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=37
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
| 单 decode step 延时(= TPOT) | **49.917 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.917 ms |
| TPOT(decode 平均每 token) | 49.917 ms |
| tokens/s/gpu | 741.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.970 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.245 ms |
| MFU(Σ sol_math / 每步实测) | 11.96% |
| MBU(Σ sol_mem / 每步实测)  | 62.59% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 212.94 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **236.88** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.681 | 71.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.414 | 16.9% | 8 |
| MoE 计算 | 2.996 | 6.0% | 8 |
| GEMM | 2.223 | 4.5% | 32 |
| Elementwise / Norm | 0.603 | 1.2% | 24 |
| **合计** | **49.917** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0124331` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0475168` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0475168` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**7**
- **全局 batch**(DP=1 × per-DP):**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 39.600 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.25 |
| **tokens/s/gpu(单卡吞吐)** | **176.8** |
| tokens/s(整集群 / 单 decode worker) | 1414.1 |
| seq/s(请求速率) | 7.106 |
| seq/s/gpu | 0.8880 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 40.29 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **78.52** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=7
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
| 单 decode step 延时(= TPOT) | **39.600 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 39.601 ms |
| TPOT(decode 平均每 token) | 39.600 ms |
| tokens/s/gpu | 176.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.785 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.812 ms |
| MFU(Σ sol_math / 每步实测) | 12.08% |
| MBU(Σ sol_mem / 每步实测)  | 60.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 40.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **78.52** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 16.121 | 40.7% | 8 |
| MoE 计算 | 10.617 | 26.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.858 | 19.8% | 8 |
| GEMM | 4.421 | 11.2% | 32 |
| Elementwise / Norm | 0.583 | 1.5% | 24 |
| **合计** | **39.601** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00566546` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0221904` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0221904` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**3**
- **全局 batch**(DP=1 × per-DP):**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.230 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.17 |
| **tokens/s/gpu(单卡吞吐)** | **63.5** |
| tokens/s(整集群 / 单 decode worker) | 254.1 |
| seq/s(请求速率) | 1.277 |
| seq/s/gpu | 0.3190 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.50 |
| KV cache         | 17.27 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **56.07** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=64000, OSL=200, BS=3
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
| 单 decode step 延时(= TPOT) | **47.230 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.230 ms |
| TPOT(decode 平均每 token) | 47.230 ms |
| tokens/s/gpu | 63.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.852 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.764 ms |
| MFU(Σ sol_math / 每步实测) | 10.27% |
| MBU(Σ sol_mem / 每步实测)  | 63.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.50 |
| KV cache          | 17.27 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **56.07** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 18.725 | 39.6% | 8 |
| Attention | 14.465 | 30.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.048 | 17.0% | 8 |
| GEMM | 5.411 | 11.5% | 32 |
| Elementwise / Norm | 0.581 | 1.2% | 24 |
| **合计** | **47.230** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00508744` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0199688` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0199688` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**17**
- **全局 batch**(DP=1 × per-DP):**17**

### 在 max_bs=17 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.215 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.18 |
| **tokens/s/gpu(单卡吞吐)** | **360.1** |
| tokens/s(整集群 / 单 decode worker) | 2880.5 |
| seq/s(请求速率) | 14.475 |
| seq/s/gpu | 1.8090 |

### 在 max_bs=17 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 97.84 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **136.07** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=17 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=17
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
| 单 decode step 延时(= TPOT) | **47.215 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.215 ms |
| TPOT(decode 平均每 token) | 47.215 ms |
| tokens/s/gpu | 360.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.250 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.517 ms |
| MFU(Σ sol_math / 每步实测) | 13.24% |
| MBU(Σ sol_mem / 每步实测)  | 62.52% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 97.84 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **136.07** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.323 | 57.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.341 | 17.7% | 8 |
| MoE 计算 | 7.435 | 15.7% | 8 |
| GEMM | 3.521 | 7.5% | 32 |
| Elementwise / Norm | 0.594 | 1.3% | 24 |
| **合计** | **47.215** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00955559` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0369001` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0369001` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**30**
- **全局 batch**(DP=1 × per-DP):**30**

### 在 max_bs=30 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.799 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.51 |
| **tokens/s/gpu(单卡吞吐)** | **735.3** |
| tokens/s(整集群 / 单 decode worker) | 47060.1 |
| seq/s(请求速率) | 236.483 |
| seq/s/gpu | 3.6950 |

### 在 max_bs=30 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 172.66 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **183.58** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=30 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=30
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
| 单 decode step 延时(= TPOT) | **40.799 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.799 ms |
| TPOT(decode 平均每 token) | 40.799 ms |
| tokens/s/gpu | 735.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.448 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.086 ms |
| MFU(Σ sol_math / 每步实测) | 13.35% |
| MBU(Σ sol_mem / 每步实测)  | 59.04% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 172.66 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **183.58** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 28.931 | 70.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.245 | 20.2% | 8 |
| GEMM | 2.220 | 5.4% | 32 |
| MoE 计算 | 0.807 | 2.0% | 8 |
| Elementwise / Norm | 0.596 | 1.5% | 24 |
| **合计** | **40.799** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0101106` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.038965` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.038965` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**3**
- **全局 batch**(DP=1 × per-DP):**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.722 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.95 |
| **tokens/s/gpu(单卡吞吐)** | **62.9** |
| tokens/s(整集群 / 单 decode worker) | 502.9 |
| seq/s(请求速率) | 2.527 |
| seq/s/gpu | 0.3160 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 17.27 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **41.20** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **47.722 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.722 ms |
| TPOT(decode 平均每 token) | 47.722 ms |
| tokens/s/gpu | 62.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.647 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.493 ms |
| MFU(Σ sol_math / 每步实测) | 11.83% |
| MBU(Σ sol_mem / 每步实测)  | 61.80% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 17.27 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.20** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17.221 | 36.1% | 8 |
| MoE 计算 | 14.866 | 31.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.879 | 18.6% | 8 |
| GEMM | 6.173 | 12.9% | 32 |
| Elementwise / Norm | 0.584 | 1.2% | 24 |
| **合计** | **47.722** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00604915` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0236599` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0236599` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **51.028 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 51.030 ms |
| TPOT(decode 平均每 token) | 51.028 ms |
| tokens/s/gpu | 19.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.701 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 32.907 ms |
| MFU(Σ sol_math / 每步实测) | 9.21% |
| MBU(Σ sol_mem / 每步实测)  | 64.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.76 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.99** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 20.549 | 40.3% | 7 |
| GEMM | 12.585 | 24.7% | 28 |
| Attention | 8.930 | 17.5% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.390 | 16.4% | 7 |
| Elementwise / Norm | 0.576 | 1.1% | 21 |
| **合计** | **51.030** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00314806` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0124453` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0124453` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.811 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 42.00 |
| **tokens/s/gpu(单卡吞吐)** | **42.0** |
| tokens/s(整集群 / 单 decode worker) | 336.0 |
| seq/s(请求速率) | 1.688 |
| seq/s/gpu | 0.2110 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 5.76 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **29.69** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **23.811 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.811 ms |
| TPOT(decode 平均每 token) | 23.811 ms |
| tokens/s/gpu | 42.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.250 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.713 ms |
| MFU(Σ sol_math / 每步实测) | 17.85% |
| MBU(Σ sol_mem / 每步实测)  | 44.99% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 5.76 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **29.69** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.973 | 33.5% | 8 |
| MoE 计算 | 5.548 | 23.3% | 8 |
| GEMM | 4.963 | 20.8% | 32 |
| Attention | 4.756 | 20.0% | 8 |
| Elementwise / Norm | 0.571 | 2.4% | 24 |
| **合计** | **23.811** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00151417` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00602247` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00602247` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 45.529 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.96 |
| **tokens/s/gpu(单卡吞吐)** | **22.0** |
| tokens/s(整集群 / 单 decode worker) | 175.7 |
| seq/s(请求速率) | 0.883 |
| seq/s/gpu | 0.1100 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 5.76 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **43.99** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **45.529 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 45.530 ms |
| TPOT(decode 平均每 token) | 45.529 ms |
| tokens/s/gpu | 22.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.514 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.205 ms |
| MFU(Σ sol_math / 每步实测) | 9.91% |
| MBU(Σ sol_mem / 每步实测)  | 61.95% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.76 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.99** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 17.613 | 38.7% | 8 |
| GEMM | 11.392 | 25.0% | 32 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.297 | 18.2% | 8 |
| Attention | 7.654 | 16.8% | 8 |
| Elementwise / Norm | 0.575 | 1.3% | 24 |
| **合计** | **45.530** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00269985` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0106912` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0106912` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**21**
- **全局 batch**(DP=1 × per-DP):**21**

### 在 max_bs=21 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.991 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **420.1** |
| tokens/s(整集群 / 单 decode worker) | 3360.6 |
| seq/s(请求速率) | 16.887 |
| seq/s/gpu | 2.1110 |

### 在 max_bs=21 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.93 |
| KV cache         | 120.86 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **159.09** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=21 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=21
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
| 单 decode step 延时(= TPOT) | **49.991 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.991 ms |
| TPOT(decode 平均每 token) | 49.991 ms |
| tokens/s/gpu | 420.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 16.890 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.405 ms |
| MFU(Σ sol_math / 每步实测) | 33.79% |
| MBU(Σ sol_mem / 每步实测)  | 62.82% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 120.86 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **159.09** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30.568 | 61.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.758 | 17.5% | 8 |
| MoE 计算 | 6.743 | 13.5% | 8 |
| GEMM | 3.325 | 6.7% | 32 |
| Elementwise / Norm | 0.598 | 1.2% | 24 |
| **合计** | **49.991** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0106752` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0410574` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0410574` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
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
| 单 decode step 延时(= TPOT) | **45.529 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 45.531 ms |
| TPOT(decode 平均每 token) | 45.529 ms |
| tokens/s/gpu | 22.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.514 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.206 ms |
| MFU(Σ sol_math / 每步实测) | 9.91% |
| MBU(Σ sol_mem / 每步实测)  | 61.95% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.93 |
| KV cache          | 5.76 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.99** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 17.613 | 38.7% | 7 |
| GEMM | 11.392 | 25.0% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.297 | 18.2% | 7 |
| Attention | 7.655 | 16.8% | 7 |
| Elementwise / Norm | 0.575 | 1.3% | 21 |
| **合计** | **45.531** | 100.0% | 70 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00269985` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0106912` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0106912` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**9**
- **全局 batch**(DP=1 × per-DP):**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 43.155 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.17 |
| **tokens/s/gpu(单卡吞吐)** | **208.5** |
| tokens/s(整集群 / 单 decode worker) | 13347.1 |
| seq/s(请求速率) | 67.071 |
| seq/s/gpu | 1.0480 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 51.80 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **62.72** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=9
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
| 单 decode step 延时(= TPOT) | **43.155 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 43.156 ms |
| TPOT(decode 平均每 token) | 43.155 ms |
| tokens/s/gpu | 208.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.055 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.159 ms |
| MFU(Σ sol_math / 每步实测) | 18.67% |
| MBU(Σ sol_mem / 每步实测)  | 60.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 51.80 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **62.72** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 28.931 | 67.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.009 | 18.6% | 8 |
| GEMM | 4.085 | 9.5% | 32 |
| MoE 计算 | 1.535 | 3.6% | 8 |
| Elementwise / Norm | 0.596 | 1.4% | 24 |
| **合计** | **43.156** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0101106` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.038965` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.038965` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**36**
- **全局 batch**(DP=1 × per-DP):**36**

### 在 max_bs=36 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.825 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.07 |
| **tokens/s/gpu(单卡吞吐)** | **722.5** |
| tokens/s(整集群 / 单 decode worker) | 5780.2 |
| seq/s(请求速率) | 29.046 |
| seq/s/gpu | 3.6310 |

### 在 max_bs=36 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 207.19 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **231.12** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=36 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=36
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
| 单 decode step 延时(= TPOT) | **49.825 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.825 ms |
| TPOT(decode 平均每 token) | 49.825 ms |
| tokens/s/gpu | 722.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.225 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.472 ms |
| MFU(Σ sol_math / 每步实测) | 12.49% |
| MBU(Σ sol_mem / 每步实测)  | 61.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 207.19 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **231.12** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.717 | 69.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 9.288 | 18.6% | 8 |
| MoE 计算 | 2.995 | 6.0% | 8 |
| GEMM | 2.223 | 4.5% | 32 |
| Elementwise / Norm | 0.602 | 1.2% | 24 |
| **合计** | **49.825** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0121021` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0463069` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0463069` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**16**
- **全局 batch**(DP=1 × per-DP):**16**

### 在 max_bs=16 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.403 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.24 |
| **tokens/s/gpu(单卡吞吐)** | **323.9** |
| tokens/s(整集群 / 单 decode worker) | 20727.4 |
| seq/s(请求速率) | 104.158 |
| seq/s/gpu | 1.6270 |

### 在 max_bs=16 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 92.08 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **103.01** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=16 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=16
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
| 单 decode step 延时(= TPOT) | **49.403 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.403 ms |
| TPOT(decode 平均每 token) | 49.403 ms |
| tokens/s/gpu | 323.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.237 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.201 ms |
| MFU(Σ sol_math / 每步实测) | 16.67% |
| MBU(Σ sol_mem / 每步实测)  | 63.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 92.08 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **103.01** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.305 | 73.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.955 | 16.1% | 8 |
| GEMM | 3.304 | 6.7% | 32 |
| MoE 计算 | 1.236 | 2.5% | 8 |
| Elementwise / Norm | 0.603 | 1.2% | 24 |
| **合计** | **49.403** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.012647` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0482976` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0482976` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**14**
- **全局 batch**(DP=1 × per-DP):**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 44.800 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.32 |
| **tokens/s/gpu(单卡吞吐)** | **312.5** |
| tokens/s(整集群 / 单 decode worker) | 19999.8 |
| seq/s(请求速率) | 100.502 |
| seq/s/gpu | 1.5700 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.62 |
| KV cache         | 80.57 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **91.50** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=14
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
| 单 decode step 延时(= TPOT) | **44.800 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 44.801 ms |
| TPOT(decode 平均每 token) | 44.800 ms |
| tokens/s/gpu | 312.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.989 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 27.562 ms |
| MFU(Σ sol_math / 每步实测) | 17.83% |
| MBU(Σ sol_mem / 每步实测)  | 61.52% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.62 |
| KV cache          | 80.57 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **91.50** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 31.767 | 70.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.900 | 17.6% | 8 |
| GEMM | 3.303 | 7.4% | 32 |
| MoE 计算 | 1.232 | 2.7% | 8 |
| Elementwise / Norm | 0.599 | 1.3% | 24 |
| **合计** | **44.801** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0110881` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0425818` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0425818` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**4**
- **全局 batch**(DP=1 × per-DP):**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.177 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.20 |
| **tokens/s/gpu(单卡吞吐)** | **84.8** |
| tokens/s(整集群 / 单 decode worker) | 678.3 |
| seq/s(请求速率) | 3.409 |
| seq/s/gpu | 0.4260 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 19.63 |
| KV cache         | 23.02 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **46.96** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-235B-A22B-FP8`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=4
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
| 单 decode step 延时(= TPOT) | **47.177 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.177 ms |
| TPOT(decode 平均每 token) | 47.177 ms |
| tokens/s/gpu | 84.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.551 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.694 ms |
| MFU(Σ sol_math / 每步实测) | 11.77% |
| MBU(Σ sol_mem / 每步实测)  | 60.82% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 19.63 |
| KV cache          | 23.02 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.96** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19.323 | 41.0% | 8 |
| MoE 计算 | 12.515 | 26.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 9.332 | 19.8% | 8 |
| GEMM | 5.420 | 11.5% | 32 |
| Elementwise / Norm | 0.586 | 1.2% | 24 |
| **合计** | **47.177** | 100.0% | 80 |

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
| `eff_inter_ll` | `0.55` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00678151` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0264533` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0264533` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

