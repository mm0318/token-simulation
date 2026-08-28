# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e ppu_m890p ppu_m890l ppu_m530 --model MiniMaxAI/MiniMax-M2.7 --best-parallel --wordy --quant best --db-mode sol empirical --tpot-slo 50 --isl 4000 32000 64000 --osl 200 --report results/llm-decode-MiniMax-M2.7.md
```
# 紧凑汇总

> **模型**:MiniMaxAI/MiniMax-M2.7  **量化**:`nvfp4`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ascend_950pr` | `SOL` | 1/4/4 | 69 | **1386** | 14.2% | 0.31x | 10 | **200** | 7.4% | 0.28x | 6 | **120** | 7.1% | 0.33x |
| `h20` | `SOL` | 1/8/8 | 214 | **4423** | 52.8% | 1.00x | 28 | **726** | 24.7% | 1.00x | 14 | **365** | 21.7% | 1.00x |
| `mi355x` | `SOL` | 1/8/8 | 536 | **11444** | 23.4% | 2.59x | 69 | **1688** | 10.2% | 2.33x | 35 | **856** | 9.0% | 2.34x |
| `h20_96gb` | `SOL` | 1/8/8 | 124 | **4105** | 52.5% | 0.93x | 16 | **605** | 24.6% | 0.83x | 8 | **304** | 22.1% | 0.83x |
| `rtx_pro_6000` | `SOL` | 1/8/8 | 80 | **1614** | 26.1% | 0.36x | 13 | **266** | 9.7% | 0.37x | 6 | **132** | 8.4% | 0.36x |
| `ppu_m890l` | `SOL` | 1/64/64 | 175 | **5233** | 23.7% | 1.18x | 22 | **722** | 14.4% | 0.99x | 11 | **363** | 13.6% | 0.99x |
| `mi308x` | `SOL` | 1/8/8 | 282 | **5659** | 52.8% | 1.28x | 41 | **1005** | 25.1% | 1.38x | 20 | **505** | 21.9% | 1.38x |
| `h800_sxm` | `SOL` | 1/8/8 | 92 | **3158** | 21.5% | 0.71x | 12 | **444** | 12.0% | 0.61x | 6 | **224** | 11.2% | 0.61x |
| `b300_sxm` | `SOL` | 1/8/8 | 536 | **12320** | 17.3% | 2.79x | 69 | **1706** | 9.4% | 2.35x | 35 | **861** | 8.7% | 2.36x |
| `rtx4090_48gb` | `SOL` | 1/8/8 | 21 | **425** | 15.0% | 0.10x | 3 | **75** | 8.4% | 0.10x | 1 | **46** | 13.1% | 0.13x |
| `rtx4090` | `SOL` | 1/8/8 | 1 | **70** | 19.1% | 0.02x | 1 | **56** | 15.7% | 0.08x | 1 | **46** | 13.1% | 0.13x |
| `rtx5090` | `SOL` | 1/8/8 | 20 | **954** | 24.6% | 0.22x | 2 | **151** | 21.6% | 0.21x | 1 | **92** | 25.0% | 0.25x |
| `l20` | `SOL` | 1/8/8 | 12 | **242** | 11.6% | 0.05x | 3 | **65** | 7.7% | 0.09x | 1 | **40** | 11.8% | 0.11x |
| `ppu_m890p` | `SOL` | 1/64/64 | 270 | **5410** | 20.8% | 1.22x | 35 | **758** | 11.5% | 1.04x | 17 | **380** | 10.8% | 1.04x |
| `ppu_m530` | `SOL` | 1/64/64 | 111 | **3574** | 26.3% | 0.81x | 14 | **491** | 15.5% | 0.68x | 7 | **247** | 14.6% | 0.68x |
| `rtx_pro_5000` | `SOL` | 1/8/8 | 66 | **1328** | 24.4% | 0.30x | 10 | **209** | 9.9% | 0.29x | 5 | **106** | 8.6% | 0.29x |
| `h100_sxm` | `SOL` | 1/8/8 | 92 | **3315** | 17.7% | 0.75x | 12 | **447** | 11.4% | 0.62x | 6 | **224** | 10.9% | 0.61x |
| `gb200` | `SOL` | 1/64/64 | 354 | **12340** | 20.6% | 2.79x | 46 | **1714** | 12.4% | 2.36x | 23 | **863** | 11.7% | 2.36x |
| `h200_sxm` | `SOL` | 1/8/8 | 214 | **6044** | 22.9% | 1.37x | 28 | **840** | 11.5% | 1.16x | 14 | **423** | 10.6% | 1.16x |
| `b200_sxm` | `SOL` | 1/8/8 | 318 | **11477** | 20.6% | 2.59x | 41 | **1578** | 12.6% | 2.17x | 20 | **791** | 12.2% | 2.16x |
| `gb300` | `SOL` | 1/64/64 | 540 | **12828** | 17.5% | 2.90x | 70 | **1784** | 9.5% | 2.46x | 35 | **899** | 8.8% | 2.46x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/8/8 | 3 | **73** | 7.8% | 0.02x | 2 | **50** | 7.8% | 0.10x | 1 | **33** | 9.4% | 0.12x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/8/8 | 36 | **729** | 15.7% | 0.23x | 6 | **126** | 8.0% | 0.24x | 3 | **69** | 7.9% | 0.26x |
| `h20` | `EMPIRICAL` | 1/8/8 | 157 | **3155** | 39.0% | 1.00x | 26 | **530** | 18.4% | 1.00x | 13 | **267** | 16.2% | 1.00x |
| `h200_sxm` | `EMPIRICAL` | 1/8/8 | 214 | **4337** | 16.4% | 1.37x | 28 | **621** | 8.5% | 1.17x | 14 | **313** | 7.8% | 1.17x |
| `ascend_950pr` | `EMPIRICAL` | 1/4/4 | 33 | **664** | 9.4% | 0.21x | 6 | **129** | 6.9% | 0.24x | 4 | **86** | 6.9% | 0.32x |
| `rtx5090` | `EMPIRICAL` | 1/8/8 | 20 | **644** | 16.6% | 0.20x | 2 | **101** | 14.4% | 0.19x | 1 | **58** | 15.8% | 0.22x |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 318 | **8044** | 14.4% | 2.55x | 41 | **1134** | 9.1% | 2.14x | 20 | **568** | 8.8% | 2.13x |
| `gb200` | `EMPIRICAL` | 1/64/64 | 354 | **8651** | 14.5% | 2.74x | 46 | **1236** | 8.9% | 2.33x | 23 | **624** | 8.5% | 2.33x |
| `h20_96gb` | `EMPIRICAL` | 1/8/8 | 124 | **2950** | 37.7% | 0.94x | 16 | **440** | 17.9% | 0.83x | 8 | **221** | 16.1% | 0.83x |
| `b300_sxm` | `EMPIRICAL` | 1/8/8 | 428 | **8561** | 13.0% | 2.71x | 62 | **1245** | 7.3% | 2.35x | 31 | **629** | 6.9% | 2.35x |
| `mi308x` | `EMPIRICAL` | 1/8/8 | 198 | **3961** | 38.4% | 1.26x | 36 | **726** | 18.8% | 1.37x | 18 | **368** | 16.4% | 1.38x |
| `l20` | `EMPIRICAL` | 1/8/8 | 3 | **64** | 7.1% | 0.02x | 2 | **44** | 7.1% | 0.08x | 1 | **29** | 8.5% | 0.11x |
| `rtx4090` | `EMPIRICAL` | 1/8/8 | 1 | **47** | 12.7% | 0.01x | 1 | **39** | 10.9% | 0.07x | 1 | **33** | 9.4% | 0.12x |
| `gb300` | `EMPIRICAL` | 1/64/64 | 451 | **9020** | 13.1% | 2.86x | 65 | **1311** | 7.3% | 2.47x | 33 | **664** | 6.8% | 2.48x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/8/8 | 45 | **908** | 16.9% | 0.29x | 8 | **166** | 8.0% | 0.31x | 4 | **85** | 7.1% | 0.32x |
| `mi355x` | `EMPIRICAL` | 1/8/8 | 379 | **7582** | 17.0% | 2.40x | 61 | **1223** | 7.9% | 2.31x | 31 | **624** | 7.1% | 2.34x |
| `ppu_m530` | `EMPIRICAL` | 1/64/64 | 111 | **2556** | 18.8% | 0.81x | 14 | **357** | 11.3% | 0.67x | 7 | **180** | 10.6% | 0.67x |
| `h100_sxm` | `EMPIRICAL` | 1/8/8 | 92 | **2378** | 12.7% | 0.75x | 12 | **326** | 8.3% | 0.61x | 6 | **164** | 8.0% | 0.61x |
| `ppu_m890l` | `EMPIRICAL` | 1/64/64 | 175 | **3791** | 17.1% | 1.20x | 22 | **528** | 10.5% | 1.00x | 11 | **265** | 10.0% | 0.99x |
| `h800_sxm` | `EMPIRICAL` | 1/8/8 | 92 | **2220** | 15.1% | 0.70x | 12 | **323** | 8.7% | 0.61x | 6 | **163** | 8.2% | 0.61x |
| `ppu_m890p` | `EMPIRICAL` | 1/64/64 | 193 | **3865** | 16.2% | 1.23x | 27 | **548** | 9.5% | 1.03x | 13 | **274** | 9.0% | 1.03x |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (decode)

> **模型**:MiniMaxAI/MiniMax-M2.7  **并行**:TP=1 DP=4 EP=4 MoE-TP=1  **量化 baseline**:`nvfp4` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TPOT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TPOT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TPOT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ascend_950pr` | `SOL` | 69 | 49.8 ms | **1386** | 10 | 50.0 ms | **200** | 6 | 49.9 ms | **120** |
| `h20` | `SOL` | 214 | 48.4 ms | **4423** | 28 | 38.6 ms | **726** | 14 | 38.3 ms | **365** |
| `mi355x` | `SOL` | 536 | 46.8 ms | **11444** | 69 | 40.9 ms | **1688** | 35 | 40.9 ms | **856** |
| `h20_96gb` | `SOL` | 124 | 30.2 ms | **4105** | 16 | 26.5 ms | **605** | 8 | 26.3 ms | **304** |
| `rtx_pro_6000` | `SOL` | 80 | 49.6 ms | **1614** | 13 | 48.9 ms | **266** | 6 | 45.4 ms | **132** |
| `ppu_m890l` | `SOL` | 175 | 33.4 ms | **5233** | 22 | 30.5 ms | **722** | 11 | 30.3 ms | **363** |
| `mi308x` | `SOL` | 282 | 49.8 ms | **5659** | 41 | 40.8 ms | **1005** | 20 | 39.6 ms | **505** |
| `h800_sxm` | `SOL` | 92 | 29.1 ms | **3158** | 12 | 27.0 ms | **444** | 6 | 26.8 ms | **224** |
| `b300_sxm` | `SOL` | 536 | 43.5 ms | **12320** | 69 | 40.4 ms | **1706** | 35 | 40.7 ms | **861** |
| `rtx4090_48gb` | `SOL` | 21 | 49.5 ms | **425** | 3 | 40.1 ms | **75** | 1 | 21.7 ms | **46** |
| `rtx4090` | `SOL` | 1 | 14.2 ms | **70** | 1 | 17.7 ms | **56** | 1 | 21.7 ms | **46** |
| `rtx5090` | `SOL` | 20 | 21.0 ms | **954** | 2 | 13.2 ms | **151** | 1 | 10.9 ms | **92** |
| `l20` | `SOL` | 12 | 49.6 ms | **242** | 3 | 46.4 ms | **65** | 1 | 24.9 ms | **40** |
| `ppu_m890p` | `SOL` | 270 | 49.9 ms | **5410** | 35 | 46.2 ms | **758** | 17 | 44.8 ms | **380** |
| `ppu_m530` | `SOL` | 111 | 31.1 ms | **3574** | 14 | 28.5 ms | **491** | 7 | 28.4 ms | **247** |
| `rtx_pro_5000` | `SOL` | 66 | 49.7 ms | **1328** | 10 | 47.9 ms | **209** | 5 | 47.2 ms | **106** |
| `h100_sxm` | `SOL` | 92 | 27.8 ms | **3315** | 12 | 26.9 ms | **447** | 6 | 26.7 ms | **224** |
| `gb200` | `SOL` | 354 | 28.7 ms | **12340** | 46 | 26.8 ms | **1714** | 23 | 26.6 ms | **863** |
| `h200_sxm` | `SOL` | 214 | 35.4 ms | **6044** | 28 | 33.3 ms | **840** | 14 | 33.1 ms | **423** |
| `b200_sxm` | `SOL` | 318 | 27.7 ms | **11477** | 41 | 26.0 ms | **1578** | 20 | 25.3 ms | **791** |
| `gb300` | `SOL` | 540 | 42.1 ms | **12828** | 70 | 39.2 ms | **1784** | 35 | 38.9 ms | **899** |
| `rtx4090_48gb` | `EMPIRICAL` | 3 | 40.9 ms | **73** | 2 | 39.6 ms | **50** | 1 | 30.5 ms | **33** |
| `rtx_pro_5000` | `EMPIRICAL` | 36 | 49.4 ms | **729** | 6 | 47.8 ms | **126** | 3 | 43.4 ms | **69** |
| `h20` | `EMPIRICAL` | 157 | 49.8 ms | **3155** | 26 | 49.1 ms | **530** | 13 | 48.7 ms | **267** |
| `h200_sxm` | `EMPIRICAL` | 214 | 49.3 ms | **4337** | 28 | 45.1 ms | **621** | 14 | 44.7 ms | **313** |
| `ascend_950pr` | `EMPIRICAL` | 33 | 49.7 ms | **664** | 6 | 46.7 ms | **129** | 4 | 46.6 ms | **86** |
| `rtx5090` | `EMPIRICAL` | 20 | 31.0 ms | **644** | 2 | 19.9 ms | **101** | 1 | 17.2 ms | **58** |
| `b200_sxm` | `EMPIRICAL` | 318 | 39.5 ms | **8044** | 41 | 36.1 ms | **1134** | 20 | 35.2 ms | **568** |
| `gb200` | `EMPIRICAL` | 354 | 40.9 ms | **8651** | 46 | 37.2 ms | **1236** | 23 | 36.9 ms | **624** |
| `h20_96gb` | `EMPIRICAL` | 124 | 42.0 ms | **2950** | 16 | 36.4 ms | **440** | 8 | 36.1 ms | **221** |
| `b300_sxm` | `EMPIRICAL` | 428 | 50.0 ms | **8561** | 62 | 49.8 ms | **1245** | 31 | 49.3 ms | **629** |
| `mi308x` | `EMPIRICAL` | 198 | 50.0 ms | **3961** | 36 | 49.6 ms | **726** | 18 | 49.0 ms | **368** |
| `l20` | `EMPIRICAL` | 3 | 46.5 ms | **64** | 2 | 45.1 ms | **44** | 1 | 34.5 ms | **29** |
| `rtx4090` | `EMPIRICAL` | 1 | 21.4 ms | **47** | 1 | 25.5 ms | **39** | 1 | 30.5 ms | **33** |
| `gb300` | `EMPIRICAL` | 451 | 50.0 ms | **9020** | 65 | 49.6 ms | **1311** | 33 | 49.7 ms | **664** |
| `rtx_pro_6000` | `EMPIRICAL` | 45 | 49.6 ms | **908** | 8 | 48.2 ms | **166** | 4 | 47.3 ms | **85** |
| `mi355x` | `EMPIRICAL` | 379 | 50.0 ms | **7582** | 61 | 49.9 ms | **1223** | 31 | 49.7 ms | **624** |
| `ppu_m530` | `EMPIRICAL` | 111 | 43.4 ms | **2556** | 14 | 39.2 ms | **357** | 7 | 39.0 ms | **180** |
| `h100_sxm` | `EMPIRICAL` | 92 | 38.7 ms | **2378** | 12 | 36.8 ms | **326** | 6 | 36.6 ms | **164** |
| `ppu_m890l` | `EMPIRICAL` | 175 | 46.2 ms | **3791** | 22 | 41.7 ms | **528** | 11 | 41.4 ms | **265** |
| `h800_sxm` | `EMPIRICAL` | 92 | 41.4 ms | **2220** | 12 | 37.2 ms | **323** | 6 | 36.8 ms | **163** |
| `ppu_m890p` | `EMPIRICAL` | 193 | 49.9 ms | **3865** | 27 | 49.2 ms | **548** | 13 | 47.5 ms | **274** |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ascend_950pr` | `SOL` | 14.2% | 89.0% | 0% | 7.4% | 94.2% | 0% | 7.1% | 94.5% | 0% |
| `h20` | `SOL` | 52.8% | 73.5% | 0% | 24.7% | 92.7% | 0% | 21.7% | 93.1% | 0% |
| `mi355x` | `SOL` | 23.4% | 80.5% | 0% | 10.2% | 91.9% | 0% | 9.0% | 92.9% | 0% |
| `h20_96gb` | `SOL` | 52.5% | 79.1% | 0% | 24.6% | 89.9% | 0% | 22.1% | 90.2% | 0% |
| `rtx_pro_6000` | `SOL` | 26.1% | 76.9% | 0% | 9.7% | 91.9% | 0% | 8.4% | 93.1% | 0% |
| `ppu_m890l` | `SOL` | 23.7% | 85.5% | 0% | 14.4% | 91.4% | 0% | 13.6% | 91.6% | 0% |
| `mi308x` | `SOL` | 52.8% | 68.9% | 0% | 25.1% | 92.4% | 0% | 21.9% | 93.0% | 0% |
| `h800_sxm` | `SOL` | 21.5% | 83.0% | 0% | 12.0% | 89.6% | 0% | 11.2% | 90.2% | 0% |
| `b300_sxm` | `SOL` | 17.3% | 86.7% | 0% | 9.4% | 92.8% | 0% | 8.7% | 93.4% | 0% |
| `rtx4090_48gb` | `SOL` | 15.0% | 86.8% | 0% | 8.4% | 92.4% | 0% | 13.1% | 87.7% | 0% |
| `rtx4090` | `SOL` | 19.1% | 81.2% | 0% | 15.7% | 84.9% | 0% | 13.1% | 87.7% | 0% |
| `rtx5090` | `SOL` | 24.6% | 77.5% | 0% | 21.6% | 79.5% | 0% | 25.0% | 76.2% | 0% |
| `l20` | `SOL` | 11.6% | 89.8% | 0% | 7.7% | 93.3% | 0% | 11.8% | 89.2% | 0% |
| `ppu_m890p` | `SOL` | 20.8% | 86.9% | 0% | 11.5% | 94.1% | 0% | 10.8% | 94.2% | 0% |
| `ppu_m530` | `SOL` | 26.3% | 85.1% | 0% | 15.5% | 90.6% | 0% | 14.6% | 90.9% | 0% |
| `rtx_pro_5000` | `SOL` | 24.4% | 80.1% | 0% | 9.9% | 92.5% | 0% | 8.6% | 93.6% | 0% |
| `h100_sxm` | `SOL` | 17.7% | 87.1% | 0% | 11.4% | 90.2% | 0% | 10.9% | 90.5% | 0% |
| `gb200` | `SOL` | 20.6% | 83.6% | 0% | 12.4% | 89.7% | 0% | 11.7% | 90.2% | 0% |
| `h200_sxm` | `SOL` | 22.9% | 85.8% | 0% | 11.5% | 91.6% | 0% | 10.6% | 92.0% | 0% |
| `b200_sxm` | `SOL` | 20.6% | 84.2% | 0% | 12.6% | 89.5% | 0% | 12.2% | 89.7% | 0% |
| `gb300` | `SOL` | 17.5% | 86.1% | 0% | 9.5% | 92.6% | 0% | 8.8% | 93.1% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 7.8% | 64.9% | 0% | 7.8% | 65.8% | 0% | 9.4% | 62.6% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 15.7% | 56.8% | 0% | 8.0% | 67.3% | 0% | 7.9% | 67.2% | 0% |
| `h20` | `EMPIRICAL` | 39.0% | 56.6% | 0% | 18.4% | 68.8% | 0% | 16.2% | 69.2% | 0% |
| `h200_sxm` | `EMPIRICAL` | 16.4% | 61.5% | 0% | 8.5% | 67.7% | 0% | 7.8% | 68.2% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 9.4% | 65.3% | 0% | 6.9% | 68.4% | 0% | 6.9% | 68.7% | 0% |
| `rtx5090` | `EMPIRICAL` | 16.6% | 52.3% | 0% | 14.4% | 53.0% | 0% | 15.8% | 48.4% | 0% |
| `b200_sxm` | `EMPIRICAL` | 14.4% | 59.0% | 0% | 9.1% | 64.4% | 0% | 8.8% | 64.5% | 0% |
| `gb200` | `EMPIRICAL` | 14.5% | 58.6% | 0% | 8.9% | 64.7% | 0% | 8.5% | 65.1% | 0% |
| `h20_96gb` | `EMPIRICAL` | 37.7% | 56.9% | 0% | 17.9% | 65.4% | 0% | 16.1% | 65.7% | 0% |
| `b300_sxm` | `EMPIRICAL` | 13.0% | 61.2% | 0% | 7.3% | 68.2% | 0% | 6.9% | 68.7% | 0% |
| `mi308x` | `EMPIRICAL` | 38.4% | 51.8% | 0% | 18.8% | 68.2% | 0% | 16.4% | 68.9% | 0% |
| `l20` | `EMPIRICAL` | 7.1% | 66.5% | 0% | 7.1% | 67.4% | 0% | 8.5% | 64.5% | 0% |
| `rtx4090` | `EMPIRICAL` | 12.7% | 53.9% | 0% | 10.9% | 59.1% | 0% | 9.4% | 62.6% | 0% |
| `gb300` | `EMPIRICAL` | 13.1% | 60.8% | 0% | 7.3% | 68.1% | 0% | 6.8% | 68.8% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 16.9% | 53.6% | 0% | 8.0% | 66.6% | 0% | 7.1% | 67.9% | 0% |
| `mi355x` | `EMPIRICAL` | 17.0% | 54.7% | 0% | 7.9% | 67.1% | 0% | 7.1% | 68.2% | 0% |
| `ppu_m530` | `EMPIRICAL` | 18.8% | 60.9% | 0% | 11.3% | 65.8% | 0% | 10.6% | 66.1% | 0% |
| `h100_sxm` | `EMPIRICAL` | 12.7% | 62.5% | 0% | 8.3% | 65.8% | 0% | 8.0% | 66.0% | 0% |
| `ppu_m890l` | `EMPIRICAL` | 17.1% | 62.0% | 0% | 10.5% | 66.8% | 0% | 10.0% | 67.0% | 0% |
| `h800_sxm` | `EMPIRICAL` | 15.1% | 58.4% | 0% | 8.7% | 65.1% | 0% | 8.2% | 65.7% | 0% |
| `ppu_m890p` | `EMPIRICAL` | 16.2% | 62.9% | 0% | 9.5% | 68.7% | 0% | 9.0% | 68.6% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TPOT ms | `ascend_950pr` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TPOT ms | `h20` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TPOT ms | `mi355x` (SOL) tok/s/gpu | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TPOT ms | `h20_96gb` (SOL) tok/s/gpu | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TPOT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `ppu_m890l` (SOL) BS | `ppu_m890l` (SOL) TPOT ms | `ppu_m890l` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TPOT ms | `mi308x` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TPOT ms | `h800_sxm` (SOL) tok/s/gpu | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TPOT ms | `b300_sxm` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TPOT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TPOT ms | `rtx4090` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TPOT ms | `rtx5090` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TPOT ms | `l20` (SOL) tok/s/gpu | `ppu_m890p` (SOL) BS | `ppu_m890p` (SOL) TPOT ms | `ppu_m890p` (SOL) tok/s/gpu | `ppu_m530` (SOL) BS | `ppu_m530` (SOL) TPOT ms | `ppu_m530` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TPOT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TPOT ms | `h100_sxm` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TPOT ms | `gb200` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TPOT ms | `h200_sxm` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TPOT ms | `b200_sxm` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TPOT ms | `gb300` (SOL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TPOT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TPOT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TPOT ms | `h20` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TPOT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TPOT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TPOT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TPOT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TPOT ms | `gb200` (EMPIRICAL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TPOT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TPOT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TPOT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TPOT ms | `l20` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TPOT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TPOT ms | `gb300` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TPOT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TPOT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `ppu_m530` (EMPIRICAL) BS | `ppu_m530` (EMPIRICAL) TPOT ms | `ppu_m530` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TPOT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `ppu_m890l` (EMPIRICAL) BS | `ppu_m890l` (EMPIRICAL) TPOT ms | `ppu_m890l` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TPOT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `ppu_m890p` (EMPIRICAL) BS | `ppu_m890p` (EMPIRICAL) TPOT ms | `ppu_m890p` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 69 | 49.8 | **1386** | 214 | 48.4 | **4423** | 536 | 46.8 | **11444** | 124 | 30.2 | **4105** | 80 | 49.6 | **1614** | 175 | 33.4 | **5233** | 282 | 49.8 | **5659** | 92 | 29.1 | **3158** | 536 | 43.5 | **12320** | 21 | 49.5 | **425** | 1 | 14.2 | **70** | 20 | 21.0 | **954** | 12 | 49.6 | **242** | 270 | 49.9 | **5410** | 111 | 31.1 | **3574** | 66 | 49.7 | **1328** | 92 | 27.8 | **3315** | 354 | 28.7 | **12340** | 214 | 35.4 | **6044** | 318 | 27.7 | **11477** | 540 | 42.1 | **12828** | 3 | 40.9 | **73** | 36 | 49.4 | **729** | 157 | 49.8 | **3155** | 214 | 49.3 | **4337** | 33 | 49.7 | **664** | 20 | 31.0 | **644** | 318 | 39.5 | **8044** | 354 | 40.9 | **8651** | 124 | 42.0 | **2950** | 428 | 50.0 | **8561** | 198 | 50.0 | **3961** | 3 | 46.5 | **64** | 1 | 21.4 | **47** | 451 | 50.0 | **9020** | 45 | 49.6 | **908** | 379 | 50.0 | **7582** | 111 | 43.4 | **2556** | 92 | 38.7 | **2378** | 175 | 46.2 | **3791** | 92 | 41.4 | **2220** | 193 | 49.9 | **3865** |
| 32000 | 10 | 50.0 | **200** | 28 | 38.6 | **726** | 69 | 40.9 | **1688** | 16 | 26.5 | **605** | 13 | 48.9 | **266** | 22 | 30.5 | **722** | 41 | 40.8 | **1005** | 12 | 27.0 | **444** | 69 | 40.4 | **1706** | 3 | 40.1 | **75** | 1 | 17.7 | **56** | 2 | 13.2 | **151** | 3 | 46.4 | **65** | 35 | 46.2 | **758** | 14 | 28.5 | **491** | 10 | 47.9 | **209** | 12 | 26.9 | **447** | 46 | 26.8 | **1714** | 28 | 33.3 | **840** | 41 | 26.0 | **1578** | 70 | 39.2 | **1784** | 2 | 39.6 | **50** | 6 | 47.8 | **126** | 26 | 49.1 | **530** | 28 | 45.1 | **621** | 6 | 46.7 | **129** | 2 | 19.9 | **101** | 41 | 36.1 | **1134** | 46 | 37.2 | **1236** | 16 | 36.4 | **440** | 62 | 49.8 | **1245** | 36 | 49.6 | **726** | 2 | 45.1 | **44** | 1 | 25.5 | **39** | 65 | 49.6 | **1311** | 8 | 48.2 | **166** | 61 | 49.9 | **1223** | 14 | 39.2 | **357** | 12 | 36.8 | **326** | 22 | 41.7 | **528** | 12 | 37.2 | **323** | 27 | 49.2 | **548** |
| 64000 | 6 | 49.9 | **120** | 14 | 38.3 | **365** | 35 | 40.9 | **856** | 8 | 26.3 | **304** | 6 | 45.4 | **132** | 11 | 30.3 | **363** | 20 | 39.6 | **505** | 6 | 26.8 | **224** | 35 | 40.7 | **861** | 1 | 21.7 | **46** | 1 | 21.7 | **46** | 1 | 10.9 | **92** | 1 | 24.9 | **40** | 17 | 44.8 | **380** | 7 | 28.4 | **247** | 5 | 47.2 | **106** | 6 | 26.7 | **224** | 23 | 26.6 | **863** | 14 | 33.1 | **423** | 20 | 25.3 | **791** | 35 | 38.9 | **899** | 1 | 30.5 | **33** | 3 | 43.4 | **69** | 13 | 48.7 | **267** | 14 | 44.7 | **313** | 4 | 46.6 | **86** | 1 | 17.2 | **58** | 20 | 35.2 | **568** | 23 | 36.9 | **624** | 8 | 36.1 | **221** | 31 | 49.3 | **629** | 18 | 49.0 | **368** | 1 | 34.5 | **29** | 1 | 30.5 | **33** | 33 | 49.7 | **664** | 4 | 47.3 | **85** | 31 | 49.7 | **624** | 7 | 39.0 | **180** | 6 | 36.6 | **164** | 11 | 41.4 | **265** | 6 | 36.8 | **163** | 13 | 47.5 | **274** |
# 各 ISL 详细拆解

## ISL=4000, `ascend_950pr` (SOL), BS=69, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.439 | 47.1% | `generation_attention` (query_generation_attention, memory): attn b=69 s=4176 n=48/n_kv=8 h=128  → 单次 **0.3621 ms** × 62 层 = **22.448 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 69×8192×3072 (nvfp4)  → 单次 **0.0091 ms** × 62 层 = **0.565 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 69×3072×6144 (nvfp4)  → 单次 **0.0069 ms** × 62 层 = **0.425 ms** |
| Logits + Other | 0.786 | 1.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 69×200064×3072 (float16)  → 单次 **0.7858 ms** × 1 层 = **0.786 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 423,936B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.131 | 0.3% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,695,744B  → 单次 **0.0011 ms** × 62 层 = **0.066 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,695,744B  → 单次 **0.0011 ms** × 62 层 = **0.066 ms** |
| * GEMM | 0.079 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 69×256×3072 (float16)  → 单次 **0.0013 ms** × 62 层 = **0.079 ms** |
| * MoE Communication | 5.484 | 11.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=69·topk=8, H=3072, D+C=1,695,744+3,391,488B, intra on bw=1.500e+11B/s  → 单次 **0.0884 ms** × 62 层 = **5.484 ms** |
| * MoE Compute | 19.877 | 39.9% | `generation_moe` (query_moe, memory): MoE tok=276·topk=8, H=3072, I=1536, E=256/EP=4  → 单次 **0.3206 ms** × 62 层 = **19.877 ms** |
| **总计** | **49.796** | **100%** | |

> 通信合计:5.48 ms(11.0%)  — 计算合计:44.31 ms(89.0%)  — 通信/计算 = 0.12×

## ISL=4000, `h20` (SOL), BS=214, TPOT=48.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.118 | 64.3% | `generation_attention` (query_generation_attention, memory): attn b=214 s=4176 n=48/n_kv=8 h=128  → 单次 **0.4382 ms** × 62 层 = **27.170 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 214×8192×3072 (fp8)  → 单次 **0.0364 ms** × 62 层 = **2.256 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 214×3072×6144 (fp8)  → 单次 **0.0273 ms** × 62 层 = **1.692 ms** |
| Logits + Other | 1.778 | 3.7% | `generation_logits_gemm` (query_gemm, compute): GEMM 214×200064×3072 (float16)  → 单次 **1.7773 ms** × 1 层 = **1.777 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,314,816B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.159 | 0.3% | `generation_add_norm_1` (query_mem_op, memory): mem-op 5,259,264B  → 单次 **0.0013 ms** × 62 层 = **0.080 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 5,259,264B  → 单次 **0.0013 ms** × 62 层 = **0.080 ms** |
| * GEMM | 0.141 | 0.3% | `generation_router_gemm` (query_gemm, compute): GEMM 214×256×3072 (float16)  → 单次 **0.0023 ms** × 62 层 = **0.141 ms** |
| * MoE Communication | 5.037 | 10.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=214·topk=8, H=3072, D+C=5,259,264+10,518,528B, intra on bw=450,000,000,000B/s  → 单次 **0.0812 ms** × 62 层 = **5.037 ms** |
| * MoE Compute | 10.152 | 21.0% | `generation_moe` (query_moe, compute): MoE tok=1712·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1637 ms** × 62 层 = **10.152 ms** |
| **总计** | **48.385** | **100%** | |

> 通信合计:5.04 ms(10.4%)  — 计算合计:43.35 ms(89.6%)  — 通信/计算 = 0.12×

## ISL=4000, `mi355x` (SOL), BS=536, TPOT=46.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.167 | 75.1% | `generation_attention` (query_generation_attention, memory): attn b=536 s=4176 n=48/n_kv=8 h=128  → 单次 **0.5625 ms** × 62 层 = **34.876 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 536×8192×3072 (nvfp4)  → 单次 **0.0027 ms** × 62 层 = **0.166 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 536×3072×6144 (nvfp4)  → 单次 **0.0020 ms** × 62 层 = **0.125 ms** |
| Logits + Other | 0.262 | 0.6% | `generation_logits_gemm` (query_gemm, compute): GEMM 536×200064×3072 (float16)  → 单次 **0.2618 ms** × 1 层 = **0.262 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 3,293,184B  → 单次 **0.0004 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.204 | 0.4% | `generation_add_norm_1` (query_mem_op, memory): mem-op 13,172,736B  → 单次 **0.0016 ms** × 62 层 = **0.102 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 13,172,736B  → 单次 **0.0016 ms** × 62 层 = **0.102 ms** |
| * GEMM | 0.040 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 536×256×3072 (float16)  → 单次 **0.0006 ms** × 62 层 = **0.040 ms** |
| * MoE Communication | 8.992 | 19.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=536·topk=8, H=3072, D+C=13,172,736+26,345,472B, intra on bw=5.375e+11B/s  → 单次 **0.1450 ms** × 62 层 = **8.992 ms** |
| * MoE Compute | 2.176 | 4.6% | `generation_moe` (query_moe, memory): MoE tok=4288·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0351 ms** × 62 层 = **2.176 ms** |
| **总计** | **46.841** | **100%** | |

> 通信合计:8.99 ms(19.2%)  — 计算合计:37.85 ms(80.8%)  — 通信/计算 = 0.24×

## ISL=4000, `h20_96gb` (SOL), BS=124, TPOT=30.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18.031 | 59.7% | `generation_attention` (query_generation_attention, memory): attn b=124 s=4176 n=48/n_kv=8 h=128  → 单次 **0.2539 ms** × 62 层 = **15.743 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 124×8192×3072 (fp8)  → 单次 **0.0211 ms** × 62 层 = **1.307 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 124×3072×6144 (fp8)  → 单次 **0.0158 ms** × 62 层 = **0.980 ms** |
| Logits + Other | 1.030 | 3.4% | `generation_logits_gemm` (query_gemm, compute): GEMM 124×200064×3072 (float16)  → 单次 **1.0299 ms** × 1 层 = **1.030 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 761,856B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.092 | 0.3% | `generation_add_norm_1` (query_mem_op, memory): mem-op 3,047,424B  → 单次 **0.0007 ms** × 62 层 = **0.046 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 3,047,424B  → 单次 **0.0007 ms** × 62 层 = **0.046 ms** |
| * GEMM | 0.082 | 0.3% | `generation_router_gemm` (query_gemm, compute): GEMM 124×256×3072 (float16)  → 单次 **0.0013 ms** × 62 层 = **0.082 ms** |
| * MoE Communication | 3.962 | 13.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=124·topk=8, H=3072, D+C=3,047,424+6,094,848B, intra on bw=450,000,000,000B/s  → 单次 **0.0639 ms** × 62 层 = **3.962 ms** |
| * MoE Compute | 7.011 | 23.2% | `generation_moe` (query_moe, memory): MoE tok=992·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1131 ms** × 62 层 = **7.011 ms** |
| **总计** | **30.208** | **100%** | |

> 通信合计:3.96 ms(13.1%)  — 计算合计:26.25 ms(86.9%)  — 通信/计算 = 0.15×

## ISL=4000, `rtx_pro_6000` (SOL), BS=80, TPOT=49.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.073 | 54.6% | `generation_attention` (query_generation_attention, memory): attn b=80 s=4176 n=48/n_kv=8 h=128  → 单次 **0.4206 ms** × 62 层 = **26.076 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 80×8192×3072 (nvfp4)  → 单次 **0.0092 ms** × 62 层 = **0.569 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 80×3072×6144 (nvfp4)  → 单次 **0.0069 ms** × 62 层 = **0.428 ms** |
| Logits + Other | 0.790 | 1.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 80×200064×3072 (float16)  → 单次 **0.7900 ms** × 1 层 = **0.790 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 491,520B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.153 | 0.3% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,966,080B  → 单次 **0.0012 ms** × 62 层 = **0.076 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,966,080B  → 单次 **0.0012 ms** × 62 层 = **0.076 ms** |
| * GEMM | 0.082 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 80×256×3072 (float16)  → 单次 **0.0013 ms** × 62 层 = **0.082 ms** |
| * MoE Communication | 11.443 | 23.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=80·topk=8, H=3072, D+C=1,966,080+3,932,160B, intra on bw=48,000,000,000B/s  → 单次 **0.1846 ms** × 62 层 = **11.443 ms** |
| * MoE Compute | 10.042 | 20.3% | `generation_moe` (query_moe, memory): MoE tok=640·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1620 ms** × 62 层 = **10.042 ms** |
| **总计** | **49.584** | **100%** | |

> 通信合计:11.44 ms(23.1%)  — 计算合计:38.14 ms(76.9%)  — 通信/计算 = 0.30×

## ISL=4000, `ppu_m890l` (SOL), BS=175, TPOT=33.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.416 | 82.0% | `generation_attention` (query_generation_attention, memory): attn b=175 s=4176 n=48/n_kv=8 h=128  → 单次 **0.4321 ms** × 62 层 = **26.792 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 175×8192×3072 (nvfp4)  → 单次 **0.0057 ms** × 62 层 = **0.356 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 175×3072×6144 (nvfp4)  → 单次 **0.0043 ms** × 62 层 = **0.267 ms** |
| Logits + Other | 0.562 | 1.7% | `generation_logits_gemm` (query_gemm, compute): GEMM 175×200064×3072 (float16)  → 单次 **0.5616 ms** × 1 层 = **0.562 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,075,200B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.157 | 0.5% | `generation_add_norm_1` (query_mem_op, memory): mem-op 4,300,800B  → 单次 **0.0013 ms** × 62 层 = **0.078 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 4,300,800B  → 单次 **0.0013 ms** × 62 层 = **0.078 ms** |
| * GEMM | 0.050 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 175×256×3072 (float16)  → 单次 **0.0008 ms** × 62 层 = **0.050 ms** |
| * MoE Communication | 3.656 | 10.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=175·topk=8, H=3072, D+C=4,300,800+8,601,600B, intra on bw=800,000,000,000B/s  → 单次 **0.0590 ms** × 62 层 = **3.656 ms** |
| * MoE Compute | 1.604 | 4.8% | `generation_moe` (query_moe, compute): MoE tok=11200·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0259 ms** × 62 层 = **1.604 ms** |
| **总计** | **33.445** | **100%** | |

> 通信合计:3.66 ms(10.9%)  — 计算合计:29.79 ms(89.1%)  — 通信/计算 = 0.12×

## ISL=4000, `mi308x` (SOL), BS=282, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.490 | 63.2% | `generation_attention` (query_generation_attention, memory): attn b=282 s=4176 n=48/n_kv=8 h=128  → 单次 **0.4467 ms** × 62 层 = **27.697 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 282×8192×3072 (fp8)  → 单次 **0.0350 ms** × 62 层 = **2.167 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 282×3072×6144 (fp8)  → 单次 **0.0262 ms** × 62 层 = **1.626 ms** |
| Logits + Other | 1.708 | 3.4% | `generation_logits_gemm` (query_gemm, compute): GEMM 282×200064×3072 (float16)  → 单次 **1.7075 ms** × 1 层 = **1.708 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,732,608B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.162 | 0.3% | `generation_add_norm_1` (query_mem_op, memory): mem-op 6,930,432B  → 单次 **0.0013 ms** × 62 层 = **0.081 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 6,930,432B  → 单次 **0.0013 ms** × 62 层 = **0.081 ms** |
| * GEMM | 0.135 | 0.3% | `generation_router_gemm` (query_gemm, compute): GEMM 282×256×3072 (float16)  → 单次 **0.0022 ms** × 62 层 = **0.135 ms** |
| * MoE Communication | 6.591 | 13.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=282·topk=8, H=3072, D+C=6,930,432+13,860,864B, intra on bw=4.480e+11B/s  → 单次 **0.1063 ms** × 62 层 = **6.591 ms** |
| * MoE Compute | 9.754 | 19.6% | `generation_moe` (query_moe, compute): MoE tok=2256·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1573 ms** × 62 层 = **9.754 ms** |
| **总计** | **49.839** | **100%** | |

> 通信合计:6.59 ms(13.2%)  — 计算合计:43.25 ms(86.8%)  — 通信/计算 = 0.15×

## ISL=4000, `h800_sxm` (SOL), BS=92, TPOT=29.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.145 | 52.0% | `generation_attention` (query_generation_attention, memory): attn b=92 s=4176 n=48/n_kv=8 h=128  → 单次 **0.2306 ms** × 62 层 = **14.295 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 92×8192×3072 (fp8)  → 单次 **0.0078 ms** × 62 层 = **0.485 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 92×3072×6144 (fp8)  → 单次 **0.0059 ms** × 62 层 = **0.365 ms** |
| Logits + Other | 0.378 | 1.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 92×200064×3072 (float16)  → 单次 **0.3781 ms** × 1 层 = **0.378 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 565,248B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.084 | 0.3% | `generation_add_norm_1` (query_mem_op, memory): mem-op 2,260,992B  → 单次 **0.0007 ms** × 62 层 = **0.042 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 2,260,992B  → 单次 **0.0007 ms** × 62 层 = **0.042 ms** |
| * GEMM | 0.040 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 92×256×3072 (float16)  → 单次 **0.0007 ms** × 62 层 = **0.040 ms** |
| * MoE Communication | 4.954 | 17.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=92·topk=8, H=3072, D+C=2,260,992+4,521,984B, intra on bw=200,000,000,000B/s  → 单次 **0.0799 ms** × 62 层 = **4.954 ms** |
| * MoE Compute | 8.530 | 29.3% | `generation_moe` (query_moe, memory): MoE tok=736·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1376 ms** × 62 层 = **8.530 ms** |
| **总计** | **29.132** | **100%** | |

> 通信合计:4.95 ms(17.0%)  — 计算合计:24.18 ms(83.0%)  — 通信/计算 = 0.20×

## ISL=4000, `b300_sxm` (SOL), BS=536, TPOT=43.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.116 | 80.7% | `generation_attention` (query_generation_attention, memory): attn b=536 s=4176 n=48/n_kv=8 h=128  → 单次 **0.5625 ms** × 62 层 = **34.876 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 536×8192×3072 (nvfp4)  → 单次 **0.0022 ms** × 62 层 = **0.136 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 536×3072×6144 (nvfp4)  → 单次 **0.0017 ms** × 62 层 = **0.104 ms** |
| Logits + Other | 0.293 | 0.7% | `generation_logits_gemm` (query_gemm, compute): GEMM 536×200064×3072 (float16)  → 单次 **0.2928 ms** × 1 层 = **0.293 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 3,293,184B  → 单次 **0.0004 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.204 | 0.5% | `generation_add_norm_1` (query_mem_op, memory): mem-op 13,172,736B  → 单次 **0.0016 ms** × 62 层 = **0.102 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 13,172,736B  → 单次 **0.0016 ms** × 62 层 = **0.102 ms** |
| * GEMM | 0.040 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 536×256×3072 (float16)  → 单次 **0.0006 ms** × 62 层 = **0.040 ms** |
| * MoE Communication | 5.683 | 13.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=536·topk=8, H=3072, D+C=13,172,736+26,345,472B, intra on bw=900,000,000,000B/s  → 单次 **0.0917 ms** × 62 层 = **5.683 ms** |
| * MoE Compute | 2.176 | 5.0% | `generation_moe` (query_moe, memory): MoE tok=4288·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0351 ms** × 62 层 = **2.176 ms** |
| **总计** | **43.512** | **100%** | |

> 通信合计:5.68 ms(13.1%)  — 计算合计:37.83 ms(86.9%)  — 通信/计算 = 0.15×

## ISL=4000, `rtx4090_48gb` (SOL), BS=21, TPOT=49.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.580 | 27.5% | `generation_attention` (query_generation_attention, memory): attn b=21 s=4176 n=48/n_kv=8 h=128  → 单次 **0.1749 ms** × 62 层 = **10.845 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 21×8192×3072 (fp8)  → 单次 **0.0252 ms** × 62 层 = **1.562 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 21×3072×6144 (fp8)  → 单次 **0.0189 ms** × 62 层 = **1.173 ms** |
| Logits + Other | 1.228 | 2.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 21×200064×3072 (float16)  → 单次 **1.2279 ms** × 1 层 = **1.228 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 129,024B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.063 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 516,096B  → 单次 **0.0005 ms** × 62 层 = **0.032 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 516,096B  → 单次 **0.0005 ms** × 62 层 = **0.032 ms** |
| * GEMM | 0.105 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 21×256×3072 (float16)  → 单次 **0.0017 ms** × 62 层 = **0.105 ms** |
| * MoE Communication | 6.513 | 13.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=21·topk=8, H=3072, D+C=516,096+1,032,192B, intra on bw=28,000,000,000B/s  → 单次 **0.1051 ms** × 62 层 = **6.513 ms** |
| * MoE Compute | 27.973 | 56.6% | `generation_moe` (query_moe, memory): MoE tok=168·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.4512 ms** × 62 层 = **27.973 ms** |
| **总计** | **49.463** | **100%** | |

> 通信合计:6.51 ms(13.2%)  — 计算合计:42.95 ms(86.8%)  — 通信/计算 = 0.15×

## ISL=4000, `rtx4090` (SOL), BS=1, TPOT=14.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.228 | 22.7% | `generation_qkv_gemm` (query_gemm, memory): GEMM 1×8192×3072 (fp8)  → 单次 **0.0250 ms** × 62 层 = **1.549 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×3072×6144 (fp8)  → 单次 **0.0187 ms** × 62 层 = **1.161 ms**<br>`generation_attention` (query_generation_attention, memory): attn b=1 s=4193 n=48/n_kv=8 h=128  → 单次 **0.0083 ms** × 62 层 = **0.517 ms** |
| Logits + Other | 1.220 | 8.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×200064×3072 (float16)  → 单次 **1.2198 ms** × 1 层 = **1.220 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 6,144B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.003 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 24,576B  → 单次 **0.0000 ms** × 62 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 24,576B  → 单次 **0.0000 ms** × 62 层 = **0.002 ms** |
| * GEMM | 0.097 | 0.7% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×3072 (float16)  → 单次 **0.0016 ms** × 62 层 = **0.097 ms** |
| * MoE Communication | 2.672 | 18.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=3072, D+C=24,576+49,152B, intra on bw=28,000,000,000B/s  → 单次 **0.0431 ms** × 62 层 = **2.672 ms** |
| * MoE Compute | 6.971 | 49.1% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1124 ms** × 62 层 = **6.971 ms** |
| **总计** | **14.190** | **100%** | |

> 通信合计:2.67 ms(18.8%)  — 计算合计:11.52 ms(81.2%)  — 通信/计算 = 0.23×

## ISL=4000, `rtx5090` (SOL), BS=20, TPOT=21.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.645 | 31.7% | `generation_attention` (query_generation_attention, memory): attn b=20 s=4176 n=48/n_kv=8 h=128  → 单次 **0.0933 ms** × 62 层 = **5.784 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 20×8192×3072 (nvfp4)  → 单次 **0.0079 ms** × 62 层 = **0.492 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 20×3072×6144 (nvfp4)  → 单次 **0.0060 ms** × 62 层 = **0.369 ms** |
| Logits + Other | 0.687 | 3.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 20×200064×3072 (float16)  → 单次 **0.6874 ms** × 1 层 = **0.687 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 122,880B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.034 | 0.2% | `generation_add_norm_1` (query_mem_op, memory): mem-op 491,520B  → 单次 **0.0003 ms** × 62 层 = **0.017 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 491,520B  → 单次 **0.0003 ms** × 62 层 = **0.017 ms** |
| * GEMM | 0.059 | 0.3% | `generation_router_gemm` (query_gemm, memory): GEMM 20×256×3072 (float16)  → 单次 **0.0009 ms** × 62 层 = **0.059 ms** |
| * MoE Communication | 4.721 | 22.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=20·topk=8, H=3072, D+C=491,520+983,040B, intra on bw=48,000,000,000B/s  → 单次 **0.0761 ms** × 62 层 = **4.721 ms** |
| * MoE Compute | 8.810 | 42.0% | `generation_moe` (query_moe, memory): MoE tok=160·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1421 ms** × 62 层 = **8.810 ms** |
| **总计** | **20.956** | **100%** | |

> 通信合计:4.72 ms(22.5%)  — 计算合计:16.23 ms(77.5%)  — 通信/计算 = 0.29×

## ISL=4000, `l20` (SOL), BS=12, TPOT=49.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 10.408 | 21.0% | `generation_attention` (query_generation_attention, memory): attn b=12 s=4176 n=48/n_kv=8 h=128  → 单次 **0.1166 ms** × 62 层 = **7.230 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 12×8192×3072 (fp8)  → 单次 **0.0293 ms** × 62 层 = **1.816 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 12×3072×6144 (fp8)  → 单次 **0.0220 ms** × 62 层 = **1.362 ms** |
| Logits + Other | 1.428 | 2.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 12×200064×3072 (float16)  → 单次 **1.4283 ms** × 1 层 = **1.428 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 73,728B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.042 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 294,912B  → 单次 **0.0003 ms** × 62 层 = **0.021 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 294,912B  → 单次 **0.0003 ms** × 62 层 = **0.021 ms** |
| * GEMM | 0.119 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 12×256×3072 (float16)  → 单次 **0.0019 ms** × 62 层 = **0.119 ms** |
| * MoE Communication | 5.061 | 10.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=12·topk=8, H=3072, D+C=294,912+589,824B, intra on bw=25,000,000,000B/s  → 单次 **0.0816 ms** × 62 层 = **5.061 ms** |
| * MoE Compute | 32.580 | 65.6% | `generation_moe` (query_moe, memory): MoE tok=96·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.5255 ms** × 62 层 = **32.580 ms** |
| **总计** | **49.638** | **100%** | |

> 通信合计:5.06 ms(10.2%)  — 计算合计:44.58 ms(89.8%)  — 通信/计算 = 0.11×

## ISL=4000, `ppu_m890p` (SOL), BS=270, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 42.225 | 84.6% | `generation_attention` (query_generation_attention, memory): attn b=270 s=4176 n=48/n_kv=8 h=128  → 单次 **0.6667 ms** × 62 层 = **41.337 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 270×8192×3072 (nvfp4)  → 单次 **0.0082 ms** × 62 层 = **0.508 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 270×3072×6144 (nvfp4)  → 单次 **0.0061 ms** × 62 层 = **0.381 ms** |
| Logits + Other | 0.800 | 1.6% | `generation_logits_gemm` (query_gemm, compute): GEMM 270×200064×3072 (float16)  → 单次 **0.7997 ms** × 1 层 = **0.800 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,658,880B  → 单次 **0.0005 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.242 | 0.5% | `generation_add_norm_1` (query_mem_op, memory): mem-op 6,635,520B  → 单次 **0.0020 ms** × 62 层 = **0.121 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 6,635,520B  → 单次 **0.0020 ms** × 62 层 = **0.121 ms** |
| * GEMM | 0.063 | 0.1% | `generation_router_gemm` (query_gemm, compute): GEMM 270×256×3072 (float16)  → 单次 **0.0010 ms** × 62 层 = **0.063 ms** |
| * MoE Communication | 4.295 | 8.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=270·topk=8, H=3072, D+C=6,635,520+13,271,040B, intra on bw=800,000,000,000B/s  → 单次 **0.0693 ms** × 62 层 = **4.295 ms** |
| * MoE Compute | 2.284 | 4.6% | `generation_moe` (query_moe, compute): MoE tok=17280·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0368 ms** × 62 层 = **2.284 ms** |
| **总计** | **49.910** | **100%** | |

> 通信合计:4.30 ms(8.6%)  — 计算合计:45.61 ms(91.4%)  — 通信/计算 = 0.09×

## ISL=4000, `ppu_m530` (SOL), BS=111, TPOT=31.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.748 | 79.7% | `generation_attention` (query_generation_attention, memory): attn b=111 s=4176 n=48/n_kv=8 h=128  → 单次 **0.3883 ms** × 62 层 = **24.075 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 111×8192×3072 (nvfp4)  → 单次 **0.0062 ms** × 62 层 = **0.384 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 111×3072×6144 (nvfp4)  → 单次 **0.0047 ms** × 62 层 = **0.289 ms** |
| Logits + Other | 0.555 | 1.8% | `generation_logits_gemm` (query_gemm, compute): GEMM 111×200064×3072 (float16)  → 单次 **0.5546 ms** × 1 层 = **0.555 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 681,984B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.141 | 0.5% | `generation_add_norm_1` (query_mem_op, memory): mem-op 2,727,936B  → 单次 **0.0011 ms** × 62 层 = **0.070 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 2,727,936B  → 单次 **0.0011 ms** × 62 层 = **0.070 ms** |
| * GEMM | 0.060 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 111×256×3072 (float16)  → 单次 **0.0010 ms** × 62 层 = **0.060 ms** |
| * MoE Communication | 3.972 | 12.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=111·topk=8, H=3072, D+C=2,727,936+5,455,872B, intra on bw=400,000,000,000B/s  → 单次 **0.0641 ms** × 62 层 = **3.972 ms** |
| * MoE Compute | 1.587 | 5.1% | `generation_moe` (query_moe, compute): MoE tok=7104·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0256 ms** × 62 层 = **1.587 ms** |
| **总计** | **31.063** | **100%** | |

> 通信合计:3.97 ms(12.8%)  — 计算合计:27.09 ms(87.2%)  — 通信/计算 = 0.15×

## ISL=4000, `rtx_pro_5000` (SOL), BS=66, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.740 | 53.8% | `generation_attention` (query_generation_attention, memory): attn b=66 s=4176 n=48/n_kv=8 h=128  → 单次 **0.4123 ms** × 62 层 = **25.562 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 66×8192×3072 (nvfp4)  → 单次 **0.0108 ms** × 62 层 = **0.672 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 66×3072×6144 (nvfp4)  → 单次 **0.0082 ms** × 62 层 = **0.506 ms** |
| Logits + Other | 0.935 | 1.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 66×200064×3072 (float16)  → 单次 **0.9345 ms** × 1 层 = **0.935 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 405,504B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.150 | 0.3% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,622,016B  → 单次 **0.0012 ms** × 62 层 = **0.075 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,622,016B  → 单次 **0.0012 ms** × 62 层 = **0.075 ms** |
| * GEMM | 0.093 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 66×256×3072 (float16)  → 单次 **0.0015 ms** × 62 层 = **0.093 ms** |
| * MoE Communication | 9.874 | 19.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=66·topk=8, H=3072, D+C=1,622,016+3,244,032B, intra on bw=48,000,000,000B/s  → 单次 **0.1593 ms** × 62 层 = **9.874 ms** |
| * MoE Compute | 11.902 | 24.0% | `generation_moe` (query_moe, memory): MoE tok=528·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1920 ms** × 62 层 = **11.902 ms** |
| **总计** | **49.693** | **100%** | |

> 通信合计:9.87 ms(19.9%)  — 计算合计:39.82 ms(80.1%)  — 通信/计算 = 0.25×

## ISL=4000, `h100_sxm` (SOL), BS=92, TPOT=27.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.145 | 54.6% | `generation_attention` (query_generation_attention, memory): attn b=92 s=4176 n=48/n_kv=8 h=128  → 单次 **0.2306 ms** × 62 层 = **14.295 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 92×8192×3072 (fp8)  → 单次 **0.0078 ms** × 62 层 = **0.485 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 92×3072×6144 (fp8)  → 单次 **0.0059 ms** × 62 层 = **0.365 ms** |
| Logits + Other | 0.378 | 1.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 92×200064×3072 (float16)  → 单次 **0.3781 ms** × 1 层 = **0.378 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 565,248B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.084 | 0.3% | `generation_add_norm_1` (query_mem_op, memory): mem-op 2,260,992B  → 单次 **0.0007 ms** × 62 层 = **0.042 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 2,260,992B  → 单次 **0.0007 ms** × 62 层 = **0.042 ms** |
| * GEMM | 0.040 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 92×256×3072 (float16)  → 单次 **0.0007 ms** × 62 层 = **0.040 ms** |
| * MoE Communication | 3.579 | 12.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=92·topk=8, H=3072, D+C=2,260,992+4,521,984B, intra on bw=450,000,000,000B/s  → 单次 **0.0577 ms** × 62 层 = **3.579 ms** |
| * MoE Compute | 8.530 | 30.7% | `generation_moe` (query_moe, memory): MoE tok=736·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1376 ms** × 62 层 = **8.530 ms** |
| **总计** | **27.757** | **100%** | |

> 通信合计:3.58 ms(12.9%)  — 计算合计:24.18 ms(87.1%)  — 通信/计算 = 0.15×

## ISL=4000, `gb200` (SOL), BS=354, TPOT=28.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.257 | 81.1% | `generation_attention` (query_generation_attention, memory): attn b=354 s=4176 n=48/n_kv=8 h=128  → 单次 **0.3715 ms** × 62 层 = **23.034 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 354×8192×3072 (nvfp4)  → 单次 **0.0020 ms** × 62 层 = **0.127 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 354×3072×6144 (nvfp4)  → 单次 **0.0016 ms** × 62 层 = **0.097 ms** |
| Logits + Other | 0.174 | 0.6% | `generation_logits_gemm` (query_gemm, compute): GEMM 354×200064×3072 (float16)  → 单次 **0.1741 ms** × 1 层 = **0.174 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,174,976B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.135 | 0.5% | `generation_add_norm_1` (query_mem_op, memory): mem-op 8,699,904B  → 单次 **0.0011 ms** × 62 层 = **0.067 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 8,699,904B  → 单次 **0.0011 ms** × 62 层 = **0.067 ms** |
| * GEMM | 0.030 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 354×256×3072 (float16)  → 单次 **0.0005 ms** × 62 层 = **0.030 ms** |
| * MoE Communication | 4.595 | 16.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=354·topk=8, H=3072, D+C=8,699,904+17,399,808B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0741 ms** × 62 层 = **4.595 ms** |
| * MoE Compute | 0.497 | 1.7% | `generation_moe` (query_moe, compute): MoE tok=22656·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0080 ms** × 62 层 = **0.497 ms** |
| **总计** | **28.689** | **100%** | |

> 通信合计:4.60 ms(16.0%)  — 计算合计:24.09 ms(84.0%)  — 通信/计算 = 0.19×

## ISL=4000, `h200_sxm` (SOL), BS=214, TPOT=35.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.833 | 67.3% | `generation_attention` (query_generation_attention, memory): attn b=214 s=4176 n=48/n_kv=8 h=128  → 单次 **0.3743 ms** × 62 层 = **23.207 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 214×8192×3072 (fp8)  → 单次 **0.0057 ms** × 62 层 = **0.356 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 214×3072×6144 (fp8)  → 单次 **0.0043 ms** × 62 层 = **0.269 ms** |
| Logits + Other | 0.274 | 0.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 214×200064×3072 (float16)  → 单次 **0.2742 ms** × 1 层 = **0.274 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,314,816B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.136 | 0.4% | `generation_add_norm_1` (query_mem_op, memory): mem-op 5,259,264B  → 单次 **0.0011 ms** × 62 层 = **0.068 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 5,259,264B  → 单次 **0.0011 ms** × 62 层 = **0.068 ms** |
| * GEMM | 0.039 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 214×256×3072 (float16)  → 单次 **0.0006 ms** × 62 层 = **0.039 ms** |
| * MoE Communication | 5.037 | 14.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=214·topk=8, H=3072, D+C=5,259,264+10,518,528B, intra on bw=450,000,000,000B/s  → 单次 **0.0812 ms** × 62 层 = **5.037 ms** |
| * MoE Compute | 6.089 | 17.2% | `generation_moe` (query_moe, memory): MoE tok=1712·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0982 ms** × 62 层 = **6.089 ms** |
| **总计** | **35.408** | **100%** | |

> 通信合计:5.04 ms(14.2%)  — 计算合计:30.37 ms(85.8%)  — 通信/计算 = 0.17×

## ISL=4000, `b200_sxm` (SOL), BS=318, TPOT=27.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.912 | 75.5% | `generation_attention` (query_generation_attention, memory): attn b=318 s=4176 n=48/n_kv=8 h=128  → 单次 **0.3337 ms** × 62 层 = **20.691 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 318×8192×3072 (nvfp4)  → 单次 **0.0020 ms** × 62 层 = **0.125 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 318×3072×6144 (nvfp4)  → 单次 **0.0015 ms** × 62 层 = **0.095 ms** |
| Logits + Other | 0.174 | 0.6% | `generation_logits_gemm` (query_gemm, compute): GEMM 318×200064×3072 (float16)  → 单次 **0.1737 ms** × 1 层 = **0.174 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,953,792B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.121 | 0.4% | `generation_add_norm_1` (query_mem_op, memory): mem-op 7,815,168B  → 单次 **0.0010 ms** × 62 层 = **0.061 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 7,815,168B  → 单次 **0.0010 ms** × 62 层 = **0.061 ms** |
| * GEMM | 0.029 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 318×256×3072 (float16)  → 单次 **0.0005 ms** × 62 层 = **0.029 ms** |
| * MoE Communication | 4.380 | 15.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=318·topk=8, H=3072, D+C=7,815,168+15,630,336B, intra on bw=900,000,000,000B/s  → 单次 **0.0706 ms** × 62 层 = **4.380 ms** |
| * MoE Compute | 2.094 | 7.6% | `generation_moe` (query_moe, memory): MoE tok=2544·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0338 ms** × 62 层 = **2.094 ms** |
| **总计** | **27.710** | **100%** | |

> 通信合计:4.38 ms(15.8%)  — 计算合计:23.33 ms(84.2%)  — 通信/计算 = 0.19×

## ISL=4000, `gb300` (SOL), BS=540, TPOT=42.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.377 | 84.0% | `generation_attention` (query_generation_attention, memory): attn b=540 s=4176 n=48/n_kv=8 h=128  → 单次 **0.5667 ms** × 62 层 = **35.136 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 540×8192×3072 (nvfp4)  → 单次 **0.0022 ms** × 62 层 = **0.136 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 540×3072×6144 (nvfp4)  → 单次 **0.0017 ms** × 62 层 = **0.104 ms** |
| Logits + Other | 0.266 | 0.6% | `generation_logits_gemm` (query_gemm, compute): GEMM 540×200064×3072 (float16)  → 单次 **0.2655 ms** × 1 层 = **0.266 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 3,317,760B  → 单次 **0.0004 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.206 | 0.5% | `generation_add_norm_1` (query_mem_op, memory): mem-op 13,271,040B  → 单次 **0.0017 ms** × 62 层 = **0.103 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 13,271,040B  → 单次 **0.0017 ms** × 62 层 = **0.103 ms** |
| * GEMM | 0.040 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 540×256×3072 (float16)  → 单次 **0.0006 ms** × 62 层 = **0.040 ms** |
| * MoE Communication | 5.707 | 13.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=540·topk=8, H=3072, D+C=13,271,040+26,542,080B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0920 ms** × 62 层 = **5.707 ms** |
| * MoE Compute | 0.506 | 1.2% | `generation_moe` (query_moe, compute): MoE tok=34560·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0082 ms** × 62 层 = **0.506 ms** |
| **总计** | **42.100** | **100%** | |

> 通信合计:5.71 ms(13.6%)  — 计算合计:36.39 ms(86.4%)  — 通信/计算 = 0.16×

## ISL=32000, `h20` (SOL), BS=28, TPOT=38.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 28.510 | 73.9% | `generation_attention` (query_generation_attention, memory): attn b=28 s=32176 n=48/n_kv=8 h=128  → 单次 **0.4490 ms** × 62 层 = **27.835 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 28×8192×3072 (fp8)  → 单次 **0.0062 ms** × 62 层 = **0.385 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 28×3072×6144 (fp8)  → 单次 **0.0047 ms** × 62 层 = **0.289 ms** |
| Logits + Other | 0.303 | 0.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 28×200064×3072 (float16)  → 单次 **0.3026 ms** × 1 层 = **0.303 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.021 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 688,128B  → 单次 **0.0002 ms** × 62 层 = **0.010 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 688,128B  → 单次 **0.0002 ms** × 62 层 = **0.010 ms** |
| * GEMM | 0.027 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 28×256×3072 (float16)  → 单次 **0.0004 ms** × 62 层 = **0.027 ms** |
| * MoE Communication | 2.815 | 7.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=28·topk=8, H=3072, D+C=688,128+1,376,256B, intra on bw=450,000,000,000B/s  → 单次 **0.0454 ms** × 62 层 = **2.815 ms** |
| * MoE Compute | 6.886 | 17.9% | `generation_moe` (query_moe, memory): MoE tok=224·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1111 ms** × 62 层 = **6.886 ms** |
| **总计** | **38.561** | **100%** | |

> 通信合计:2.81 ms(7.3%)  — 计算合计:35.75 ms(92.7%)  — 通信/计算 = 0.08×

## ISL=32000, `h20_96gb` (SOL), BS=16, TPOT=26.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.577 | 62.7% | `generation_attention` (query_generation_attention, memory): attn b=16 s=32176 n=48/n_kv=8 h=128  → 单次 **0.2565 ms** × 62 层 = **15.906 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 16×8192×3072 (fp8)  → 单次 **0.0062 ms** × 62 层 = **0.383 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 16×3072×6144 (fp8)  → 单次 **0.0046 ms** × 62 层 = **0.288 ms** |
| Logits + Other | 0.301 | 1.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 16×200064×3072 (float16)  → 单次 **0.3014 ms** × 1 层 = **0.301 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 98,304B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.012 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 393,216B  → 单次 **0.0001 ms** × 62 层 = **0.006 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 393,216B  → 单次 **0.0001 ms** × 62 层 = **0.006 ms** |
| * GEMM | 0.025 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 16×256×3072 (float16)  → 单次 **0.0004 ms** × 62 层 = **0.025 ms** |
| * MoE Communication | 2.671 | 10.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=16·topk=8, H=3072, D+C=393,216+786,432B, intra on bw=450,000,000,000B/s  → 单次 **0.0431 ms** × 62 层 = **2.671 ms** |
| * MoE Compute | 6.871 | 26.0% | `generation_moe` (query_moe, memory): MoE tok=128·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1108 ms** × 62 层 = **6.871 ms** |
| **总计** | **26.457** | **100%** | |

> 通信合计:2.67 ms(10.1%)  — 计算合计:23.79 ms(89.9%)  — 通信/计算 = 0.11×

## ISL=32000, `h100_sxm` (SOL), BS=12, TPOT=26.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.420 | 57.4% | `generation_attention` (query_generation_attention, memory): attn b=12 s=32176 n=48/n_kv=8 h=128  → 单次 **0.2355 ms** × 62 层 = **14.600 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 12×8192×3072 (fp8)  → 单次 **0.0076 ms** × 62 层 = **0.468 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 12×3072×6144 (fp8)  → 单次 **0.0057 ms** × 62 层 = **0.351 ms** |
| Logits + Other | 0.368 | 1.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 12×200064×3072 (float16)  → 单次 **0.3684 ms** × 1 层 = **0.368 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 73,728B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.011 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 294,912B  → 单次 **0.0001 ms** × 62 层 = **0.005 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 294,912B  → 单次 **0.0001 ms** × 62 层 = **0.005 ms** |
| * GEMM | 0.031 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 12×256×3072 (float16)  → 单次 **0.0005 ms** × 62 层 = **0.031 ms** |
| * MoE Communication | 2.623 | 9.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=12·topk=8, H=3072, D+C=294,912+589,824B, intra on bw=450,000,000,000B/s  → 单次 **0.0423 ms** × 62 层 = **2.623 ms** |
| * MoE Compute | 8.403 | 31.3% | `generation_moe` (query_moe, memory): MoE tok=96·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1355 ms** × 62 层 = **8.403 ms** |
| **总计** | **26.856** | **100%** | |

> 通信合计:2.62 ms(9.8%)  — 计算合计:24.23 ms(90.2%)  — 通信/计算 = 0.11×

## ISL=32000, `b200_sxm` (SOL), BS=41, TPOT=26.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.084 | 81.1% | `generation_attention` (query_generation_attention, memory): attn b=41 s=32176 n=48/n_kv=8 h=128  → 单次 **0.3369 ms** × 62 层 = **20.889 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 41×8192×3072 (nvfp4)  → 单次 **0.0018 ms** × 62 层 = **0.112 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 41×3072×6144 (nvfp4)  → 单次 **0.0014 ms** × 62 层 = **0.084 ms** |
| Logits + Other | 0.156 | 0.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 41×200064×3072 (float16)  → 单次 **0.1557 ms** × 1 层 = **0.156 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 251,904B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.016 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,007,616B  → 单次 **0.0001 ms** × 62 层 = **0.008 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,007,616B  → 单次 **0.0001 ms** × 62 层 = **0.008 ms** |
| * GEMM | 0.014 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 41×256×3072 (float16)  → 单次 **0.0002 ms** × 62 层 = **0.014 ms** |
| * MoE Communication | 2.725 | 10.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=41·topk=8, H=3072, D+C=1,007,616+2,015,232B, intra on bw=900,000,000,000B/s  → 单次 **0.0440 ms** × 62 层 = **2.725 ms** |
| * MoE Compute | 1.990 | 7.7% | `generation_moe` (query_moe, memory): MoE tok=328·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0321 ms** × 62 层 = **1.990 ms** |
| **总计** | **25.985** | **100%** | |

> 通信合计:2.72 ms(10.5%)  — 计算合计:23.26 ms(89.5%)  — 通信/计算 = 0.12×

## ISL=32000, `gb200` (SOL), BS=46, TPOT=26.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.632 | 88.1% | `generation_attention` (query_generation_attention, memory): attn b=46 s=32176 n=48/n_kv=8 h=128  → 单次 **0.3780 ms** × 62 层 = **23.436 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 46×8192×3072 (nvfp4)  → 单次 **0.0018 ms** × 62 层 = **0.112 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 46×3072×6144 (nvfp4)  → 单次 **0.0014 ms** × 62 层 = **0.084 ms** |
| Logits + Other | 0.156 | 0.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 46×200064×3072 (float16)  → 单次 **0.1560 ms** × 1 层 = **0.156 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 282,624B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.018 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,130,496B  → 单次 **0.0001 ms** × 62 层 = **0.009 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,130,496B  → 单次 **0.0001 ms** × 62 层 = **0.009 ms** |
| * GEMM | 0.015 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 46×256×3072 (float16)  → 单次 **0.0002 ms** × 62 层 = **0.015 ms** |
| * MoE Communication | 2.755 | 10.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=46·topk=8, H=3072, D+C=1,130,496+2,260,992B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0444 ms** × 62 层 = **2.755 ms** |
| * MoE Compute | 0.264 | 1.0% | `generation_moe` (query_moe, memory): MoE tok=2944·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0043 ms** × 62 层 = **0.264 ms** |
| **总计** | **26.839** | **100%** | |

> 通信合计:2.75 ms(10.3%)  — 计算合计:24.08 ms(89.7%)  — 通信/计算 = 0.11×

## ISL=32000, `gb300` (SOL), BS=70, TPOT=39.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.862 | 91.4% | `generation_attention` (query_generation_attention, memory): attn b=70 s=32176 n=48/n_kv=8 h=128  → 单次 **0.5752 ms** × 62 层 = **35.664 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 70×8192×3072 (nvfp4)  → 单次 **0.0018 ms** × 62 层 = **0.113 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 70×3072×6144 (nvfp4)  → 单次 **0.0014 ms** × 62 层 = **0.085 ms** |
| Logits + Other | 0.157 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 70×200064×3072 (float16)  → 单次 **0.1572 ms** × 1 层 = **0.157 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 430,080B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.027 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,720,320B  → 单次 **0.0002 ms** × 62 层 = **0.013 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,720,320B  → 单次 **0.0002 ms** × 62 层 = **0.013 ms** |
| * GEMM | 0.016 | 0.0% | `generation_router_gemm` (query_gemm, memory): GEMM 70×256×3072 (float16)  → 单次 **0.0003 ms** × 62 层 = **0.016 ms** |
| * MoE Communication | 2.898 | 7.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=70·topk=8, H=3072, D+C=1,720,320+3,440,640B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0467 ms** × 62 层 = **2.898 ms** |
| * MoE Compute | 0.273 | 0.7% | `generation_moe` (query_moe, memory): MoE tok=4480·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0044 ms** × 62 层 = **0.273 ms** |
| **总计** | **39.233** | **100%** | |

> 通信合计:2.90 ms(7.4%)  — 计算合计:36.33 ms(92.6%)  — 通信/计算 = 0.08×

## ISL=32000, `rtx5090` (SOL), BS=2, TPOT=13.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.383 | 40.7% | `generation_attention` (query_generation_attention, memory): attn b=2 s=32176 n=48/n_kv=8 h=128  → 单次 **0.0730 ms** × 62 层 = **4.529 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 2×8192×3072 (nvfp4)  → 单次 **0.0079 ms** × 62 层 = **0.488 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 2×3072×6144 (nvfp4)  → 单次 **0.0059 ms** × 62 层 = **0.366 ms** |
| Logits + Other | 0.683 | 5.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 2×200064×3072 (float16)  → 单次 **0.6833 ms** × 1 层 = **0.683 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.003 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 62 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 62 层 = **0.002 ms** |
| * GEMM | 0.055 | 0.4% | `generation_router_gemm` (query_gemm, memory): GEMM 2×256×3072 (float16)  → 单次 **0.0009 ms** × 62 层 = **0.055 ms** |
| * MoE Communication | 2.704 | 20.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=2·topk=8, H=3072, D+C=49,152+98,304B, intra on bw=48,000,000,000B/s  → 单次 **0.0436 ms** × 62 层 = **2.704 ms** |
| * MoE Compute | 4.392 | 33.2% | `generation_moe` (query_moe, memory): MoE tok=16·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0708 ms** × 62 层 = **4.392 ms** |
| **总计** | **13.220** | **100%** | |

> 通信合计:2.70 ms(20.5%)  — 计算合计:10.52 ms(79.5%)  — 通信/计算 = 0.26×

## ISL=32000, `ascend_950pr` (SOL), BS=10, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.439 | 52.9% | `generation_attention` (query_generation_attention, memory): attn b=10 s=32176 n=48/n_kv=8 h=128  → 单次 **0.4109 ms** × 62 层 = **25.474 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 10×8192×3072 (nvfp4)  → 单次 **0.0089 ms** × 62 层 = **0.551 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 10×3072×6144 (nvfp4)  → 单次 **0.0067 ms** × 62 层 = **0.413 ms** |
| Logits + Other | 0.771 | 1.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 10×200064×3072 (float16)  → 单次 **0.7708 ms** × 1 层 = **0.771 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 61,440B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.019 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 245,760B  → 单次 **0.0002 ms** × 62 层 = **0.010 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 245,760B  → 单次 **0.0002 ms** × 62 层 = **0.010 ms** |
| * GEMM | 0.064 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 10×256×3072 (float16)  → 单次 **0.0010 ms** × 62 层 = **0.064 ms** |
| * MoE Communication | 2.915 | 5.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=10·topk=8, H=3072, D+C=245,760+491,520B, intra on bw=1.500e+11B/s  → 单次 **0.0470 ms** × 62 层 = **2.915 ms** |
| * MoE Compute | 19.766 | 39.6% | `generation_moe` (query_moe, memory): MoE tok=40·topk=8, H=3072, I=1536, E=256/EP=4  → 单次 **0.3188 ms** × 62 层 = **19.766 ms** |
| **总计** | **49.973** | **100%** | |

> 通信合计:2.92 ms(5.8%)  — 计算合计:47.06 ms(94.2%)  — 通信/计算 = 0.06×

## ISL=32000, `b300_sxm` (SOL), BS=69, TPOT=40.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.352 | 87.4% | `generation_attention` (query_generation_attention, memory): attn b=69 s=32176 n=48/n_kv=8 h=128  → 单次 **0.5670 ms** × 62 层 = **35.154 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 69×8192×3072 (nvfp4)  → 单次 **0.0018 ms** × 62 层 = **0.113 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 69×3072×6144 (nvfp4)  → 单次 **0.0014 ms** × 62 层 = **0.085 ms** |
| Logits + Other | 0.157 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 69×200064×3072 (float16)  → 单次 **0.1572 ms** × 1 层 = **0.157 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 423,936B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.026 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,695,744B  → 单次 **0.0002 ms** × 62 层 = **0.013 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,695,744B  → 单次 **0.0002 ms** × 62 层 = **0.013 ms** |
| * GEMM | 0.016 | 0.0% | `generation_router_gemm` (query_gemm, memory): GEMM 69×256×3072 (float16)  → 单次 **0.0003 ms** × 62 层 = **0.016 ms** |
| * MoE Communication | 2.892 | 7.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=69·topk=8, H=3072, D+C=1,695,744+3,391,488B, intra on bw=900,000,000,000B/s  → 单次 **0.0466 ms** × 62 层 = **2.892 ms** |
| * MoE Compute | 2.001 | 4.9% | `generation_moe` (query_moe, memory): MoE tok=552·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0323 ms** × 62 层 = **2.001 ms** |
| **总计** | **40.445** | **100%** | |

> 通信合计:2.89 ms(7.2%)  — 计算合计:37.55 ms(92.8%)  — 通信/计算 = 0.08×

## ISL=32000, `h800_sxm` (SOL), BS=12, TPOT=27.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.420 | 57.0% | `generation_attention` (query_generation_attention, memory): attn b=12 s=32176 n=48/n_kv=8 h=128  → 单次 **0.2355 ms** × 62 层 = **14.600 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 12×8192×3072 (fp8)  → 单次 **0.0076 ms** × 62 层 = **0.468 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 12×3072×6144 (fp8)  → 单次 **0.0057 ms** × 62 层 = **0.351 ms** |
| Logits + Other | 0.368 | 1.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 12×200064×3072 (float16)  → 单次 **0.3684 ms** × 1 层 = **0.368 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 73,728B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.011 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 294,912B  → 单次 **0.0001 ms** × 62 层 = **0.005 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 294,912B  → 单次 **0.0001 ms** × 62 层 = **0.005 ms** |
| * GEMM | 0.031 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 12×256×3072 (float16)  → 单次 **0.0005 ms** × 62 层 = **0.031 ms** |
| * MoE Communication | 2.803 | 10.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=12·topk=8, H=3072, D+C=294,912+589,824B, intra on bw=200,000,000,000B/s  → 单次 **0.0452 ms** × 62 层 = **2.803 ms** |
| * MoE Compute | 8.403 | 31.1% | `generation_moe` (query_moe, memory): MoE tok=96·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1355 ms** × 62 层 = **8.403 ms** |
| **总计** | **27.035** | **100%** | |

> 通信合计:2.80 ms(10.4%)  — 计算合计:24.23 ms(89.6%)  — 通信/计算 = 0.12×

## ISL=32000, `mi308x` (SOL), BS=41, TPOT=40.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 32.082 | 78.6% | `generation_attention` (query_generation_attention, memory): attn b=41 s=32176 n=48/n_kv=8 h=128  → 单次 **0.5086 ms** × 62 层 = **31.530 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 41×8192×3072 (fp8)  → 单次 **0.0051 ms** × 62 层 = **0.315 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 41×3072×6144 (fp8)  → 单次 **0.0038 ms** × 62 层 = **0.236 ms** |
| Logits + Other | 0.248 | 0.6% | `generation_logits_gemm` (query_gemm, compute): GEMM 41×200064×3072 (float16)  → 单次 **0.2483 ms** × 1 层 = **0.248 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 251,904B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.024 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,007,616B  → 单次 **0.0002 ms** × 62 层 = **0.012 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,007,616B  → 单次 **0.0002 ms** × 62 层 = **0.012 ms** |
| * GEMM | 0.022 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 41×256×3072 (float16)  → 单次 **0.0003 ms** × 62 层 = **0.022 ms** |
| * MoE Communication | 3.078 | 7.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=41·topk=8, H=3072, D+C=1,007,616+2,015,232B, intra on bw=4.480e+11B/s  → 单次 **0.0496 ms** × 62 层 = **3.078 ms** |
| * MoE Compute | 5.340 | 13.1% | `generation_moe` (query_moe, memory): MoE tok=328·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0861 ms** × 62 层 = **5.340 ms** |
| **总计** | **40.793** | **100%** | |

> 通信合计:3.08 ms(7.5%)  — 计算合计:37.72 ms(92.5%)  — 通信/计算 = 0.08×

## ISL=32000, `ppu_m530` (SOL), BS=14, TPOT=28.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.420 | 85.7% | `generation_attention` (query_generation_attention, memory): attn b=14 s=32176 n=48/n_kv=8 h=128  → 单次 **0.3835 ms** × 62 层 = **23.776 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 14×8192×3072 (nvfp4)  → 单次 **0.0059 ms** × 62 层 = **0.368 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 14×3072×6144 (nvfp4)  → 单次 **0.0045 ms** × 62 层 = **0.276 ms** |
| Logits + Other | 0.515 | 1.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 14×200064×3072 (float16)  → 单次 **0.5145 ms** × 1 层 = **0.515 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 86,016B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.018 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 344,064B  → 单次 **0.0001 ms** × 62 层 = **0.009 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 344,064B  → 单次 **0.0001 ms** × 62 层 = **0.009 ms** |
| * GEMM | 0.043 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 14×256×3072 (float16)  → 单次 **0.0007 ms** × 62 层 = **0.043 ms** |
| * MoE Communication | 2.668 | 9.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=14·topk=8, H=3072, D+C=344,064+688,128B, intra on bw=400,000,000,000B/s  → 单次 **0.0430 ms** × 62 层 = **2.668 ms** |
| * MoE Compute | 0.840 | 2.9% | `generation_moe` (query_moe, memory): MoE tok=896·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0136 ms** × 62 层 = **0.840 ms** |
| **总计** | **28.504** | **100%** | |

> 通信合计:2.67 ms(9.4%)  — 计算合计:25.84 ms(90.6%)  — 通信/计算 = 0.10×

## ISL=32000, `l20` (SOL), BS=3, TPOT=46.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.317 | 37.3% | `generation_attention` (query_generation_attention, memory): attn b=3 s=32176 n=48/n_kv=8 h=128  → 单次 **0.2283 ms** × 62 层 = **14.152 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 3×8192×3072 (fp8)  → 单次 **0.0292 ms** × 62 层 = **1.808 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 3×3072×6144 (fp8)  → 单次 **0.0219 ms** × 62 层 = **1.356 ms** |
| Logits + Other | 1.424 | 3.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 3×200064×3072 (float16)  → 单次 **1.4241 ms** × 1 层 = **1.424 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 18,432B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.011 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 73,728B  → 单次 **0.0001 ms** × 62 层 = **0.005 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 73,728B  → 单次 **0.0001 ms** × 62 层 = **0.005 ms** |
| * GEMM | 0.114 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 3×256×3072 (float16)  → 单次 **0.0018 ms** × 62 层 = **0.114 ms** |
| * MoE Communication | 3.125 | 6.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=3·topk=8, H=3072, D+C=73,728+147,456B, intra on bw=25,000,000,000B/s  → 单次 **0.0504 ms** × 62 层 = **3.125 ms** |
| * MoE Compute | 24.398 | 52.6% | `generation_moe` (query_moe, memory): MoE tok=24·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.3935 ms** × 62 层 = **24.398 ms** |
| **总计** | **46.389** | **100%** | |

> 通信合计:3.13 ms(6.7%)  — 计算合计:43.26 ms(93.3%)  — 通信/计算 = 0.07×

## ISL=32000, `rtx4090_48gb` (SOL), BS=3, TPOT=40.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.843 | 37.0% | `generation_attention` (query_generation_attention, memory): attn b=3 s=32176 n=48/n_kv=8 h=128  → 单次 **0.1957 ms** × 62 层 = **12.131 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 3×8192×3072 (fp8)  → 单次 **0.0250 ms** × 62 层 = **1.550 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 3×3072×6144 (fp8)  → 单次 **0.0188 ms** × 62 层 = **1.163 ms** |
| Logits + Other | 1.221 | 3.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 3×200064×3072 (float16)  → 单次 **1.2206 ms** × 1 层 = **1.221 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 18,432B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.009 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 73,728B  → 单次 **0.0001 ms** × 62 层 = **0.005 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 73,728B  → 单次 **0.0001 ms** × 62 层 = **0.005 ms** |
| * GEMM | 0.098 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 3×256×3072 (float16)  → 单次 **0.0016 ms** × 62 层 = **0.098 ms** |
| * MoE Communication | 3.056 | 7.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=3·topk=8, H=3072, D+C=73,728+147,456B, intra on bw=28,000,000,000B/s  → 单次 **0.0493 ms** × 62 层 = **3.056 ms** |
| * MoE Compute | 20.912 | 52.1% | `generation_moe` (query_moe, memory): MoE tok=24·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.3373 ms** × 62 层 = **20.912 ms** |
| **总计** | **40.140** | **100%** | |

> 通信合计:3.06 ms(7.6%)  — 计算合计:37.08 ms(92.4%)  — 通信/计算 = 0.08×

## ISL=32000, `ppu_m890l` (SOL), BS=22, TPOT=30.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.830 | 88.0% | `generation_attention` (query_generation_attention, memory): attn b=22 s=32176 n=48/n_kv=8 h=128  → 单次 **0.4254 ms** × 62 层 = **26.373 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 22×8192×3072 (nvfp4)  → 单次 **0.0042 ms** × 62 层 = **0.261 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 22×3072×6144 (nvfp4)  → 单次 **0.0032 ms** × 62 层 = **0.196 ms** |
| Logits + Other | 0.364 | 1.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 22×200064×3072 (float16)  → 单次 **0.3642 ms** × 1 层 = **0.364 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 135,168B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.020 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 540,672B  → 单次 **0.0002 ms** × 62 层 = **0.010 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 540,672B  → 单次 **0.0002 ms** × 62 层 = **0.010 ms** |
| * GEMM | 0.031 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 22×256×3072 (float16)  → 单次 **0.0005 ms** × 62 层 = **0.031 ms** |
| * MoE Communication | 2.628 | 8.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=22·topk=8, H=3072, D+C=540,672+1,081,344B, intra on bw=800,000,000,000B/s  → 单次 **0.0424 ms** × 62 层 = **2.628 ms** |
| * MoE Compute | 0.600 | 2.0% | `generation_moe` (query_moe, memory): MoE tok=1408·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0097 ms** × 62 层 = **0.600 ms** |
| **总计** | **30.473** | **100%** | |

> 通信合计:2.63 ms(8.6%)  — 计算合计:27.85 ms(91.4%)  — 通信/计算 = 0.09×

## ISL=32000, `rtx4090` (SOL), BS=1, TPOT=17.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.755 | 38.1% | `generation_attention` (query_generation_attention, memory): attn b=1 s=32193 n=48/n_kv=8 h=128  → 单次 **0.0652 ms** × 62 层 = **4.045 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 1×8192×3072 (fp8)  → 单次 **0.0250 ms** × 62 层 = **1.549 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×3072×6144 (fp8)  → 单次 **0.0187 ms** × 62 层 = **1.161 ms** |
| Logits + Other | 1.220 | 6.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×200064×3072 (float16)  → 单次 **1.2198 ms** × 1 层 = **1.220 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 6,144B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.003 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 24,576B  → 单次 **0.0000 ms** × 62 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 24,576B  → 单次 **0.0000 ms** × 62 层 = **0.002 ms** |
| * GEMM | 0.097 | 0.5% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×3072 (float16)  → 单次 **0.0016 ms** × 62 层 = **0.097 ms** |
| * MoE Communication | 2.672 | 15.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=3072, D+C=24,576+49,152B, intra on bw=28,000,000,000B/s  → 单次 **0.0431 ms** × 62 层 = **2.672 ms** |
| * MoE Compute | 6.971 | 39.3% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1124 ms** × 62 层 = **6.971 ms** |
| **总计** | **17.718** | **100%** | |

> 通信合计:2.67 ms(15.1%)  — 计算合计:15.05 ms(84.9%)  — 通信/计算 = 0.18×

## ISL=32000, `rtx_pro_5000` (SOL), BS=10, TPOT=47.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.474 | 65.8% | `generation_attention` (query_generation_attention, memory): attn b=10 s=32176 n=48/n_kv=8 h=128  → 单次 **0.4891 ms** × 62 层 = **30.326 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 10×8192×3072 (nvfp4)  → 单次 **0.0106 ms** × 62 层 = **0.656 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 10×3072×6144 (nvfp4)  → 单次 **0.0079 ms** × 62 层 = **0.492 ms** |
| Logits + Other | 0.918 | 1.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 10×200064×3072 (float16)  → 单次 **0.9176 ms** × 1 层 = **0.918 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 61,440B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.023 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 245,760B  → 单次 **0.0002 ms** × 62 层 = **0.011 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 245,760B  → 单次 **0.0002 ms** × 62 层 = **0.011 ms** |
| * GEMM | 0.076 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 10×256×3072 (float16)  → 单次 **0.0012 ms** × 62 层 = **0.076 ms** |
| * MoE Communication | 3.600 | 7.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=10·topk=8, H=3072, D+C=245,760+491,520B, intra on bw=48,000,000,000B/s  → 单次 **0.0581 ms** × 62 层 = **3.600 ms** |
| * MoE Compute | 11.777 | 24.6% | `generation_moe` (query_moe, memory): MoE tok=80·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1899 ms** × 62 层 = **11.777 ms** |
| **总计** | **47.867** | **100%** | |

> 通信合计:3.60 ms(7.5%)  — 计算合计:44.27 ms(92.5%)  — 通信/计算 = 0.08×

## ISL=32000, `ppu_m890p` (SOL), BS=35, TPOT=46.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 42.417 | 91.9% | `generation_attention` (query_generation_attention, memory): attn b=35 s=32176 n=48/n_kv=8 h=128  → 单次 **0.6767 ms** × 62 层 = **41.957 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 35×8192×3072 (nvfp4)  → 单次 **0.0042 ms** × 62 层 = **0.262 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 35×3072×6144 (nvfp4)  → 单次 **0.0032 ms** × 62 层 = **0.197 ms** |
| Logits + Other | 0.366 | 0.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 35×200064×3072 (float16)  → 单次 **0.3657 ms** × 1 层 = **0.366 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 215,040B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.031 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 860,160B  → 单次 **0.0003 ms** × 62 层 = **0.016 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 860,160B  → 单次 **0.0003 ms** × 62 层 = **0.016 ms** |
| * GEMM | 0.033 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 35×256×3072 (float16)  → 单次 **0.0005 ms** × 62 层 = **0.033 ms** |
| * MoE Communication | 2.715 | 5.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=35·topk=8, H=3072, D+C=860,160+1,720,320B, intra on bw=800,000,000,000B/s  → 单次 **0.0438 ms** × 62 层 = **2.715 ms** |
| * MoE Compute | 0.612 | 1.3% | `generation_moe` (query_moe, memory): MoE tok=2240·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0099 ms** × 62 层 = **0.612 ms** |
| **总计** | **46.174** | **100%** | |

> 通信合计:2.72 ms(5.9%)  — 计算合计:43.46 ms(94.1%)  — 通信/计算 = 0.06×

## ISL=32000, `rtx_pro_6000` (SOL), BS=13, TPOT=48.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.146 | 69.9% | `generation_attention` (query_generation_attention, memory): attn b=13 s=32176 n=48/n_kv=8 h=128  → 单次 **0.5351 ms** × 62 层 = **33.179 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 13×8192×3072 (nvfp4)  → 单次 **0.0089 ms** × 62 层 = **0.553 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 13×3072×6144 (nvfp4)  → 单次 **0.0067 ms** × 62 层 = **0.415 ms** |
| Logits + Other | 0.773 | 1.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 13×200064×3072 (float16)  → 单次 **0.7730 ms** × 1 层 = **0.773 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 79,872B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.025 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 319,488B  → 单次 **0.0002 ms** × 62 层 = **0.012 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 319,488B  → 单次 **0.0002 ms** × 62 层 = **0.012 ms** |
| * GEMM | 0.064 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 13×256×3072 (float16)  → 单次 **0.0010 ms** × 62 层 = **0.064 ms** |
| * MoE Communication | 3.936 | 8.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=13·topk=8, H=3072, D+C=319,488+638,976B, intra on bw=48,000,000,000B/s  → 单次 **0.0635 ms** × 62 层 = **3.936 ms** |
| * MoE Compute | 9.917 | 20.3% | `generation_moe` (query_moe, memory): MoE tok=104·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1599 ms** × 62 层 = **9.917 ms** |
| **总计** | **48.862** | **100%** | |

> 通信合计:3.94 ms(8.1%)  — 计算合计:44.93 ms(91.9%)  — 通信/计算 = 0.09×

## ISL=32000, `h200_sxm` (SOL), BS=28, TPOT=33.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.352 | 73.0% | `generation_attention` (query_generation_attention, memory): attn b=28 s=32176 n=48/n_kv=8 h=128  → 单次 **0.3835 ms** × 62 层 = **23.776 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 28×8192×3072 (fp8)  → 单次 **0.0053 ms** × 62 层 = **0.329 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 28×3072×6144 (fp8)  → 单次 **0.0040 ms** × 62 层 = **0.247 ms** |
| Logits + Other | 0.258 | 0.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 28×200064×3072 (float16)  → 单次 **0.2585 ms** × 1 层 = **0.258 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.018 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 688,128B  → 单次 **0.0001 ms** × 62 层 = **0.009 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 688,128B  → 单次 **0.0001 ms** × 62 层 = **0.009 ms** |
| * GEMM | 0.023 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 28×256×3072 (float16)  → 单次 **0.0004 ms** × 62 层 = **0.023 ms** |
| * MoE Communication | 2.815 | 8.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=28·topk=8, H=3072, D+C=688,128+1,376,256B, intra on bw=450,000,000,000B/s  → 单次 **0.0454 ms** × 62 层 = **2.815 ms** |
| * MoE Compute | 5.882 | 17.6% | `generation_moe` (query_moe, memory): MoE tok=224·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0949 ms** × 62 层 = **5.882 ms** |
| **总计** | **33.348** | **100%** | |

> 通信合计:2.81 ms(8.4%)  — 计算合计:30.53 ms(91.6%)  — 通信/计算 = 0.09×

## ISL=32000, `mi355x` (SOL), BS=69, TPOT=40.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.352 | 86.5% | `generation_attention` (query_generation_attention, memory): attn b=69 s=32176 n=48/n_kv=8 h=128  → 单次 **0.5670 ms** × 62 层 = **35.154 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 69×8192×3072 (nvfp4)  → 单次 **0.0018 ms** × 62 层 = **0.113 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 69×3072×6144 (nvfp4)  → 单次 **0.0014 ms** × 62 层 = **0.085 ms** |
| Logits + Other | 0.157 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 69×200064×3072 (float16)  → 单次 **0.1572 ms** × 1 层 = **0.157 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 423,936B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.026 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,695,744B  → 单次 **0.0002 ms** × 62 层 = **0.013 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,695,744B  → 单次 **0.0002 ms** × 62 层 = **0.013 ms** |
| * GEMM | 0.016 | 0.0% | `generation_router_gemm` (query_gemm, memory): GEMM 69×256×3072 (float16)  → 单次 **0.0003 ms** × 62 层 = **0.016 ms** |
| * MoE Communication | 3.318 | 8.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=69·topk=8, H=3072, D+C=1,695,744+3,391,488B, intra on bw=5.375e+11B/s  → 单次 **0.0535 ms** × 62 层 = **3.318 ms** |
| * MoE Compute | 2.001 | 4.9% | `generation_moe` (query_moe, memory): MoE tok=552·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0323 ms** × 62 层 = **2.001 ms** |
| **总计** | **40.871** | **100%** | |

> 通信合计:3.32 ms(8.1%)  — 计算合计:37.55 ms(91.9%)  — 通信/计算 = 0.09×

## ISL=64000, `h20_96gb` (SOL), BS=8, TPOT=26.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.550 | 62.9% | `generation_attention` (query_generation_attention, memory): attn b=8 s=64176 n=48/n_kv=8 h=128  → 单次 **0.2561 ms** × 62 层 = **15.881 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 8×8192×3072 (fp8)  → 单次 **0.0062 ms** × 62 层 = **0.382 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 8×3072×6144 (fp8)  → 单次 **0.0046 ms** × 62 层 = **0.287 ms** |
| Logits + Other | 0.301 | 1.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 8×200064×3072 (float16)  → 单次 **0.3006 ms** × 1 层 = **0.301 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.006 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 196,608B  → 单次 **0.0000 ms** × 62 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 196,608B  → 单次 **0.0000 ms** × 62 层 = **0.003 ms** |
| * GEMM | 0.025 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 8×256×3072 (float16)  → 单次 **0.0004 ms** × 62 层 = **0.025 ms** |
| * MoE Communication | 2.576 | 9.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=8·topk=8, H=3072, D+C=196,608+393,216B, intra on bw=450,000,000,000B/s  → 单次 **0.0415 ms** × 62 层 = **2.576 ms** |
| * MoE Compute | 6.860 | 26.1% | `generation_moe` (query_moe, memory): MoE tok=64·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1107 ms** × 62 层 = **6.860 ms** |
| **总计** | **26.317** | **100%** | |

> 通信合计:2.58 ms(9.8%)  — 计算合计:23.74 ms(90.2%)  — 通信/计算 = 0.11×

## ISL=64000, `h20` (SOL), BS=14, TPOT=38.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 28.462 | 74.3% | `generation_attention` (query_generation_attention, memory): attn b=14 s=64176 n=48/n_kv=8 h=128  → 单次 **0.4483 ms** × 62 层 = **27.792 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 14×8192×3072 (fp8)  → 单次 **0.0062 ms** × 62 层 = **0.383 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 14×3072×6144 (fp8)  → 单次 **0.0046 ms** × 62 层 = **0.287 ms** |
| Logits + Other | 0.301 | 0.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 14×200064×3072 (float16)  → 单次 **0.3012 ms** × 1 层 = **0.301 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 86,016B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.010 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 344,064B  → 单次 **0.0001 ms** × 62 层 = **0.005 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 344,064B  → 单次 **0.0001 ms** × 62 层 = **0.005 ms** |
| * GEMM | 0.025 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 14×256×3072 (float16)  → 单次 **0.0004 ms** × 62 层 = **0.025 ms** |
| * MoE Communication | 2.647 | 6.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=14·topk=8, H=3072, D+C=344,064+688,128B, intra on bw=450,000,000,000B/s  → 单次 **0.0427 ms** × 62 层 = **2.647 ms** |
| * MoE Compute | 6.868 | 17.9% | `generation_moe` (query_moe, memory): MoE tok=112·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1108 ms** × 62 层 = **6.868 ms** |
| **总计** | **38.315** | **100%** | |

> 通信合计:2.65 ms(6.9%)  — 计算合计:35.67 ms(93.1%)  — 通信/计算 = 0.07×

## ISL=64000, `b200_sxm` (SOL), BS=20, TPOT=25.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.542 | 81.2% | `generation_attention` (query_generation_attention, memory): attn b=20 s=64176 n=48/n_kv=8 h=128  → 单次 **0.3282 ms** × 62 层 = **20.348 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 20×8192×3072 (nvfp4)  → 单次 **0.0018 ms** × 62 层 = **0.111 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 20×3072×6144 (nvfp4)  → 单次 **0.0013 ms** × 62 层 = **0.083 ms** |
| Logits + Other | 0.155 | 0.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 20×200064×3072 (float16)  → 单次 **0.1547 ms** × 1 层 = **0.155 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 122,880B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.008 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 491,520B  → 单次 **0.0001 ms** × 62 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 491,520B  → 单次 **0.0001 ms** × 62 层 = **0.004 ms** |
| * GEMM | 0.013 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 20×256×3072 (float16)  → 单次 **0.0002 ms** × 62 层 = **0.013 ms** |
| * MoE Communication | 2.600 | 10.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=20·topk=8, H=3072, D+C=491,520+983,040B, intra on bw=900,000,000,000B/s  → 单次 **0.0419 ms** × 62 层 = **2.600 ms** |
| * MoE Compute | 1.982 | 7.8% | `generation_moe` (query_moe, memory): MoE tok=160·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0320 ms** × 62 层 = **1.982 ms** |
| **总计** | **25.299** | **100%** | |

> 通信合计:2.60 ms(10.3%)  — 计算合计:22.70 ms(89.7%)  — 通信/计算 = 0.11×

## ISL=64000, `l20` (SOL), BS=1, TPOT=24.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 12.582 | 50.4% | `generation_attention` (query_generation_attention, memory): attn b=1 s=64176 n=48/n_kv=8 h=128  → 单次 **0.1519 ms** × 62 层 = **9.420 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 1×8192×3072 (fp8)  → 单次 **0.0291 ms** × 62 层 = **1.807 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×3072×6144 (fp8)  → 单次 **0.0219 ms** × 62 层 = **1.355 ms** |
| Logits + Other | 1.423 | 5.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×200064×3072 (float16)  → 单次 **1.4231 ms** × 1 层 = **1.423 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 6,144B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.004 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 24,576B  → 单次 **0.0000 ms** × 62 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 24,576B  → 单次 **0.0000 ms** × 62 层 = **0.002 ms** |
| * GEMM | 0.113 | 0.5% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×3072 (float16)  → 单次 **0.0018 ms** × 62 层 = **0.113 ms** |
| * MoE Communication | 2.695 | 10.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=3072, D+C=24,576+49,152B, intra on bw=25,000,000,000B/s  → 单次 **0.0435 ms** × 62 层 = **2.695 ms** |
| * MoE Compute | 8.133 | 32.6% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1312 ms** × 62 层 = **8.133 ms** |
| **总计** | **24.950** | **100%** | |

> 通信合计:2.70 ms(10.8%)  — 计算合计:22.25 ms(89.2%)  — 通信/计算 = 0.12×

## ISL=64000, `h200_sxm` (SOL), BS=14, TPOT=33.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.312 | 73.4% | `generation_attention` (query_generation_attention, memory): attn b=14 s=64176 n=48/n_kv=8 h=128  → 单次 **0.3829 ms** × 62 层 = **23.739 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 14×8192×3072 (fp8)  → 单次 **0.0053 ms** × 62 层 = **0.327 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 14×3072×6144 (fp8)  → 单次 **0.0040 ms** × 62 层 = **0.245 ms** |
| Logits + Other | 0.257 | 0.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 14×200064×3072 (float16)  → 单次 **0.2573 ms** × 1 层 = **0.257 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 86,016B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.009 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 344,064B  → 单次 **0.0001 ms** × 62 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 344,064B  → 单次 **0.0001 ms** × 62 层 = **0.004 ms** |
| * GEMM | 0.022 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 14×256×3072 (float16)  → 单次 **0.0003 ms** × 62 层 = **0.022 ms** |
| * MoE Communication | 2.647 | 8.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=14·topk=8, H=3072, D+C=344,064+688,128B, intra on bw=450,000,000,000B/s  → 单次 **0.0427 ms** × 62 层 = **2.647 ms** |
| * MoE Compute | 5.867 | 17.7% | `generation_moe` (query_moe, memory): MoE tok=112·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0946 ms** × 62 层 = **5.867 ms** |
| **总计** | **33.113** | **100%** | |

> 通信合计:2.65 ms(8.0%)  — 计算合计:30.47 ms(92.0%)  — 通信/计算 = 0.09×

## ISL=64000, `ascend_950pr` (SOL), BS=6, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.484 | 63.1% | `generation_attention` (query_generation_attention, memory): attn b=6 s=64176 n=48/n_kv=8 h=128  → 单次 **0.4923 ms** × 62 层 = **30.522 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 6×8192×3072 (nvfp4)  → 单次 **0.0089 ms** × 62 层 = **0.550 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 6×3072×6144 (nvfp4)  → 单次 **0.0067 ms** × 62 层 = **0.413 ms** |
| Logits + Other | 0.770 | 1.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 6×200064×3072 (float16)  → 单次 **0.7698 ms** × 1 层 = **0.770 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 36,864B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.011 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 147,456B  → 单次 **0.0001 ms** × 62 层 = **0.006 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 147,456B  → 单次 **0.0001 ms** × 62 层 = **0.006 ms** |
| * GEMM | 0.062 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 6×256×3072 (float16)  → 单次 **0.0010 ms** × 62 层 = **0.062 ms** |
| * MoE Communication | 2.741 | 5.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=6·topk=8, H=3072, D+C=147,456+294,912B, intra on bw=1.500e+11B/s  → 单次 **0.0442 ms** × 62 层 = **2.741 ms** |
| * MoE Compute | 14.822 | 29.7% | `generation_moe` (query_moe, memory): MoE tok=24·topk=8, H=3072, I=1536, E=256/EP=4  → 单次 **0.2391 ms** × 62 层 = **14.822 ms** |
| **总计** | **49.891** | **100%** | |

> 通信合计:2.74 ms(5.5%)  — 计算合计:47.15 ms(94.5%)  — 通信/计算 = 0.06×

## ISL=64000, `mi308x` (SOL), BS=20, TPOT=39.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.234 | 78.9% | `generation_attention` (query_generation_attention, memory): attn b=20 s=64176 n=48/n_kv=8 h=128  → 单次 **0.4954 ms** × 62 层 = **30.714 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 20×8192×3072 (fp8)  → 单次 **0.0048 ms** × 62 层 = **0.297 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 20×3072×6144 (fp8)  → 单次 **0.0036 ms** × 62 层 = **0.223 ms** |
| Logits + Other | 0.233 | 0.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 20×200064×3072 (float16)  → 单次 **0.2335 ms** × 1 层 = **0.233 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 122,880B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.011 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 491,520B  → 单次 **0.0001 ms** × 62 层 = **0.006 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 491,520B  → 单次 **0.0001 ms** × 62 层 = **0.006 ms** |
| * GEMM | 0.020 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 20×256×3072 (float16)  → 单次 **0.0003 ms** × 62 层 = **0.020 ms** |
| * MoE Communication | 2.772 | 7.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=20·topk=8, H=3072, D+C=491,520+983,040B, intra on bw=4.480e+11B/s  → 单次 **0.0447 ms** × 62 层 = **2.772 ms** |
| * MoE Compute | 5.319 | 13.4% | `generation_moe` (query_moe, memory): MoE tok=160·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0858 ms** × 62 层 = **5.319 ms** |
| **总计** | **39.589** | **100%** | |

> 通信合计:2.77 ms(7.0%)  — 计算合计:36.82 ms(93.0%)  — 通信/计算 = 0.08×

## ISL=64000, `b300_sxm` (SOL), BS=35, TPOT=40.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.804 | 88.0% | `generation_attention` (query_generation_attention, memory): attn b=35 s=64176 n=48/n_kv=8 h=128  → 单次 **0.5743 ms** × 62 层 = **35.609 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 35×8192×3072 (nvfp4)  → 单次 **0.0018 ms** × 62 层 = **0.111 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 35×3072×6144 (nvfp4)  → 单次 **0.0013 ms** × 62 层 = **0.084 ms** |
| Logits + Other | 0.155 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 35×200064×3072 (float16)  → 单次 **0.1554 ms** × 1 层 = **0.155 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 215,040B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.013 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 860,160B  → 单次 **0.0001 ms** × 62 层 = **0.007 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 860,160B  → 单次 **0.0001 ms** × 62 层 = **0.007 ms** |
| * GEMM | 0.014 | 0.0% | `generation_router_gemm` (query_gemm, memory): GEMM 35×256×3072 (float16)  → 单次 **0.0002 ms** × 62 层 = **0.014 ms** |
| * MoE Communication | 2.689 | 6.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=35·topk=8, H=3072, D+C=860,160+1,720,320B, intra on bw=900,000,000,000B/s  → 单次 **0.0434 ms** × 62 层 = **2.689 ms** |
| * MoE Compute | 1.988 | 4.9% | `generation_moe` (query_moe, memory): MoE tok=280·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0321 ms** × 62 层 = **1.988 ms** |
| **总计** | **40.663** | **100%** | |

> 通信合计:2.69 ms(6.6%)  — 计算合计:37.97 ms(93.4%)  — 通信/计算 = 0.07×

## ISL=64000, `rtx4090_48gb` (SOL), BS=1, TPOT=21.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 10.785 | 49.6% | `generation_attention` (query_generation_attention, memory): attn b=1 s=64176 n=48/n_kv=8 h=128  → 单次 **0.1302 ms** × 62 层 = **8.075 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 1×8192×3072 (fp8)  → 单次 **0.0250 ms** × 62 层 = **1.549 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×3072×6144 (fp8)  → 单次 **0.0187 ms** × 62 层 = **1.161 ms** |
| Logits + Other | 1.220 | 5.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×200064×3072 (float16)  → 单次 **1.2198 ms** × 1 层 = **1.220 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 6,144B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.003 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 24,576B  → 单次 **0.0000 ms** × 62 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 24,576B  → 单次 **0.0000 ms** × 62 层 = **0.002 ms** |
| * GEMM | 0.097 | 0.4% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×3072 (float16)  → 单次 **0.0016 ms** × 62 层 = **0.097 ms** |
| * MoE Communication | 2.672 | 12.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=3072, D+C=24,576+49,152B, intra on bw=28,000,000,000B/s  → 单次 **0.0431 ms** × 62 层 = **2.672 ms** |
| * MoE Compute | 6.971 | 32.1% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1124 ms** × 62 层 = **6.971 ms** |
| **总计** | **21.748** | **100%** | |

> 通信合计:2.67 ms(12.3%)  — 计算合计:19.08 ms(87.7%)  — 通信/计算 = 0.14×

## ISL=64000, `h100_sxm` (SOL), BS=6, TPOT=26.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.395 | 57.6% | `generation_attention` (query_generation_attention, memory): attn b=6 s=64176 n=48/n_kv=8 h=128  → 单次 **0.2351 ms** × 62 层 = **14.577 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 6×8192×3072 (fp8)  → 单次 **0.0075 ms** × 62 层 = **0.467 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 6×3072×6144 (fp8)  → 单次 **0.0057 ms** × 62 层 = **0.350 ms** |
| Logits + Other | 0.368 | 1.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 6×200064×3072 (float16)  → 单次 **0.3677 ms** × 1 层 = **0.368 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 36,864B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 147,456B  → 单次 **0.0000 ms** × 62 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 147,456B  → 单次 **0.0000 ms** × 62 层 = **0.003 ms** |
| * GEMM | 0.030 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 6×256×3072 (float16)  → 单次 **0.0005 ms** × 62 层 = **0.030 ms** |
| * MoE Communication | 2.552 | 9.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=6·topk=8, H=3072, D+C=147,456+294,912B, intra on bw=450,000,000,000B/s  → 单次 **0.0412 ms** × 62 层 = **2.552 ms** |
| * MoE Compute | 8.393 | 31.4% | `generation_moe` (query_moe, memory): MoE tok=48·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1354 ms** × 62 层 = **8.393 ms** |
| **总计** | **26.743** | **100%** | |

> 通信合计:2.55 ms(9.5%)  — 计算合计:24.19 ms(90.5%)  — 通信/计算 = 0.11×

## ISL=64000, `gb300` (SOL), BS=35, TPOT=38.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.804 | 92.0% | `generation_attention` (query_generation_attention, memory): attn b=35 s=64176 n=48/n_kv=8 h=128  → 单次 **0.5743 ms** × 62 层 = **35.609 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 35×8192×3072 (nvfp4)  → 单次 **0.0018 ms** × 62 层 = **0.111 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 35×3072×6144 (nvfp4)  → 单次 **0.0013 ms** × 62 层 = **0.084 ms** |
| Logits + Other | 0.155 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 35×200064×3072 (float16)  → 单次 **0.1554 ms** × 1 层 = **0.155 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 215,040B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.013 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 860,160B  → 单次 **0.0001 ms** × 62 层 = **0.007 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 860,160B  → 单次 **0.0001 ms** × 62 层 = **0.007 ms** |
| * GEMM | 0.014 | 0.0% | `generation_router_gemm` (query_gemm, memory): GEMM 35×256×3072 (float16)  → 单次 **0.0002 ms** × 62 层 = **0.014 ms** |
| * MoE Communication | 2.689 | 6.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=35·topk=8, H=3072, D+C=860,160+1,720,320B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0434 ms** × 62 层 = **2.689 ms** |
| * MoE Compute | 0.260 | 0.7% | `generation_moe` (query_moe, memory): MoE tok=2240·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0042 ms** × 62 层 = **0.260 ms** |
| **总计** | **38.936** | **100%** | |

> 通信合计:2.69 ms(6.9%)  — 计算合计:36.25 ms(93.1%)  — 通信/计算 = 0.07×

## ISL=64000, `rtx5090` (SOL), BS=1, TPOT=10.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.375 | 49.3% | `generation_attention` (query_generation_attention, memory): attn b=1 s=64176 n=48/n_kv=8 h=128  → 单次 **0.0729 ms** × 62 层 = **4.522 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 1×8192×3072 (nvfp4)  → 单次 **0.0079 ms** × 62 层 = **0.488 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×3072×6144 (nvfp4)  → 单次 **0.0059 ms** × 62 层 = **0.366 ms** |
| Logits + Other | 0.683 | 6.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×200064×3072 (float16)  → 单次 **0.6831 ms** × 1 层 = **0.683 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 6,144B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 24,576B  → 单次 **0.0000 ms** × 62 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 24,576B  → 单次 **0.0000 ms** × 62 层 = **0.001 ms** |
| * GEMM | 0.054 | 0.5% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×3072 (float16)  → 单次 **0.0009 ms** × 62 层 = **0.054 ms** |
| * MoE Communication | 2.592 | 23.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=3072, D+C=24,576+49,152B, intra on bw=48,000,000,000B/s  → 单次 **0.0418 ms** × 62 层 = **2.592 ms** |
| * MoE Compute | 2.196 | 20.1% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0354 ms** × 62 层 = **2.196 ms** |
| **总计** | **10.902** | **100%** | |

> 通信合计:2.59 ms(23.8%)  — 计算合计:8.31 ms(76.2%)  — 通信/计算 = 0.31×

## ISL=64000, `rtx4090` (SOL), BS=1, TPOT=21.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 10.786 | 49.6% | `generation_attention` (query_generation_attention, memory): attn b=1 s=64193 n=48/n_kv=8 h=128  → 单次 **0.1303 ms** × 62 层 = **8.076 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 1×8192×3072 (fp8)  → 单次 **0.0250 ms** × 62 层 = **1.549 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1×3072×6144 (fp8)  → 单次 **0.0187 ms** × 62 层 = **1.161 ms** |
| Logits + Other | 1.220 | 5.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×200064×3072 (float16)  → 单次 **1.2198 ms** × 1 层 = **1.220 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 6,144B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.003 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 24,576B  → 单次 **0.0000 ms** × 62 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 24,576B  → 单次 **0.0000 ms** × 62 层 = **0.002 ms** |
| * GEMM | 0.097 | 0.4% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×3072 (float16)  → 单次 **0.0016 ms** × 62 层 = **0.097 ms** |
| * MoE Communication | 2.672 | 12.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=8, H=3072, D+C=24,576+49,152B, intra on bw=28,000,000,000B/s  → 单次 **0.0431 ms** × 62 层 = **2.672 ms** |
| * MoE Compute | 6.971 | 32.1% | `generation_moe` (query_moe, memory): MoE tok=8·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1124 ms** × 62 层 = **6.971 ms** |
| **总计** | **21.749** | **100%** | |

> 通信合计:2.67 ms(12.3%)  — 计算合计:19.08 ms(87.7%)  — 通信/计算 = 0.14×

## ISL=64000, `h800_sxm` (SOL), BS=6, TPOT=26.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.395 | 57.4% | `generation_attention` (query_generation_attention, memory): attn b=6 s=64176 n=48/n_kv=8 h=128  → 单次 **0.2351 ms** × 62 层 = **14.577 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 6×8192×3072 (fp8)  → 单次 **0.0075 ms** × 62 层 = **0.467 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 6×3072×6144 (fp8)  → 单次 **0.0057 ms** × 62 层 = **0.350 ms** |
| Logits + Other | 0.368 | 1.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 6×200064×3072 (float16)  → 单次 **0.3677 ms** × 1 层 = **0.368 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 36,864B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 147,456B  → 单次 **0.0000 ms** × 62 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 147,456B  → 单次 **0.0000 ms** × 62 层 = **0.003 ms** |
| * GEMM | 0.030 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 6×256×3072 (float16)  → 单次 **0.0005 ms** × 62 层 = **0.030 ms** |
| * MoE Communication | 2.641 | 9.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=6·topk=8, H=3072, D+C=147,456+294,912B, intra on bw=200,000,000,000B/s  → 单次 **0.0426 ms** × 62 层 = **2.641 ms** |
| * MoE Compute | 8.393 | 31.3% | `generation_moe` (query_moe, memory): MoE tok=48·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1354 ms** × 62 层 = **8.393 ms** |
| **总计** | **26.832** | **100%** | |

> 通信合计:2.64 ms(9.8%)  — 计算合计:24.19 ms(90.2%)  — 通信/计算 = 0.11×

## ISL=64000, `gb200` (SOL), BS=23, TPOT=26.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.594 | 88.6% | `generation_attention` (query_generation_attention, memory): attn b=23 s=64176 n=48/n_kv=8 h=128  → 单次 **0.3774 ms** × 62 层 = **23.400 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 23×8192×3072 (nvfp4)  → 单次 **0.0018 ms** × 62 层 = **0.111 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 23×3072×6144 (nvfp4)  → 单次 **0.0013 ms** × 62 层 = **0.083 ms** |
| Logits + Other | 0.155 | 0.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 23×200064×3072 (float16)  → 单次 **0.1548 ms** × 1 层 = **0.155 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 141,312B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.009 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 565,248B  → 单次 **0.0001 ms** × 62 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 565,248B  → 单次 **0.0001 ms** × 62 层 = **0.004 ms** |
| * GEMM | 0.013 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 23×256×3072 (float16)  → 单次 **0.0002 ms** × 62 层 = **0.013 ms** |
| * MoE Communication | 2.617 | 9.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=23·topk=8, H=3072, D+C=565,248+1,130,496B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0422 ms** × 62 层 = **2.617 ms** |
| * MoE Compute | 0.255 | 1.0% | `generation_moe` (query_moe, memory): MoE tok=1472·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0041 ms** × 62 层 = **0.255 ms** |
| **总计** | **26.644** | **100%** | |

> 通信合计:2.62 ms(9.8%)  — 计算合计:24.03 ms(90.2%)  — 通信/计算 = 0.11×

## ISL=64000, `mi355x` (SOL), BS=35, TPOT=40.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.804 | 87.6% | `generation_attention` (query_generation_attention, memory): attn b=35 s=64176 n=48/n_kv=8 h=128  → 单次 **0.5743 ms** × 62 层 = **35.609 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 35×8192×3072 (nvfp4)  → 单次 **0.0018 ms** × 62 层 = **0.111 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 35×3072×6144 (nvfp4)  → 单次 **0.0013 ms** × 62 层 = **0.084 ms** |
| Logits + Other | 0.155 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 35×200064×3072 (float16)  → 单次 **0.1554 ms** × 1 层 = **0.155 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 215,040B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.013 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 860,160B  → 单次 **0.0001 ms** × 62 层 = **0.007 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 860,160B  → 单次 **0.0001 ms** × 62 层 = **0.007 ms** |
| * GEMM | 0.014 | 0.0% | `generation_router_gemm` (query_gemm, memory): GEMM 35×256×3072 (float16)  → 单次 **0.0002 ms** × 62 层 = **0.014 ms** |
| * MoE Communication | 2.905 | 7.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=35·topk=8, H=3072, D+C=860,160+1,720,320B, intra on bw=5.375e+11B/s  → 单次 **0.0469 ms** × 62 层 = **2.905 ms** |
| * MoE Compute | 1.988 | 4.9% | `generation_moe` (query_moe, memory): MoE tok=280·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0321 ms** × 62 层 = **1.988 ms** |
| **总计** | **40.880** | **100%** | |

> 通信合计:2.91 ms(7.1%)  — 计算合计:37.97 ms(92.9%)  — 通信/计算 = 0.08×

## ISL=64000, `rtx_pro_5000` (SOL), BS=5, TPOT=47.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.425 | 66.5% | `generation_attention` (query_generation_attention, memory): attn b=5 s=64176 n=48/n_kv=8 h=128  → 单次 **0.4884 ms** × 62 层 = **30.279 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 5×8192×3072 (nvfp4)  → 单次 **0.0106 ms** × 62 层 = **0.654 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 5×3072×6144 (nvfp4)  → 单次 **0.0079 ms** × 62 层 = **0.491 ms** |
| Logits + Other | 0.916 | 1.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 5×200064×3072 (float16)  → 单次 **0.9161 ms** × 1 层 = **0.916 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 30,720B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.011 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 122,880B  → 单次 **0.0001 ms** × 62 层 = **0.006 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 122,880B  → 单次 **0.0001 ms** × 62 层 = **0.006 ms** |
| * GEMM | 0.074 | 0.2% | `generation_router_gemm` (query_gemm, memory): GEMM 5×256×3072 (float16)  → 单次 **0.0012 ms** × 62 层 = **0.074 ms** |
| * MoE Communication | 3.040 | 6.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=5·topk=8, H=3072, D+C=122,880+245,760B, intra on bw=48,000,000,000B/s  → 单次 **0.0490 ms** × 62 层 = **3.040 ms** |
| * MoE Compute | 11.766 | 24.9% | `generation_moe` (query_moe, memory): MoE tok=40·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1898 ms** × 62 层 = **11.766 ms** |
| **总计** | **47.232** | **100%** | |

> 通信合计:3.04 ms(6.4%)  — 计算合计:44.19 ms(93.6%)  — 通信/计算 = 0.07×

## ISL=64000, `ppu_m530` (SOL), BS=7, TPOT=28.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.381 | 86.0% | `generation_attention` (query_generation_attention, memory): attn b=7 s=64176 n=48/n_kv=8 h=128  → 单次 **0.3829 ms** × 62 层 = **23.739 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 7×8192×3072 (nvfp4)  → 单次 **0.0059 ms** × 62 层 = **0.367 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 7×3072×6144 (nvfp4)  → 单次 **0.0044 ms** × 62 层 = **0.275 ms** |
| Logits + Other | 0.513 | 1.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 7×200064×3072 (float16)  → 单次 **0.5133 ms** × 1 层 = **0.513 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 43,008B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.009 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0001 ms** × 62 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0001 ms** × 62 层 = **0.004 ms** |
| * GEMM | 0.042 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 7×256×3072 (float16)  → 单次 **0.0007 ms** × 62 层 = **0.042 ms** |
| * MoE Communication | 2.574 | 9.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=7·topk=8, H=3072, D+C=172,032+344,064B, intra on bw=400,000,000,000B/s  → 单次 **0.0415 ms** × 62 层 = **2.574 ms** |
| * MoE Compute | 0.832 | 2.9% | `generation_moe` (query_moe, memory): MoE tok=448·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0134 ms** × 62 层 = **0.832 ms** |
| **总计** | **28.351** | **100%** | |

> 通信合计:2.57 ms(9.1%)  — 计算合计:25.78 ms(90.9%)  — 通信/计算 = 0.10×

## ISL=64000, `rtx_pro_6000` (SOL), BS=6, TPOT=45.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.543 | 69.4% | `generation_attention` (query_generation_attention, memory): attn b=6 s=64176 n=48/n_kv=8 h=128  → 单次 **0.4932 ms** × 62 层 = **30.579 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 6×8192×3072 (nvfp4)  → 单次 **0.0089 ms** × 62 层 = **0.551 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 6×3072×6144 (nvfp4)  → 单次 **0.0067 ms** × 62 层 = **0.413 ms** |
| Logits + Other | 0.771 | 1.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 6×200064×3072 (float16)  → 单次 **0.7712 ms** × 1 层 = **0.771 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 36,864B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.011 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 147,456B  → 单次 **0.0001 ms** × 62 层 = **0.006 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 147,456B  → 单次 **0.0001 ms** × 62 层 = **0.006 ms** |
| * GEMM | 0.063 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 6×256×3072 (float16)  → 单次 **0.0010 ms** × 62 层 = **0.063 ms** |
| * MoE Communication | 3.152 | 6.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=6·topk=8, H=3072, D+C=147,456+294,912B, intra on bw=48,000,000,000B/s  → 单次 **0.0508 ms** × 62 层 = **3.152 ms** |
| * MoE Compute | 9.903 | 21.8% | `generation_moe` (query_moe, memory): MoE tok=48·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1597 ms** × 62 层 = **9.903 ms** |
| **总计** | **45.444** | **100%** | |

> 通信合计:3.15 ms(6.9%)  — 计算合计:42.29 ms(93.1%)  — 通信/计算 = 0.07×

## ISL=64000, `ppu_m890l` (SOL), BS=11, TPOT=30.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.786 | 88.3% | `generation_attention` (query_generation_attention, memory): attn b=11 s=64176 n=48/n_kv=8 h=128  → 单次 **0.4247 ms** × 62 层 = **26.332 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 11×8192×3072 (nvfp4)  → 单次 **0.0042 ms** × 62 层 = **0.259 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 11×3072×6144 (nvfp4)  → 单次 **0.0031 ms** × 62 层 = **0.195 ms** |
| Logits + Other | 0.363 | 1.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 11×200064×3072 (float16)  → 单次 **0.3628 ms** × 1 层 = **0.363 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 67,584B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.010 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 270,336B  → 单次 **0.0001 ms** × 62 层 = **0.005 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 270,336B  → 单次 **0.0001 ms** × 62 层 = **0.005 ms** |
| * GEMM | 0.030 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 11×256×3072 (float16)  → 单次 **0.0005 ms** × 62 层 = **0.030 ms** |
| * MoE Communication | 2.554 | 8.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=11·topk=8, H=3072, D+C=270,336+540,672B, intra on bw=800,000,000,000B/s  → 单次 **0.0412 ms** × 62 层 = **2.554 ms** |
| * MoE Compute | 0.591 | 1.9% | `generation_moe` (query_moe, memory): MoE tok=704·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0095 ms** × 62 层 = **0.591 ms** |
| **总计** | **30.334** | **100%** | |

> 通信合计:2.55 ms(8.4%)  — 计算合计:27.78 ms(91.6%)  — 通信/计算 = 0.09×

## ISL=64000, `ppu_m890p` (SOL), BS=17, TPOT=44.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 41.151 | 92.0% | `generation_attention` (query_generation_attention, memory): attn b=17 s=64176 n=48/n_kv=8 h=128  → 单次 **0.6564 ms** × 62 层 = **40.695 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 17×8192×3072 (nvfp4)  → 单次 **0.0042 ms** × 62 层 = **0.260 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 17×3072×6144 (nvfp4)  → 单次 **0.0031 ms** × 62 层 = **0.195 ms** |
| Logits + Other | 0.364 | 0.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 17×200064×3072 (float16)  → 单次 **0.3636 ms** × 1 层 = **0.364 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 104,448B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.015 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 417,792B  → 单次 **0.0001 ms** × 62 层 = **0.008 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 417,792B  → 单次 **0.0001 ms** × 62 层 = **0.008 ms** |
| * GEMM | 0.031 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 17×256×3072 (float16)  → 单次 **0.0005 ms** × 62 层 = **0.031 ms** |
| * MoE Communication | 2.594 | 5.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=17·topk=8, H=3072, D+C=417,792+835,584B, intra on bw=800,000,000,000B/s  → 单次 **0.0418 ms** × 62 层 = **2.594 ms** |
| * MoE Compute | 0.596 | 1.3% | `generation_moe` (query_moe, memory): MoE tok=1088·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0096 ms** × 62 层 = **0.596 ms** |
| **总计** | **44.750** | **100%** | |

> 通信合计:2.59 ms(5.8%)  — 计算合计:42.16 ms(94.2%)  — 通信/计算 = 0.06×

## ISL=4000, `rtx4090_48gb` (EMPIRICAL), BS=3, TPOT=40.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.257 | 15.3% | `generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×8192×3072 (fp8)  → 单次 **0.0362 ms** × 62 层 = **2.247 ms**<br>`generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=3 s=4176 n=48/n_kv=8 h=128  → 单次 **0.0362 ms** × 62 层 = **2.247 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×3072×6144 (fp8)  → 单次 **0.0284 ms** × 62 层 = **1.763 ms** |
| Logits + Other | 1.529 | 3.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×200064×3072 (float16)  → 单次 **1.5258 ms** × 1 层 = **1.526 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.006): mem-op 18,432B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.383 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.024): mem-op 73,728B  → 单次 **0.0031 ms** × 62 层 = **0.192 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.024): mem-op 73,728B  → 单次 **0.0031 ms** × 62 层 = **0.192 ms** |
| * GEMM | 0.432 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×256×3072 (float16)  → 单次 **0.0070 ms** × 62 层 = **0.432 ms** |
| * MoE Communication | 6.112 | 15.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=3·topk=8, H=3072, D+C=73,728+147,456B, intra on bw=28,000,000,000B/s  → 单次 **0.0986 ms** × 62 层 = **6.112 ms** |
| * MoE Compute | 26.141 | 64.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=24·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.4216 ms** × 62 层 = **26.141 ms** |
| **总计** | **40.855** | **100%** | |

> 通信合计:6.11 ms(15.0%)  — 计算合计:34.74 ms(85.0%)  — 通信/计算 = 0.18×

## ISL=4000, `rtx_pro_5000` (EMPIRICAL), BS=36, TPOT=49.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.501 | 39.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=36 s=4176 n=48/n_kv=8 h=128  → 单次 **0.2811 ms** × 62 层 = **17.429 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×8192×3072 (nvfp4)  → 单次 **0.0184 ms** × 62 层 = **1.139 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×3072×6144 (nvfp4)  → 单次 **0.0150 ms** × 62 层 = **0.933 ms** |
| Logits + Other | 1.160 | 2.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×200064×3072 (float16)  → 单次 **1.1568 ms** × 1 层 = **1.157 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.051): mem-op 221,184B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.474 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.17): mem-op 884,736B  → 单次 **0.0038 ms** × 62 层 = **0.237 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.17): mem-op 884,736B  → 单次 **0.0038 ms** × 62 层 = **0.237 ms** |
| * GEMM | 0.415 | 0.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×256×3072 (float16)  → 单次 **0.0067 ms** × 62 层 = **0.415 ms** |
| * MoE Communication | 13.027 | 26.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=36·topk=8, H=3072, D+C=884,736+1,769,472B, intra on bw=48,000,000,000B/s  → 单次 **0.2101 ms** × 62 层 = **13.027 ms** |
| * MoE Compute | 14.793 | 30.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=288·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.2386 ms** × 62 层 = **14.793 ms** |
| **总计** | **49.370** | **100%** | |

> 通信合计:13.03 ms(26.4%)  — 计算合计:36.34 ms(73.6%)  — 通信/计算 = 0.36×

## ISL=4000, `h20` (EMPIRICAL), BS=157, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.157 | 58.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=157 s=4176 n=48/n_kv=8 h=128  → 单次 **0.4019 ms** × 62 层 = **24.916 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 157×8192×3072 (fp8)  → 单次 **0.0384 ms** × 62 层 = **2.379 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 157×3072×6144 (fp8)  → 单次 **0.0300 ms** × 62 层 = **1.862 ms** |
| Logits + Other | 1.633 | 3.3% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 157×200064×3072 (float16)  → 单次 **1.6299 ms** × 1 层 = **1.630 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.071): mem-op 964,608B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.518 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.23): mem-op 3,858,432B  → 单次 **0.0042 ms** × 62 层 = **0.259 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.23): mem-op 3,858,432B  → 单次 **0.0042 ms** × 62 层 = **0.259 ms** |
| * GEMM | 0.439 | 0.9% | `generation_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 157×256×3072 (float16)  → 单次 **0.0071 ms** × 62 层 = **0.439 ms** |
| * MoE Communication | 8.713 | 17.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=157·topk=8, H=3072, D+C=3,858,432+7,716,864B, intra on bw=450,000,000,000B/s  → 单次 **0.1405 ms** × 62 层 = **8.713 ms** |
| * MoE Compute | 9.310 | 18.7% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1256·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1502 ms** × 62 层 = **9.310 ms** |
| **总计** | **49.770** | **100%** | |

> 通信合计:8.71 ms(17.5%)  — 计算合计:41.06 ms(82.5%)  — 通信/计算 = 0.21×

## ISL=4000, `h200_sxm` (EMPIRICAL), BS=214, TPOT=49.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.411 | 61.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=214 s=4176 n=48/n_kv=8 h=128  → 单次 **0.4679 ms** × 62 层 = **29.009 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 214×8192×3072 (fp8)  → 单次 **0.0122 ms** × 62 层 = **0.755 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 214×3072×6144 (fp8)  → 单次 **0.0104 ms** × 62 层 = **0.647 ms** |
| Logits + Other | 0.346 | 0.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 214×200064×3072 (float16)  → 单次 **0.3427 ms** × 1 层 = **0.343 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.082): mem-op 1,314,816B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.542 | 1.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.25): mem-op 5,259,264B  → 单次 **0.0044 ms** × 62 层 = **0.271 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.25): mem-op 5,259,264B  → 单次 **0.0044 ms** × 62 层 = **0.271 ms** |
| * GEMM | 0.358 | 0.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 214×256×3072 (float16)  → 单次 **0.0058 ms** × 62 层 = **0.358 ms** |
| * MoE Communication | 10.075 | 20.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=214·topk=8, H=3072, D+C=5,259,264+10,518,528B, intra on bw=450,000,000,000B/s  → 单次 **0.1625 ms** × 62 层 = **10.075 ms** |
| * MoE Compute | 7.611 | 15.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1712·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1228 ms** × 62 层 = **7.611 ms** |
| **总计** | **49.343** | **100%** | |

> 通信合计:10.07 ms(20.4%)  — 计算合计:39.27 ms(79.6%)  — 通信/计算 = 0.26×

## ISL=4000, `ascend_950pr` (EMPIRICAL), BS=33, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.258 | 30.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=33 s=4176 n=48/n_kv=8 h=128  → 单次 **0.2165 ms** × 62 层 = **13.420 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×8192×3072 (nvfp4)  → 单次 **0.0162 ms** × 62 层 = **1.006 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×3072×6144 (nvfp4)  → 单次 **0.0134 ms** × 62 层 = **0.833 ms** |
| Logits + Other | 0.974 | 2.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×200064×3072 (float16)  → 单次 **0.9708 ms** × 1 层 = **0.971 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.04): mem-op 202,752B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.451 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.14): mem-op 811,008B  → 单次 **0.0036 ms** × 62 层 = **0.225 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.14): mem-op 811,008B  → 单次 **0.0036 ms** × 62 层 = **0.225 ms** |
| * GEMM | 0.397 | 0.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×256×3072 (float16)  → 单次 **0.0064 ms** × 62 层 = **0.397 ms** |
| * MoE Communication | 7.833 | 15.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=33·topk=8, H=3072, D+C=811,008+1,622,016B, intra on bw=1.500e+11B/s  → 单次 **0.1263 ms** × 62 层 = **7.833 ms** |
| * MoE Compute | 24.761 | 49.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=132·topk=8, H=3072, I=1536, E=256/EP=4  → 单次 **0.3994 ms** × 62 层 = **24.761 ms** |
| **总计** | **49.675** | **100%** | |

> 通信合计:7.83 ms(15.8%)  — 计算合计:41.84 ms(84.2%)  — 通信/计算 = 0.19×

## ISL=4000, `rtx5090` (EMPIRICAL), BS=20, TPOT=31.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.926 | 28.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=20 s=4176 n=48/n_kv=8 h=128  → 单次 **0.1166 ms** × 62 层 = **7.230 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20×8192×3072 (nvfp4)  → 单次 **0.0149 ms** × 62 层 = **0.925 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20×3072×6144 (nvfp4)  → 单次 **0.0124 ms** × 62 层 = **0.772 ms** |
| Logits + Other | 0.862 | 2.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20×200064×3072 (float16)  → 单次 **0.8592 ms** × 1 层 = **0.859 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.022): mem-op 122,880B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.414 | 1.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.082): mem-op 491,520B  → 单次 **0.0033 ms** × 62 层 = **0.207 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.082): mem-op 491,520B  → 单次 **0.0033 ms** × 62 层 = **0.207 ms** |
| * GEMM | 0.383 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20×256×3072 (float16)  → 单次 **0.0062 ms** × 62 层 = **0.383 ms** |
| * MoE Communication | 9.442 | 30.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=20·topk=8, H=3072, D+C=491,520+983,040B, intra on bw=48,000,000,000B/s  → 单次 **0.1523 ms** × 62 层 = **9.442 ms** |
| * MoE Compute | 11.012 | 35.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=160·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1776 ms** × 62 层 = **11.012 ms** |
| **总计** | **31.040** | **100%** | |

> 通信合计:9.44 ms(30.4%)  — 计算合计:21.60 ms(69.6%)  — 通信/计算 = 0.44×

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=318, TPOT=39.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.760 | 67.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=318 s=4176 n=48/n_kv=8 h=128  → 单次 **0.4172 ms** × 62 层 = **25.864 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 318×8192×3072 (nvfp4)  → 单次 **0.0075 ms** × 62 层 = **0.467 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 318×3072×6144 (nvfp4)  → 单次 **0.0069 ms** × 62 层 = **0.429 ms** |
| Logits + Other | 0.220 | 0.6% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 318×200064×3072 (float16)  → 单次 **0.2172 ms** × 1 层 = **0.217 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.074): mem-op 1,953,792B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.523 | 1.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.23): mem-op 7,815,168B  → 单次 **0.0042 ms** × 62 层 = **0.262 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.23): mem-op 7,815,168B  → 单次 **0.0042 ms** × 62 层 = **0.262 ms** |
| * GEMM | 0.346 | 0.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 318×256×3072 (float16)  → 单次 **0.0056 ms** × 62 层 = **0.346 ms** |
| * MoE Communication | 8.760 | 22.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=318·topk=8, H=3072, D+C=7,815,168+15,630,336B, intra on bw=900,000,000,000B/s  → 单次 **0.1413 ms** × 62 层 = **8.760 ms** |
| * MoE Compute | 2.927 | 7.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2544·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0472 ms** × 62 层 = **2.927 ms** |
| **总计** | **39.537** | **100%** | |

> 通信合计:8.76 ms(22.2%)  — 计算合计:30.78 ms(77.8%)  — 通信/计算 = 0.28×

## ISL=4000, `gb200` (EMPIRICAL), BS=354, TPOT=40.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.692 | 72.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=354 s=4176 n=48/n_kv=8 h=128  → 单次 **0.4644 ms** × 62 层 = **28.792 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 354×8192×3072 (nvfp4)  → 单次 **0.0076 ms** × 62 层 = **0.469 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 354×3072×6144 (nvfp4)  → 单次 **0.0069 ms** × 62 层 = **0.431 ms** |
| Logits + Other | 0.221 | 0.5% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 354×200064×3072 (float16)  → 单次 **0.2176 ms** × 1 层 = **0.218 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.081): mem-op 2,174,976B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.541 | 1.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.25): mem-op 8,699,904B  → 单次 **0.0044 ms** × 62 层 = **0.270 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.25): mem-op 8,699,904B  → 单次 **0.0044 ms** × 62 层 = **0.270 ms** |
| * GEMM | 0.348 | 0.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 354×256×3072 (float16)  → 单次 **0.0056 ms** × 62 层 = **0.348 ms** |
| * MoE Communication | 9.191 | 22.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=354·topk=8, H=3072, D+C=8,699,904+17,399,808B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.1482 ms** × 62 层 = **9.191 ms** |
| * MoE Compute | 0.931 | 2.3% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=22656·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0150 ms** × 62 层 = **0.931 ms** |
| **总计** | **40.923** | **100%** | |

> 通信合计:9.19 ms(22.5%)  — 计算合计:31.73 ms(77.5%)  — 通信/计算 = 0.29×

## ISL=4000, `h20_96gb` (EMPIRICAL), BS=124, TPOT=42.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.159 | 55.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=124 s=4176 n=48/n_kv=8 h=128  → 单次 **0.3174 ms** × 62 层 = **19.679 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 124×8192×3072 (fp8)  → 单次 **0.0314 ms** × 62 层 = **1.944 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 124×3072×6144 (fp8)  → 单次 **0.0248 ms** × 62 层 = **1.536 ms** |
| Logits + Other | 1.291 | 3.1% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 124×200064×3072 (float16)  → 单次 **1.2873 ms** × 1 层 = **1.287 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.057): mem-op 761,856B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.487 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.19): mem-op 3,047,424B  → 单次 **0.0039 ms** × 62 层 = **0.244 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.19): mem-op 3,047,424B  → 单次 **0.0039 ms** × 62 层 = **0.244 ms** |
| * GEMM | 0.412 | 1.0% | `generation_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 124×256×3072 (float16)  → 单次 **0.0066 ms** × 62 层 = **0.412 ms** |
| * MoE Communication | 7.924 | 18.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=124·topk=8, H=3072, D+C=3,047,424+6,094,848B, intra on bw=450,000,000,000B/s  → 单次 **0.1278 ms** × 62 层 = **7.924 ms** |
| * MoE Compute | 8.764 | 20.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=992·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1414 ms** × 62 层 = **8.764 ms** |
| **总计** | **42.036** | **100%** | |

> 通信合计:7.92 ms(18.8%)  — 计算合计:34.11 ms(81.2%)  — 通信/计算 = 0.23×

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=428, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.719 | 71.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=428 s=4176 n=48/n_kv=8 h=128  → 单次 **0.5615 ms** × 62 层 = **34.811 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 428×8192×3072 (nvfp4)  → 单次 **0.0076 ms** × 62 层 = **0.473 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 428×3072×6144 (nvfp4)  → 单次 **0.0070 ms** × 62 层 = **0.434 ms** |
| Logits + Other | 0.296 | 0.6% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 428×200064×3072 (float16)  → 单次 **0.2923 ms** × 1 层 = **0.292 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.096): mem-op 2,629,632B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.576 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.28): mem-op 10,518,528B  → 单次 **0.0046 ms** × 62 层 = **0.288 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.28): mem-op 10,518,528B  → 单次 **0.0046 ms** × 62 层 = **0.288 ms** |
| * GEMM | 0.353 | 0.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 428×256×3072 (float16)  → 单次 **0.0057 ms** × 62 层 = **0.353 ms** |
| * MoE Communication | 10.075 | 20.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=428·topk=8, H=3072, D+C=10,518,528+21,037,056B, intra on bw=900,000,000,000B/s  → 单次 **0.1625 ms** × 62 层 = **10.075 ms** |
| * MoE Compute | 2.979 | 6.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=3424·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0480 ms** × 62 层 = **2.979 ms** |
| **总计** | **49.997** | **100%** | |

> 通信合计:10.07 ms(20.2%)  — 计算合计:39.92 ms(79.8%)  — 通信/计算 = 0.25×

## ISL=4000, `mi308x` (EMPIRICAL), BS=198, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 28.257 | 56.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=198 s=4176 n=48/n_kv=8 h=128  → 单次 **0.3921 ms** × 62 层 = **24.308 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 198×8192×3072 (fp8)  → 单次 **0.0357 ms** × 62 层 = **2.212 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 198×3072×6144 (fp8)  → 单次 **0.0280 ms** × 62 层 = **1.737 ms** |
| Logits + Other | 1.502 | 3.0% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 198×200064×3072 (float16)  → 单次 **1.4986 ms** × 1 层 = **1.499 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.07): mem-op 1,216,512B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.514 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.22): mem-op 4,866,048B  → 单次 **0.0041 ms** × 62 层 = **0.257 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.22): mem-op 4,866,048B  → 单次 **0.0041 ms** × 62 层 = **0.257 ms** |
| * GEMM | 0.429 | 0.9% | `generation_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 198×256×3072 (float16)  → 单次 **0.0069 ms** × 62 层 = **0.429 ms** |
| * MoE Communication | 10.732 | 21.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=198·topk=8, H=3072, D+C=4,866,048+9,732,096B, intra on bw=4.480e+11B/s  → 单次 **0.1731 ms** × 62 层 = **10.732 ms** |
| * MoE Compute | 8.560 | 17.1% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1584·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1381 ms** × 62 层 = **8.560 ms** |
| **总计** | **49.995** | **100%** | |

> 通信合计:10.73 ms(21.5%)  — 计算合计:39.26 ms(78.5%)  — 通信/计算 = 0.27×

## ISL=4000, `l20` (EMPIRICAL), BS=3, TPOT=46.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.145 | 15.4% | `generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×8192×3072 (fp8)  → 单次 **0.0415 ms** × 62 层 = **2.570 ms**<br>`generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=3 s=4176 n=48/n_kv=8 h=128  → 单次 **0.0414 ms** × 62 层 = **2.569 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×3072×6144 (fp8)  → 单次 **0.0323 ms** × 62 层 = **2.005 ms** |
| Logits + Other | 1.783 | 3.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×200064×3072 (float16)  → 单次 **1.7801 ms** × 1 层 = **1.780 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.007): mem-op 18,432B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.385 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.027): mem-op 73,728B  → 单次 **0.0031 ms** × 62 层 = **0.193 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.027): mem-op 73,728B  → 单次 **0.0031 ms** × 62 层 = **0.193 ms** |
| * GEMM | 0.453 | 1.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×256×3072 (float16)  → 单次 **0.0073 ms** × 62 层 = **0.453 ms** |
| * MoE Communication | 6.251 | 13.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=3·topk=8, H=3072, D+C=73,728+147,456B, intra on bw=25,000,000,000B/s  → 单次 **0.1008 ms** × 62 层 = **6.251 ms** |
| * MoE Compute | 30.497 | 65.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=24·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.4919 ms** × 62 层 = **30.497 ms** |
| **总计** | **46.514** | **100%** | |

> 通信合计:6.25 ms(13.4%)  — 计算合计:40.26 ms(86.6%)  — 通信/计算 = 0.16×

## ISL=4000, `rtx4090` (EMPIRICAL), BS=1, TPOT=21.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.964 | 23.2% | `generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×8192×3072 (fp8)  → 单次 **0.0362 ms** × 62 层 = **2.246 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×3072×6144 (fp8)  → 单次 **0.0284 ms** × 62 层 = **1.762 ms**<br>`generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=4193 n=48/n_kv=8 h=128  → 单次 **0.0154 ms** × 62 层 = **0.957 ms** |
| Logits + Other | 1.528 | 7.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×200064×3072 (float16)  → 单次 **1.5248 ms** × 1 层 = **1.525 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.002): mem-op 6,144B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.376 | 1.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.008): mem-op 24,576B  → 单次 **0.0030 ms** × 62 层 = **0.188 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.008): mem-op 24,576B  → 单次 **0.0030 ms** × 62 层 = **0.188 ms** |
| * GEMM | 0.431 | 2.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×3072 (float16)  → 单次 **0.0070 ms** × 62 层 = **0.431 ms** |
| * MoE Communication | 5.344 | 25.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=3072, D+C=24,576+49,152B, intra on bw=28,000,000,000B/s  → 单次 **0.0862 ms** × 62 层 = **5.344 ms** |
| * MoE Compute | 8.714 | 40.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1405 ms** × 62 层 = **8.714 ms** |
| **总计** | **21.357** | **100%** | |

> 通信合计:5.34 ms(25.0%)  — 计算合计:16.01 ms(75.0%)  — 通信/计算 = 0.33×

## ISL=4000, `gb300` (EMPIRICAL), BS=451, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.592 | 75.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=451 s=4176 n=48/n_kv=8 h=128  → 单次 **0.5916 ms** × 62 层 = **36.682 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 451×8192×3072 (nvfp4)  → 单次 **0.0077 ms** × 62 层 = **0.475 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 451×3072×6144 (nvfp4)  → 单次 **0.0070 ms** × 62 层 = **0.435 ms** |
| Logits + Other | 0.281 | 0.6% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 451×200064×3072 (float16)  → 单次 **0.2772 ms** × 1 层 = **0.277 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.1): mem-op 2,770,944B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.587 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.29): mem-op 11,083,776B  → 单次 **0.0047 ms** × 62 层 = **0.293 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.29): mem-op 11,083,776B  → 单次 **0.0047 ms** × 62 层 = **0.293 ms** |
| * GEMM | 0.354 | 0.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 451×256×3072 (float16)  → 单次 **0.0057 ms** × 62 层 = **0.354 ms** |
| * MoE Communication | 10.350 | 20.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=451·topk=8, H=3072, D+C=11,083,776+22,167,552B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.1669 ms** × 62 层 = **10.350 ms** |
| * MoE Compute | 0.838 | 1.7% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=28864·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0135 ms** × 62 层 = **0.838 ms** |
| **总计** | **50.001** | **100%** | |

> 通信合计:10.35 ms(20.7%)  — 计算合计:39.65 ms(79.3%)  — 通信/计算 = 0.26×

## ISL=4000, `rtx_pro_6000` (EMPIRICAL), BS=45, TPOT=49.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.182 | 40.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=45 s=4176 n=48/n_kv=8 h=128  → 单次 **0.2957 ms** × 62 层 = **18.335 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 45×8192×3072 (nvfp4)  → 单次 **0.0163 ms** × 62 层 = **1.011 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 45×3072×6144 (nvfp4)  → 单次 **0.0135 ms** × 62 层 = **0.837 ms** |
| Logits + Other | 0.980 | 2.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 45×200064×3072 (float16)  → 单次 **0.9764 ms** × 1 层 = **0.976 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.054): mem-op 276,480B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.479 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.18): mem-op 1,105,920B  → 单次 **0.0039 ms** × 62 层 = **0.240 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.18): mem-op 1,105,920B  → 单次 **0.0039 ms** × 62 层 = **0.240 ms** |
| * GEMM | 0.401 | 0.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 45×256×3072 (float16)  → 单次 **0.0065 ms** × 62 层 = **0.401 ms** |
| * MoE Communication | 15.043 | 30.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=45·topk=8, H=3072, D+C=1,105,920+2,211,840B, intra on bw=48,000,000,000B/s  → 单次 **0.2426 ms** × 62 层 = **15.043 ms** |
| * MoE Compute | 12.471 | 25.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=360·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.2011 ms** × 62 层 = **12.471 ms** |
| **总计** | **49.556** | **100%** | |

> 通信合计:15.04 ms(30.4%)  — 计算合计:34.51 ms(69.6%)  — 通信/计算 = 0.44×

## ISL=4000, `mi355x` (EMPIRICAL), BS=379, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.728 | 63.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=379 s=4176 n=48/n_kv=8 h=128  → 单次 **0.4972 ms** × 62 层 = **30.826 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 379×8192×3072 (nvfp4)  → 单次 **0.0076 ms** × 62 层 = **0.470 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 379×3072×6144 (nvfp4)  → 单次 **0.0070 ms** × 62 层 = **0.432 ms** |
| Logits + Other | 0.235 | 0.5% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 379×200064×3072 (float16)  → 单次 **0.2314 ms** × 1 层 = **0.231 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.087): mem-op 2,328,576B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.552 | 1.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.26): mem-op 9,314,304B  → 单次 **0.0045 ms** × 62 层 = **0.276 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.26): mem-op 9,314,304B  → 单次 **0.0045 ms** × 62 层 = **0.276 ms** |
| * GEMM | 0.350 | 0.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 379×256×3072 (float16)  → 单次 **0.0056 ms** × 62 层 = **0.350 ms** |
| * MoE Communication | 14.169 | 28.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=379·topk=8, H=3072, D+C=9,314,304+18,628,608B, intra on bw=5.375e+11B/s  → 单次 **0.2285 ms** × 62 层 = **14.169 ms** |
| * MoE Compute | 2.956 | 5.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=3032·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0477 ms** × 62 层 = **2.956 ms** |
| **总计** | **49.990** | **100%** | |

> 通信合计:14.17 ms(28.3%)  — 计算合计:35.82 ms(71.7%)  — 通信/计算 = 0.40×

## ISL=4000, `ppu_m530` (EMPIRICAL), BS=111, TPOT=43.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.555 | 72.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=111 s=4176 n=48/n_kv=8 h=128  → 单次 **0.4854 ms** × 62 层 = **30.094 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 111×8192×3072 (nvfp4)  → 单次 **0.0127 ms** × 62 层 = **0.790 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 111×3072×6144 (nvfp4)  → 单次 **0.0108 ms** × 62 层 = **0.671 ms** |
| Logits + Other | 0.697 | 1.6% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 111×200064×3072 (float16)  → 单次 **0.6933 ms** × 1 层 = **0.693 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.085): mem-op 681,984B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.548 | 1.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.26): mem-op 2,727,936B  → 单次 **0.0044 ms** × 62 层 = **0.274 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.26): mem-op 2,727,936B  → 单次 **0.0044 ms** × 62 层 = **0.274 ms** |
| * GEMM | 0.385 | 0.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 111×256×3072 (float16)  → 单次 **0.0062 ms** × 62 层 = **0.385 ms** |
| * MoE Communication | 7.945 | 18.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=111·topk=8, H=3072, D+C=2,727,936+5,455,872B, intra on bw=400,000,000,000B/s  → 单次 **0.1281 ms** × 62 层 = **7.945 ms** |
| * MoE Compute | 2.294 | 5.3% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=7104·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0370 ms** × 62 层 = **2.294 ms** |
| **总计** | **43.423** | **100%** | |

> 通信合计:7.94 ms(18.3%)  — 计算合计:35.48 ms(81.7%)  — 通信/计算 = 0.22×

## ISL=4000, `h100_sxm` (EMPIRICAL), BS=92, TPOT=38.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.552 | 50.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=92 s=4176 n=48/n_kv=8 h=128  → 单次 **0.2882 ms** × 62 层 = **17.869 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 92×8192×3072 (fp8)  → 单次 **0.0148 ms** × 62 层 = **0.916 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 92×3072×6144 (fp8)  → 单次 **0.0124 ms** × 62 层 = **0.766 ms** |
| Logits + Other | 0.476 | 1.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 92×200064×3072 (float16)  → 单次 **0.4726 ms** × 1 层 = **0.473 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.053): mem-op 565,248B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.477 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.18): mem-op 2,260,992B  → 单次 **0.0038 ms** × 62 层 = **0.238 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.18): mem-op 2,260,992B  → 单次 **0.0038 ms** × 62 层 = **0.238 ms** |
| * GEMM | 0.361 | 0.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 92×256×3072 (float16)  → 单次 **0.0058 ms** × 62 层 = **0.361 ms** |
| * MoE Communication | 7.159 | 18.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=92·topk=8, H=3072, D+C=2,260,992+4,521,984B, intra on bw=450,000,000,000B/s  → 单次 **0.1155 ms** × 62 层 = **7.159 ms** |
| * MoE Compute | 10.663 | 27.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=736·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1720 ms** × 62 层 = **10.663 ms** |
| **总计** | **38.686** | **100%** | |

> 通信合计:7.16 ms(18.5%)  — 计算合计:31.53 ms(81.5%)  — 通信/计算 = 0.23×

## ISL=4000, `ppu_m890l` (EMPIRICAL), BS=175, TPOT=46.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.890 | 75.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=175 s=4176 n=48/n_kv=8 h=128  → 单次 **0.5402 ms** × 62 层 = **33.491 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 175×8192×3072 (nvfp4)  → 单次 **0.0122 ms** × 62 层 = **0.756 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 175×3072×6144 (nvfp4)  → 单次 **0.0104 ms** × 62 层 = **0.644 ms** |
| Logits + Other | 0.705 | 1.5% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 175×200064×3072 (float16)  → 单次 **0.7021 ms** × 1 层 = **0.702 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.093): mem-op 1,075,200B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.568 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.28): mem-op 4,300,800B  → 单次 **0.0046 ms** × 62 层 = **0.284 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.28): mem-op 4,300,800B  → 单次 **0.0046 ms** × 62 层 = **0.284 ms** |
| * GEMM | 0.372 | 0.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 175×256×3072 (float16)  → 单次 **0.0060 ms** × 62 层 = **0.372 ms** |
| * MoE Communication | 7.313 | 15.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=175·topk=8, H=3072, D+C=4,300,800+8,601,600B, intra on bw=800,000,000,000B/s  → 单次 **0.1179 ms** × 62 层 = **7.313 ms** |
| * MoE Compute | 2.315 | 5.0% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=11200·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0373 ms** × 62 层 = **2.315 ms** |
| **总计** | **46.164** | **100%** | |

> 通信合计:7.31 ms(15.8%)  — 计算合计:38.85 ms(84.2%)  — 通信/计算 = 0.19×

## ISL=4000, `h800_sxm` (EMPIRICAL), BS=92, TPOT=41.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.552 | 47.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=92 s=4176 n=48/n_kv=8 h=128  → 单次 **0.2882 ms** × 62 层 = **17.869 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 92×8192×3072 (fp8)  → 单次 **0.0148 ms** × 62 层 = **0.916 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 92×3072×6144 (fp8)  → 单次 **0.0124 ms** × 62 层 = **0.766 ms** |
| Logits + Other | 0.476 | 1.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 92×200064×3072 (float16)  → 单次 **0.4726 ms** × 1 层 = **0.473 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.053): mem-op 565,248B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.477 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.18): mem-op 2,260,992B  → 单次 **0.0038 ms** × 62 层 = **0.238 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.18): mem-op 2,260,992B  → 单次 **0.0038 ms** × 62 层 = **0.238 ms** |
| * GEMM | 0.361 | 0.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 92×256×3072 (float16)  → 单次 **0.0058 ms** × 62 层 = **0.361 ms** |
| * MoE Communication | 9.908 | 23.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=92·topk=8, H=3072, D+C=2,260,992+4,521,984B, intra on bw=200,000,000,000B/s  → 单次 **0.1598 ms** × 62 层 = **9.908 ms** |
| * MoE Compute | 10.663 | 25.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=736·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1720 ms** × 62 层 = **10.663 ms** |
| **总计** | **41.435** | **100%** | |

> 通信合计:9.91 ms(23.9%)  — 计算合计:31.53 ms(76.1%)  — 通信/计算 = 0.31×

## ISL=4000, `ppu_m890p` (EMPIRICAL), BS=193, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 38.349 | 76.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=193 s=4176 n=48/n_kv=8 h=128  → 单次 **0.5957 ms** × 62 层 = **36.935 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 193×8192×3072 (nvfp4)  → 单次 **0.0123 ms** × 62 层 = **0.764 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 193×3072×6144 (nvfp4)  → 单次 **0.0105 ms** × 62 层 = **0.650 ms** |
| Logits + Other | 0.718 | 1.4% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 193×200064×3072 (float16)  → 单次 **0.7146 ms** × 1 层 = **0.715 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.1): mem-op 1,185,792B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.588 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.29): mem-op 4,743,168B  → 单次 **0.0047 ms** × 62 层 = **0.294 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.29): mem-op 4,743,168B  → 单次 **0.0047 ms** × 62 层 = **0.294 ms** |
| * GEMM | 0.375 | 0.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 193×256×3072 (float16)  → 单次 **0.0061 ms** × 62 层 = **0.375 ms** |
| * MoE Communication | 7.555 | 15.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=193·topk=8, H=3072, D+C=4,743,168+9,486,336B, intra on bw=800,000,000,000B/s  → 单次 **0.1219 ms** × 62 层 = **7.555 ms** |
| * MoE Compute | 2.351 | 4.7% | `generation_moe` (query_moe, compute, empirical ÷0.8): MoE tok=12352·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0379 ms** × 62 层 = **2.351 ms** |
| **总计** | **49.936** | **100%** | |

> 通信合计:7.55 ms(15.1%)  — 计算合计:42.38 ms(84.9%)  — 通信/计算 = 0.18×

## ISL=32000, `h20` (EMPIRICAL), BS=26, TPOT=49.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 33.771 | 68.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=26 s=32176 n=48/n_kv=8 h=128  → 单次 **0.5211 ms** × 62 层 = **32.309 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×8192×3072 (fp8)  → 单次 **0.0128 ms** × 62 层 = **0.791 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×3072×6144 (fp8)  → 单次 **0.0108 ms** × 62 层 = **0.671 ms** |
| Logits + Other | 0.381 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×200064×3072 (float16)  → 单次 **0.3780 ms** × 1 层 = **0.378 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.013): mem-op 159,744B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.396 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.049): mem-op 638,976B  → 单次 **0.0032 ms** × 62 层 = **0.198 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.049): mem-op 638,976B  → 单次 **0.0032 ms** × 62 层 = **0.198 ms** |
| * GEMM | 0.343 | 0.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×256×3072 (float16)  → 单次 **0.0055 ms** × 62 层 = **0.343 ms** |
| * MoE Communication | 5.581 | 11.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=26·topk=8, H=3072, D+C=638,976+1,277,952B, intra on bw=450,000,000,000B/s  → 单次 **0.0900 ms** × 62 层 = **5.581 ms** |
| * MoE Compute | 8.605 | 17.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=208·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1388 ms** × 62 层 = **8.605 ms** |
| **总计** | **49.078** | **100%** | |

> 通信合计:5.58 ms(11.4%)  — 计算合计:43.50 ms(88.6%)  — 通信/计算 = 0.13×

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=41, TPOT=36.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.976 | 74.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=41 s=32176 n=48/n_kv=8 h=128  → 单次 **0.4211 ms** × 62 层 = **26.111 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 41×8192×3072 (nvfp4)  → 单次 **0.0073 ms** × 62 层 = **0.450 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 41×3072×6144 (nvfp4)  → 单次 **0.0067 ms** × 62 层 = **0.415 ms** |
| Logits + Other | 0.198 | 0.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 41×200064×3072 (float16)  → 单次 **0.1947 ms** × 1 层 = **0.195 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.01): mem-op 251,904B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.392 | 1.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.04): mem-op 1,007,616B  → 单次 **0.0032 ms** × 62 层 = **0.196 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.04): mem-op 1,007,616B  → 单次 **0.0032 ms** × 62 层 = **0.196 ms** |
| * GEMM | 0.328 | 0.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 41×256×3072 (float16)  → 单次 **0.0053 ms** × 62 层 = **0.328 ms** |
| * MoE Communication | 5.450 | 15.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=41·topk=8, H=3072, D+C=1,007,616+2,015,232B, intra on bw=900,000,000,000B/s  → 单次 **0.0879 ms** × 62 层 = **5.450 ms** |
| * MoE Compute | 2.798 | 7.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=328·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0451 ms** × 62 层 = **2.798 ms** |
| **总计** | **36.140** | **100%** | |

> 通信合计:5.45 ms(15.1%)  — 计算合计:30.69 ms(84.9%)  — 通信/计算 = 0.18×

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=62, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 40.352 | 81.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=62 s=32176 n=48/n_kv=8 h=128  → 单次 **0.6369 ms** × 62 层 = **39.485 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 62×8192×3072 (nvfp4)  → 单次 **0.0073 ms** × 62 层 = **0.451 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 62×3072×6144 (nvfp4)  → 单次 **0.0067 ms** × 62 层 = **0.416 ms** |
| Logits + Other | 0.199 | 0.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 62×200064×3072 (float16)  → 单次 **0.1960 ms** × 1 层 = **0.196 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.016): mem-op 380,928B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.402 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.059): mem-op 1,523,712B  → 单次 **0.0032 ms** × 62 层 = **0.201 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.059): mem-op 1,523,712B  → 单次 **0.0032 ms** × 62 层 = **0.201 ms** |
| * GEMM | 0.329 | 0.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 62×256×3072 (float16)  → 单次 **0.0053 ms** × 62 层 = **0.329 ms** |
| * MoE Communication | 5.701 | 11.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=62·topk=8, H=3072, D+C=1,523,712+3,047,424B, intra on bw=900,000,000,000B/s  → 单次 **0.0920 ms** × 62 层 = **5.701 ms** |
| * MoE Compute | 2.807 | 5.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=496·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0453 ms** × 62 层 = **2.807 ms** |
| **总计** | **49.790** | **100%** | |

> 通信合计:5.70 ms(11.4%)  — 计算合计:44.09 ms(88.6%)  — 通信/计算 = 0.13×

## ISL=32000, `gb300` (EMPIRICAL), BS=65, TPOT=49.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 42.263 | 85.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=65 s=32176 n=48/n_kv=8 h=128  → 单次 **0.6677 ms** × 62 层 = **41.396 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 65×8192×3072 (nvfp4)  → 单次 **0.0073 ms** × 62 层 = **0.451 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 65×3072×6144 (nvfp4)  → 单次 **0.0067 ms** × 62 层 = **0.416 ms** |
| Logits + Other | 0.199 | 0.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 65×200064×3072 (float16)  → 单次 **0.1962 ms** × 1 层 = **0.196 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.016): mem-op 399,360B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.403 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.061): mem-op 1,597,440B  → 单次 **0.0032 ms** × 62 层 = **0.201 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.061): mem-op 1,597,440B  → 单次 **0.0032 ms** × 62 层 = **0.201 ms** |
| * GEMM | 0.329 | 0.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 65×256×3072 (float16)  → 单次 **0.0053 ms** × 62 层 = **0.329 ms** |
| * MoE Communication | 5.737 | 11.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=65·topk=8, H=3072, D+C=1,597,440+3,194,880B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0925 ms** × 62 层 = **5.737 ms** |
| * MoE Compute | 0.649 | 1.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4160·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0105 ms** × 62 层 = **0.649 ms** |
| **总计** | **49.580** | **100%** | |

> 通信合计:5.74 ms(11.6%)  — 计算合计:43.84 ms(88.4%)  — 通信/计算 = 0.13×

## ISL=32000, `h20_96gb` (EMPIRICAL), BS=16, TPOT=36.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.341 | 58.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=16 s=32176 n=48/n_kv=8 h=128  → 单次 **0.3207 ms** × 62 层 = **19.882 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×8192×3072 (fp8)  → 单次 **0.0127 ms** × 62 层 = **0.789 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×3072×6144 (fp8)  → 单次 **0.0108 ms** × 62 层 = **0.670 ms** |
| Logits + Other | 0.380 | 1.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×200064×3072 (float16)  → 单次 **0.3767 ms** × 1 层 = **0.377 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0079): mem-op 98,304B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.387 | 1.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.031): mem-op 393,216B  → 单次 **0.0031 ms** × 62 层 = **0.193 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.031): mem-op 393,216B  → 单次 **0.0031 ms** × 62 层 = **0.193 ms** |
| * GEMM | 0.342 | 0.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×256×3072 (float16)  → 单次 **0.0055 ms** × 62 层 = **0.342 ms** |
| * MoE Communication | 5.342 | 14.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=16·topk=8, H=3072, D+C=393,216+786,432B, intra on bw=450,000,000,000B/s  → 单次 **0.0862 ms** × 62 层 = **5.342 ms** |
| * MoE Compute | 8.589 | 23.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=128·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1385 ms** × 62 层 = **8.589 ms** |
| **总计** | **36.380** | **100%** | |

> 通信合计:5.34 ms(14.7%)  — 计算合计:31.04 ms(85.3%)  — 通信/计算 = 0.17×

## ISL=32000, `rtx_pro_6000` (EMPIRICAL), BS=8, TPOT=48.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.349 | 56.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=8 s=32176 n=48/n_kv=8 h=128  → 单次 **0.4116 ms** × 62 层 = **25.522 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×8192×3072 (nvfp4)  → 单次 **0.0161 ms** × 62 层 = **0.999 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×3072×6144 (nvfp4)  → 单次 **0.0133 ms** × 62 层 = **0.827 ms** |
| Logits + Other | 0.968 | 2.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×200064×3072 (float16)  → 单次 **0.9647 ms** × 1 层 = **0.965 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.01): mem-op 49,152B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.391 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.039): mem-op 196,608B  → 单次 **0.0032 ms** × 62 层 = **0.196 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.039): mem-op 196,608B  → 单次 **0.0032 ms** × 62 层 = **0.196 ms** |
| * GEMM | 0.389 | 0.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×256×3072 (float16)  → 单次 **0.0063 ms** × 62 层 = **0.389 ms** |
| * MoE Communication | 6.753 | 14.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=8·topk=8, H=3072, D+C=196,608+393,216B, intra on bw=48,000,000,000B/s  → 单次 **0.1089 ms** × 62 层 = **6.753 ms** |
| * MoE Compute | 12.384 | 25.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=64·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1997 ms** × 62 层 = **12.384 ms** |
| **总计** | **48.233** | **100%** | |

> 通信合计:6.75 ms(14.0%)  — 计算合计:41.48 ms(86.0%)  — 通信/计算 = 0.16×

## ISL=32000, `l20` (EMPIRICAL), BS=2, TPOT=45.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.368 | 36.3% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=2 s=32176 n=48/n_kv=8 h=128  → 单次 **0.1902 ms** × 62 层 = **11.794 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×8192×3072 (fp8)  → 单次 **0.0414 ms** × 62 层 = **2.569 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×3072×6144 (fp8)  → 单次 **0.0323 ms** × 62 层 = **2.005 ms** |
| Logits + Other | 1.783 | 3.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×200064×3072 (float16)  → 单次 **1.7795 ms** × 1 层 = **1.780 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.381 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.019): mem-op 49,152B  → 单次 **0.0031 ms** × 62 层 = **0.190 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.019): mem-op 49,152B  → 单次 **0.0031 ms** × 62 层 = **0.190 ms** |
| * GEMM | 0.452 | 1.0% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×256×3072 (float16)  → 单次 **0.0073 ms** × 62 层 = **0.452 ms** |
| * MoE Communication | 5.820 | 12.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=2·topk=8, H=3072, D+C=49,152+98,304B, intra on bw=25,000,000,000B/s  → 单次 **0.0939 ms** × 62 层 = **5.820 ms** |
| * MoE Compute | 20.332 | 45.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=16·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.3279 ms** × 62 层 = **20.332 ms** |
| **总计** | **45.135** | **100%** | |

> 通信合计:5.82 ms(12.9%)  — 计算合计:39.31 ms(87.1%)  — 通信/计算 = 0.15×

## ISL=32000, `h800_sxm` (EMPIRICAL), BS=12, TPOT=37.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.895 | 53.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=12 s=32176 n=48/n_kv=8 h=128  → 单次 **0.2944 ms** × 62 层 = **18.250 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×8192×3072 (fp8)  → 单次 **0.0144 ms** × 62 层 = **0.895 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×3072×6144 (fp8)  → 单次 **0.0121 ms** × 62 层 = **0.749 ms** |
| Logits + Other | 0.464 | 1.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×200064×3072 (float16)  → 单次 **0.4605 ms** × 1 层 = **0.460 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0073): mem-op 73,728B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.386 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.028): mem-op 294,912B  → 单次 **0.0031 ms** × 62 层 = **0.193 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.028): mem-op 294,912B  → 单次 **0.0031 ms** × 62 层 = **0.193 ms** |
| * GEMM | 0.348 | 0.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×256×3072 (float16)  → 单次 **0.0056 ms** × 62 层 = **0.348 ms** |
| * MoE Communication | 5.605 | 15.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=12·topk=8, H=3072, D+C=294,912+589,824B, intra on bw=200,000,000,000B/s  → 单次 **0.0904 ms** × 62 层 = **5.605 ms** |
| * MoE Compute | 10.503 | 28.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=96·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1694 ms** × 62 层 = **10.503 ms** |
| **总计** | **37.201** | **100%** | |

> 通信合计:5.61 ms(15.1%)  — 计算合计:31.60 ms(84.9%)  — 通信/计算 = 0.18×

## ISL=32000, `gb200` (EMPIRICAL), BS=46, TPOT=37.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.160 | 81.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=46 s=32176 n=48/n_kv=8 h=128  → 单次 **0.4725 ms** × 62 层 = **29.295 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 46×8192×3072 (nvfp4)  → 单次 **0.0073 ms** × 62 层 = **0.450 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 46×3072×6144 (nvfp4)  → 单次 **0.0067 ms** × 62 层 = **0.415 ms** |
| Logits + Other | 0.198 | 0.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 46×200064×3072 (float16)  → 单次 **0.1950 ms** × 1 层 = **0.195 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.012): mem-op 282,624B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.394 | 1.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.044): mem-op 1,130,496B  → 单次 **0.0032 ms** × 62 层 = **0.197 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.044): mem-op 1,130,496B  → 单次 **0.0032 ms** × 62 层 = **0.197 ms** |
| * GEMM | 0.328 | 0.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 46×256×3072 (float16)  → 单次 **0.0053 ms** × 62 层 = **0.328 ms** |
| * MoE Communication | 5.510 | 14.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=46·topk=8, H=3072, D+C=1,130,496+2,260,992B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0889 ms** × 62 层 = **5.510 ms** |
| * MoE Compute | 0.640 | 1.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2944·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0103 ms** × 62 层 = **0.640 ms** |
| **总计** | **37.230** | **100%** | |

> 通信合计:5.51 ms(14.8%)  — 计算合计:31.72 ms(85.2%)  — 通信/计算 = 0.17×

## ISL=32000, `mi308x` (EMPIRICAL), BS=36, TPOT=49.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.881 | 72.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=36 s=32176 n=48/n_kv=8 h=128  → 单次 **0.5582 ms** × 62 层 = **34.606 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×8192×3072 (fp8)  → 单次 **0.0110 ms** × 62 层 = **0.684 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×3072×6144 (fp8)  → 单次 **0.0095 ms** × 62 层 = **0.591 ms** |
| Logits + Other | 0.296 | 0.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×200064×3072 (float16)  → 单次 **0.2934 ms** × 1 层 = **0.293 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.014): mem-op 221,184B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.398 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.052): mem-op 884,736B  → 单次 **0.0032 ms** × 62 层 = **0.199 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.052): mem-op 884,736B  → 单次 **0.0032 ms** × 62 层 = **0.199 ms** |
| * GEMM | 0.337 | 0.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×256×3072 (float16)  → 单次 **0.0054 ms** × 62 层 = **0.337 ms** |
| * MoE Communication | 6.009 | 12.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=36·topk=8, H=3072, D+C=884,736+1,769,472B, intra on bw=4.480e+11B/s  → 单次 **0.0969 ms** × 62 层 = **6.009 ms** |
| * MoE Compute | 6.669 | 13.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=288·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1076 ms** × 62 层 = **6.669 ms** |
| **总计** | **49.591** | **100%** | |

> 通信合计:6.01 ms(12.1%)  — 计算合计:43.58 ms(87.9%)  — 通信/计算 = 0.14×

## ISL=32000, `mi355x` (EMPIRICAL), BS=61, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 39.715 | 79.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=61 s=32176 n=48/n_kv=8 h=128  → 单次 **0.6266 ms** × 62 层 = **38.848 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 61×8192×3072 (nvfp4)  → 单次 **0.0073 ms** × 62 层 = **0.451 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 61×3072×6144 (nvfp4)  → 单次 **0.0067 ms** × 62 层 = **0.416 ms** |
| Logits + Other | 0.199 | 0.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 61×200064×3072 (float16)  → 单次 **0.1959 ms** × 1 层 = **0.196 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.015): mem-op 374,784B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.401 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.058): mem-op 1,499,136B  → 单次 **0.0032 ms** × 62 层 = **0.201 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.058): mem-op 1,499,136B  → 单次 **0.0032 ms** × 62 层 = **0.201 ms** |
| * GEMM | 0.329 | 0.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 61×256×3072 (float16)  → 单次 **0.0053 ms** × 62 层 = **0.329 ms** |
| * MoE Communication | 6.442 | 12.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=61·topk=8, H=3072, D+C=1,499,136+2,998,272B, intra on bw=5.375e+11B/s  → 单次 **0.1039 ms** × 62 层 = **6.442 ms** |
| * MoE Compute | 2.807 | 5.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=488·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0453 ms** × 62 层 = **2.807 ms** |
| **总计** | **49.893** | **100%** | |

> 通信合计:6.44 ms(12.9%)  — 计算合计:43.45 ms(87.1%)  — 通信/计算 = 0.15×

## ISL=32000, `rtx4090_48gb` (EMPIRICAL), BS=2, TPOT=39.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.118 | 35.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=2 s=32176 n=48/n_kv=8 h=128  → 单次 **0.1630 ms** × 62 层 = **10.109 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×8192×3072 (fp8)  → 单次 **0.0362 ms** × 62 层 = **2.247 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×3072×6144 (fp8)  → 单次 **0.0284 ms** × 62 层 = **1.763 ms** |
| Logits + Other | 1.528 | 3.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×200064×3072 (float16)  → 单次 **1.5253 ms** × 1 层 = **1.525 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.004): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.380 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.016): mem-op 49,152B  → 单次 **0.0031 ms** × 62 层 = **0.190 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.016): mem-op 49,152B  → 单次 **0.0031 ms** × 62 层 = **0.190 ms** |
| * GEMM | 0.432 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×256×3072 (float16)  → 单次 **0.0070 ms** × 62 层 = **0.432 ms** |
| * MoE Communication | 5.728 | 14.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=2·topk=8, H=3072, D+C=49,152+98,304B, intra on bw=28,000,000,000B/s  → 单次 **0.0924 ms** × 62 层 = **5.728 ms** |
| * MoE Compute | 17.427 | 44.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=16·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.2811 ms** × 62 层 = **17.427 ms** |
| **总计** | **39.613** | **100%** | |

> 通信合计:5.73 ms(14.5%)  — 计算合计:33.88 ms(85.5%)  — 通信/计算 = 0.17×

## ISL=32000, `h100_sxm` (EMPIRICAL), BS=12, TPOT=36.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.895 | 54.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=12 s=32176 n=48/n_kv=8 h=128  → 单次 **0.2944 ms** × 62 层 = **18.250 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×8192×3072 (fp8)  → 单次 **0.0144 ms** × 62 层 = **0.895 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×3072×6144 (fp8)  → 单次 **0.0121 ms** × 62 层 = **0.749 ms** |
| Logits + Other | 0.464 | 1.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×200064×3072 (float16)  → 单次 **0.4605 ms** × 1 层 = **0.460 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0073): mem-op 73,728B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.386 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.028): mem-op 294,912B  → 单次 **0.0031 ms** × 62 层 = **0.193 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.028): mem-op 294,912B  → 单次 **0.0031 ms** × 62 层 = **0.193 ms** |
| * GEMM | 0.348 | 0.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 12×256×3072 (float16)  → 单次 **0.0056 ms** × 62 层 = **0.348 ms** |
| * MoE Communication | 5.247 | 14.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=12·topk=8, H=3072, D+C=294,912+589,824B, intra on bw=450,000,000,000B/s  → 单次 **0.0846 ms** × 62 层 = **5.247 ms** |
| * MoE Compute | 10.503 | 28.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=96·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1694 ms** × 62 层 = **10.503 ms** |
| **总计** | **36.842** | **100%** | |

> 通信合计:5.25 ms(14.2%)  — 计算合计:31.60 ms(85.8%)  — 通信/计算 = 0.17×

## ISL=32000, `h200_sxm` (EMPIRICAL), BS=28, TPOT=45.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.060 | 68.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=28 s=32176 n=48/n_kv=8 h=128  → 单次 **0.4794 ms** × 62 层 = **29.720 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 28×8192×3072 (fp8)  → 单次 **0.0116 ms** × 62 层 = **0.721 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 28×3072×6144 (fp8)  → 单次 **0.0100 ms** × 62 层 = **0.619 ms** |
| Logits + Other | 0.326 | 0.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 28×200064×3072 (float16)  → 单次 **0.3231 ms** × 1 层 = **0.323 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.012): mem-op 172,032B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.394 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.045): mem-op 688,128B  → 单次 **0.0032 ms** × 62 层 = **0.197 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.045): mem-op 688,128B  → 单次 **0.0032 ms** × 62 层 = **0.197 ms** |
| * GEMM | 0.338 | 0.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 28×256×3072 (float16)  → 单次 **0.0055 ms** × 62 层 = **0.338 ms** |
| * MoE Communication | 5.629 | 12.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=28·topk=8, H=3072, D+C=688,128+1,376,256B, intra on bw=450,000,000,000B/s  → 单次 **0.0908 ms** × 62 层 = **5.629 ms** |
| * MoE Compute | 7.353 | 16.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=224·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1186 ms** × 62 层 = **7.353 ms** |
| **总计** | **45.101** | **100%** | |

> 通信合计:5.63 ms(12.5%)  — 计算合计:39.47 ms(87.5%)  — 通信/计算 = 0.14×

## ISL=32000, `ascend_950pr` (EMPIRICAL), BS=6, TPOT=46.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.929 | 44.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=6 s=32176 n=48/n_kv=8 h=128  → 单次 **0.3082 ms** × 62 层 = **19.106 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×8192×3072 (nvfp4)  → 单次 **0.0161 ms** × 62 层 = **0.998 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×3072×6144 (nvfp4)  → 单次 **0.0133 ms** × 62 层 = **0.826 ms** |
| Logits + Other | 0.965 | 2.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×200064×3072 (float16)  → 单次 **0.9622 ms** × 1 层 = **0.962 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0076): mem-op 36,864B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.386 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.03): mem-op 147,456B  → 单次 **0.0031 ms** × 62 层 = **0.193 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.03): mem-op 147,456B  → 单次 **0.0031 ms** × 62 层 = **0.193 ms** |
| * GEMM | 0.388 | 0.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×256×3072 (float16)  → 单次 **0.0063 ms** × 62 层 = **0.388 ms** |
| * MoE Communication | 5.482 | 11.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=6·topk=8, H=3072, D+C=147,456+294,912B, intra on bw=1.500e+11B/s  → 单次 **0.0884 ms** × 62 层 = **5.482 ms** |
| * MoE Compute | 18.527 | 39.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=24·topk=8, H=3072, I=1536, E=256/EP=4  → 单次 **0.2988 ms** × 62 层 = **18.527 ms** |
| **总计** | **46.678** | **100%** | |

> 通信合计:5.48 ms(11.7%)  — 计算合计:41.20 ms(88.3%)  — 通信/计算 = 0.13×

## ISL=32000, `ppu_m530` (EMPIRICAL), BS=14, TPOT=39.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.145 | 79.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=14 s=32176 n=48/n_kv=8 h=128  → 单次 **0.4794 ms** × 62 层 = **29.720 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×8192×3072 (nvfp4)  → 单次 **0.0124 ms** × 62 层 = **0.770 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×3072×6144 (nvfp4)  → 单次 **0.0106 ms** × 62 层 = **0.655 ms** |
| Logits + Other | 0.646 | 1.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×200064×3072 (float16)  → 单次 **0.6432 ms** × 1 层 = **0.643 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.012): mem-op 86,016B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.394 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.045): mem-op 344,064B  → 单次 **0.0032 ms** × 62 层 = **0.197 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.045): mem-op 344,064B  → 单次 **0.0032 ms** × 62 层 = **0.197 ms** |
| * GEMM | 0.364 | 0.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×256×3072 (float16)  → 单次 **0.0059 ms** × 62 层 = **0.364 ms** |
| * MoE Communication | 5.336 | 13.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=14·topk=8, H=3072, D+C=344,064+688,128B, intra on bw=400,000,000,000B/s  → 单次 **0.0861 ms** × 62 层 = **5.336 ms** |
| * MoE Compute | 1.360 | 3.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=896·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0219 ms** × 62 层 = **1.360 ms** |
| **总计** | **39.246** | **100%** | |

> 通信合计:5.34 ms(13.6%)  — 计算合计:33.91 ms(86.4%)  — 通信/计算 = 0.16×

## ISL=32000, `rtx_pro_5000` (EMPIRICAL), BS=6, TPOT=47.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.797 | 51.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=6 s=32176 n=48/n_kv=8 h=128  → 单次 **0.3669 ms** × 62 层 = **22.745 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×8192×3072 (nvfp4)  → 单次 **0.0182 ms** × 62 层 = **1.128 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×3072×6144 (nvfp4)  → 单次 **0.0149 ms** × 62 层 = **0.924 ms** |
| Logits + Other | 1.149 | 2.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×200064×3072 (float16)  → 单次 **1.1455 ms** × 1 层 = **1.145 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.009): mem-op 36,864B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.389 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.035): mem-op 147,456B  → 单次 **0.0031 ms** × 62 层 = **0.195 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.035): mem-op 147,456B  → 单次 **0.0031 ms** × 62 层 = **0.195 ms** |
| * GEMM | 0.403 | 0.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×256×3072 (float16)  → 单次 **0.0065 ms** × 62 层 = **0.403 ms** |
| * MoE Communication | 6.304 | 13.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=6·topk=8, H=3072, D+C=147,456+294,912B, intra on bw=48,000,000,000B/s  → 单次 **0.1017 ms** × 62 层 = **6.304 ms** |
| * MoE Compute | 14.710 | 30.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=48·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.2373 ms** × 62 层 = **14.710 ms** |
| **总计** | **47.752** | **100%** | |

> 通信合计:6.30 ms(13.2%)  — 计算合计:41.45 ms(86.8%)  — 通信/计算 = 0.15×

## ISL=32000, `ppu_m890p` (EMPIRICAL), BS=27, TPOT=49.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 41.651 | 84.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=27 s=32176 n=48/n_kv=8 h=128  → 单次 **0.6526 ms** × 62 层 = **40.459 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 27×8192×3072 (nvfp4)  → 单次 **0.0103 ms** × 62 层 = **0.637 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 27×3072×6144 (nvfp4)  → 单次 **0.0090 ms** × 62 层 = **0.555 ms** |
| Logits + Other | 0.459 | 0.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 27×200064×3072 (float16)  → 单次 **0.4559 ms** × 1 层 = **0.456 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.016): mem-op 165,888B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.402 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.06): mem-op 663,552B  → 单次 **0.0032 ms** × 62 层 = **0.201 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.06): mem-op 663,552B  → 单次 **0.0032 ms** × 62 层 = **0.201 ms** |
| * GEMM | 0.350 | 0.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 27×256×3072 (float16)  → 单次 **0.0056 ms** × 62 层 = **0.350 ms** |
| * MoE Communication | 5.323 | 10.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=27·topk=8, H=3072, D+C=663,552+1,327,104B, intra on bw=800,000,000,000B/s  → 单次 **0.0859 ms** × 62 层 = **5.323 ms** |
| * MoE Compute | 1.066 | 2.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1728·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0172 ms** × 62 层 = **1.066 ms** |
| **总计** | **49.251** | **100%** | |

> 通信合计:5.32 ms(10.8%)  — 计算合计:43.93 ms(89.2%)  — 通信/计算 = 0.12×

## ISL=32000, `rtx5090` (EMPIRICAL), BS=2, TPOT=19.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.349 | 37.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=2 s=32176 n=48/n_kv=8 h=128  → 单次 **0.0913 ms** × 62 层 = **5.661 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×8192×3072 (nvfp4)  → 单次 **0.0148 ms** × 62 层 = **0.920 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×3072×6144 (nvfp4)  → 单次 **0.0124 ms** × 62 层 = **0.768 ms** |
| Logits + Other | 0.857 | 4.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×200064×3072 (float16)  → 单次 **0.8542 ms** × 1 层 = **0.854 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0023): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.376 | 1.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.009): mem-op 49,152B  → 单次 **0.0030 ms** × 62 层 = **0.188 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.009): mem-op 49,152B  → 单次 **0.0030 ms** × 62 层 = **0.188 ms** |
| * GEMM | 0.378 | 1.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×256×3072 (float16)  → 单次 **0.0061 ms** × 62 层 = **0.378 ms** |
| * MoE Communication | 5.408 | 27.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=2·topk=8, H=3072, D+C=49,152+98,304B, intra on bw=48,000,000,000B/s  → 单次 **0.0872 ms** × 62 层 = **5.408 ms** |
| * MoE Compute | 5.490 | 27.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=16·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0885 ms** × 62 层 = **5.490 ms** |
| **总计** | **19.858** | **100%** | |

> 通信合计:5.41 ms(27.2%)  — 计算合计:14.45 ms(72.8%)  — 通信/计算 = 0.37×

## ISL=32000, `ppu_m890l` (EMPIRICAL), BS=22, TPOT=41.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.157 | 82.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=22 s=32176 n=48/n_kv=8 h=128  → 单次 **0.5317 ms** × 62 层 = **32.967 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 22×8192×3072 (nvfp4)  → 单次 **0.0103 ms** × 62 层 = **0.636 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 22×3072×6144 (nvfp4)  → 单次 **0.0089 ms** × 62 层 = **0.555 ms** |
| Logits + Other | 0.458 | 1.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 22×200064×3072 (float16)  → 单次 **0.4552 ms** × 1 层 = **0.455 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.013): mem-op 135,168B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.397 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.05): mem-op 540,672B  → 单次 **0.0032 ms** × 62 层 = **0.198 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.05): mem-op 540,672B  → 单次 **0.0032 ms** × 62 层 = **0.198 ms** |
| * GEMM | 0.349 | 0.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 22×256×3072 (float16)  → 单次 **0.0056 ms** × 62 层 = **0.349 ms** |
| * MoE Communication | 5.256 | 12.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=22·topk=8, H=3072, D+C=540,672+1,081,344B, intra on bw=800,000,000,000B/s  → 单次 **0.0848 ms** × 62 层 = **5.256 ms** |
| * MoE Compute | 1.060 | 2.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1408·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0171 ms** × 62 层 = **1.060 ms** |
| **总计** | **41.677** | **100%** | |

> 通信合计:5.26 ms(12.6%)  — 计算合计:36.42 ms(87.4%)  — 通信/计算 = 0.14×

## ISL=32000, `rtx4090` (EMPIRICAL), BS=1, TPOT=25.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9.063 | 35.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=32193 n=48/n_kv=8 h=128  → 单次 **0.0815 ms** × 62 层 = **5.056 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×8192×3072 (fp8)  → 单次 **0.0362 ms** × 62 层 = **2.246 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×3072×6144 (fp8)  → 单次 **0.0284 ms** × 62 层 = **1.762 ms** |
| Logits + Other | 1.528 | 6.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×200064×3072 (float16)  → 单次 **1.5248 ms** × 1 层 = **1.525 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.002): mem-op 6,144B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.376 | 1.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.008): mem-op 24,576B  → 单次 **0.0030 ms** × 62 层 = **0.188 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.008): mem-op 24,576B  → 单次 **0.0030 ms** × 62 层 = **0.188 ms** |
| * GEMM | 0.431 | 1.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×3072 (float16)  → 单次 **0.0070 ms** × 62 层 = **0.431 ms** |
| * MoE Communication | 5.344 | 21.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=3072, D+C=24,576+49,152B, intra on bw=28,000,000,000B/s  → 单次 **0.0862 ms** × 62 层 = **5.344 ms** |
| * MoE Compute | 8.714 | 34.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1405 ms** × 62 层 = **8.714 ms** |
| **总计** | **25.456** | **100%** | |

> 通信合计:5.34 ms(21.0%)  — 计算合计:20.11 ms(79.0%)  — 通信/计算 = 0.27×

## ISL=64000, `gb200` (EMPIRICAL), BS=23, TPOT=36.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.112 | 81.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=23 s=64176 n=48/n_kv=8 h=128  → 单次 **0.4718 ms** × 62 层 = **29.250 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×8192×3072 (nvfp4)  → 单次 **0.0072 ms** × 62 层 = **0.449 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×3072×6144 (nvfp4)  → 单次 **0.0067 ms** × 62 层 = **0.414 ms** |
| Logits + Other | 0.197 | 0.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×200064×3072 (float16)  → 单次 **0.1935 ms** × 1 层 = **0.194 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0058): mem-op 141,312B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.383 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.023): mem-op 565,248B  → 单次 **0.0031 ms** × 62 层 = **0.191 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.023): mem-op 565,248B  → 单次 **0.0031 ms** × 62 层 = **0.191 ms** |
| * GEMM | 0.327 | 0.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×256×3072 (float16)  → 单次 **0.0053 ms** × 62 层 = **0.327 ms** |
| * MoE Communication | 5.235 | 14.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=23·topk=8, H=3072, D+C=565,248+1,130,496B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0844 ms** × 62 层 = **5.235 ms** |
| * MoE Compute | 0.629 | 1.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1472·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0102 ms** × 62 层 = **0.629 ms** |
| **总计** | **36.883** | **100%** | |

> 通信合计:5.23 ms(14.2%)  — 计算合计:31.65 ms(85.8%)  — 通信/计算 = 0.17×

## ISL=64000, `rtx4090_48gb` (EMPIRICAL), BS=1, TPOT=30.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.101 | 46.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=64176 n=48/n_kv=8 h=128  → 单次 **0.1628 ms** × 62 层 = **10.093 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×8192×3072 (fp8)  → 单次 **0.0362 ms** × 62 层 = **2.246 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×3072×6144 (fp8)  → 单次 **0.0284 ms** × 62 层 = **1.762 ms** |
| Logits + Other | 1.528 | 5.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×200064×3072 (float16)  → 单次 **1.5248 ms** × 1 层 = **1.525 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.002): mem-op 6,144B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.376 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.008): mem-op 24,576B  → 单次 **0.0030 ms** × 62 层 = **0.188 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.008): mem-op 24,576B  → 单次 **0.0030 ms** × 62 层 = **0.188 ms** |
| * GEMM | 0.431 | 1.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×3072 (float16)  → 单次 **0.0070 ms** × 62 层 = **0.431 ms** |
| * MoE Communication | 5.344 | 17.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=3072, D+C=24,576+49,152B, intra on bw=28,000,000,000B/s  → 单次 **0.0862 ms** × 62 层 = **5.344 ms** |
| * MoE Compute | 8.714 | 28.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1405 ms** × 62 层 = **8.714 ms** |
| **总计** | **30.493** | **100%** | |

> 通信合计:5.34 ms(17.5%)  — 计算合计:25.15 ms(82.5%)  — 通信/计算 = 0.21×

## ISL=64000, `rtx_pro_6000` (EMPIRICAL), BS=4, TPOT=47.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.307 | 57.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=4 s=64176 n=48/n_kv=8 h=128  → 单次 **0.4110 ms** × 62 层 = **25.482 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×8192×3072 (nvfp4)  → 单次 **0.0161 ms** × 62 层 = **0.998 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×3072×6144 (nvfp4)  → 单次 **0.0133 ms** × 62 层 = **0.826 ms** |
| Logits + Other | 0.966 | 2.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×200064×3072 (float16)  → 单次 **0.9634 ms** × 1 层 = **0.963 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0051): mem-op 24,576B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.382 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.02): mem-op 98,304B  → 单次 **0.0031 ms** × 62 层 = **0.191 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.02): mem-op 98,304B  → 单次 **0.0031 ms** × 62 层 = **0.191 ms** |
| * GEMM | 0.388 | 0.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×256×3072 (float16)  → 单次 **0.0063 ms** × 62 层 = **0.388 ms** |
| * MoE Communication | 5.856 | 12.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=4·topk=8, H=3072, D+C=98,304+196,608B, intra on bw=48,000,000,000B/s  → 单次 **0.0945 ms** × 62 层 = **5.856 ms** |
| * MoE Compute | 12.375 | 26.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=32·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1996 ms** × 62 层 = **12.375 ms** |
| **总计** | **47.273** | **100%** | |

> 通信合计:5.86 ms(12.4%)  — 计算合计:41.42 ms(87.6%)  — 通信/计算 = 0.14×

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=20, TPOT=35.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.297 | 74.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=20 s=64176 n=48/n_kv=8 h=128  → 单次 **0.4102 ms** × 62 层 = **25.435 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20×8192×3072 (nvfp4)  → 单次 **0.0072 ms** × 62 层 = **0.448 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20×3072×6144 (nvfp4)  → 单次 **0.0067 ms** × 62 层 = **0.414 ms** |
| Logits + Other | 0.196 | 0.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20×200064×3072 (float16)  → 单次 **0.1933 ms** × 1 层 = **0.193 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0051): mem-op 122,880B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.382 | 1.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.02): mem-op 491,520B  → 单次 **0.0031 ms** × 62 层 = **0.191 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.02): mem-op 491,520B  → 单次 **0.0031 ms** × 62 层 = **0.191 ms** |
| * GEMM | 0.327 | 0.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20×256×3072 (float16)  → 单次 **0.0053 ms** × 62 层 = **0.327 ms** |
| * MoE Communication | 5.199 | 14.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=20·topk=8, H=3072, D+C=491,520+983,040B, intra on bw=900,000,000,000B/s  → 单次 **0.0839 ms** × 62 层 = **5.199 ms** |
| * MoE Compute | 2.788 | 7.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=160·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0450 ms** × 62 层 = **2.788 ms** |
| **总计** | **35.188** | **100%** | |

> 通信合计:5.20 ms(14.8%)  — 计算合计:29.99 ms(85.2%)  — 通信/计算 = 0.17×

## ISL=64000, `h200_sxm` (EMPIRICAL), BS=14, TPOT=44.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.009 | 69.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=14 s=64176 n=48/n_kv=8 h=128  → 单次 **0.4786 ms** × 62 层 = **29.674 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×8192×3072 (fp8)  → 单次 **0.0116 ms** × 62 层 = **0.719 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×3072×6144 (fp8)  → 单次 **0.0099 ms** × 62 层 = **0.617 ms** |
| Logits + Other | 0.325 | 0.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×200064×3072 (float16)  → 单次 **0.3216 ms** × 1 层 = **0.322 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0059): mem-op 86,016B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.383 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.023): mem-op 344,064B  → 单次 **0.0031 ms** × 62 层 = **0.192 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.023): mem-op 344,064B  → 单次 **0.0031 ms** × 62 层 = **0.192 ms** |
| * GEMM | 0.337 | 0.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×256×3072 (float16)  → 单次 **0.0054 ms** × 62 层 = **0.337 ms** |
| * MoE Communication | 5.295 | 11.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=14·topk=8, H=3072, D+C=344,064+688,128B, intra on bw=450,000,000,000B/s  → 单次 **0.0854 ms** × 62 层 = **5.295 ms** |
| * MoE Compute | 7.333 | 16.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=112·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1183 ms** × 62 层 = **7.333 ms** |
| **总计** | **44.682** | **100%** | |

> 通信合计:5.29 ms(11.8%)  — 计算合计:39.39 ms(88.2%)  — 通信/计算 = 0.13×

## ISL=64000, `gb300` (EMPIRICAL), BS=33, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 42.831 | 86.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=33 s=64176 n=48/n_kv=8 h=128  → 单次 **0.6769 ms** × 62 层 = **41.967 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×8192×3072 (nvfp4)  → 单次 **0.0072 ms** × 62 层 = **0.449 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×3072×6144 (nvfp4)  → 单次 **0.0067 ms** × 62 层 = **0.415 ms** |
| Logits + Other | 0.197 | 0.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×200064×3072 (float16)  → 单次 **0.1942 ms** × 1 层 = **0.194 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0084): mem-op 202,752B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.388 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.032): mem-op 811,008B  → 单次 **0.0031 ms** × 62 层 = **0.194 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.032): mem-op 811,008B  → 单次 **0.0031 ms** × 62 层 = **0.194 ms** |
| * GEMM | 0.327 | 0.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×256×3072 (float16)  → 单次 **0.0053 ms** × 62 层 = **0.327 ms** |
| * MoE Communication | 5.354 | 10.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=33·topk=8, H=3072, D+C=811,008+1,622,016B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.0864 ms** × 62 层 = **5.354 ms** |
| * MoE Compute | 0.634 | 1.3% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2112·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0102 ms** × 62 层 = **0.634 ms** |
| **总计** | **49.732** | **100%** | |

> 通信合计:5.35 ms(10.8%)  — 计算合计:44.38 ms(89.2%)  — 通信/计算 = 0.12×

## ISL=64000, `mi308x` (EMPIRICAL), BS=18, TPOT=49.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.822 | 73.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=18 s=64176 n=48/n_kv=8 h=128  → 单次 **0.5573 ms** × 62 层 = **34.553 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×8192×3072 (fp8)  → 单次 **0.0110 ms** × 62 层 = **0.681 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×3072×6144 (fp8)  → 单次 **0.0095 ms** × 62 层 = **0.588 ms** |
| Logits + Other | 0.295 | 0.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×200064×3072 (float16)  → 单次 **0.2916 ms** × 1 层 = **0.292 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0069): mem-op 110,592B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.385 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.027): mem-op 442,368B  → 单次 **0.0031 ms** × 62 层 = **0.192 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.027): mem-op 442,368B  → 单次 **0.0031 ms** × 62 层 = **0.192 ms** |
| * GEMM | 0.335 | 0.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×256×3072 (float16)  → 单次 **0.0054 ms** × 62 层 = **0.335 ms** |
| * MoE Communication | 5.485 | 11.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=18·topk=8, H=3072, D+C=442,368+884,736B, intra on bw=4.480e+11B/s  → 单次 **0.0885 ms** × 62 层 = **5.485 ms** |
| * MoE Compute | 6.646 | 13.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=144·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1072 ms** × 62 层 = **6.646 ms** |
| **总计** | **48.968** | **100%** | |

> 通信合计:5.48 ms(11.2%)  — 计算合计:43.48 ms(88.8%)  — 通信/计算 = 0.13×

## ISL=64000, `rtx_pro_5000` (EMPIRICAL), BS=3, TPOT=43.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.760 | 57.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=3 s=64176 n=48/n_kv=8 h=128  → 单次 **0.3663 ms** × 62 层 = **22.710 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×8192×3072 (nvfp4)  → 单次 **0.0182 ms** × 62 层 = **1.127 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×3072×6144 (nvfp4)  → 单次 **0.0149 ms** × 62 层 = **0.923 ms** |
| Logits + Other | 1.147 | 2.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×200064×3072 (float16)  → 单次 **1.1444 ms** × 1 层 = **1.144 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0045): mem-op 18,432B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.381 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.018): mem-op 73,728B  → 单次 **0.0031 ms** × 62 层 = **0.190 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.018): mem-op 73,728B  → 单次 **0.0031 ms** × 62 层 = **0.190 ms** |
| * GEMM | 0.402 | 0.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×256×3072 (float16)  → 单次 **0.0065 ms** × 62 层 = **0.402 ms** |
| * MoE Communication | 5.632 | 13.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=3·topk=8, H=3072, D+C=73,728+147,456B, intra on bw=48,000,000,000B/s  → 单次 **0.0908 ms** × 62 层 = **5.632 ms** |
| * MoE Compute | 11.028 | 25.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=24·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1779 ms** × 62 层 = **11.028 ms** |
| **总计** | **43.350** | **100%** | |

> 通信合计:5.63 ms(13.0%)  — 计算合计:37.72 ms(87.0%)  — 通信/计算 = 0.15×

## ISL=64000, `ppu_m530` (EMPIRICAL), BS=7, TPOT=39.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.096 | 79.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=7 s=64176 n=48/n_kv=8 h=128  → 单次 **0.4786 ms** × 62 层 = **29.674 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×8192×3072 (nvfp4)  → 单次 **0.0124 ms** × 62 层 = **0.769 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×3072×6144 (nvfp4)  → 单次 **0.0105 ms** × 62 层 = **0.654 ms** |
| Logits + Other | 0.645 | 1.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×200064×3072 (float16)  → 单次 **0.6417 ms** × 1 层 = **0.642 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0059): mem-op 43,008B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.383 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.023): mem-op 172,032B  → 单次 **0.0031 ms** × 62 层 = **0.192 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.023): mem-op 172,032B  → 单次 **0.0031 ms** × 62 层 = **0.192 ms** |
| * GEMM | 0.362 | 0.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×256×3072 (float16)  → 单次 **0.0058 ms** × 62 层 = **0.362 ms** |
| * MoE Communication | 5.148 | 13.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=7·topk=8, H=3072, D+C=172,032+344,064B, intra on bw=400,000,000,000B/s  → 单次 **0.0830 ms** × 62 层 = **5.148 ms** |
| * MoE Compute | 1.349 | 3.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=448·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0218 ms** × 62 层 = **1.349 ms** |
| **总计** | **38.984** | **100%** | |

> 通信合计:5.15 ms(13.2%)  — 计算合计:33.84 ms(86.8%)  — 通信/计算 = 0.15×

## ISL=64000, `h100_sxm` (EMPIRICAL), BS=6, TPOT=36.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.864 | 54.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=6 s=64176 n=48/n_kv=8 h=128  → 单次 **0.2939 ms** × 62 层 = **18.222 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×8192×3072 (fp8)  → 单次 **0.0144 ms** × 62 层 = **0.894 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×3072×6144 (fp8)  → 单次 **0.0121 ms** × 62 层 = **0.748 ms** |
| Logits + Other | 0.463 | 1.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×200064×3072 (float16)  → 单次 **0.4596 ms** × 1 层 = **0.460 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0037): mem-op 36,864B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.379 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.014): mem-op 147,456B  → 单次 **0.0031 ms** × 62 层 = **0.189 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.014): mem-op 147,456B  → 单次 **0.0031 ms** × 62 层 = **0.189 ms** |
| * GEMM | 0.347 | 0.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×256×3072 (float16)  → 单次 **0.0056 ms** × 62 层 = **0.347 ms** |
| * MoE Communication | 5.103 | 13.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=6·topk=8, H=3072, D+C=147,456+294,912B, intra on bw=450,000,000,000B/s  → 单次 **0.0823 ms** × 62 层 = **5.103 ms** |
| * MoE Compute | 10.491 | 28.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=48·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1692 ms** × 62 层 = **10.491 ms** |
| **总计** | **36.647** | **100%** | |

> 通信合计:5.10 ms(13.9%)  — 计算合计:31.54 ms(86.1%)  — 通信/计算 = 0.16×

## ISL=64000, `ascend_950pr` (EMPIRICAL), BS=4, TPOT=46.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.257 | 58.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=4 s=64176 n=48/n_kv=8 h=128  → 单次 **0.4102 ms** × 62 层 = **25.435 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×8192×3072 (nvfp4)  → 单次 **0.0161 ms** × 62 层 = **0.997 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×3072×6144 (nvfp4)  → 单次 **0.0133 ms** × 62 层 = **0.825 ms** |
| Logits + Other | 0.965 | 2.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×200064×3072 (float16)  → 单次 **0.9616 ms** × 1 层 = **0.962 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0051): mem-op 24,576B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.382 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.02): mem-op 98,304B  → 单次 **0.0031 ms** × 62 层 = **0.191 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.02): mem-op 98,304B  → 单次 **0.0031 ms** × 62 层 = **0.191 ms** |
| * GEMM | 0.387 | 0.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 4×256×3072 (float16)  → 单次 **0.0062 ms** × 62 层 = **0.387 ms** |
| * MoE Communication | 5.308 | 11.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=4·topk=8, H=3072, D+C=98,304+196,608B, intra on bw=1.500e+11B/s  → 单次 **0.0856 ms** × 62 层 = **5.308 ms** |
| * MoE Compute | 12.351 | 26.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=16·topk=8, H=3072, I=1536, E=256/EP=4  → 单次 **0.1992 ms** × 62 层 = **12.351 ms** |
| **总计** | **46.650** | **100%** | |

> 通信合计:5.31 ms(11.4%)  — 计算合计:41.34 ms(88.6%)  — 通信/计算 = 0.13×

## ISL=64000, `h20_96gb` (EMPIRICAL), BS=8, TPOT=36.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.307 | 59.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=8 s=64176 n=48/n_kv=8 h=128  → 单次 **0.3202 ms** × 62 层 = **19.851 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×8192×3072 (fp8)  → 单次 **0.0127 ms** × 62 层 = **0.787 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×3072×6144 (fp8)  → 单次 **0.0108 ms** × 62 层 = **0.668 ms** |
| Logits + Other | 0.379 | 1.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×200064×3072 (float16)  → 单次 **0.3757 ms** × 1 层 = **0.376 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.004): mem-op 49,152B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.379 | 1.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.016): mem-op 196,608B  → 单次 **0.0031 ms** × 62 层 = **0.190 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.016): mem-op 196,608B  → 单次 **0.0031 ms** × 62 层 = **0.190 ms** |
| * GEMM | 0.341 | 0.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 8×256×3072 (float16)  → 单次 **0.0055 ms** × 62 层 = **0.341 ms** |
| * MoE Communication | 5.151 | 14.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=8·topk=8, H=3072, D+C=196,608+393,216B, intra on bw=450,000,000,000B/s  → 单次 **0.0831 ms** × 62 层 = **5.151 ms** |
| * MoE Compute | 8.576 | 23.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=64·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1383 ms** × 62 层 = **8.576 ms** |
| **总计** | **36.133** | **100%** | |

> 通信合计:5.15 ms(14.3%)  — 计算合计:30.98 ms(85.7%)  — 通信/计算 = 0.17×

## ISL=64000, `l20` (EMPIRICAL), BS=1, TPOT=34.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.348 | 47.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=64176 n=48/n_kv=8 h=128  → 单次 **0.1899 ms** × 62 层 = **11.775 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×8192×3072 (fp8)  → 单次 **0.0414 ms** × 62 层 = **2.568 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×3072×6144 (fp8)  → 单次 **0.0323 ms** × 62 层 = **2.004 ms** |
| Logits + Other | 1.782 | 5.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×200064×3072 (float16)  → 单次 **1.7789 ms** × 1 层 = **1.779 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0024): mem-op 6,144B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.376 | 1.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0094): mem-op 24,576B  → 单次 **0.0030 ms** × 62 层 = **0.188 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0094): mem-op 24,576B  → 单次 **0.0030 ms** × 62 层 = **0.188 ms** |
| * GEMM | 0.452 | 1.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×3072 (float16)  → 单次 **0.0073 ms** × 62 层 = **0.452 ms** |
| * MoE Communication | 5.390 | 15.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=3072, D+C=24,576+49,152B, intra on bw=25,000,000,000B/s  → 单次 **0.0869 ms** × 62 层 = **5.390 ms** |
| * MoE Compute | 10.166 | 29.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1640 ms** × 62 层 = **10.166 ms** |
| **总计** | **34.514** | **100%** | |

> 通信合计:5.39 ms(15.6%)  — 计算合计:29.12 ms(84.4%)  — 通信/计算 = 0.19×

## ISL=64000, `h20` (EMPIRICAL), BS=13, TPOT=48.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 33.716 | 69.3% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=13 s=64176 n=48/n_kv=8 h=128  → 单次 **0.5203 ms** × 62 层 = **32.259 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×8192×3072 (fp8)  → 单次 **0.0127 ms** × 62 层 = **0.788 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×3072×6144 (fp8)  → 单次 **0.0108 ms** × 62 层 = **0.669 ms** |
| Logits + Other | 0.379 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×200064×3072 (float16)  → 单次 **0.3764 ms** × 1 层 = **0.376 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0064): mem-op 79,872B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.384 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.025): mem-op 319,488B  → 单次 **0.0031 ms** × 62 层 = **0.192 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.025): mem-op 319,488B  → 单次 **0.0031 ms** × 62 层 = **0.192 ms** |
| * GEMM | 0.341 | 0.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×256×3072 (float16)  → 单次 **0.0055 ms** × 62 层 = **0.341 ms** |
| * MoE Communication | 5.271 | 10.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=13·topk=8, H=3072, D+C=319,488+638,976B, intra on bw=450,000,000,000B/s  → 单次 **0.0850 ms** × 62 层 = **5.271 ms** |
| * MoE Compute | 8.584 | 17.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=104·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1384 ms** × 62 层 = **8.584 ms** |
| **总计** | **48.675** | **100%** | |

> 通信合计:5.27 ms(10.8%)  — 计算合计:43.40 ms(89.2%)  — 通信/计算 = 0.12×

## ISL=64000, `h800_sxm` (EMPIRICAL), BS=6, TPOT=36.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.864 | 53.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=6 s=64176 n=48/n_kv=8 h=128  → 单次 **0.2939 ms** × 62 层 = **18.222 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×8192×3072 (fp8)  → 单次 **0.0144 ms** × 62 层 = **0.894 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×3072×6144 (fp8)  → 单次 **0.0121 ms** × 62 层 = **0.748 ms** |
| Logits + Other | 0.463 | 1.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×200064×3072 (float16)  → 单次 **0.4596 ms** × 1 层 = **0.460 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0037): mem-op 36,864B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.379 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.014): mem-op 147,456B  → 单次 **0.0031 ms** × 62 层 = **0.189 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.014): mem-op 147,456B  → 单次 **0.0031 ms** × 62 层 = **0.189 ms** |
| * GEMM | 0.347 | 0.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×256×3072 (float16)  → 单次 **0.0056 ms** × 62 层 = **0.347 ms** |
| * MoE Communication | 5.283 | 14.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=6·topk=8, H=3072, D+C=147,456+294,912B, intra on bw=200,000,000,000B/s  → 单次 **0.0852 ms** × 62 层 = **5.283 ms** |
| * MoE Compute | 10.491 | 28.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=48·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1692 ms** × 62 层 = **10.491 ms** |
| **总计** | **36.826** | **100%** | |

> 通信合计:5.28 ms(14.3%)  — 计算合计:31.54 ms(85.7%)  — 通信/计算 = 0.17×

## ISL=64000, `mi355x` (EMPIRICAL), BS=31, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 40.287 | 81.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=31 s=64176 n=48/n_kv=8 h=128  → 单次 **0.6359 ms** × 62 层 = **39.424 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 31×8192×3072 (nvfp4)  → 单次 **0.0072 ms** × 62 层 = **0.449 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 31×3072×6144 (nvfp4)  → 单次 **0.0067 ms** × 62 层 = **0.414 ms** |
| Logits + Other | 0.197 | 0.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 31×200064×3072 (float16)  → 单次 **0.1940 ms** × 1 层 = **0.194 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0079): mem-op 190,464B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.387 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.031): mem-op 761,856B  → 单次 **0.0031 ms** × 62 层 = **0.193 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.031): mem-op 761,856B  → 单次 **0.0031 ms** × 62 层 = **0.193 ms** |
| * GEMM | 0.327 | 0.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 31×256×3072 (float16)  → 单次 **0.0053 ms** × 62 层 = **0.327 ms** |
| * MoE Communication | 5.713 | 11.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=31·topk=8, H=3072, D+C=761,856+1,523,712B, intra on bw=5.375e+11B/s  → 单次 **0.0921 ms** × 62 层 = **5.713 ms** |
| * MoE Compute | 2.793 | 5.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=248·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0450 ms** × 62 层 = **2.793 ms** |
| **总计** | **49.704** | **100%** | |

> 通信合计:5.71 ms(11.5%)  — 计算合计:43.99 ms(88.5%)  — 通信/计算 = 0.13×

## ISL=64000, `ppu_m890p` (EMPIRICAL), BS=13, TPOT=47.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 40.088 | 84.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=13 s=64176 n=48/n_kv=8 h=128  → 单次 **0.6274 ms** × 62 层 = **38.900 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×8192×3072 (nvfp4)  → 单次 **0.0102 ms** × 62 层 = **0.635 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×3072×6144 (nvfp4)  → 单次 **0.0089 ms** × 62 层 = **0.554 ms** |
| Logits + Other | 0.457 | 1.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×200064×3072 (float16)  → 单次 **0.4539 ms** × 1 层 = **0.454 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0078): mem-op 79,872B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.387 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.03): mem-op 319,488B  → 单次 **0.0031 ms** × 62 层 = **0.193 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.03): mem-op 319,488B  → 单次 **0.0031 ms** × 62 层 = **0.193 ms** |
| * GEMM | 0.348 | 0.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 13×256×3072 (float16)  → 单次 **0.0056 ms** × 62 层 = **0.348 ms** |
| * MoE Communication | 5.135 | 10.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=13·topk=8, H=3072, D+C=319,488+638,976B, intra on bw=800,000,000,000B/s  → 单次 **0.0828 ms** × 62 层 = **5.135 ms** |
| * MoE Compute | 1.050 | 2.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=832·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0169 ms** × 62 层 = **1.050 ms** |
| **总计** | **47.465** | **100%** | |

> 通信合计:5.13 ms(10.8%)  — 计算合计:42.33 ms(89.2%)  — 通信/计算 = 0.12×

## ISL=64000, `rtx5090` (EMPIRICAL), BS=1, TPOT=17.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.339 | 42.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=64176 n=48/n_kv=8 h=128  → 单次 **0.0912 ms** × 62 层 = **5.652 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×8192×3072 (nvfp4)  → 单次 **0.0148 ms** × 62 层 = **0.920 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×3072×6144 (nvfp4)  → 单次 **0.0124 ms** × 62 层 = **0.767 ms** |
| Logits + Other | 0.857 | 5.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×200064×3072 (float16)  → 单次 **0.8539 ms** × 1 层 = **0.854 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0011): mem-op 6,144B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.374 | 2.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0045): mem-op 24,576B  → 单次 **0.0030 ms** × 62 层 = **0.187 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0045): mem-op 24,576B  → 单次 **0.0030 ms** × 62 层 = **0.187 ms** |
| * GEMM | 0.378 | 2.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×3072 (float16)  → 单次 **0.0061 ms** × 62 层 = **0.378 ms** |
| * MoE Communication | 5.184 | 30.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=3072, D+C=24,576+49,152B, intra on bw=48,000,000,000B/s  → 单次 **0.0836 ms** × 62 层 = **5.184 ms** |
| * MoE Compute | 3.055 | 17.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0493 ms** × 62 层 = **3.055 ms** |
| **总计** | **17.187** | **100%** | |

> 通信合计:5.18 ms(30.2%)  — 计算合计:12.00 ms(69.8%)  — 通信/计算 = 0.43×

## ISL=64000, `ppu_m890l` (EMPIRICAL), BS=11, TPOT=41.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.103 | 82.3% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=11 s=64176 n=48/n_kv=8 h=128  → 单次 **0.5309 ms** × 62 层 = **32.915 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 11×8192×3072 (nvfp4)  → 单次 **0.0102 ms** × 62 层 = **0.634 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 11×3072×6144 (nvfp4)  → 单次 **0.0089 ms** × 62 层 = **0.553 ms** |
| Logits + Other | 0.457 | 1.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 11×200064×3072 (float16)  → 单次 **0.4536 ms** × 1 层 = **0.454 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0066): mem-op 67,584B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.384 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.026): mem-op 270,336B  → 单次 **0.0031 ms** × 62 层 = **0.192 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.026): mem-op 270,336B  → 单次 **0.0031 ms** × 62 层 = **0.192 ms** |
| * GEMM | 0.348 | 0.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 11×256×3072 (float16)  → 单次 **0.0056 ms** × 62 层 = **0.348 ms** |
| * MoE Communication | 5.108 | 12.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=11·topk=8, H=3072, D+C=270,336+540,672B, intra on bw=800,000,000,000B/s  → 单次 **0.0824 ms** × 62 层 = **5.108 ms** |
| * MoE Compute | 1.048 | 2.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=704·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0169 ms** × 62 层 = **1.048 ms** |
| **总计** | **41.447** | **100%** | |

> 通信合计:5.11 ms(12.3%)  — 计算合计:36.34 ms(87.7%)  — 通信/计算 = 0.14×

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=31, TPOT=49.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 40.287 | 81.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=31 s=64176 n=48/n_kv=8 h=128  → 单次 **0.6359 ms** × 62 层 = **39.424 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 31×8192×3072 (nvfp4)  → 单次 **0.0072 ms** × 62 层 = **0.449 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 31×3072×6144 (nvfp4)  → 单次 **0.0067 ms** × 62 层 = **0.414 ms** |
| Logits + Other | 0.197 | 0.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 31×200064×3072 (float16)  → 单次 **0.1940 ms** × 1 层 = **0.194 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0079): mem-op 190,464B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.387 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.031): mem-op 761,856B  → 单次 **0.0031 ms** × 62 层 = **0.193 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.031): mem-op 761,856B  → 单次 **0.0031 ms** × 62 层 = **0.193 ms** |
| * GEMM | 0.327 | 0.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 31×256×3072 (float16)  → 单次 **0.0053 ms** × 62 层 = **0.327 ms** |
| * MoE Communication | 5.330 | 10.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=31·topk=8, H=3072, D+C=761,856+1,523,712B, intra on bw=900,000,000,000B/s  → 单次 **0.0860 ms** × 62 层 = **5.330 ms** |
| * MoE Compute | 2.793 | 5.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=248·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.0450 ms** × 62 层 = **2.793 ms** |
| **总计** | **49.322** | **100%** | |

> 通信合计:5.33 ms(10.8%)  — 计算合计:43.99 ms(89.2%)  — 通信/计算 = 0.12×

## ISL=64000, `rtx4090` (EMPIRICAL), BS=1, TPOT=30.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.102 | 46.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1 s=64193 n=48/n_kv=8 h=128  → 单次 **0.1628 ms** × 62 层 = **10.094 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×8192×3072 (fp8)  → 单次 **0.0362 ms** × 62 层 = **2.246 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×3072×6144 (fp8)  → 单次 **0.0284 ms** × 62 层 = **1.762 ms** |
| Logits + Other | 1.528 | 5.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×200064×3072 (float16)  → 单次 **1.5248 ms** × 1 层 = **1.525 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.002): mem-op 6,144B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.376 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.008): mem-op 24,576B  → 单次 **0.0030 ms** × 62 层 = **0.188 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.008): mem-op 24,576B  → 单次 **0.0030 ms** × 62 层 = **0.188 ms** |
| * GEMM | 0.431 | 1.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×3072 (float16)  → 单次 **0.0070 ms** × 62 层 = **0.431 ms** |
| * MoE Communication | 5.344 | 17.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=8, H=3072, D+C=24,576+49,152B, intra on bw=28,000,000,000B/s  → 单次 **0.0862 ms** × 62 层 = **5.344 ms** |
| * MoE Compute | 8.714 | 28.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=8·topk=8, H=3072, I=1536, E=256/EP=8  → 单次 **0.1405 ms** × 62 层 = **8.714 ms** |
| **总计** | **30.495** | **100%** | |

> 通信合计:5.34 ms(17.5%)  — 计算合计:25.15 ms(82.5%)  — 通信/计算 = 0.21×

## 通信 vs 计算汇总


**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.48 | 11.0% | 44.31 | 89.0% | 0.12× |
| 32000 | 2.92 | 5.8% | 47.06 | 94.2% | 0.06× |
| 64000 | 2.74 | 5.5% | 47.15 | 94.5% | 0.06× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.04 | 10.4% | 43.35 | 89.6% | 0.12× |
| 32000 | 2.81 | 7.3% | 35.75 | 92.7% | 0.08× |
| 64000 | 2.65 | 6.9% | 35.67 | 93.1% | 0.07× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 8.99 | 19.2% | 37.85 | 80.8% | 0.24× |
| 32000 | 3.32 | 8.1% | 37.55 | 91.9% | 0.09× |
| 64000 | 2.91 | 7.1% | 37.97 | 92.9% | 0.08× |

**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3.96 | 13.1% | 26.25 | 86.9% | 0.15× |
| 32000 | 2.67 | 10.1% | 23.79 | 89.9% | 0.11× |
| 64000 | 2.58 | 9.8% | 23.74 | 90.2% | 0.11× |

**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 11.44 | 23.1% | 38.14 | 76.9% | 0.30× |
| 32000 | 3.94 | 8.1% | 44.93 | 91.9% | 0.09× |
| 64000 | 3.15 | 6.9% | 42.29 | 93.1% | 0.07× |

**`ppu_m890l` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3.66 | 10.9% | 29.79 | 89.1% | 0.12× |
| 32000 | 2.63 | 8.6% | 27.85 | 91.4% | 0.09× |
| 64000 | 2.55 | 8.4% | 27.78 | 91.6% | 0.09× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 6.59 | 13.2% | 43.25 | 86.8% | 0.15× |
| 32000 | 3.08 | 7.5% | 37.72 | 92.5% | 0.08× |
| 64000 | 2.77 | 7.0% | 36.82 | 93.0% | 0.08× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4.95 | 17.0% | 24.18 | 83.0% | 0.20× |
| 32000 | 2.80 | 10.4% | 24.23 | 89.6% | 0.12× |
| 64000 | 2.64 | 9.8% | 24.19 | 90.2% | 0.11× |

**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.68 | 13.1% | 37.83 | 86.9% | 0.15× |
| 32000 | 2.89 | 7.2% | 37.55 | 92.8% | 0.08× |
| 64000 | 2.69 | 6.6% | 37.97 | 93.4% | 0.07× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 6.51 | 13.2% | 42.95 | 86.8% | 0.15× |
| 32000 | 3.06 | 7.6% | 37.08 | 92.4% | 0.08× |
| 64000 | 2.67 | 12.3% | 19.08 | 87.7% | 0.14× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2.67 | 18.8% | 11.52 | 81.2% | 0.23× |
| 32000 | 2.67 | 15.1% | 15.05 | 84.9% | 0.18× |
| 64000 | 2.67 | 12.3% | 19.08 | 87.7% | 0.14× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4.72 | 22.5% | 16.23 | 77.5% | 0.29× |
| 32000 | 2.70 | 20.5% | 10.52 | 79.5% | 0.26× |
| 64000 | 2.59 | 23.8% | 8.31 | 76.2% | 0.31× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.06 | 10.2% | 44.58 | 89.8% | 0.11× |
| 32000 | 3.13 | 6.7% | 43.26 | 93.3% | 0.07× |
| 64000 | 2.70 | 10.8% | 22.25 | 89.2% | 0.12× |

**`ppu_m890p` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4.30 | 8.6% | 45.61 | 91.4% | 0.09× |
| 32000 | 2.72 | 5.9% | 43.46 | 94.1% | 0.06× |
| 64000 | 2.59 | 5.8% | 42.16 | 94.2% | 0.06× |

**`ppu_m530` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3.97 | 12.8% | 27.09 | 87.2% | 0.15× |
| 32000 | 2.67 | 9.4% | 25.84 | 90.6% | 0.10× |
| 64000 | 2.57 | 9.1% | 25.78 | 90.9% | 0.10× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 9.87 | 19.9% | 39.82 | 80.1% | 0.25× |
| 32000 | 3.60 | 7.5% | 44.27 | 92.5% | 0.08× |
| 64000 | 3.04 | 6.4% | 44.19 | 93.6% | 0.07× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3.58 | 12.9% | 24.18 | 87.1% | 0.15× |
| 32000 | 2.62 | 9.8% | 24.23 | 90.2% | 0.11× |
| 64000 | 2.55 | 9.5% | 24.19 | 90.5% | 0.11× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4.60 | 16.0% | 24.09 | 84.0% | 0.19× |
| 32000 | 2.75 | 10.3% | 24.08 | 89.7% | 0.11× |
| 64000 | 2.62 | 9.8% | 24.03 | 90.2% | 0.11× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.04 | 14.2% | 30.37 | 85.8% | 0.17× |
| 32000 | 2.81 | 8.4% | 30.53 | 91.6% | 0.09× |
| 64000 | 2.65 | 8.0% | 30.47 | 92.0% | 0.09× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4.38 | 15.8% | 23.33 | 84.2% | 0.19× |
| 32000 | 2.72 | 10.5% | 23.26 | 89.5% | 0.12× |
| 64000 | 2.60 | 10.3% | 22.70 | 89.7% | 0.11× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.71 | 13.6% | 36.39 | 86.4% | 0.16× |
| 32000 | 2.90 | 7.4% | 36.33 | 92.6% | 0.08× |
| 64000 | 2.69 | 6.9% | 36.25 | 93.1% | 0.07× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 6.11 | 15.0% | 34.74 | 85.0% | 0.18× |
| 32000 | 5.73 | 14.5% | 33.88 | 85.5% | 0.17× |
| 64000 | 5.34 | 17.5% | 25.15 | 82.5% | 0.21× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 13.03 | 26.4% | 36.34 | 73.6% | 0.36× |
| 32000 | 6.30 | 13.2% | 41.45 | 86.8% | 0.15× |
| 64000 | 5.63 | 13.0% | 37.72 | 87.0% | 0.15× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 8.71 | 17.5% | 41.06 | 82.5% | 0.21× |
| 32000 | 5.58 | 11.4% | 43.50 | 88.6% | 0.13× |
| 64000 | 5.27 | 10.8% | 43.40 | 89.2% | 0.12× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 10.07 | 20.4% | 39.27 | 79.6% | 0.26× |
| 32000 | 5.63 | 12.5% | 39.47 | 87.5% | 0.14× |
| 64000 | 5.29 | 11.8% | 39.39 | 88.2% | 0.13× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 7.83 | 15.8% | 41.84 | 84.2% | 0.19× |
| 32000 | 5.48 | 11.7% | 41.20 | 88.3% | 0.13× |
| 64000 | 5.31 | 11.4% | 41.34 | 88.6% | 0.13× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 9.44 | 30.4% | 21.60 | 69.6% | 0.44× |
| 32000 | 5.41 | 27.2% | 14.45 | 72.8% | 0.37× |
| 64000 | 5.18 | 30.2% | 12.00 | 69.8% | 0.43× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 8.76 | 22.2% | 30.78 | 77.8% | 0.28× |
| 32000 | 5.45 | 15.1% | 30.69 | 84.9% | 0.18× |
| 64000 | 5.20 | 14.8% | 29.99 | 85.2% | 0.17× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 9.19 | 22.5% | 31.73 | 77.5% | 0.29× |
| 32000 | 5.51 | 14.8% | 31.72 | 85.2% | 0.17× |
| 64000 | 5.23 | 14.2% | 31.65 | 85.8% | 0.17× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 7.92 | 18.8% | 34.11 | 81.2% | 0.23× |
| 32000 | 5.34 | 14.7% | 31.04 | 85.3% | 0.17× |
| 64000 | 5.15 | 14.3% | 30.98 | 85.7% | 0.17× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 10.07 | 20.2% | 39.92 | 79.8% | 0.25× |
| 32000 | 5.70 | 11.4% | 44.09 | 88.6% | 0.13× |
| 64000 | 5.33 | 10.8% | 43.99 | 89.2% | 0.12× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 10.73 | 21.5% | 39.26 | 78.5% | 0.27× |
| 32000 | 6.01 | 12.1% | 43.58 | 87.9% | 0.14× |
| 64000 | 5.48 | 11.2% | 43.48 | 88.8% | 0.13× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 6.25 | 13.4% | 40.26 | 86.6% | 0.16× |
| 32000 | 5.82 | 12.9% | 39.31 | 87.1% | 0.15× |
| 64000 | 5.39 | 15.6% | 29.12 | 84.4% | 0.19× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.34 | 25.0% | 16.01 | 75.0% | 0.33× |
| 32000 | 5.34 | 21.0% | 20.11 | 79.0% | 0.27× |
| 64000 | 5.34 | 17.5% | 25.15 | 82.5% | 0.21× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 10.35 | 20.7% | 39.65 | 79.3% | 0.26× |
| 32000 | 5.74 | 11.6% | 43.84 | 88.4% | 0.13× |
| 64000 | 5.35 | 10.8% | 44.38 | 89.2% | 0.12× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 15.04 | 30.4% | 34.51 | 69.6% | 0.44× |
| 32000 | 6.75 | 14.0% | 41.48 | 86.0% | 0.16× |
| 64000 | 5.86 | 12.4% | 41.42 | 87.6% | 0.14× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 14.17 | 28.3% | 35.82 | 71.7% | 0.40× |
| 32000 | 6.44 | 12.9% | 43.45 | 87.1% | 0.15× |
| 64000 | 5.71 | 11.5% | 43.99 | 88.5% | 0.13× |

**`ppu_m530` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 7.94 | 18.3% | 35.48 | 81.7% | 0.22× |
| 32000 | 5.34 | 13.6% | 33.91 | 86.4% | 0.16× |
| 64000 | 5.15 | 13.2% | 33.84 | 86.8% | 0.15× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 7.16 | 18.5% | 31.53 | 81.5% | 0.23× |
| 32000 | 5.25 | 14.2% | 31.60 | 85.8% | 0.17× |
| 64000 | 5.10 | 13.9% | 31.54 | 86.1% | 0.16× |

**`ppu_m890l` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 7.31 | 15.8% | 38.85 | 84.2% | 0.19× |
| 32000 | 5.26 | 12.6% | 36.42 | 87.4% | 0.14× |
| 64000 | 5.11 | 12.3% | 36.34 | 87.7% | 0.14× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 9.91 | 23.9% | 31.53 | 76.1% | 0.31× |
| 32000 | 5.61 | 15.1% | 31.60 | 84.9% | 0.18× |
| 64000 | 5.28 | 14.3% | 31.54 | 85.7% | 0.17× |

**`ppu_m890p` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 7.55 | 15.1% | 42.38 | 84.9% | 0.18× |
| 32000 | 5.32 | 10.8% | 43.93 | 89.2% | 0.12× |
| 64000 | 5.13 | 10.8% | 42.33 | 89.2% | 0.12× |

# 系统对比总览

## 硬件规格对比

| 指标 | ascend_950pr | h20 | mi355x | h20_96gb | rtx_pro_6000 | ppu_m890l | mi308x | h800_sxm | b300_sxm | rtx4090_48gb | rtx4090 | rtx5090 | l20 | ppu_m890p | ppu_m530 | rtx_pro_5000 | h100_sxm | gb200 | h200_sxm | b200_sxm | gb300 | 对比(vs ascend_950pr) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 128 GiB | 141 GiB | 288 GiB | 96 GiB | 96 GiB | 96 GiB | 192 GiB | 80 GiB | 288 GiB | 48 GiB | 24 GiB | 32 GiB | 48 GiB | 144 GiB | 64 GiB | 72 GiB | 80 GiB | 185 GiB | 141 GiB | 180 GiB | 278 GiB | h20=1.10×, mi355x=2.25×, h20_96gb=0.75×, rtx_pro_6000=0.75×, ppu_m890l=0.75×, mi308x=1.50×, h800_sxm=0.62×, b300_sxm=2.25×, rtx4090_48gb=0.38×, rtx4090=0.19×, rtx5090=0.25×, l20=0.38×, ppu_m890p=1.12×, ppu_m530=0.50×, rtx_pro_5000=0.56×, h100_sxm=0.62×, gb200=1.45×, h200_sxm=1.10×, b200_sxm=1.41×, gb300=2.17× |
| HBM 带宽 | 1.6 TB/s | 4.1 TB/s | 8.0 TB/s | 4.1 TB/s | 1.6 TB/s | 3.4 TB/s | 5.3 TB/s | 3.4 TB/s | 8.0 TB/s | 1.0 TB/s | 1.0 TB/s | 1.8 TB/s | 0.9 TB/s | 3.4 TB/s | 2.4 TB/s | 1.3 TB/s | 3.4 TB/s | 8.0 TB/s | 4.8 TB/s | 8.0 TB/s | 8.0 TB/s | h20=2.56×, mi355x=5.00×, h20_96gb=2.56×, rtx_pro_6000=1.00×, ppu_m890l=2.12×, mi308x=3.31×, h800_sxm=2.09×, b300_sxm=5.00×, rtx4090_48gb=0.63×, rtx4090=0.63×, rtx5090=1.12×, l20=0.54×, ppu_m890p=2.12×, ppu_m530=1.50×, rtx_pro_5000=0.84×, h100_sxm=2.09×, gb200=5.00×, h200_sxm=3.00×, b200_sxm=5.00×, gb300=5.00× |
| BF16/FP16 TFLOPS | 425 TFLOPS | 148 TFLOPS | 2517 TFLOPS | 148 TFLOPS | 468 TFLOPS | 383 TFLOPS | 203 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 330 TFLOPS | 330 TFLOPS | 419 TFLOPS | 239 TFLOPS | 415 TFLOPS | 246 TFLOPS | 274 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | h20=0.35×, mi355x=5.92×, h20_96gb=0.35×, rtx_pro_6000=1.10×, ppu_m890l=0.90×, mi308x=0.48×, h800_sxm=2.33×, b300_sxm=5.29×, rtx4090_48gb=0.78×, rtx4090=0.78×, rtx5090=0.99×, l20=0.56×, ppu_m890p=0.98×, ppu_m530=0.58×, rtx_pro_5000=0.64×, h100_sxm=2.33×, gb200=5.88×, h200_sxm=2.33×, b200_sxm=5.29×, gb300=5.88× |
| FP8 TFLOPS | 800 TFLOPS | 296 TFLOPS | 5033 TFLOPS | 296 TFLOPS | 1000 TFLOPS | 766 TFLOPS | 406 TFLOPS | 1979 TFLOPS | 4500 TFLOPS | 661 TFLOPS | 661 TFLOPS | 838 TFLOPS | 478 TFLOPS | 830 TFLOPS | 491 TFLOPS | 549 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | h20=0.37×, mi355x=6.29×, h20_96gb=0.37×, rtx_pro_6000=1.25×, ppu_m890l=0.96×, mi308x=0.51×, h800_sxm=2.47×, b300_sxm=5.62×, rtx4090_48gb=0.83×, rtx4090=0.83×, rtx5090=1.05×, l20=0.60×, ppu_m890p=1.04×, ppu_m530=0.61×, rtx_pro_5000=0.69×, h100_sxm=2.47×, gb200=6.25×, h200_sxm=2.47×, b200_sxm=5.62×, gb300=6.25× |
| FP4 TFLOPS | 1600 TFLOPS | — | 10066 TFLOPS | — | 2000 TFLOPS | 1532 TFLOPS | — | — | 13125 TFLOPS | — | — | 1678 TFLOPS | — | 1660 TFLOPS | 982 TFLOPS | 1098 TFLOPS | — | 10000 TFLOPS | — | 9000 TFLOPS | 15000 TFLOPS | h20=—, mi355x=6.29×, h20_96gb=—, rtx_pro_6000=1.25×, ppu_m890l=0.96×, mi308x=—, h800_sxm=—, b300_sxm=8.20×, rtx4090_48gb=—, rtx4090=—, rtx5090=1.05×, l20=—, ppu_m890p=1.04×, ppu_m530=0.61×, rtx_pro_5000=0.69×, h100_sxm=—, gb200=6.25×, h200_sxm=—, b200_sxm=5.62×, gb300=9.38× |
| TDP | 600 W | 400 W | 750 W | 500 W | 600 W | 850 W | 650 W | 700 W | 1400 W | 450 W | 450 W | 575 W | 275 W | 1000 W | 450 W | 250 W | 700 W | 1200 W | 700 W | 1000 W | 1400 W | h20=0.67×, mi355x=1.25×, h20_96gb=0.83×, rtx_pro_6000=1.00×, ppu_m890l=1.42×, mi308x=1.08×, h800_sxm=1.17×, b300_sxm=2.33×, rtx4090_48gb=0.75×, rtx4090=0.75×, rtx5090=0.96×, l20=0.46×, ppu_m890p=1.67×, ppu_m530=0.75×, rtx_pro_5000=0.42×, h100_sxm=1.17×, gb200=2.00×, h200_sxm=1.17×, b200_sxm=1.67×, gb300=2.33× |
| SM 架构版本 | 0 | 90 | 0 | 90 | 100 | 0 | 0 | 90 | 103 | 89 | 89 | 100 | 89 | 0 | 0 | 100 | 90 | 100 | 90 | 100 | 103 | — |
| 每节点 GPU 数 | 4 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 8 | 8 | 4 | 8 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 150 GB/s | 450 GB/s | 538 GB/s | 450 GB/s | 48 GB/s | 800 GB/s | 448 GB/s | 200 GB/s | 900 GB/s | 28 GB/s | 28 GB/s | 48 GB/s | 25 GB/s | 800 GB/s | 400 GB/s | 48 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | h20=3.00×, mi355x=3.58×, h20_96gb=3.00×, rtx_pro_6000=0.32×, ppu_m890l=5.33×, mi308x=2.99×, h800_sxm=1.33×, b300_sxm=6.00×, rtx4090_48gb=0.19×, rtx4090=0.19×, rtx5090=0.32×, l20=0.17×, ppu_m890p=5.33×, ppu_m530=2.67×, rtx_pro_5000=0.32×, h100_sxm=3.00×, gb200=6.00×, h200_sxm=3.00×, b200_sxm=6.00×, gb300=6.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | h20=1.00×, mi355x=1.00×, h20_96gb=1.00×, rtx_pro_6000=1.00×, ppu_m890l=16.00×, mi308x=1.00×, h800_sxm=1.00×, b300_sxm=2.00×, rtx4090_48gb=1.00×, rtx4090=1.00×, rtx5090=1.00×, l20=1.00×, ppu_m890p=16.00×, ppu_m530=8.00×, rtx_pro_5000=1.00×, h100_sxm=1.00×, gb200=18.00×, h200_sxm=1.00×, b200_sxm=2.00×, gb300=18.00× |
| 互联拓扑 | fullmesh | nvswitch | fullmesh | nvswitch | pcie | icn_switch | fullmesh | nvswitch | nvswitch | pcie | pcie | pcie | pcie | icn_switch | icn_switch | pcie | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | h20=1.00×, mi355x=1.00×, h20_96gb=1.00×, rtx_pro_6000=1.00×, ppu_m890l=2.00×, mi308x=1.00×, h800_sxm=1.00×, b300_sxm=2.00×, rtx4090_48gb=0.50×, rtx4090=0.50×, rtx5090=1.00×, l20=0.50×, ppu_m890p=2.00×, ppu_m530=2.00×, rtx_pro_5000=1.00×, h100_sxm=1.00×, gb200=1.00×, h200_sxm=1.00×, b200_sxm=2.00×, gb300=1.00× |

## 端到端对比

| 指标 | ascend_950pr | h20 | mi355x | h20_96gb | rtx_pro_6000 | ppu_m890l | mi308x | h800_sxm | b300_sxm | rtx4090_48gb | rtx4090 | rtx5090 | l20 | ppu_m890p | ppu_m530 | rtx_pro_5000 | h100_sxm | gb200 | h200_sxm | b200_sxm | gb300 | 对比(vs ascend_950pr) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **69** | **214** | **536** | **124** | **80** | **175** | **282** | **92** | **536** | **21** | **1** | **20** | **12** | **270** | **111** | **66** | **92** | **354** | **214** | **318** | **540** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 276 | 1712 | 4288 | 992 | 640 | 11200 | 2256 | 736 | 4288 | 168 | 8 | 160 | 96 | 17280 | 7104 | 528 | 736 | 22656 | 1712 | 2544 | 34560 | — |
| 单 decode step 延时(= TPOT) | 49.793 ms | 48.382 ms | 46.837 ms | 30.206 ms | 49.581 ms | 33.443 ms | 49.836 ms | 29.130 ms | 43.508 ms | 49.462 ms | 14.189 ms | 20.955 ms | 49.637 ms | 49.905 ms | 31.061 ms | 49.691 ms | 27.756 ms | 28.687 ms | 35.406 ms | 27.707 ms | 42.097 ms | h20=0.97×, mi355x=0.94×, h20_96gb=0.61×, rtx_pro_6000=1.00×, ppu_m890l=0.67×, mi308x=1.00×, h800_sxm=0.59×, b300_sxm=0.87×, rtx4090_48gb=0.99×, rtx4090=0.28×, rtx5090=0.42×, l20=1.00×, ppu_m890p=1.00×, ppu_m530=0.62×, rtx_pro_5000=1.00×, h100_sxm=0.56×, gb200=0.58×, h200_sxm=0.71×, b200_sxm=0.56×, gb300=0.85×  (越低越好) |
| tokens/s/gpu | 1385.729 | 4423.103 | 11443.939 | 4105.113 | 1613.529 | 5232.856 | 5658.518 | 3158.254 | 12319.601 | 424.567 | 70.477 | 954.421 | 241.753 | 5410.243 | 3573.669 | 1328.216 | 3314.636 | 12340.112 | 6044.240 | 11477.087 | 12827.629 | h20=3.19×, mi355x=8.26×, h20_96gb=2.96×, rtx_pro_6000=1.16×, ppu_m890l=3.78×, mi308x=4.08×, h800_sxm=2.28×, b300_sxm=8.89×, rtx4090_48gb=0.31×, rtx4090=0.05×, rtx5090=0.69×, l20=0.17×, ppu_m890p=3.90×, ppu_m530=2.58×, rtx_pro_5000=0.96×, h100_sxm=2.39×, gb200=8.91×, h200_sxm=4.36×, b200_sxm=8.28×, gb300=9.26×  (越高越好) |
| Σ sol_math(SDK 口径) | 7.078 ms | 25.559 ms | 10.976 ms | 15.853 ms | 12.948 ms | 7.913 ms | 26.306 ms | 6.273 ms | 7.537 ms | 7.415 ms | 2.715 ms | 5.165 ms | 5.774 ms | 10.356 ms | 8.184 ms | 12.115 ms | 4.900 ms | 5.915 ms | 8.108 ms | 5.697 ms | 7.368 ms | h20=3.61×, mi355x=1.55×, h20_96gb=2.24×, rtx_pro_6000=1.83×, ppu_m890l=1.12×, mi308x=3.72×, h800_sxm=0.89×, b300_sxm=1.06×, rtx4090_48gb=1.05×, rtx4090=0.38×, rtx5090=0.73×, l20=0.82×, ppu_m890p=1.46×, ppu_m530=1.16×, rtx_pro_5000=1.71×, h100_sxm=0.69×, gb200=0.84×, h200_sxm=1.15×, b200_sxm=0.80×, gb300=1.04×  (越低越好) |
| Σ sol_mem(SDK 口径) | 44.312 ms | 35.556 ms | 37.717 ms | 23.899 ms | 38.141 ms | 28.606 ms | 34.318 ms | 24.178 ms | 37.717 ms | 42.950 ms | 11.518 ms | 16.235 ms | 44.577 ms | 43.362 ms | 26.441 ms | 39.819 ms | 24.178 ms | 23.974 ms | 30.371 ms | 23.326 ms | 36.253 ms | h20=0.80×, mi355x=0.85×, h20_96gb=0.54×, rtx_pro_6000=0.86×, ppu_m890l=0.65×, mi308x=0.77×, h800_sxm=0.55×, b300_sxm=0.85×, rtx4090_48gb=0.97×, rtx4090=0.26×, rtx5090=0.37×, l20=1.01×, ppu_m890p=0.98×, ppu_m530=0.60×, rtx_pro_5000=0.90×, h100_sxm=0.55×, gb200=0.54×, h200_sxm=0.69×, b200_sxm=0.53×, gb300=0.82×  (越低越好) |
| MFU | 14.21 % | 52.82 % | 23.43 % | 52.48 % | 26.11 % | 23.66 % | 52.78 % | 21.53 % | 17.32 % | 14.99 % | 19.13 % | 24.65 % | 11.63 % | 20.75 % | 26.34 % | 24.38 % | 17.65 % | 20.62 % | 22.90 % | 20.56 % | 17.50 % | h20=3.72×, mi355x=1.65×, h20_96gb=3.69×, rtx_pro_6000=1.84×, ppu_m890l=1.66×, mi308x=3.71×, h800_sxm=1.52×, b300_sxm=1.22×, rtx4090_48gb=1.05×, rtx4090=1.35×, rtx5090=1.73×, l20=0.82×, ppu_m890p=1.46×, ppu_m530=1.85×, rtx_pro_5000=1.72×, h100_sxm=1.24×, gb200=1.45×, h200_sxm=1.61×, b200_sxm=1.45×, gb300=1.23×  (越高越好) |
| MBU | 88.99 % | 73.48 % | 80.52 % | 79.12 % | 76.92 % | 85.53 % | 68.86 % | 83.00 % | 86.68 % | 86.83 % | 81.17 % | 77.47 % | 89.80 % | 86.88 % | 85.12 % | 80.13 % | 87.10 % | 83.56 % | 85.77 % | 84.18 % | 86.11 % | h20=0.83×, mi355x=0.90×, h20_96gb=0.89×, rtx_pro_6000=0.86×, ppu_m890l=0.96×, mi308x=0.77×, h800_sxm=0.93×, b300_sxm=0.97×, rtx4090_48gb=0.98×, rtx4090=0.91×, rtx5090=0.87×, l20=1.01×, ppu_m890p=0.98×, ppu_m530=0.96×, rtx_pro_5000=0.90×, h100_sxm=0.98×, gb200=0.94×, h200_sxm=0.96×, b200_sxm=0.95×, gb300=0.97×  (越高越好) |
| 显存合计 / 容量 | 70.7 / 128 GiB (✅) | 140.5 / 141 GiB (✅) | 288.0 / 288 GiB (✅) | 95.8 / 96 GiB (✅) | 61.4 / 96 GiB (✅) | 95.7 / 96 GiB (✅) | 174.3 / 192 GiB (✅) | 79.9 / 80 GiB (✅) | 288.0 / 288 GiB (✅) | 44.7 / 48 GiB (✅) | 34.7 / 24 GiB (❌ OOM) | 31.6 / 32 GiB (✅) | 40.2 / 48 GiB (✅) | 142.9 / 144 GiB (✅) | 63.9 / 64 GiB (✅) | 54.5 / 72 GiB (✅) | 79.9 / 80 GiB (✅) | 184.7 / 185 GiB (✅) | 140.5 / 141 GiB (✅) | 179.6 / 180 GiB (✅) | 277.1 / 278 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | ascend_950pr | h20 | mi355x | h20_96gb | rtx_pro_6000 | ppu_m890l | mi308x | h800_sxm | b300_sxm | rtx4090_48gb | rtx4090 | rtx5090 | l20 | ppu_m890p | ppu_m530 | rtx_pro_5000 | h100_sxm | gb200 | h200_sxm | b200_sxm | gb300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=69  TPOT=49.79ms  tok/s/gpu=1385.7 | — | max_bs=214  TPOT=48.38ms  tok/s/gpu=4423.1 | max_bs=536  TPOT=46.84ms  tok/s/gpu=11443.9 | max_bs=124  TPOT=30.21ms  tok/s/gpu=4105.1 | max_bs=80  TPOT=49.58ms  tok/s/gpu=1613.5 | max_bs=175  TPOT=33.44ms  tok/s/gpu=5232.9 | max_bs=282  TPOT=49.84ms  tok/s/gpu=5658.5 | max_bs=92  TPOT=29.13ms  tok/s/gpu=3158.3 | max_bs=536  TPOT=43.51ms  tok/s/gpu=12319.6 | max_bs=21  TPOT=49.46ms  tok/s/gpu=424.6 | — | max_bs=20  TPOT=20.95ms  tok/s/gpu=954.4 | — | max_bs=12  TPOT=49.64ms  tok/s/gpu=241.8 | max_bs=270  TPOT=49.91ms  tok/s/gpu=5410.2 | — | — | max_bs=111  TPOT=31.06ms  tok/s/gpu=3573.7 | max_bs=66  TPOT=49.69ms  tok/s/gpu=1328.2 | max_bs=92  TPOT=27.76ms  tok/s/gpu=3314.6 | max_bs=354  TPOT=28.69ms  tok/s/gpu=12340.1 | max_bs=214  TPOT=35.41ms  tok/s/gpu=6044.2 | max_bs=318  TPOT=27.71ms  tok/s/gpu=11477.1 | max_bs=540  TPOT=42.10ms  tok/s/gpu=12827.6 |

## 大类耗时对比

| 算子大类 | ascend_950pr | h20 | mi355x | h20_96gb | rtx_pro_6000 | ppu_m890l | mi308x | h800_sxm | b300_sxm | rtx4090_48gb | rtx4090 | rtx5090 | l20 | ppu_m890p | ppu_m530 | rtx_pro_5000 | h100_sxm | gb200 | h200_sxm | b200_sxm | gb300 | 差值(vs ascend_950pr) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 22.448 ms | 27.170 ms | 34.876 ms | 15.743 ms | 26.076 ms | 26.792 ms | 27.697 ms | 14.295 ms | 34.876 ms | 10.845 ms | 0.517 ms | 5.784 ms | 7.230 ms | 41.337 ms | 24.075 ms | 25.562 ms | 14.295 ms | 23.034 ms | 23.207 ms | 20.691 ms | 35.136 ms | +4.721 ms | 1.21× |
| MoE 计算 | 19.877 ms | 10.152 ms | 2.176 ms | 7.011 ms | 10.042 ms | 1.604 ms | 9.754 ms | 8.530 ms | 2.176 ms | 27.973 ms | 6.971 ms | 8.810 ms | 32.580 ms | 2.284 ms | 1.587 ms | 11.902 ms | 8.530 ms | 0.497 ms | 6.089 ms | 2.094 ms | 0.506 ms | -9.724 ms | 0.51× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.484 ms | 5.037 ms | 8.992 ms | 3.962 ms | 11.443 ms | 3.656 ms | 6.591 ms | 4.954 ms | 5.683 ms | 6.513 ms | 2.672 ms | 4.721 ms | 5.061 ms | 4.295 ms | 3.972 ms | 9.874 ms | 3.579 ms | 4.595 ms | 5.037 ms | 4.380 ms | 5.707 ms | -0.446 ms | 0.92× |
| GEMM | 1.855 ms | 5.866 ms | 0.592 ms | 3.399 ms | 1.869 ms | 1.235 ms | 5.636 ms | 1.268 ms | 0.573 ms | 4.069 ms | 4.027 ms | 1.607 ms | 4.725 ms | 1.751 ms | 1.287 ms | 2.205 ms | 1.268 ms | 0.428 ms | 0.938 ms | 0.423 ms | 0.546 ms | +4.011 ms | 3.16× |
| Elementwise / Norm | 0.132 ms | 0.159 ms | 0.205 ms | 0.092 ms | 0.153 ms | 0.157 ms | 0.162 ms | 0.084 ms | 0.205 ms | 0.064 ms | 0.003 ms | 0.034 ms | 0.042 ms | 0.242 ms | 0.141 ms | 0.150 ms | 0.084 ms | 0.135 ms | 0.136 ms | 0.121 ms | 0.206 ms | +0.028 ms | 1.21× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`ascend_950pr` 单卡吞吐(tokens/s/gpu)= **1385.7**,`h20` = **4423.1**,后者高 **3.19×**。问:为什么 `ascend_950pr` 吞吐更低?

### 第一步:`ascend_950pr` 的 max batch 受什么限制?

- **TPOT SLO 限制**:在 bs=69 时 TPOT 已 = **49.79 ms**,逼近 SLO,再加 batch 会超标。  此时显存只占 70.7 / 128 GiB,HBM 还有富余 → **瓶颈不在显存,而在延时**。

### 第二步:在各自 max_bs 上,哪个 stage 占了 `ascend_950pr` 的 TPOT?

| 算子大类 | `ascend_950pr` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 22.448  (45.1%) | 27.170  (56.2%) |
| MoE 计算 | 19.877  (39.9%) | 10.152  (21.0%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.484  (11.0%) | 5.037  (10.4%) |
| GEMM | 1.855  (3.7%) | 5.866  (12.1%) |

### 第三步:根因 —— 哪个硬件轴让 `ascend_950pr` 受限?

- **Attention**(`ascend_950pr` 耗 **22.45 ms**,占 45%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ascend_950pr` 此轴 = 1.600e+12,`h20` = 4.100e+12(差 **2.56×**)。  若 `ascend_950pr` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 8.76 ms(省 13.69 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 计算**(`ascend_950pr` 耗 **19.88 ms**,占 40%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ascend_950pr` 此轴 = 1.600e+12,`h20` = 4.100e+12(差 **2.56×**)。  若 `ascend_950pr` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 7.76 ms(省 12.12 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`ascend_950pr` 耗 **5.48 ms**,占 11%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `ascend_950pr` 此轴 = 8.000e+14,`h20` = 2.960e+14(差 **0.37×**)。  若 `ascend_950pr` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 14.82 ms(省 -9.34 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**69**
- **全局 batch**(DP=1 × per-DP):**69**

### 在 max_bs=69 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.793 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.08 |
| **tokens/s/gpu(单卡吞吐)** | **1385.7** |
| tokens/s(整集群 / 单 decode worker) | 5542.9 |
| seq/s(请求速率) | 27.854 |
| seq/s/gpu | 6.9630 |

### 在 max_bs=69 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 32.09 |
| KV cache         | 34.27 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **70.66** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=69 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=200, BS=69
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
| 单 decode step 延时(= TPOT) | **49.793 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.796 ms |
| TPOT(decode 平均每 token) | 49.793 ms |
| tokens/s/gpu | 1385.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.078 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 44.312 ms |
| MFU(Σ sol_math / 每步实测) | 14.21% |
| MBU(Σ sol_mem / 每步实测)  | 88.99% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 32.09 |
| KV cache          | 34.27 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **70.66** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.448 | 45.1% | 8 |
| MoE 计算 | 19.877 | 39.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.484 | 11.0% | 8 |
| GEMM | 1.855 | 3.7% | 32 |
| Elementwise / Norm | 0.132 | 0.3% | 24 |
| **合计** | **49.796** | 100.0% | 80 |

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


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**214**
- **全局 batch**(DP=1 × per-DP):**214**

### 在 max_bs=214 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.382 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.67 |
| **tokens/s/gpu(单卡吞吐)** | **4423.1** |
| tokens/s(整集群 / 单 decode worker) | 35384.8 |
| seq/s(请求速率) | 177.813 |
| seq/s/gpu | 22.2270 |

### 在 max_bs=214 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 106.29 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.52** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=214 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=214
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
| 单 decode step 延时(= TPOT) | **48.382 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.385 ms |
| TPOT(decode 平均每 token) | 48.382 ms |
| tokens/s/gpu | 4423.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 25.559 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 35.556 ms |
| MFU(Σ sol_math / 每步实测) | 52.82% |
| MBU(Σ sol_mem / 每步实测)  | 73.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 106.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.52** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.170 | 56.2% | 8 |
| MoE 计算 | 10.152 | 21.0% | 8 |
| GEMM | 5.866 | 12.1% | 32 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.037 | 10.4% | 8 |
| Elementwise / Norm | 0.159 | 0.3% | 24 |
| **合计** | **48.385** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**536**
- **全局 batch**(DP=1 × per-DP):**536**

### 在 max_bs=536 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 46.837 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.35 |
| **tokens/s/gpu(单卡吞吐)** | **11443.9** |
| tokens/s(整集群 / 单 decode worker) | 91551.5 |
| seq/s(请求速率) | 460.058 |
| seq/s/gpu | 57.5070 |

### 在 max_bs=536 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 266.22 |
| 激活 activations | 0.20 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.99** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=536 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=536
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
| 单 decode step 延时(= TPOT) | **46.837 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 46.841 ms |
| TPOT(decode 平均每 token) | 46.837 ms |
| tokens/s/gpu | 11443.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 10.976 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.717 ms |
| MFU(Σ sol_math / 每步实测) | 23.43% |
| MBU(Σ sol_mem / 每步实测)  | 80.52% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 266.22 |
| 激活 activations  | 0.20 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.99** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.876 | 74.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.992 | 19.2% | 8 |
| MoE 计算 | 2.176 | 4.6% | 8 |
| GEMM | 0.592 | 1.3% | 32 |
| Elementwise / Norm | 0.205 | 0.4% | 24 |
| **合计** | **46.841** | 100.0% | 80 |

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


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**124**
- **全局 batch**(DP=1 × per-DP):**124**

### 在 max_bs=124 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.206 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 33.11 |
| **tokens/s/gpu(单卡吞吐)** | **4105.1** |
| tokens/s(整集群 / 单 decode worker) | 32840.9 |
| seq/s(请求速率) | 165.030 |
| seq/s/gpu | 20.6290 |

### 在 max_bs=124 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 61.59 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.82** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=124 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=124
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
| 单 decode step 延时(= TPOT) | **30.206 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.208 ms |
| TPOT(decode 平均每 token) | 30.206 ms |
| tokens/s/gpu | 4105.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15.853 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.899 ms |
| MFU(Σ sol_math / 每步实测) | 52.48% |
| MBU(Σ sol_mem / 每步实测)  | 79.12% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 61.59 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.82** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 15.743 | 52.1% | 8 |
| MoE 计算 | 7.011 | 23.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.962 | 13.1% | 8 |
| GEMM | 3.399 | 11.3% | 32 |
| Elementwise / Norm | 0.092 | 0.3% | 24 |
| **合计** | **30.208** | 100.0% | 80 |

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


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**80**
- **全局 batch**(DP=1 × per-DP):**80**

### 在 max_bs=80 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.581 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.17 |
| **tokens/s/gpu(单卡吞吐)** | **1613.5** |
| tokens/s(整集群 / 单 decode worker) | 12908.2 |
| seq/s(请求速率) | 64.866 |
| seq/s/gpu | 8.1080 |

### 在 max_bs=80 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 39.73 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **61.41** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=80 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=80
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
| 单 decode step 延时(= TPOT) | **49.581 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.584 ms |
| TPOT(decode 平均每 token) | 49.581 ms |
| tokens/s/gpu | 1613.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12.948 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.141 ms |
| MFU(Σ sol_math / 每步实测) | 26.11% |
| MBU(Σ sol_mem / 每步实测)  | 76.92% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 39.73 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **61.41** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26.076 | 52.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 11.443 | 23.1% | 8 |
| MoE 计算 | 10.042 | 20.3% | 8 |
| GEMM | 1.869 | 3.8% | 32 |
| Elementwise / Norm | 0.153 | 0.3% | 24 |
| **合计** | **49.584** | 100.0% | 80 |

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


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**175**
- **全局 batch**(DP=1 × per-DP):**175**

### 在 max_bs=175 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 33.443 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 29.90 |
| **tokens/s/gpu(单卡吞吐)** | **5232.9** |
| tokens/s(整集群 / 单 decode worker) | 334902.8 |
| seq/s(请求速率) | 1682.929 |
| seq/s/gpu | 26.2960 |

### 在 max_bs=175 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 86.92 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.72** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=175 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=175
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
| 单 decode step 延时(= TPOT) | **33.443 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 33.445 ms |
| TPOT(decode 平均每 token) | 33.443 ms |
| tokens/s/gpu | 5232.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.913 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.606 ms |
| MFU(Σ sol_math / 每步实测) | 23.66% |
| MBU(Σ sol_mem / 每步实测)  | 85.53% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 86.92 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.72** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26.792 | 80.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.656 | 10.9% | 8 |
| MoE 计算 | 1.604 | 4.8% | 8 |
| GEMM | 1.235 | 3.7% | 32 |
| Elementwise / Norm | 0.157 | 0.5% | 24 |
| **合计** | **33.445** | 100.0% | 80 |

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


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**282**
- **全局 batch**(DP=1 × per-DP):**282**

### 在 max_bs=282 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.836 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.07 |
| **tokens/s/gpu(单卡吞吐)** | **5658.5** |
| tokens/s(整集群 / 单 decode worker) | 45268.1 |
| seq/s(请求速率) | 227.478 |
| seq/s/gpu | 28.4350 |

### 在 max_bs=282 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 140.06 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **174.30** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=282 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=282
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
| 单 decode step 延时(= TPOT) | **49.836 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.839 ms |
| TPOT(decode 平均每 token) | 49.836 ms |
| tokens/s/gpu | 5658.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 26.306 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 34.318 ms |
| MFU(Σ sol_math / 每步实测) | 52.78% |
| MBU(Σ sol_mem / 每步实测)  | 68.86% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 140.06 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **174.30** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.697 | 55.6% | 8 |
| MoE 计算 | 9.754 | 19.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.591 | 13.2% | 8 |
| GEMM | 5.636 | 11.3% | 32 |
| Elementwise / Norm | 0.162 | 0.3% | 24 |
| **合计** | **49.839** | 100.0% | 80 |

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


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**92**
- **全局 batch**(DP=1 × per-DP):**92**

### 在 max_bs=92 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 29.130 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 34.33 |
| **tokens/s/gpu(单卡吞吐)** | **3158.3** |
| tokens/s(整集群 / 单 decode worker) | 25266.0 |
| seq/s(请求速率) | 126.965 |
| seq/s/gpu | 15.8710 |

### 在 max_bs=92 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 45.69 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.93** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=92 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=92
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
| 单 decode step 延时(= TPOT) | **29.130 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 29.132 ms |
| TPOT(decode 平均每 token) | 29.130 ms |
| tokens/s/gpu | 3158.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.273 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.178 ms |
| MFU(Σ sol_math / 每步实测) | 21.53% |
| MBU(Σ sol_mem / 每步实测)  | 83.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 45.69 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.93** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 14.295 | 49.1% | 8 |
| MoE 计算 | 8.530 | 29.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.954 | 17.0% | 8 |
| GEMM | 1.268 | 4.4% | 32 |
| Elementwise / Norm | 0.084 | 0.3% | 24 |
| **合计** | **29.132** | 100.0% | 80 |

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


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**536**
- **全局 batch**(DP=1 × per-DP):**536**

### 在 max_bs=536 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 43.508 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.98 |
| **tokens/s/gpu(单卡吞吐)** | **12319.6** |
| tokens/s(整集群 / 单 decode worker) | 98556.8 |
| seq/s(请求速率) | 495.260 |
| seq/s/gpu | 61.9080 |

### 在 max_bs=536 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 266.22 |
| 激活 activations | 0.20 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.99** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=536 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=536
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
| 单 decode step 延时(= TPOT) | **43.508 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 43.512 ms |
| TPOT(decode 平均每 token) | 43.508 ms |
| tokens/s/gpu | 12319.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.537 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.717 ms |
| MFU(Σ sol_math / 每步实测) | 17.32% |
| MBU(Σ sol_mem / 每步实测)  | 86.68% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 266.22 |
| 激活 activations  | 0.20 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.99** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.876 | 80.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.683 | 13.1% | 8 |
| MoE 计算 | 2.176 | 5.0% | 8 |
| GEMM | 0.573 | 1.3% | 32 |
| Elementwise / Norm | 0.205 | 0.5% | 24 |
| **合计** | **43.512** | 100.0% | 80 |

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


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**21**
- **全局 batch**(DP=1 × per-DP):**21**

### 在 max_bs=21 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.462 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.22 |
| **tokens/s/gpu(单卡吞吐)** | **424.6** |
| tokens/s(整集群 / 单 decode worker) | 3396.5 |
| seq/s(请求速率) | 17.068 |
| seq/s/gpu | 2.1340 |

### 在 max_bs=21 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 10.43 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **44.67** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=21 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=21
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
| 单 decode step 延时(= TPOT) | **49.462 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.463 ms |
| TPOT(decode 平均每 token) | 49.462 ms |
| tokens/s/gpu | 424.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.415 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 42.950 ms |
| MFU(Σ sol_math / 每步实测) | 14.99% |
| MBU(Σ sol_mem / 每步实测)  | 86.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 10.43 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.67** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 27.973 | 56.6% | 8 |
| Attention | 10.845 | 21.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.513 | 13.2% | 8 |
| GEMM | 4.069 | 8.2% | 32 |
| Elementwise / Norm | 0.064 | 0.1% | 24 |
| **合计** | **49.463** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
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
| 单 decode step 延时(= TPOT) | **14.189 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.190 ms |
| TPOT(decode 平均每 token) | 14.189 ms |
| tokens/s/gpu | 70.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.715 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.518 ms |
| MFU(Σ sol_math / 每步实测) | 19.13% |
| MBU(Σ sol_mem / 每步实测)  | 81.17% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 0.50 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **34.73** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.971 | 49.1% | 7 |
| GEMM | 4.027 | 28.4% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.672 | 18.8% | 7 |
| Attention | 0.517 | 3.6% | 7 |
| Elementwise / Norm | 0.003 | 0.0% | 21 |
| **合计** | **14.190** | 100.0% | 70 |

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


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**20**
- **全局 batch**(DP=1 × per-DP):**20**

### 在 max_bs=20 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 20.955 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 47.72 |
| **tokens/s/gpu(单卡吞吐)** | **954.4** |
| tokens/s(整集群 / 单 decode worker) | 7635.4 |
| seq/s(请求速率) | 38.369 |
| seq/s/gpu | 4.7960 |

### 在 max_bs=20 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 9.93 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **31.61** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=20 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=20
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
| 单 decode step 延时(= TPOT) | **20.955 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 20.956 ms |
| TPOT(decode 平均每 token) | 20.955 ms |
| tokens/s/gpu | 954.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.165 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16.235 ms |
| MFU(Σ sol_math / 每步实测) | 24.65% |
| MBU(Σ sol_mem / 每步实测)  | 77.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 9.93 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **31.61** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.810 | 42.0% | 8 |
| Attention | 5.784 | 27.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.721 | 22.5% | 8 |
| GEMM | 1.607 | 7.7% | 32 |
| Elementwise / Norm | 0.034 | 0.2% | 24 |
| **合计** | **20.956** | 100.0% | 80 |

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


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**12**
- **全局 batch**(DP=1 × per-DP):**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.637 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.15 |
| **tokens/s/gpu(单卡吞吐)** | **241.8** |
| tokens/s(整集群 / 单 decode worker) | 1934.0 |
| seq/s(请求速率) | 9.719 |
| seq/s/gpu | 1.2150 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 5.96 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **40.20** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=12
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
| 单 decode step 延时(= TPOT) | **49.637 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.638 ms |
| TPOT(decode 平均每 token) | 49.637 ms |
| tokens/s/gpu | 241.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.774 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 44.577 ms |
| MFU(Σ sol_math / 每步实测) | 11.63% |
| MBU(Σ sol_mem / 每步实测)  | 89.80% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 5.96 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **40.20** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 32.580 | 65.6% | 8 |
| Attention | 7.230 | 14.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.061 | 10.2% | 8 |
| GEMM | 4.725 | 9.5% | 32 |
| Elementwise / Norm | 0.042 | 0.1% | 24 |
| **合计** | **49.638** | 100.0% | 80 |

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


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**270**
- **全局 batch**(DP=1 × per-DP):**270**

### 在 max_bs=270 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.905 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.04 |
| **tokens/s/gpu(单卡吞吐)** | **5410.2** |
| tokens/s(整集群 / 单 decode worker) | 346255.6 |
| seq/s(请求速率) | 1739.978 |
| seq/s/gpu | 27.1870 |

### 在 max_bs=270 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 134.10 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **142.91** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=270 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=270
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
| 单 decode step 延时(= TPOT) | **49.905 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.910 ms |
| TPOT(decode 平均每 token) | 49.905 ms |
| tokens/s/gpu | 5410.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 10.356 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 43.362 ms |
| MFU(Σ sol_math / 每步实测) | 20.75% |
| MBU(Σ sol_mem / 每步实测)  | 86.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 134.10 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **142.91** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 41.337 | 82.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.295 | 8.6% | 8 |
| MoE 计算 | 2.284 | 4.6% | 8 |
| GEMM | 1.751 | 3.5% | 32 |
| Elementwise / Norm | 0.242 | 0.5% | 24 |
| **合计** | **49.910** | 100.0% | 80 |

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


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**111**
- **全局 batch**(DP=1 × per-DP):**111**

### 在 max_bs=111 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 31.061 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.20 |
| **tokens/s/gpu(单卡吞吐)** | **3573.7** |
| tokens/s(整集群 / 单 decode worker) | 228714.8 |
| seq/s(请求速率) | 1149.321 |
| seq/s/gpu | 17.9580 |

### 在 max_bs=111 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 55.13 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **63.94** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=111 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=111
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
| 单 decode step 延时(= TPOT) | **31.061 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 31.063 ms |
| TPOT(decode 平均每 token) | 31.061 ms |
| tokens/s/gpu | 3573.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.184 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.441 ms |
| MFU(Σ sol_math / 每步实测) | 26.34% |
| MBU(Σ sol_mem / 每步实测)  | 85.12% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 55.13 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.94** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 24.075 | 77.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.972 | 12.8% | 8 |
| MoE 计算 | 1.587 | 5.1% | 8 |
| GEMM | 1.287 | 4.1% | 32 |
| Elementwise / Norm | 0.141 | 0.5% | 24 |
| **合计** | **31.063** | 100.0% | 80 |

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


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**66**
- **全局 batch**(DP=1 × per-DP):**66**

### 在 max_bs=66 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.691 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.12 |
| **tokens/s/gpu(单卡吞吐)** | **1328.2** |
| tokens/s(整集群 / 单 decode worker) | 10625.7 |
| seq/s(请求速率) | 53.396 |
| seq/s/gpu | 6.6740 |

### 在 max_bs=66 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 32.78 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **54.46** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=66 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=66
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
| 单 decode step 延时(= TPOT) | **49.691 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.693 ms |
| TPOT(decode 平均每 token) | 49.691 ms |
| tokens/s/gpu | 1328.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12.115 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 39.819 ms |
| MFU(Σ sol_math / 每步实测) | 24.38% |
| MBU(Σ sol_mem / 每步实测)  | 80.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 32.78 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **54.46** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25.562 | 51.4% | 8 |
| MoE 计算 | 11.902 | 24.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 9.874 | 19.9% | 8 |
| GEMM | 2.205 | 4.4% | 32 |
| Elementwise / Norm | 0.150 | 0.3% | 24 |
| **合计** | **49.693** | 100.0% | 80 |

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


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**92**
- **全局 batch**(DP=1 × per-DP):**92**

### 在 max_bs=92 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 27.756 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 36.03 |
| **tokens/s/gpu(单卡吞吐)** | **3314.6** |
| tokens/s(整集群 / 单 decode worker) | 26517.1 |
| seq/s(请求速率) | 133.252 |
| seq/s/gpu | 16.6560 |

### 在 max_bs=92 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 45.69 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.93** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=92 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=92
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
| 单 decode step 延时(= TPOT) | **27.756 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 27.757 ms |
| TPOT(decode 平均每 token) | 27.756 ms |
| tokens/s/gpu | 3314.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.900 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.178 ms |
| MFU(Σ sol_math / 每步实测) | 17.65% |
| MBU(Σ sol_mem / 每步实测)  | 87.10% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 45.69 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.93** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 14.295 | 51.5% | 8 |
| MoE 计算 | 8.530 | 30.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.579 | 12.9% | 8 |
| GEMM | 1.268 | 4.6% | 32 |
| Elementwise / Norm | 0.084 | 0.3% | 24 |
| **合计** | **27.757** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**354**
- **全局 batch**(DP=1 × per-DP):**354**

### 在 max_bs=354 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 28.687 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 34.86 |
| **tokens/s/gpu(单卡吞吐)** | **12340.1** |
| tokens/s(整集群 / 单 decode worker) | 789767.2 |
| seq/s(请求速率) | 3968.679 |
| seq/s/gpu | 62.0110 |

### 在 max_bs=354 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 175.82 |
| 激活 activations | 0.13 |
| NCCL / 其他       | 4.20 |
| **合计**          | **184.66** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=354 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=354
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
| 单 decode step 延时(= TPOT) | **28.687 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 28.689 ms |
| TPOT(decode 平均每 token) | 28.687 ms |
| tokens/s/gpu | 12340.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.915 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.974 ms |
| MFU(Σ sol_math / 每步实测) | 20.62% |
| MBU(Σ sol_mem / 每步实测)  | 83.56% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 175.82 |
| 激活 activations  | 0.13 |
| NCCL / 其他        | 4.20 |
| **合计**           | **184.66** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.034 | 80.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.595 | 16.0% | 8 |
| MoE 计算 | 0.497 | 1.7% | 8 |
| GEMM | 0.428 | 1.5% | 32 |
| Elementwise / Norm | 0.135 | 0.5% | 24 |
| **合计** | **28.689** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**214**
- **全局 batch**(DP=1 × per-DP):**214**

### 在 max_bs=214 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 35.406 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 28.24 |
| **tokens/s/gpu(单卡吞吐)** | **6044.2** |
| tokens/s(整集群 / 单 decode worker) | 48353.9 |
| seq/s(请求速率) | 242.985 |
| seq/s/gpu | 30.3730 |

### 在 max_bs=214 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 106.29 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.52** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=214 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=214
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
| 单 decode step 延时(= TPOT) | **35.406 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 35.408 ms |
| TPOT(decode 平均每 token) | 35.406 ms |
| tokens/s/gpu | 6044.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.108 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.371 ms |
| MFU(Σ sol_math / 每步实测) | 22.90% |
| MBU(Σ sol_mem / 每步实测)  | 85.77% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 106.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.52** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.207 | 65.5% | 8 |
| MoE 计算 | 6.089 | 17.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.037 | 14.2% | 8 |
| GEMM | 0.938 | 2.7% | 32 |
| Elementwise / Norm | 0.136 | 0.4% | 24 |
| **合计** | **35.408** | 100.0% | 80 |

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


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**318**
- **全局 batch**(DP=1 × per-DP):**318**

### 在 max_bs=318 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 27.707 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 36.09 |
| **tokens/s/gpu(单卡吞吐)** | **11477.1** |
| tokens/s(整集群 / 单 decode worker) | 91816.7 |
| seq/s(请求速率) | 461.390 |
| seq/s/gpu | 57.6740 |

### 在 max_bs=318 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 157.94 |
| 激活 activations | 0.12 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.64** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=318 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=318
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
| 单 decode step 延时(= TPOT) | **27.707 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 27.710 ms |
| TPOT(decode 平均每 token) | 27.707 ms |
| tokens/s/gpu | 11477.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.697 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.326 ms |
| MFU(Σ sol_math / 每步实测) | 20.56% |
| MBU(Σ sol_mem / 每步实测)  | 84.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 157.94 |
| 激活 activations  | 0.12 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.64** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 20.691 | 74.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.380 | 15.8% | 8 |
| MoE 计算 | 2.094 | 7.6% | 8 |
| GEMM | 0.423 | 1.5% | 32 |
| Elementwise / Norm | 0.121 | 0.4% | 24 |
| **合计** | **27.710** | 100.0% | 80 |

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


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**540**
- **全局 batch**(DP=1 × per-DP):**540**

### 在 max_bs=540 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 42.097 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.75 |
| **tokens/s/gpu(单卡吞吐)** | **12827.6** |
| tokens/s(整集群 / 单 decode worker) | 820968.2 |
| seq/s(请求速率) | 4125.469 |
| seq/s/gpu | 64.4600 |

### 在 max_bs=540 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 268.20 |
| 激活 activations | 0.20 |
| NCCL / 其他       | 4.20 |
| **合计**          | **277.11** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=540 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=540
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
| 单 decode step 延时(= TPOT) | **42.097 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 42.100 ms |
| TPOT(decode 平均每 token) | 42.097 ms |
| tokens/s/gpu | 12827.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.368 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.253 ms |
| MFU(Σ sol_math / 每步实测) | 17.50% |
| MBU(Σ sol_mem / 每步实测)  | 86.11% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 268.20 |
| 激活 activations  | 0.20 |
| NCCL / 其他        | 4.20 |
| **合计**           | **277.11** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.136 | 83.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.707 | 13.6% | 8 |
| GEMM | 0.546 | 1.3% | 32 |
| MoE 计算 | 0.506 | 1.2% | 8 |
| Elementwise / Norm | 0.206 | 0.5% | 24 |
| **合计** | **42.100** | 100.0% | 80 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | h100_sxm | b200_sxm | gb200 | gb300 | rtx5090 | ascend_950pr | b300_sxm | h800_sxm | mi308x | ppu_m530 | l20 | rtx4090_48gb | ppu_m890l | rtx4090 | rtx_pro_5000 | ppu_m890p | rtx_pro_6000 | h200_sxm | mi355x | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 80 GiB | 180 GiB | 185 GiB | 278 GiB | 32 GiB | 128 GiB | 288 GiB | 80 GiB | 192 GiB | 64 GiB | 48 GiB | 48 GiB | 96 GiB | 24 GiB | 72 GiB | 144 GiB | 96 GiB | 141 GiB | 288 GiB | h20_96gb=0.68×, h100_sxm=0.57×, b200_sxm=1.28×, gb200=1.31×, gb300=1.97×, rtx5090=0.23×, ascend_950pr=0.91×, b300_sxm=2.04×, h800_sxm=0.57×, mi308x=1.36×, ppu_m530=0.45×, l20=0.34×, rtx4090_48gb=0.34×, ppu_m890l=0.68×, rtx4090=0.17×, rtx_pro_5000=0.51×, ppu_m890p=1.02×, rtx_pro_6000=0.68×, h200_sxm=1.00×, mi355x=2.04× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 1.8 TB/s | 1.6 TB/s | 8.0 TB/s | 3.4 TB/s | 5.3 TB/s | 2.4 TB/s | 0.9 TB/s | 1.0 TB/s | 3.4 TB/s | 1.0 TB/s | 1.3 TB/s | 3.4 TB/s | 1.6 TB/s | 4.8 TB/s | 8.0 TB/s | h20_96gb=1.00×, h100_sxm=0.82×, b200_sxm=1.95×, gb200=1.95×, gb300=1.95×, rtx5090=0.44×, ascend_950pr=0.39×, b300_sxm=1.95×, h800_sxm=0.82×, mi308x=1.29×, ppu_m530=0.59×, l20=0.21×, rtx4090_48gb=0.25×, ppu_m890l=0.83×, rtx4090=0.25×, rtx_pro_5000=0.33×, ppu_m890p=0.83×, rtx_pro_6000=0.39×, h200_sxm=1.17×, mi355x=1.95× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 419 TFLOPS | 425 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 203 TFLOPS | 246 TFLOPS | 239 TFLOPS | 330 TFLOPS | 383 TFLOPS | 330 TFLOPS | 274 TFLOPS | 415 TFLOPS | 468 TFLOPS | 989 TFLOPS | 2517 TFLOPS | h20_96gb=1.00×, h100_sxm=6.68×, b200_sxm=15.20×, gb200=16.89×, gb300=16.89×, rtx5090=2.83×, ascend_950pr=2.87×, b300_sxm=15.20×, h800_sxm=6.68×, mi308x=1.37×, ppu_m530=1.66×, l20=1.61×, rtx4090_48gb=2.23×, ppu_m890l=2.59×, rtx4090=2.23×, rtx_pro_5000=1.85×, ppu_m890p=2.80×, rtx_pro_6000=3.16×, h200_sxm=6.68×, mi355x=17.00× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 838 TFLOPS | 800 TFLOPS | 4500 TFLOPS | 1979 TFLOPS | 406 TFLOPS | 491 TFLOPS | 478 TFLOPS | 661 TFLOPS | 766 TFLOPS | 661 TFLOPS | 549 TFLOPS | 830 TFLOPS | 1000 TFLOPS | 1978 TFLOPS | 5033 TFLOPS | h20_96gb=1.00×, h100_sxm=6.68×, b200_sxm=15.20×, gb200=16.89×, gb300=16.89×, rtx5090=2.83×, ascend_950pr=2.70×, b300_sxm=15.20×, h800_sxm=6.69×, mi308x=1.37×, ppu_m530=1.66×, l20=1.61×, rtx4090_48gb=2.23×, ppu_m890l=2.59×, rtx4090=2.23×, rtx_pro_5000=1.85×, ppu_m890p=2.80×, rtx_pro_6000=3.38×, h200_sxm=6.68×, mi355x=17.00× |
| FP4 TFLOPS | — | — | — | 9000 TFLOPS | 10000 TFLOPS | 15000 TFLOPS | 1678 TFLOPS | 1600 TFLOPS | 13125 TFLOPS | — | — | 982 TFLOPS | — | — | 1532 TFLOPS | — | 1098 TFLOPS | 1660 TFLOPS | 2000 TFLOPS | — | 10066 TFLOPS | h20_96gb=—, h100_sxm=—, b200_sxm=—, gb200=—, gb300=—, rtx5090=—, ascend_950pr=—, b300_sxm=—, h800_sxm=—, mi308x=—, ppu_m530=—, l20=—, rtx4090_48gb=—, ppu_m890l=—, rtx4090=—, rtx_pro_5000=—, ppu_m890p=—, rtx_pro_6000=—, h200_sxm=—, mi355x=— |
| TDP | 400 W | 500 W | 700 W | 1000 W | 1200 W | 1400 W | 575 W | 600 W | 1400 W | 700 W | 650 W | 450 W | 275 W | 450 W | 850 W | 450 W | 250 W | 1000 W | 600 W | 700 W | 750 W | h20_96gb=1.25×, h100_sxm=1.75×, b200_sxm=2.50×, gb200=3.00×, gb300=3.50×, rtx5090=1.44×, ascend_950pr=1.50×, b300_sxm=3.50×, h800_sxm=1.75×, mi308x=1.62×, ppu_m530=1.12×, l20=0.69×, rtx4090_48gb=1.12×, ppu_m890l=2.12×, rtx4090=1.12×, rtx_pro_5000=0.62×, ppu_m890p=2.50×, rtx_pro_6000=1.50×, h200_sxm=1.75×, mi355x=1.88× |
| SM 架构版本 | 90 | 90 | 90 | 100 | 100 | 103 | 100 | 0 | 103 | 90 | 0 | 0 | 89 | 89 | 0 | 89 | 100 | 0 | 100 | 90 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 4 | 8 | 8 | 8 | 64 | 8 | 8 | 64 | 8 | 8 | 64 | 8 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 48 GB/s | 150 GB/s | 900 GB/s | 200 GB/s | 448 GB/s | 400 GB/s | 25 GB/s | 28 GB/s | 800 GB/s | 28 GB/s | 48 GB/s | 800 GB/s | 48 GB/s | 450 GB/s | 538 GB/s | h20_96gb=1.00×, h100_sxm=1.00×, b200_sxm=2.00×, gb200=2.00×, gb300=2.00×, rtx5090=0.11×, ascend_950pr=0.33×, b300_sxm=2.00×, h800_sxm=0.44×, mi308x=1.00×, ppu_m530=0.89×, l20=0.06×, rtx4090_48gb=0.06×, ppu_m890l=1.78×, rtx4090=0.06×, rtx_pro_5000=0.11×, ppu_m890p=1.78×, rtx_pro_6000=0.11×, h200_sxm=1.00×, mi355x=1.19× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | h20_96gb=1.00×, h100_sxm=1.00×, b200_sxm=2.00×, gb200=18.00×, gb300=18.00×, rtx5090=1.00×, ascend_950pr=1.00×, b300_sxm=2.00×, h800_sxm=1.00×, mi308x=1.00×, ppu_m530=8.00×, l20=1.00×, rtx4090_48gb=1.00×, ppu_m890l=16.00×, rtx4090=1.00×, rtx_pro_5000=1.00×, ppu_m890p=16.00×, rtx_pro_6000=1.00×, h200_sxm=1.00×, mi355x=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | fullmesh | nvswitch | nvswitch | fullmesh | icn_switch | pcie | pcie | icn_switch | pcie | pcie | icn_switch | pcie | nvswitch | fullmesh | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 32 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | h20_96gb=1.00×, h100_sxm=1.00×, b200_sxm=2.00×, gb200=1.00×, gb300=1.00×, rtx5090=1.00×, ascend_950pr=1.00×, b300_sxm=2.00×, h800_sxm=1.00×, mi308x=1.00×, ppu_m530=2.00×, l20=0.50×, rtx4090_48gb=0.50×, ppu_m890l=2.00×, rtx4090=0.50×, rtx_pro_5000=1.00×, ppu_m890p=2.00×, rtx_pro_6000=1.00×, h200_sxm=1.00×, mi355x=1.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | h100_sxm | b200_sxm | gb200 | gb300 | rtx5090 | ascend_950pr | b300_sxm | h800_sxm | mi308x | ppu_m530 | l20 | rtx4090_48gb | ppu_m890l | rtx4090 | rtx_pro_5000 | ppu_m890p | rtx_pro_6000 | h200_sxm | mi355x | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **28** | **16** | **12** | **41** | **46** | **70** | **2** | **10** | **69** | **12** | **41** | **14** | **3** | **3** | **22** | **1** | **10** | **35** | **13** | **28** | **69** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 224 | 128 | 96 | 328 | 2944 | 4480 | 16 | 40 | 552 | 96 | 328 | 896 | 24 | 24 | 1408 | 8 | 80 | 2240 | 104 | 224 | 552 | — |
| 单 decode step 延时(= TPOT) | 38.561 ms | 26.457 ms | 26.856 ms | 25.985 ms | 26.839 ms | 39.233 ms | 13.220 ms | 49.973 ms | 40.444 ms | 27.035 ms | 40.793 ms | 28.504 ms | 46.389 ms | 40.139 ms | 30.473 ms | 17.716 ms | 47.867 ms | 46.173 ms | 48.861 ms | 33.348 ms | 40.870 ms | h20_96gb=0.69×, h100_sxm=0.70×, b200_sxm=0.67×, gb200=0.70×, gb300=1.02×, rtx5090=0.34×, ascend_950pr=1.30×, b300_sxm=1.05×, h800_sxm=0.70×, mi308x=1.06×, ppu_m530=0.74×, l20=1.20×, rtx4090_48gb=1.04×, ppu_m890l=0.79×, rtx4090=0.46×, rtx_pro_5000=1.24×, ppu_m890p=1.20×, rtx_pro_6000=1.27×, h200_sxm=0.86×, mi355x=1.06×  (越低越好) |
| tokens/s/gpu | 726.131 | 604.749 | 446.835 | 1577.836 | 1713.920 | 1784.228 | 151.288 | 200.108 | 1706.056 | 443.872 | 1005.080 | 491.166 | 64.670 | 74.740 | 721.960 | 56.446 | 208.912 | 758.019 | 266.060 | 839.641 | 1688.274 | h20_96gb=0.83×, h100_sxm=0.62×, b200_sxm=2.17×, gb200=2.36×, gb300=2.46×, rtx5090=0.21×, ascend_950pr=0.28×, b300_sxm=2.35×, h800_sxm=0.61×, mi308x=1.38×, ppu_m530=0.68×, l20=0.09×, rtx4090_48gb=0.10×, ppu_m890l=0.99×, rtx4090=0.08×, rtx_pro_5000=0.29×, ppu_m890p=1.04×, rtx_pro_6000=0.37×, h200_sxm=1.16×, mi355x=2.33×  (越高越好) |
| Σ sol_math(SDK 口径) | 9.535 ms | 6.512 ms | 3.054 ms | 3.283 ms | 3.319 ms | 3.711 ms | 2.850 ms | 3.680 ms | 3.785 ms | 3.233 ms | 10.253 ms | 4.416 ms | 3.571 ms | 3.379 ms | 4.388 ms | 2.780 ms | 4.717 ms | 5.300 ms | 4.736 ms | 3.820 ms | 4.159 ms | h20_96gb=0.68×, h100_sxm=0.32×, b200_sxm=0.34×, gb200=0.35×, gb300=0.39×, rtx5090=0.30×, ascend_950pr=0.39×, b300_sxm=0.40×, h800_sxm=0.34×, mi308x=1.08×, ppu_m530=0.46×, l20=0.37×, rtx4090_48gb=0.35×, ppu_m890l=0.46×, rtx4090=0.29×, rtx_pro_5000=0.49×, ppu_m890p=0.56×, rtx_pro_6000=0.50×, h200_sxm=0.40×, mi355x=0.44×  (越低越好) |
| Σ sol_mem(SDK 口径) | 35.746 ms | 23.786 ms | 24.232 ms | 23.260 ms | 24.085 ms | 36.335 ms | 10.516 ms | 47.058 ms | 37.552 ms | 24.232 ms | 37.676 ms | 25.836 ms | 43.264 ms | 37.083 ms | 27.845 ms | 15.046 ms | 44.267 ms | 43.458 ms | 44.925 ms | 30.533 ms | 37.552 ms | h20_96gb=0.67×, h100_sxm=0.68×, b200_sxm=0.65×, gb200=0.67×, gb300=1.02×, rtx5090=0.29×, ascend_950pr=1.32×, b300_sxm=1.05×, h800_sxm=0.68×, mi308x=1.05×, ppu_m530=0.72×, l20=1.21×, rtx4090_48gb=1.04×, ppu_m890l=0.78×, rtx4090=0.42×, rtx_pro_5000=1.24×, ppu_m890p=1.22×, rtx_pro_6000=1.26×, h200_sxm=0.85×, mi355x=1.05×  (越低越好) |
| MFU | 24.73 % | 24.61 % | 11.37 % | 12.64 % | 12.37 % | 9.46 % | 21.56 % | 7.36 % | 9.36 % | 11.96 % | 25.13 % | 15.49 % | 7.70 % | 8.42 % | 14.40 % | 15.69 % | 9.85 % | 11.48 % | 9.69 % | 11.46 % | 10.18 % | h20_96gb=1.00×, h100_sxm=0.46×, b200_sxm=0.51×, gb200=0.50×, gb300=0.38×, rtx5090=0.87×, ascend_950pr=0.30×, b300_sxm=0.38×, h800_sxm=0.48×, mi308x=1.02×, ppu_m530=0.63×, l20=0.31×, rtx4090_48gb=0.34×, ppu_m890l=0.58×, rtx4090=0.63×, rtx_pro_5000=0.40×, ppu_m890p=0.46×, rtx_pro_6000=0.39×, h200_sxm=0.46×, mi355x=0.41×  (越高越好) |
| MBU | 92.70 % | 89.90 % | 90.23 % | 89.51 % | 89.74 % | 92.61 % | 79.55 % | 94.17 % | 92.85 % | 89.63 % | 92.36 % | 90.64 % | 93.26 % | 92.39 % | 91.38 % | 84.92 % | 92.48 % | 94.12 % | 91.94 % | 91.56 % | 91.88 % | h20_96gb=0.97×, h100_sxm=0.97×, b200_sxm=0.97×, gb200=0.97×, gb300=1.00×, rtx5090=0.86×, ascend_950pr=1.02×, b300_sxm=1.00×, h800_sxm=0.97×, mi308x=1.00×, ppu_m530=0.98×, l20=1.01×, rtx4090_48gb=1.00×, ppu_m890l=0.99×, rtx4090=0.92×, rtx_pro_5000=1.00×, ppu_m890p=1.02×, rtx_pro_6000=0.99×, h200_sxm=0.99×, mi355x=0.99×  (越高越好) |
| 显存合计 / 容量 | 140.9 / 141 GiB (✅) | 95.2 / 96 GiB (✅) | 79.9 / 80 GiB (✅) | 177.8 / 180 GiB (✅) | 184.0 / 185 GiB (✅) | 275.4 / 278 GiB (✅) | 29.3 / 32 GiB (✅) | 74.5 / 128 GiB (✅) | 284.4 / 288 GiB (✅) | 79.9 / 80 GiB (✅) | 190.4 / 192 GiB (✅) | 62.1 / 64 GiB (✅) | 45.7 / 48 GiB (✅) | 45.7 / 48 GiB (✅) | 92.6 / 96 GiB (✅) | 38.0 / 24 GiB (❌ OOM) | 59.8 / 72 GiB (✅) | 142.1 / 144 GiB (✅) | 71.2 / 96 GiB (✅) | 140.9 / 141 GiB (✅) | 284.4 / 288 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | h100_sxm | b200_sxm | gb200 | gb300 | rtx5090 | ascend_950pr | b300_sxm | h800_sxm | mi308x | ppu_m530 | l20 | rtx4090_48gb | ppu_m890l | rtx4090 | rtx_pro_5000 | ppu_m890p | rtx_pro_6000 | h200_sxm | mi355x |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=28  TPOT=38.56ms  tok/s/gpu=726.1 | max_bs=16  TPOT=26.46ms  tok/s/gpu=604.7 | max_bs=12  TPOT=26.86ms  tok/s/gpu=446.8 | max_bs=41  TPOT=25.98ms  tok/s/gpu=1577.8 | max_bs=46  TPOT=26.84ms  tok/s/gpu=1713.9 | max_bs=70  TPOT=39.23ms  tok/s/gpu=1784.2 | max_bs=2  TPOT=13.22ms  tok/s/gpu=151.3 | max_bs=10  TPOT=49.97ms  tok/s/gpu=200.1 | max_bs=69  TPOT=40.44ms  tok/s/gpu=1706.1 | max_bs=12  TPOT=27.04ms  tok/s/gpu=443.9 | max_bs=41  TPOT=40.79ms  tok/s/gpu=1005.1 | max_bs=14  TPOT=28.50ms  tok/s/gpu=491.2 | max_bs=3  TPOT=46.39ms  tok/s/gpu=64.7 | max_bs=3  TPOT=40.14ms  tok/s/gpu=74.7 | max_bs=22  TPOT=30.47ms  tok/s/gpu=722.0 | — | max_bs=10  TPOT=47.87ms  tok/s/gpu=208.9 | max_bs=35  TPOT=46.17ms  tok/s/gpu=758.0 | max_bs=13  TPOT=48.86ms  tok/s/gpu=266.1 | max_bs=28  TPOT=33.35ms  tok/s/gpu=839.6 | max_bs=69  TPOT=40.87ms  tok/s/gpu=1688.3 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | h100_sxm | b200_sxm | gb200 | gb300 | rtx5090 | ascend_950pr | b300_sxm | h800_sxm | mi308x | ppu_m530 | l20 | rtx4090_48gb | ppu_m890l | rtx4090 | rtx_pro_5000 | ppu_m890p | rtx_pro_6000 | h200_sxm | mi355x | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 27.835 ms | 15.906 ms | 14.600 ms | 20.889 ms | 23.436 ms | 35.664 ms | 4.529 ms | 25.474 ms | 35.154 ms | 14.600 ms | 31.530 ms | 23.776 ms | 14.152 ms | 12.131 ms | 26.373 ms | 4.045 ms | 30.326 ms | 41.957 ms | 33.179 ms | 23.776 ms | 35.154 ms | -11.929 ms | 0.57× |
| MoE 计算 | 6.886 ms | 6.871 ms | 8.403 ms | 1.990 ms | 0.264 ms | 0.273 ms | 4.392 ms | 19.766 ms | 2.001 ms | 8.403 ms | 5.340 ms | 0.840 ms | 24.398 ms | 20.912 ms | 0.600 ms | 6.971 ms | 11.777 ms | 0.612 ms | 9.917 ms | 5.882 ms | 2.001 ms | -0.016 ms | 1.00× |
| GEMM | 1.004 ms | 0.998 ms | 1.219 ms | 0.366 ms | 0.367 ms | 0.371 ms | 1.592 ms | 1.799 ms | 0.371 ms | 1.219 ms | 0.821 ms | 1.202 ms | 4.703 ms | 4.031 ms | 0.852 ms | 4.027 ms | 2.141 ms | 0.858 ms | 1.805 ms | 0.857 ms | 0.371 ms | -0.006 ms | 0.99× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.815 ms | 2.671 ms | 2.623 ms | 2.725 ms | 2.755 ms | 2.898 ms | 2.704 ms | 2.915 ms | 2.892 ms | 2.803 ms | 3.078 ms | 2.668 ms | 3.125 ms | 3.056 ms | 2.628 ms | 2.672 ms | 3.600 ms | 2.715 ms | 3.936 ms | 2.815 ms | 3.318 ms | -0.143 ms | 0.95× |
| Elementwise / Norm | 0.021 ms | 0.012 ms | 0.011 ms | 0.016 ms | 0.018 ms | 0.027 ms | 0.003 ms | 0.019 ms | 0.026 ms | 0.011 ms | 0.024 ms | 0.018 ms | 0.011 ms | 0.009 ms | 0.020 ms | 0.003 ms | 0.023 ms | 0.031 ms | 0.025 ms | 0.018 ms | 0.026 ms | -0.009 ms | 0.57× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **604.7**,`h20` = **726.1**,后者高 **1.20×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TPOT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 15.906  (60.1%) | 27.835  (72.2%) |
| MoE 计算 | 6.871  (26.0%) | 6.886  (17.9%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.671  (10.1%) | 2.815  (7.3%) |
| GEMM | 0.998  (3.8%) | 1.004  (2.6%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **15.91 ms**,占 60%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 15.91 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **6.87 ms**,占 26%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 6.87 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20_96gb` 耗 **2.67 ms**,占 10%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 2.67 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**28**
- **全局 batch**(DP=1 × per-DP):**28**

### 在 max_bs=28 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 38.561 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.93 |
| **tokens/s/gpu(单卡吞吐)** | **726.1** |
| tokens/s(整集群 / 单 decode worker) | 5809.0 |
| seq/s(请求速率) | 29.191 |
| seq/s/gpu | 3.6490 |

### 在 max_bs=28 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 106.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.86** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=28 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=28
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
| 单 decode step 延时(= TPOT) | **38.561 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.561 ms |
| TPOT(decode 平均每 token) | 38.561 ms |
| tokens/s/gpu | 726.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9.535 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 35.746 ms |
| MFU(Σ sol_math / 每步实测) | 24.73% |
| MBU(Σ sol_mem / 每步实测)  | 92.70% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 106.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.86** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.835 | 72.2% | 8 |
| MoE 计算 | 6.886 | 17.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.815 | 7.3% | 8 |
| GEMM | 1.004 | 2.6% | 32 |
| Elementwise / Norm | 0.021 | 0.1% | 24 |
| **合计** | **38.561** | 100.0% | 80 |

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


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**16**
- **全局 batch**(DP=1 × per-DP):**16**

### 在 max_bs=16 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 26.457 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 37.80 |
| **tokens/s/gpu(单卡吞吐)** | **604.7** |
| tokens/s(整集群 / 单 decode worker) | 4838.0 |
| seq/s(请求速率) | 24.312 |
| seq/s/gpu | 3.0390 |

### 在 max_bs=16 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 60.93 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.16** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=16 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=16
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
| 单 decode step 延时(= TPOT) | **26.457 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.457 ms |
| TPOT(decode 平均每 token) | 26.457 ms |
| tokens/s/gpu | 604.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.512 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.786 ms |
| MFU(Σ sol_math / 每步实测) | 24.61% |
| MBU(Σ sol_mem / 每步实测)  | 89.90% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 60.93 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.16** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 15.906 | 60.1% | 8 |
| MoE 计算 | 6.871 | 26.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.671 | 10.1% | 8 |
| GEMM | 0.998 | 3.8% | 32 |
| Elementwise / Norm | 0.012 | 0.0% | 24 |
| **合计** | **26.457** | 100.0% | 80 |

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


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**12**
- **全局 batch**(DP=1 × per-DP):**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 26.856 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 37.24 |
| **tokens/s/gpu(单卡吞吐)** | **446.8** |
| tokens/s(整集群 / 单 decode worker) | 3574.7 |
| seq/s(请求速率) | 17.963 |
| seq/s/gpu | 2.2450 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 45.69 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.93** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=12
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
| 单 decode step 延时(= TPOT) | **26.856 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.856 ms |
| TPOT(decode 平均每 token) | 26.856 ms |
| tokens/s/gpu | 446.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.054 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.232 ms |
| MFU(Σ sol_math / 每步实测) | 11.37% |
| MBU(Σ sol_mem / 每步实测)  | 90.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 45.69 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.93** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 14.600 | 54.4% | 8 |
| MoE 计算 | 8.403 | 31.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.623 | 9.8% | 8 |
| GEMM | 1.219 | 4.5% | 32 |
| Elementwise / Norm | 0.011 | 0.0% | 24 |
| **合计** | **26.856** | 100.0% | 80 |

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


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**41**
- **全局 batch**(DP=1 × per-DP):**41**

### 在 max_bs=41 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 25.985 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 38.48 |
| **tokens/s/gpu(单卡吞吐)** | **1577.8** |
| tokens/s(整集群 / 单 decode worker) | 12622.7 |
| seq/s(请求速率) | 63.431 |
| seq/s/gpu | 7.9290 |

### 在 max_bs=41 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 156.12 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **177.80** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=41 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=41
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
| 单 decode step 延时(= TPOT) | **25.985 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 25.985 ms |
| TPOT(decode 平均每 token) | 25.985 ms |
| tokens/s/gpu | 1577.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.283 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.260 ms |
| MFU(Σ sol_math / 每步实测) | 12.64% |
| MBU(Σ sol_mem / 每步实测)  | 89.51% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 156.12 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **177.80** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 20.889 | 80.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.725 | 10.5% | 8 |
| MoE 计算 | 1.990 | 7.7% | 8 |
| GEMM | 0.366 | 1.4% | 32 |
| Elementwise / Norm | 0.016 | 0.1% | 24 |
| **合计** | **25.985** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**46**
- **全局 batch**(DP=1 × per-DP):**46**

### 在 max_bs=46 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 26.839 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 37.26 |
| **tokens/s/gpu(单卡吞吐)** | **1713.9** |
| tokens/s(整集群 / 单 decode worker) | 109690.9 |
| seq/s(请求速率) | 551.210 |
| seq/s/gpu | 8.6130 |

### 在 max_bs=46 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 175.16 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **183.97** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=46 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=46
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
| 单 decode step 延时(= TPOT) | **26.839 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.839 ms |
| TPOT(decode 平均每 token) | 26.839 ms |
| tokens/s/gpu | 1713.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.319 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.085 ms |
| MFU(Σ sol_math / 每步实测) | 12.37% |
| MBU(Σ sol_mem / 每步实测)  | 89.74% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 175.16 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **183.97** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.436 | 87.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.755 | 10.3% | 8 |
| GEMM | 0.367 | 1.4% | 32 |
| MoE 计算 | 0.264 | 1.0% | 8 |
| Elementwise / Norm | 0.018 | 0.1% | 24 |
| **合计** | **26.839** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**70**
- **全局 batch**(DP=1 × per-DP):**70**

### 在 max_bs=70 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 39.233 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.49 |
| **tokens/s/gpu(单卡吞吐)** | **1784.2** |
| tokens/s(整集群 / 单 decode worker) | 114190.6 |
| seq/s(请求速率) | 573.822 |
| seq/s/gpu | 8.9660 |

### 在 max_bs=70 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 266.55 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **275.35** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=70 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=70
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
| 单 decode step 延时(= TPOT) | **39.233 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 39.233 ms |
| TPOT(decode 平均每 token) | 39.233 ms |
| tokens/s/gpu | 1784.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.711 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.335 ms |
| MFU(Σ sol_math / 每步实测) | 9.46% |
| MBU(Σ sol_mem / 每步实测)  | 92.61% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 266.55 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **275.35** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.664 | 90.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.898 | 7.4% | 8 |
| GEMM | 0.371 | 0.9% | 32 |
| MoE 计算 | 0.273 | 0.7% | 8 |
| Elementwise / Norm | 0.027 | 0.1% | 24 |
| **合计** | **39.233** | 100.0% | 80 |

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


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 13.220 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 75.64 |
| **tokens/s/gpu(单卡吞吐)** | **151.3** |
| tokens/s(整集群 / 单 decode worker) | 1210.3 |
| seq/s(请求速率) | 6.082 |
| seq/s/gpu | 0.7600 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 7.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **29.30** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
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
| 单 decode step 延时(= TPOT) | **13.220 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 13.220 ms |
| TPOT(decode 平均每 token) | 13.220 ms |
| tokens/s/gpu | 151.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.850 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.516 ms |
| MFU(Σ sol_math / 每步实测) | 21.56% |
| MBU(Σ sol_mem / 每步实测)  | 79.55% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 7.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **29.30** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4.529 | 34.3% | 8 |
| MoE 计算 | 4.392 | 33.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.704 | 20.5% | 8 |
| GEMM | 1.592 | 12.0% | 32 |
| Elementwise / Norm | 0.003 | 0.0% | 24 |
| **合计** | **13.220** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**10**
- **全局 batch**(DP=1 × per-DP):**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.973 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.01 |
| **tokens/s/gpu(单卡吞吐)** | **200.1** |
| tokens/s(整集群 / 单 decode worker) | 800.4 |
| seq/s(请求速率) | 4.022 |
| seq/s/gpu | 1.0060 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 32.09 |
| KV cache         | 38.08 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **74.47** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=32000, OSL=200, BS=10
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
| 单 decode step 延时(= TPOT) | **49.973 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.973 ms |
| TPOT(decode 平均每 token) | 49.973 ms |
| tokens/s/gpu | 200.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.680 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 47.058 ms |
| MFU(Σ sol_math / 每步实测) | 7.36% |
| MBU(Σ sol_mem / 每步实测)  | 94.17% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 32.09 |
| KV cache          | 38.08 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.47** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25.474 | 51.0% | 8 |
| MoE 计算 | 19.766 | 39.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.915 | 5.8% | 8 |
| GEMM | 1.799 | 3.6% | 32 |
| Elementwise / Norm | 0.019 | 0.0% | 24 |
| **合计** | **49.973** | 100.0% | 80 |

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


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**69**
- **全局 batch**(DP=1 × per-DP):**69**

### 在 max_bs=69 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.444 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.73 |
| **tokens/s/gpu(单卡吞吐)** | **1706.1** |
| tokens/s(整集群 / 单 decode worker) | 13648.5 |
| seq/s(请求速率) | 68.585 |
| seq/s/gpu | 8.5730 |

### 在 max_bs=69 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 262.74 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **284.42** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=69 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=69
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
| 单 decode step 延时(= TPOT) | **40.444 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.445 ms |
| TPOT(decode 平均每 token) | 40.444 ms |
| tokens/s/gpu | 1706.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.785 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.552 ms |
| MFU(Σ sol_math / 每步实测) | 9.36% |
| MBU(Σ sol_mem / 每步实测)  | 92.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 262.74 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **284.42** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.154 | 86.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.892 | 7.2% | 8 |
| MoE 计算 | 2.001 | 4.9% | 8 |
| GEMM | 0.371 | 0.9% | 32 |
| Elementwise / Norm | 0.026 | 0.1% | 24 |
| **合计** | **40.445** | 100.0% | 80 |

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


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**12**
- **全局 batch**(DP=1 × per-DP):**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 27.035 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 36.99 |
| **tokens/s/gpu(单卡吞吐)** | **443.9** |
| tokens/s(整集群 / 单 decode worker) | 3551.0 |
| seq/s(请求速率) | 17.844 |
| seq/s/gpu | 2.2310 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 45.69 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.93** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=12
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
| 单 decode step 延时(= TPOT) | **27.035 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 27.035 ms |
| TPOT(decode 平均每 token) | 27.035 ms |
| tokens/s/gpu | 443.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.233 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.232 ms |
| MFU(Σ sol_math / 每步实测) | 11.96% |
| MBU(Σ sol_mem / 每步实测)  | 89.63% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 45.69 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.93** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 14.600 | 54.0% | 8 |
| MoE 计算 | 8.403 | 31.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.803 | 10.4% | 8 |
| GEMM | 1.219 | 4.5% | 32 |
| Elementwise / Norm | 0.011 | 0.0% | 24 |
| **合计** | **27.035** | 100.0% | 80 |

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


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**41**
- **全局 batch**(DP=1 × per-DP):**41**

### 在 max_bs=41 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.793 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.51 |
| **tokens/s/gpu(单卡吞吐)** | **1005.1** |
| tokens/s(整集群 / 单 decode worker) | 8040.6 |
| seq/s(请求速率) | 40.405 |
| seq/s/gpu | 5.0510 |

### 在 max_bs=41 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 156.12 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **190.36** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=41 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=41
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
| 单 decode step 延时(= TPOT) | **40.793 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.793 ms |
| TPOT(decode 平均每 token) | 40.793 ms |
| tokens/s/gpu | 1005.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 10.253 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.676 ms |
| MFU(Σ sol_math / 每步实测) | 25.13% |
| MBU(Σ sol_mem / 每步实测)  | 92.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 156.12 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **190.36** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 31.530 | 77.3% | 8 |
| MoE 计算 | 5.340 | 13.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.078 | 7.5% | 8 |
| GEMM | 0.821 | 2.0% | 32 |
| Elementwise / Norm | 0.024 | 0.1% | 24 |
| **合计** | **40.793** | 100.0% | 80 |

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


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**14**
- **全局 batch**(DP=1 × per-DP):**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 28.504 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 35.08 |
| **tokens/s/gpu(单卡吞吐)** | **491.2** |
| tokens/s(整集群 / 单 decode worker) | 31434.6 |
| seq/s(请求速率) | 157.963 |
| seq/s/gpu | 2.4680 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 53.31 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **62.12** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=14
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
| 单 decode step 延时(= TPOT) | **28.504 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 28.504 ms |
| TPOT(decode 平均每 token) | 28.504 ms |
| tokens/s/gpu | 491.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.416 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 25.836 ms |
| MFU(Σ sol_math / 每步实测) | 15.49% |
| MBU(Σ sol_mem / 每步实测)  | 90.64% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 53.31 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **62.12** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.776 | 83.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.668 | 9.4% | 8 |
| GEMM | 1.202 | 4.2% | 32 |
| MoE 计算 | 0.840 | 2.9% | 8 |
| Elementwise / Norm | 0.018 | 0.1% | 24 |
| **合计** | **28.504** | 100.0% | 80 |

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


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**3**
- **全局 batch**(DP=1 × per-DP):**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 46.389 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.56 |
| **tokens/s/gpu(单卡吞吐)** | **64.7** |
| tokens/s(整集群 / 单 decode worker) | 517.4 |
| seq/s(请求速率) | 2.600 |
| seq/s/gpu | 0.3250 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 11.42 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **45.66** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=3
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
| 单 decode step 延时(= TPOT) | **46.389 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 46.389 ms |
| TPOT(decode 平均每 token) | 46.389 ms |
| tokens/s/gpu | 64.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.571 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 43.264 ms |
| MFU(Σ sol_math / 每步实测) | 7.70% |
| MBU(Σ sol_mem / 每步实测)  | 93.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 11.42 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **45.66** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 24.398 | 52.6% | 8 |
| Attention | 14.152 | 30.5% | 8 |
| GEMM | 4.703 | 10.1% | 32 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.125 | 6.7% | 8 |
| Elementwise / Norm | 0.011 | 0.0% | 24 |
| **合计** | **46.389** | 100.0% | 80 |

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


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**3**
- **全局 batch**(DP=1 × per-DP):**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.139 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.91 |
| **tokens/s/gpu(单卡吞吐)** | **74.7** |
| tokens/s(整集群 / 单 decode worker) | 597.9 |
| seq/s(请求速率) | 3.005 |
| seq/s/gpu | 0.3760 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 11.42 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **45.66** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=3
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
| 单 decode step 延时(= TPOT) | **40.139 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.140 ms |
| TPOT(decode 平均每 token) | 40.139 ms |
| tokens/s/gpu | 74.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.379 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.083 ms |
| MFU(Σ sol_math / 每步实测) | 8.42% |
| MBU(Σ sol_mem / 每步实测)  | 92.39% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 11.42 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **45.66** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 20.912 | 52.1% | 8 |
| Attention | 12.131 | 30.2% | 8 |
| GEMM | 4.031 | 10.0% | 32 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.056 | 7.6% | 8 |
| Elementwise / Norm | 0.009 | 0.0% | 24 |
| **合计** | **40.140** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**22**
- **全局 batch**(DP=1 × per-DP):**22**

### 在 max_bs=22 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.473 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.82 |
| **tokens/s/gpu(单卡吞吐)** | **722.0** |
| tokens/s(整集群 / 单 decode worker) | 46205.4 |
| seq/s(请求速率) | 232.188 |
| seq/s/gpu | 3.6280 |

### 在 max_bs=22 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 83.77 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **92.58** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=22 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=22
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
| 单 decode step 延时(= TPOT) | **30.473 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.473 ms |
| TPOT(decode 平均每 token) | 30.473 ms |
| tokens/s/gpu | 722.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.388 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 27.845 ms |
| MFU(Σ sol_math / 每步实测) | 14.40% |
| MBU(Σ sol_mem / 每步实测)  | 91.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 83.77 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.58** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26.373 | 86.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.628 | 8.6% | 8 |
| GEMM | 0.852 | 2.8% | 32 |
| MoE 计算 | 0.600 | 2.0% | 8 |
| Elementwise / Norm | 0.020 | 0.1% | 24 |
| **合计** | **30.473** | 100.0% | 80 |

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


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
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
| 单 decode step 延时(= TPOT) | **17.716 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 17.718 ms |
| TPOT(decode 平均每 token) | 17.716 ms |
| tokens/s/gpu | 56.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.780 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.046 ms |
| MFU(Σ sol_math / 每步实测) | 15.69% |
| MBU(Σ sol_mem / 每步实测)  | 84.92% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 3.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **38.04** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.971 | 39.3% | 7 |
| Attention | 4.045 | 22.8% | 7 |
| GEMM | 4.027 | 22.7% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.672 | 15.1% | 7 |
| Elementwise / Norm | 0.003 | 0.0% | 21 |
| **合计** | **17.718** | 100.0% | 70 |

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

- **每个 DP rank 最大 batch**:**10**
- **全局 batch**(DP=1 × per-DP):**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.867 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.89 |
| **tokens/s/gpu(单卡吞吐)** | **208.9** |
| tokens/s(整集群 / 单 decode worker) | 1671.3 |
| seq/s(请求速率) | 8.398 |
| seq/s/gpu | 1.0500 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 38.08 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **59.76** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=10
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
| 单 decode step 延时(= TPOT) | **47.867 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.867 ms |
| TPOT(decode 平均每 token) | 47.867 ms |
| tokens/s/gpu | 208.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.717 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 44.267 ms |
| MFU(Σ sol_math / 每步实测) | 9.85% |
| MBU(Σ sol_mem / 每步实测)  | 92.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 38.08 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.76** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30.326 | 63.4% | 8 |
| MoE 计算 | 11.777 | 24.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.600 | 7.5% | 8 |
| GEMM | 2.141 | 4.5% | 32 |
| Elementwise / Norm | 0.023 | 0.0% | 24 |
| **合计** | **47.867** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**35**
- **全局 batch**(DP=1 × per-DP):**35**

### 在 max_bs=35 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 46.173 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.66 |
| **tokens/s/gpu(单卡吞吐)** | **758.0** |
| tokens/s(整集群 / 单 decode worker) | 48513.2 |
| seq/s(请求速率) | 243.785 |
| seq/s/gpu | 3.8090 |

### 在 max_bs=35 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 133.27 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **142.08** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=35 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=35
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
| 单 decode step 延时(= TPOT) | **46.173 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 46.174 ms |
| TPOT(decode 平均每 token) | 46.173 ms |
| tokens/s/gpu | 758.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.300 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 43.458 ms |
| MFU(Σ sol_math / 每步实测) | 11.48% |
| MBU(Σ sol_mem / 每步实测)  | 94.12% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 133.27 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **142.08** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 41.957 | 90.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.715 | 5.9% | 8 |
| GEMM | 0.858 | 1.9% | 32 |
| MoE 计算 | 0.612 | 1.3% | 8 |
| Elementwise / Norm | 0.031 | 0.1% | 24 |
| **合计** | **46.174** | 100.0% | 80 |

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


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**13**
- **全局 batch**(DP=1 × per-DP):**13**

### 在 max_bs=13 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.861 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.47 |
| **tokens/s/gpu(单卡吞吐)** | **266.1** |
| tokens/s(整集群 / 单 decode worker) | 2128.5 |
| seq/s(请求速率) | 10.696 |
| seq/s/gpu | 1.3370 |

### 在 max_bs=13 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 49.50 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **71.18** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=13 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=13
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
| 单 decode step 延时(= TPOT) | **48.861 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.862 ms |
| TPOT(decode 平均每 token) | 48.861 ms |
| tokens/s/gpu | 266.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.736 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 44.925 ms |
| MFU(Σ sol_math / 每步实测) | 9.69% |
| MBU(Σ sol_mem / 每步实测)  | 91.94% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 49.50 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **71.18** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 33.179 | 67.9% | 8 |
| MoE 计算 | 9.917 | 20.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.936 | 8.1% | 8 |
| GEMM | 1.805 | 3.7% | 32 |
| Elementwise / Norm | 0.025 | 0.1% | 24 |
| **合计** | **48.862** | 100.0% | 80 |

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


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**28**
- **全局 batch**(DP=1 × per-DP):**28**

### 在 max_bs=28 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 33.348 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 29.99 |
| **tokens/s/gpu(单卡吞吐)** | **839.6** |
| tokens/s(整集群 / 单 decode worker) | 6717.1 |
| seq/s(请求速率) | 33.754 |
| seq/s/gpu | 4.2190 |

### 在 max_bs=28 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 106.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.86** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=28 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=28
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
| 单 decode step 延时(= TPOT) | **33.348 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 33.348 ms |
| TPOT(decode 平均每 token) | 33.348 ms |
| tokens/s/gpu | 839.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.820 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.533 ms |
| MFU(Σ sol_math / 每步实测) | 11.46% |
| MBU(Σ sol_mem / 每步实测)  | 91.56% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 106.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.86** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.776 | 71.3% | 8 |
| MoE 计算 | 5.882 | 17.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.815 | 8.4% | 8 |
| GEMM | 0.857 | 2.6% | 32 |
| Elementwise / Norm | 0.018 | 0.1% | 24 |
| **合计** | **33.348** | 100.0% | 80 |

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


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**69**
- **全局 batch**(DP=1 × per-DP):**69**

### 在 max_bs=69 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.870 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.47 |
| **tokens/s/gpu(单卡吞吐)** | **1688.3** |
| tokens/s(整集群 / 单 decode worker) | 13506.2 |
| seq/s(请求速率) | 67.870 |
| seq/s/gpu | 8.4840 |

### 在 max_bs=69 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 262.74 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **284.42** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=69 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=69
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
| 单 decode step 延时(= TPOT) | **40.870 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.871 ms |
| TPOT(decode 平均每 token) | 40.870 ms |
| tokens/s/gpu | 1688.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.159 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.552 ms |
| MFU(Σ sol_math / 每步实测) | 10.18% |
| MBU(Σ sol_mem / 每步实测)  | 91.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 262.74 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **284.42** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.154 | 86.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.318 | 8.1% | 8 |
| MoE 计算 | 2.001 | 4.9% | 8 |
| GEMM | 0.371 | 0.9% | 32 |
| Elementwise / Norm | 0.026 | 0.1% | 24 |
| **合计** | **40.871** | 100.0% | 80 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | h20_96gb | h20 | b200_sxm | l20 | h200_sxm | ascend_950pr | mi308x | b300_sxm | rtx4090_48gb | h100_sxm | gb300 | rtx5090 | rtx4090 | h800_sxm | gb200 | mi355x | rtx_pro_5000 | ppu_m530 | rtx_pro_6000 | ppu_m890l | ppu_m890p | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 141 GiB | 180 GiB | 48 GiB | 141 GiB | 128 GiB | 192 GiB | 288 GiB | 48 GiB | 80 GiB | 278 GiB | 32 GiB | 24 GiB | 80 GiB | 185 GiB | 288 GiB | 72 GiB | 64 GiB | 96 GiB | 96 GiB | 144 GiB | h20=1.47×, b200_sxm=1.88×, l20=0.50×, h200_sxm=1.47×, ascend_950pr=1.33×, mi308x=2.00×, b300_sxm=3.00×, rtx4090_48gb=0.50×, h100_sxm=0.83×, gb300=2.89×, rtx5090=0.33×, rtx4090=0.25×, h800_sxm=0.83×, gb200=1.93×, mi355x=3.00×, rtx_pro_5000=0.75×, ppu_m530=0.67×, rtx_pro_6000=1.00×, ppu_m890l=1.00×, ppu_m890p=1.50× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 0.9 TB/s | 4.8 TB/s | 1.6 TB/s | 5.3 TB/s | 8.0 TB/s | 1.0 TB/s | 3.4 TB/s | 8.0 TB/s | 1.8 TB/s | 1.0 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 1.3 TB/s | 2.4 TB/s | 1.6 TB/s | 3.4 TB/s | 3.4 TB/s | h20=1.00×, b200_sxm=1.95×, l20=0.21×, h200_sxm=1.17×, ascend_950pr=0.39×, mi308x=1.29×, b300_sxm=1.95×, rtx4090_48gb=0.25×, h100_sxm=0.82×, gb300=1.95×, rtx5090=0.44×, rtx4090=0.25×, h800_sxm=0.82×, gb200=1.95×, mi355x=1.95×, rtx_pro_5000=0.33×, ppu_m530=0.59×, rtx_pro_6000=0.39×, ppu_m890l=0.83×, ppu_m890p=0.83× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 239 TFLOPS | 989 TFLOPS | 425 TFLOPS | 203 TFLOPS | 2250 TFLOPS | 330 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 419 TFLOPS | 330 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 2517 TFLOPS | 274 TFLOPS | 246 TFLOPS | 468 TFLOPS | 383 TFLOPS | 415 TFLOPS | h20=1.00×, b200_sxm=15.20×, l20=1.61×, h200_sxm=6.68×, ascend_950pr=2.87×, mi308x=1.37×, b300_sxm=15.20×, rtx4090_48gb=2.23×, h100_sxm=6.68×, gb300=16.89×, rtx5090=2.83×, rtx4090=2.23×, h800_sxm=6.68×, gb200=16.89×, mi355x=17.00×, rtx_pro_5000=1.85×, ppu_m530=1.66×, rtx_pro_6000=3.16×, ppu_m890l=2.59×, ppu_m890p=2.80× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 478 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 406 TFLOPS | 4500 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 838 TFLOPS | 661 TFLOPS | 1979 TFLOPS | 5000 TFLOPS | 5033 TFLOPS | 549 TFLOPS | 491 TFLOPS | 1000 TFLOPS | 766 TFLOPS | 830 TFLOPS | h20=1.00×, b200_sxm=15.20×, l20=1.61×, h200_sxm=6.68×, ascend_950pr=2.70×, mi308x=1.37×, b300_sxm=15.20×, rtx4090_48gb=2.23×, h100_sxm=6.68×, gb300=16.89×, rtx5090=2.83×, rtx4090=2.23×, h800_sxm=6.69×, gb200=16.89×, mi355x=17.00×, rtx_pro_5000=1.85×, ppu_m530=1.66×, rtx_pro_6000=3.38×, ppu_m890l=2.59×, ppu_m890p=2.80× |
| FP4 TFLOPS | — | — | 9000 TFLOPS | — | — | 1600 TFLOPS | — | 13125 TFLOPS | — | — | 15000 TFLOPS | 1678 TFLOPS | — | — | 10000 TFLOPS | 10066 TFLOPS | 1098 TFLOPS | 982 TFLOPS | 2000 TFLOPS | 1532 TFLOPS | 1660 TFLOPS | h20=—, b200_sxm=—, l20=—, h200_sxm=—, ascend_950pr=—, mi308x=—, b300_sxm=—, rtx4090_48gb=—, h100_sxm=—, gb300=—, rtx5090=—, rtx4090=—, h800_sxm=—, gb200=—, mi355x=—, rtx_pro_5000=—, ppu_m530=—, rtx_pro_6000=—, ppu_m890l=—, ppu_m890p=— |
| TDP | 500 W | 400 W | 1000 W | 275 W | 700 W | 600 W | 650 W | 1400 W | 450 W | 700 W | 1400 W | 575 W | 450 W | 700 W | 1200 W | 750 W | 250 W | 450 W | 600 W | 850 W | 1000 W | h20=0.80×, b200_sxm=2.00×, l20=0.55×, h200_sxm=1.40×, ascend_950pr=1.20×, mi308x=1.30×, b300_sxm=2.80×, rtx4090_48gb=0.90×, h100_sxm=1.40×, gb300=2.80×, rtx5090=1.15×, rtx4090=0.90×, h800_sxm=1.40×, gb200=2.40×, mi355x=1.50×, rtx_pro_5000=0.50×, ppu_m530=0.90×, rtx_pro_6000=1.20×, ppu_m890l=1.70×, ppu_m890p=2.00× |
| SM 架构版本 | 90 | 90 | 100 | 89 | 90 | 0 | 0 | 103 | 89 | 90 | 103 | 100 | 89 | 90 | 100 | 0 | 100 | 0 | 100 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 4 | 8 | 8 | 64 | 8 | 64 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 25 GB/s | 450 GB/s | 150 GB/s | 448 GB/s | 900 GB/s | 28 GB/s | 450 GB/s | 900 GB/s | 48 GB/s | 28 GB/s | 200 GB/s | 900 GB/s | 538 GB/s | 48 GB/s | 400 GB/s | 48 GB/s | 800 GB/s | 800 GB/s | h20=1.00×, b200_sxm=2.00×, l20=0.06×, h200_sxm=1.00×, ascend_950pr=0.33×, mi308x=1.00×, b300_sxm=2.00×, rtx4090_48gb=0.06×, h100_sxm=1.00×, gb300=2.00×, rtx5090=0.11×, rtx4090=0.06×, h800_sxm=0.44×, gb200=2.00×, mi355x=1.19×, rtx_pro_5000=0.11×, ppu_m530=0.89×, rtx_pro_6000=0.11×, ppu_m890l=1.78×, ppu_m890p=1.78× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 800 GB/s | 800 GB/s | h20=1.00×, b200_sxm=2.00×, l20=1.00×, h200_sxm=1.00×, ascend_950pr=1.00×, mi308x=1.00×, b300_sxm=2.00×, rtx4090_48gb=1.00×, h100_sxm=1.00×, gb300=18.00×, rtx5090=1.00×, rtx4090=1.00×, h800_sxm=1.00×, gb200=18.00×, mi355x=1.00×, rtx_pro_5000=1.00×, ppu_m530=8.00×, rtx_pro_6000=1.00×, ppu_m890l=16.00×, ppu_m890p=16.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | pcie | nvswitch | fullmesh | fullmesh | nvswitch | pcie | nvswitch | nvswitch | pcie | pcie | nvswitch | nvswitch | fullmesh | pcie | icn_switch | pcie | icn_switch | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | h20=1.00×, b200_sxm=2.00×, l20=0.50×, h200_sxm=1.00×, ascend_950pr=1.00×, mi308x=1.00×, b300_sxm=2.00×, rtx4090_48gb=0.50×, h100_sxm=1.00×, gb300=1.00×, rtx5090=1.00×, rtx4090=0.50×, h800_sxm=1.00×, gb200=1.00×, mi355x=1.00×, rtx_pro_5000=1.00×, ppu_m530=2.00×, rtx_pro_6000=1.00×, ppu_m890l=2.00×, ppu_m890p=2.00× |

## 端到端对比

| 指标 | h20_96gb | h20 | b200_sxm | l20 | h200_sxm | ascend_950pr | mi308x | b300_sxm | rtx4090_48gb | h100_sxm | gb300 | rtx5090 | rtx4090 | h800_sxm | gb200 | mi355x | rtx_pro_5000 | ppu_m530 | rtx_pro_6000 | ppu_m890l | ppu_m890p | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **8** | **14** | **20** | **1** | **14** | **6** | **20** | **35** | **1** | **6** | **35** | **1** | **1** | **6** | **23** | **35** | **5** | **7** | **6** | **11** | **17** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 64 | 112 | 160 | 8 | 112 | 24 | 160 | 280 | 8 | 48 | 2240 | 8 | 8 | 48 | 1472 | 280 | 40 | 448 | 48 | 704 | 1088 | — |
| 单 decode step 延时(= TPOT) | 26.317 ms | 38.315 ms | 25.299 ms | 24.950 ms | 33.113 ms | 49.891 ms | 39.589 ms | 40.663 ms | 21.747 ms | 26.743 ms | 38.935 ms | 10.902 ms | 21.747 ms | 26.832 ms | 26.644 ms | 40.879 ms | 47.232 ms | 28.351 ms | 45.444 ms | 30.333 ms | 44.750 ms | h20=1.46×, b200_sxm=0.96×, l20=0.95×, h200_sxm=1.26×, ascend_950pr=1.90×, mi308x=1.50×, b300_sxm=1.55×, rtx4090_48gb=0.83×, h100_sxm=1.02×, gb300=1.48×, rtx5090=0.41×, rtx4090=0.83×, h800_sxm=1.02×, gb200=1.01×, mi355x=1.55×, rtx_pro_5000=1.79×, ppu_m530=1.08×, rtx_pro_6000=1.73×, ppu_m890l=1.15×, ppu_m890p=1.70×  (越低越好) |
| tokens/s/gpu | 303.990 | 365.397 | 790.556 | 40.081 | 422.794 | 120.263 | 505.191 | 860.729 | 45.982 | 224.361 | 898.927 | 91.723 | 45.983 | 223.612 | 863.245 | 856.179 | 105.861 | 246.908 | 132.030 | 362.636 | 379.887 | h20=1.20×, b200_sxm=2.60×, l20=0.13×, h200_sxm=1.39×, ascend_950pr=0.40×, mi308x=1.66×, b300_sxm=2.83×, rtx4090_48gb=0.15×, h100_sxm=0.74×, gb300=2.96×, rtx5090=0.30×, rtx4090=0.15×, h800_sxm=0.74×, gb200=2.84×, mi355x=2.82×, rtx_pro_5000=0.35×, ppu_m530=0.81×, rtx_pro_6000=0.43×, ppu_m890l=1.19×, ppu_m890p=1.25×  (越高越好) |
| Σ sol_math(SDK 口径) | 5.814 ms | 8.314 ms | 3.089 ms | 2.946 ms | 3.495 ms | 3.565 ms | 8.673 ms | 3.521 ms | 2.853 ms | 2.915 ms | 3.437 ms | 2.723 ms | 2.853 ms | 3.005 ms | 3.124 ms | 3.671 ms | 4.043 ms | 4.143 ms | 3.814 ms | 4.134 ms | 4.848 ms | h20=1.43×, b200_sxm=0.53×, l20=0.51×, h200_sxm=0.60×, ascend_950pr=0.61×, mi308x=1.49×, b300_sxm=0.61×, rtx4090_48gb=0.49×, h100_sxm=0.50×, gb300=0.59×, rtx5090=0.47×, rtx4090=0.49×, h800_sxm=0.52×, gb200=0.54×, mi355x=0.63×, rtx_pro_5000=0.70×, ppu_m530=0.71×, rtx_pro_6000=0.66×, ppu_m890l=0.71×, ppu_m890p=0.83×  (越低越好) |
| Σ sol_mem(SDK 口径) | 23.741 ms | 35.667 ms | 22.699 ms | 22.255 ms | 30.466 ms | 47.150 ms | 36.818 ms | 37.974 ms | 19.075 ms | 24.191 ms | 36.246 ms | 8.310 ms | 19.077 ms | 24.191 ms | 24.026 ms | 37.974 ms | 44.192 ms | 25.777 ms | 42.292 ms | 27.780 ms | 42.156 ms | h20=1.50×, b200_sxm=0.96×, l20=0.94×, h200_sxm=1.28×, ascend_950pr=1.99×, mi308x=1.55×, b300_sxm=1.60×, rtx4090_48gb=0.80×, h100_sxm=1.02×, gb300=1.53×, rtx5090=0.35×, rtx4090=0.80×, h800_sxm=1.02×, gb200=1.01×, mi355x=1.60×, rtx_pro_5000=1.86×, ppu_m530=1.09×, rtx_pro_6000=1.78×, ppu_m890l=1.17×, ppu_m890p=1.78×  (越低越好) |
| MFU | 22.09 % | 21.70 % | 12.21 % | 11.81 % | 10.56 % | 7.15 % | 21.91 % | 8.66 % | 13.12 % | 10.90 % | 8.83 % | 24.98 % | 13.12 % | 11.20 % | 11.72 % | 8.98 % | 8.56 % | 14.61 % | 8.39 % | 13.63 % | 10.83 % | h20=0.98×, b200_sxm=0.55×, l20=0.53×, h200_sxm=0.48×, ascend_950pr=0.32×, mi308x=0.99×, b300_sxm=0.39×, rtx4090_48gb=0.59×, h100_sxm=0.49×, gb300=0.40×, rtx5090=1.13×, rtx4090=0.59×, h800_sxm=0.51×, gb200=0.53×, mi355x=0.41×, rtx_pro_5000=0.39×, ppu_m530=0.66×, rtx_pro_6000=0.38×, ppu_m890l=0.62×, ppu_m890p=0.49×  (越高越好) |
| MBU | 90.21 % | 93.09 % | 89.72 % | 89.20 % | 92.01 % | 94.51 % | 93.00 % | 93.39 % | 87.71 % | 90.46 % | 93.09 % | 76.23 % | 87.71 % | 90.16 % | 90.18 % | 92.89 % | 93.56 % | 90.92 % | 93.06 % | 91.58 % | 94.20 % | h20=1.03×, b200_sxm=0.99×, l20=0.99×, h200_sxm=1.02×, ascend_950pr=1.05×, mi308x=1.03×, b300_sxm=1.04×, rtx4090_48gb=0.97×, h100_sxm=1.00×, gb300=1.03×, rtx5090=0.84×, rtx4090=0.97×, h800_sxm=1.00×, gb200=1.00×, mi355x=1.03×, rtx_pro_5000=1.04×, ppu_m530=1.01×, rtx_pro_6000=1.03×, ppu_m890l=1.02×, ppu_m890p=1.04×  (越高越好) |
| 显存合计 / 容量 | 95.0 / 96 GiB (✅) | 140.5 / 141 GiB (✅) | 173.5 / 180 GiB (✅) | 41.8 / 48 GiB (✅) | 140.5 / 141 GiB (✅) | 81.9 / 128 GiB (✅) | 186.1 / 192 GiB (✅) | 287.4 / 288 GiB (✅) | 41.8 / 48 GiB (✅) | 79.8 / 80 GiB (✅) | 274.5 / 278 GiB (✅) | 29.3 / 32 GiB (✅) | 41.8 / 24 GiB (❌ OOM) | 79.8 / 80 GiB (✅) | 183.4 / 185 GiB (✅) | 287.4 / 288 GiB (✅) | 59.6 / 72 GiB (✅) | 62.0 / 64 GiB (✅) | 67.2 / 96 GiB (✅) | 92.3 / 96 GiB (✅) | 137.9 / 144 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20_96gb | h20 | b200_sxm | l20 | h200_sxm | ascend_950pr | mi308x | b300_sxm | rtx4090_48gb | h100_sxm | gb300 | rtx5090 | rtx4090 | h800_sxm | gb200 | mi355x | rtx_pro_5000 | ppu_m530 | rtx_pro_6000 | ppu_m890l | ppu_m890p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=8  TPOT=26.32ms  tok/s/gpu=304.0 | max_bs=14  TPOT=38.31ms  tok/s/gpu=365.4 | max_bs=20  TPOT=25.30ms  tok/s/gpu=790.6 | max_bs=1  TPOT=24.95ms  tok/s/gpu=40.1 | max_bs=14  TPOT=33.11ms  tok/s/gpu=422.8 | max_bs=6  TPOT=49.89ms  tok/s/gpu=120.3 | max_bs=20  TPOT=39.59ms  tok/s/gpu=505.2 | max_bs=35  TPOT=40.66ms  tok/s/gpu=860.7 | max_bs=1  TPOT=21.75ms  tok/s/gpu=46.0 | max_bs=6  TPOT=26.74ms  tok/s/gpu=224.4 | max_bs=35  TPOT=38.94ms  tok/s/gpu=898.9 | max_bs=1  TPOT=10.90ms  tok/s/gpu=91.7 | — | max_bs=6  TPOT=26.83ms  tok/s/gpu=223.6 | max_bs=23  TPOT=26.64ms  tok/s/gpu=863.2 | max_bs=35  TPOT=40.88ms  tok/s/gpu=856.2 | max_bs=5  TPOT=47.23ms  tok/s/gpu=105.9 | max_bs=7  TPOT=28.35ms  tok/s/gpu=246.9 | max_bs=6  TPOT=45.44ms  tok/s/gpu=132.0 | max_bs=11  TPOT=30.33ms  tok/s/gpu=362.6 | max_bs=17  TPOT=44.75ms  tok/s/gpu=379.9 |

## 大类耗时对比

| 算子大类 | h20_96gb | h20 | b200_sxm | l20 | h200_sxm | ascend_950pr | mi308x | b300_sxm | rtx4090_48gb | h100_sxm | gb300 | rtx5090 | rtx4090 | h800_sxm | gb200 | mi355x | rtx_pro_5000 | ppu_m530 | rtx_pro_6000 | ppu_m890l | ppu_m890p | 差值(vs h20_96gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 15.881 ms | 27.792 ms | 20.348 ms | 9.420 ms | 23.739 ms | 30.522 ms | 30.714 ms | 35.609 ms | 8.075 ms | 14.577 ms | 35.609 ms | 4.522 ms | 8.076 ms | 14.577 ms | 23.400 ms | 35.609 ms | 30.279 ms | 23.739 ms | 30.579 ms | 26.332 ms | 40.695 ms | +11.911 ms | 1.75× |
| MoE 计算 | 6.860 ms | 6.868 ms | 1.982 ms | 8.133 ms | 5.867 ms | 14.822 ms | 5.319 ms | 1.988 ms | 6.971 ms | 8.393 ms | 0.260 ms | 2.196 ms | 6.971 ms | 8.393 ms | 0.255 ms | 1.988 ms | 11.766 ms | 0.832 ms | 9.903 ms | 0.591 ms | 0.596 ms | +0.008 ms | 1.00× |
| GEMM | 0.994 ms | 0.997 ms | 0.362 ms | 4.698 ms | 0.851 ms | 1.795 ms | 0.773 ms | 0.365 ms | 4.027 ms | 1.215 ms | 0.365 ms | 1.591 ms | 4.027 ms | 1.215 ms | 0.362 ms | 0.365 ms | 2.136 ms | 1.197 ms | 1.798 ms | 0.847 ms | 0.850 ms | +0.003 ms | 1.00× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.576 ms | 2.647 ms | 2.600 ms | 2.695 ms | 2.647 ms | 2.741 ms | 2.772 ms | 2.689 ms | 2.672 ms | 2.552 ms | 2.689 ms | 2.592 ms | 2.672 ms | 2.641 ms | 2.617 ms | 2.905 ms | 3.040 ms | 2.574 ms | 3.152 ms | 2.554 ms | 2.594 ms | +0.072 ms | 1.03× |
| Elementwise / Norm | 0.006 ms | 0.010 ms | 0.008 ms | 0.004 ms | 0.009 ms | 0.011 ms | 0.012 ms | 0.013 ms | 0.003 ms | 0.005 ms | 0.013 ms | 0.002 ms | 0.003 ms | 0.005 ms | 0.009 ms | 0.013 ms | 0.011 ms | 0.009 ms | 0.011 ms | 0.010 ms | 0.015 ms | +0.004 ms | 1.75× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **304.0**,`h20` = **365.4**,后者高 **1.20×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TPOT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 15.881  (60.3%) | 27.792  (72.5%) |
| MoE 计算 | 6.860  (26.1%) | 6.868  (17.9%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.576  (9.8%) | 2.647  (6.9%) |
| GEMM | 0.994  (3.8%) | 0.997  (2.6%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **15.88 ms**,占 60%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 15.88 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **6.86 ms**,占 26%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 6.86 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20_96gb` 耗 **2.58 ms**,占 10%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 2.58 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**8**
- **全局 batch**(DP=1 × per-DP):**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 26.317 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 38.00 |
| **tokens/s/gpu(单卡吞吐)** | **304.0** |
| tokens/s(整集群 / 单 decode worker) | 2431.9 |
| seq/s(请求速率) | 12.221 |
| seq/s/gpu | 1.5280 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 60.74 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.97** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=8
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
| 单 decode step 延时(= TPOT) | **26.317 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.317 ms |
| TPOT(decode 平均每 token) | 26.317 ms |
| tokens/s/gpu | 304.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.814 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.741 ms |
| MFU(Σ sol_math / 每步实测) | 22.09% |
| MBU(Σ sol_mem / 每步实测)  | 90.21% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 60.74 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.97** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 15.881 | 60.3% | 8 |
| MoE 计算 | 6.860 | 26.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.576 | 9.8% | 8 |
| GEMM | 0.994 | 3.8% | 32 |
| Elementwise / Norm | 0.006 | 0.0% | 24 |
| **合计** | **26.317** | 100.0% | 80 |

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


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**14**
- **全局 batch**(DP=1 × per-DP):**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 38.315 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.10 |
| **tokens/s/gpu(单卡吞吐)** | **365.4** |
| tokens/s(整集群 / 单 decode worker) | 2923.2 |
| seq/s(请求速率) | 14.689 |
| seq/s/gpu | 1.8360 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 106.29 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.52** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=14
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
| 单 decode step 延时(= TPOT) | **38.315 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.315 ms |
| TPOT(decode 平均每 token) | 38.315 ms |
| tokens/s/gpu | 365.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.314 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 35.667 ms |
| MFU(Σ sol_math / 每步实测) | 21.70% |
| MBU(Σ sol_mem / 每步实测)  | 93.09% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 106.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.52** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 27.792 | 72.5% | 8 |
| MoE 计算 | 6.868 | 17.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.647 | 6.9% | 8 |
| GEMM | 0.997 | 2.6% | 32 |
| Elementwise / Norm | 0.010 | 0.0% | 24 |
| **合计** | **38.315** | 100.0% | 80 |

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


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**20**
- **全局 batch**(DP=1 × per-DP):**20**

### 在 max_bs=20 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 25.299 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 39.53 |
| **tokens/s/gpu(单卡吞吐)** | **790.6** |
| tokens/s(整集群 / 单 decode worker) | 6324.5 |
| seq/s(请求速率) | 31.781 |
| seq/s/gpu | 3.9730 |

### 在 max_bs=20 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 151.84 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **173.52** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=20 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=20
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
| 单 decode step 延时(= TPOT) | **25.299 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 25.299 ms |
| TPOT(decode 平均每 token) | 25.299 ms |
| tokens/s/gpu | 790.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.089 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.699 ms |
| MFU(Σ sol_math / 每步实测) | 12.21% |
| MBU(Σ sol_mem / 每步实测)  | 89.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 151.84 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **173.52** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 20.348 | 80.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.600 | 10.3% | 8 |
| MoE 计算 | 1.982 | 7.8% | 8 |
| GEMM | 0.362 | 1.4% | 32 |
| Elementwise / Norm | 0.008 | 0.0% | 24 |
| **合计** | **25.299** | 100.0% | 80 |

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


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 24.950 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 40.08 |
| **tokens/s/gpu(单卡吞吐)** | **40.1** |
| tokens/s(整集群 / 单 decode worker) | 320.6 |
| seq/s(请求速率) | 1.611 |
| seq/s/gpu | 0.2010 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 7.59 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **41.83** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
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
| 单 decode step 延时(= TPOT) | **24.950 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 24.950 ms |
| TPOT(decode 平均每 token) | 24.950 ms |
| tokens/s/gpu | 40.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.946 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.255 ms |
| MFU(Σ sol_math / 每步实测) | 11.81% |
| MBU(Σ sol_mem / 每步实测)  | 89.20% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.59 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.83** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 9.420 | 37.8% | 8 |
| MoE 计算 | 8.133 | 32.6% | 8 |
| GEMM | 4.698 | 18.8% | 32 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.695 | 10.8% | 8 |
| Elementwise / Norm | 0.004 | 0.0% | 24 |
| **合计** | **24.950** | 100.0% | 80 |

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


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**14**
- **全局 batch**(DP=1 × per-DP):**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 33.113 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 30.20 |
| **tokens/s/gpu(单卡吞吐)** | **422.8** |
| tokens/s(整集群 / 单 decode worker) | 3382.4 |
| seq/s(请求速率) | 16.997 |
| seq/s/gpu | 2.1250 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 106.29 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.52** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=14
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
| 单 decode step 延时(= TPOT) | **33.113 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 33.113 ms |
| TPOT(decode 平均每 token) | 33.113 ms |
| tokens/s/gpu | 422.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.495 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.466 ms |
| MFU(Σ sol_math / 每步实测) | 10.56% |
| MBU(Σ sol_mem / 每步实测)  | 92.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 106.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.52** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.739 | 71.7% | 8 |
| MoE 计算 | 5.867 | 17.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.647 | 8.0% | 8 |
| GEMM | 0.851 | 2.6% | 32 |
| Elementwise / Norm | 0.009 | 0.0% | 24 |
| **合计** | **33.113** | 100.0% | 80 |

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


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**6**
- **全局 batch**(DP=1 × per-DP):**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.891 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.04 |
| **tokens/s/gpu(单卡吞吐)** | **120.3** |
| tokens/s(整集群 / 单 decode worker) | 481.1 |
| seq/s(请求速率) | 2.417 |
| seq/s/gpu | 0.6040 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 32.09 |
| KV cache         | 45.55 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **81.94** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=64000, OSL=200, BS=6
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
| 单 decode step 延时(= TPOT) | **49.891 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.891 ms |
| TPOT(decode 平均每 token) | 49.891 ms |
| tokens/s/gpu | 120.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.565 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 47.150 ms |
| MFU(Σ sol_math / 每步实测) | 7.15% |
| MBU(Σ sol_mem / 每步实测)  | 94.51% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 32.09 |
| KV cache          | 45.55 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **81.94** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30.522 | 61.2% | 8 |
| MoE 计算 | 14.822 | 29.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.741 | 5.5% | 8 |
| GEMM | 1.795 | 3.6% | 32 |
| Elementwise / Norm | 0.011 | 0.0% | 24 |
| **合计** | **49.891** | 100.0% | 80 |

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


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**20**
- **全局 batch**(DP=1 × per-DP):**20**

### 在 max_bs=20 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 39.589 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.26 |
| **tokens/s/gpu(单卡吞吐)** | **505.2** |
| tokens/s(整集群 / 单 decode worker) | 4041.5 |
| seq/s(请求速率) | 20.309 |
| seq/s/gpu | 2.5390 |

### 在 max_bs=20 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 151.84 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **186.08** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=20 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=20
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
| 单 decode step 延时(= TPOT) | **39.589 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 39.589 ms |
| TPOT(decode 平均每 token) | 39.589 ms |
| tokens/s/gpu | 505.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.673 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.818 ms |
| MFU(Σ sol_math / 每步实测) | 21.91% |
| MBU(Σ sol_mem / 每步实测)  | 93.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 151.84 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **186.08** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30.714 | 77.6% | 8 |
| MoE 计算 | 5.319 | 13.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.772 | 7.0% | 8 |
| GEMM | 0.773 | 2.0% | 32 |
| Elementwise / Norm | 0.012 | 0.0% | 24 |
| **合计** | **39.589** | 100.0% | 80 |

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


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**35**
- **全局 batch**(DP=1 × per-DP):**35**

### 在 max_bs=35 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.663 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.59 |
| **tokens/s/gpu(单卡吞吐)** | **860.7** |
| tokens/s(整集群 / 单 decode worker) | 6885.8 |
| seq/s(请求速率) | 34.602 |
| seq/s/gpu | 4.3250 |

### 在 max_bs=35 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 265.72 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.40** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=35 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=35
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
| 单 decode step 延时(= TPOT) | **40.663 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.663 ms |
| TPOT(decode 平均每 token) | 40.663 ms |
| tokens/s/gpu | 860.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.521 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.974 ms |
| MFU(Σ sol_math / 每步实测) | 8.66% |
| MBU(Σ sol_mem / 每步实测)  | 93.39% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 265.72 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.40** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.609 | 87.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.689 | 6.6% | 8 |
| MoE 计算 | 1.988 | 4.9% | 8 |
| GEMM | 0.365 | 0.9% | 32 |
| Elementwise / Norm | 0.013 | 0.0% | 24 |
| **合计** | **40.663** | 100.0% | 80 |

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


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 21.747 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 45.98 |
| **tokens/s/gpu(单卡吞吐)** | **46.0** |
| tokens/s(整集群 / 单 decode worker) | 367.9 |
| seq/s(请求速率) | 1.849 |
| seq/s/gpu | 0.2310 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 7.59 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **41.83** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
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
| 单 decode step 延时(= TPOT) | **21.747 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 21.748 ms |
| TPOT(decode 平均每 token) | 21.747 ms |
| tokens/s/gpu | 46.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.853 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 19.075 ms |
| MFU(Σ sol_math / 每步实测) | 13.12% |
| MBU(Σ sol_mem / 每步实测)  | 87.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.59 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.83** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8.075 | 37.1% | 8 |
| MoE 计算 | 6.971 | 32.1% | 8 |
| GEMM | 4.027 | 18.5% | 32 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.672 | 12.3% | 8 |
| Elementwise / Norm | 0.003 | 0.0% | 24 |
| **合计** | **21.748** | 100.0% | 80 |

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


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**6**
- **全局 batch**(DP=1 × per-DP):**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 26.743 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 37.39 |
| **tokens/s/gpu(单卡吞吐)** | **224.4** |
| tokens/s(整集群 / 单 decode worker) | 1794.9 |
| seq/s(请求速率) | 9.020 |
| seq/s/gpu | 1.1270 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 45.55 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.79** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=6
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
| 单 decode step 延时(= TPOT) | **26.743 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.743 ms |
| TPOT(decode 平均每 token) | 26.743 ms |
| tokens/s/gpu | 224.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.915 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.191 ms |
| MFU(Σ sol_math / 每步实测) | 10.90% |
| MBU(Σ sol_mem / 每步实测)  | 90.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 45.55 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.79** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 14.577 | 54.5% | 8 |
| MoE 计算 | 8.393 | 31.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.552 | 9.5% | 8 |
| GEMM | 1.215 | 4.5% | 32 |
| Elementwise / Norm | 0.005 | 0.0% | 24 |
| **合计** | **26.743** | 100.0% | 80 |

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


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**35**
- **全局 batch**(DP=1 × per-DP):**35**

### 在 max_bs=35 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 38.935 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.68 |
| **tokens/s/gpu(单卡吞吐)** | **898.9** |
| tokens/s(整集群 / 单 decode worker) | 57531.3 |
| seq/s(请求速率) | 289.102 |
| seq/s/gpu | 4.5170 |

### 在 max_bs=35 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 265.72 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **274.53** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=35 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=35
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
| 单 decode step 延时(= TPOT) | **38.935 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.936 ms |
| TPOT(decode 平均每 token) | 38.935 ms |
| tokens/s/gpu | 898.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.437 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.246 ms |
| MFU(Σ sol_math / 每步实测) | 8.83% |
| MBU(Σ sol_mem / 每步实测)  | 93.09% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 265.72 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **274.53** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.609 | 91.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.689 | 6.9% | 8 |
| GEMM | 0.365 | 0.9% | 32 |
| MoE 计算 | 0.260 | 0.7% | 8 |
| Elementwise / Norm | 0.013 | 0.0% | 24 |
| **合计** | **38.936** | 100.0% | 80 |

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


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 10.902 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 91.72 |
| **tokens/s/gpu(单卡吞吐)** | **91.7** |
| tokens/s(整集群 / 单 decode worker) | 733.8 |
| seq/s(请求速率) | 3.687 |
| seq/s/gpu | 0.4610 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 7.59 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **29.27** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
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
| 单 decode step 延时(= TPOT) | **10.902 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 10.902 ms |
| TPOT(decode 平均每 token) | 10.902 ms |
| tokens/s/gpu | 91.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.723 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8.310 ms |
| MFU(Σ sol_math / 每步实测) | 24.98% |
| MBU(Σ sol_mem / 每步实测)  | 76.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 7.59 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **29.27** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4.522 | 41.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.592 | 23.8% | 8 |
| MoE 计算 | 2.196 | 20.1% | 8 |
| GEMM | 1.591 | 14.6% | 32 |
| Elementwise / Norm | 0.002 | 0.0% | 24 |
| **合计** | **10.902** | 100.0% | 80 |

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


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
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
| 单 decode step 延时(= TPOT) | **21.747 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 21.749 ms |
| TPOT(decode 平均每 token) | 21.747 ms |
| tokens/s/gpu | 46.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.853 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 19.077 ms |
| MFU(Σ sol_math / 每步实测) | 13.12% |
| MBU(Σ sol_mem / 每步实测)  | 87.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.59 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.83** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8.076 | 37.1% | 7 |
| MoE 计算 | 6.971 | 32.1% | 7 |
| GEMM | 4.027 | 18.5% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.672 | 12.3% | 7 |
| Elementwise / Norm | 0.003 | 0.0% | 21 |
| **合计** | **21.749** | 100.0% | 70 |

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


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**6**
- **全局 batch**(DP=1 × per-DP):**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 26.832 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 37.27 |
| **tokens/s/gpu(单卡吞吐)** | **223.6** |
| tokens/s(整集群 / 单 decode worker) | 1788.9 |
| seq/s(请求速率) | 8.989 |
| seq/s/gpu | 1.1240 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 45.55 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.79** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=6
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
| 单 decode step 延时(= TPOT) | **26.832 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.832 ms |
| TPOT(decode 平均每 token) | 26.832 ms |
| tokens/s/gpu | 223.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.005 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.191 ms |
| MFU(Σ sol_math / 每步实测) | 11.20% |
| MBU(Σ sol_mem / 每步实测)  | 90.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 45.55 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.79** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 14.577 | 54.3% | 8 |
| MoE 计算 | 8.393 | 31.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.641 | 9.8% | 8 |
| GEMM | 1.215 | 4.5% | 32 |
| Elementwise / Norm | 0.005 | 0.0% | 24 |
| **合计** | **26.832** | 100.0% | 80 |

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


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**23**
- **全局 batch**(DP=1 × per-DP):**23**

### 在 max_bs=23 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 26.644 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 37.53 |
| **tokens/s/gpu(单卡吞吐)** | **863.2** |
| tokens/s(整集群 / 单 decode worker) | 55247.7 |
| seq/s(请求速率) | 277.626 |
| seq/s/gpu | 4.3380 |

### 在 max_bs=23 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 174.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **183.42** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=23 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=23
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
| 单 decode step 延时(= TPOT) | **26.644 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.644 ms |
| TPOT(decode 平均每 token) | 26.644 ms |
| tokens/s/gpu | 863.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.124 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.026 ms |
| MFU(Σ sol_math / 每步实测) | 11.72% |
| MBU(Σ sol_mem / 每步实测)  | 90.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 174.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **183.42** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.400 | 87.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.617 | 9.8% | 8 |
| GEMM | 0.362 | 1.4% | 32 |
| MoE 计算 | 0.255 | 1.0% | 8 |
| Elementwise / Norm | 0.009 | 0.0% | 24 |
| **合计** | **26.644** | 100.0% | 80 |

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


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**35**
- **全局 batch**(DP=1 × per-DP):**35**

### 在 max_bs=35 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.879 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.46 |
| **tokens/s/gpu(单卡吞吐)** | **856.2** |
| tokens/s(整集群 / 单 decode worker) | 6849.4 |
| seq/s(请求速率) | 34.419 |
| seq/s/gpu | 4.3020 |

### 在 max_bs=35 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 265.72 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.40** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=35 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=35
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
| 单 decode step 延时(= TPOT) | **40.879 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.880 ms |
| TPOT(decode 平均每 token) | 40.879 ms |
| tokens/s/gpu | 856.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.671 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.974 ms |
| MFU(Σ sol_math / 每步实测) | 8.98% |
| MBU(Σ sol_mem / 每步实测)  | 92.89% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 265.72 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.40** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.609 | 87.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.905 | 7.1% | 8 |
| MoE 计算 | 1.988 | 4.9% | 8 |
| GEMM | 0.365 | 0.9% | 32 |
| Elementwise / Norm | 0.013 | 0.0% | 24 |
| **合计** | **40.880** | 100.0% | 80 |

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


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**5**
- **全局 batch**(DP=1 × per-DP):**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.232 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.17 |
| **tokens/s/gpu(单卡吞吐)** | **105.9** |
| tokens/s(整集群 / 单 decode worker) | 846.9 |
| seq/s(请求速率) | 4.256 |
| seq/s/gpu | 0.5320 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 37.96 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **59.64** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **47.232 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.232 ms |
| TPOT(decode 平均每 token) | 47.232 ms |
| tokens/s/gpu | 105.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.043 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 44.192 ms |
| MFU(Σ sol_math / 每步实测) | 8.56% |
| MBU(Σ sol_mem / 每步实测)  | 93.56% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 37.96 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.64** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30.279 | 64.1% | 8 |
| MoE 计算 | 11.766 | 24.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.040 | 6.4% | 8 |
| GEMM | 2.136 | 4.5% | 32 |
| Elementwise / Norm | 0.011 | 0.0% | 24 |
| **合计** | **47.232** | 100.0% | 80 |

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


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**7**
- **全局 batch**(DP=1 × per-DP):**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 28.351 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 35.27 |
| **tokens/s/gpu(单卡吞吐)** | **246.9** |
| tokens/s(整集群 / 单 decode worker) | 15802.1 |
| seq/s(请求速率) | 79.408 |
| seq/s/gpu | 1.2410 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 53.14 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **61.95** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=7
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
| 单 decode step 延时(= TPOT) | **28.351 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 28.351 ms |
| TPOT(decode 平均每 token) | 28.351 ms |
| tokens/s/gpu | 246.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.143 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 25.777 ms |
| MFU(Σ sol_math / 每步实测) | 14.61% |
| MBU(Σ sol_mem / 每步实测)  | 90.92% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 53.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **61.95** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.739 | 83.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.574 | 9.1% | 8 |
| GEMM | 1.197 | 4.2% | 32 |
| MoE 计算 | 0.832 | 2.9% | 8 |
| Elementwise / Norm | 0.009 | 0.0% | 24 |
| **合计** | **28.351** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**6**
- **全局 batch**(DP=1 × per-DP):**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 45.444 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.00 |
| **tokens/s/gpu(单卡吞吐)** | **132.0** |
| tokens/s(整集群 / 单 decode worker) | 1056.2 |
| seq/s(请求速率) | 5.308 |
| seq/s/gpu | 0.6630 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 45.55 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **67.23** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=6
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
| 单 decode step 延时(= TPOT) | **45.444 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 45.444 ms |
| TPOT(decode 平均每 token) | 45.444 ms |
| tokens/s/gpu | 132.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.814 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 42.292 ms |
| MFU(Σ sol_math / 每步实测) | 8.39% |
| MBU(Σ sol_mem / 每步实测)  | 93.06% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 45.55 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **67.23** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30.579 | 67.3% | 8 |
| MoE 计算 | 9.903 | 21.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.152 | 6.9% | 8 |
| GEMM | 1.798 | 4.0% | 32 |
| Elementwise / Norm | 0.011 | 0.0% | 24 |
| **合计** | **45.444** | 100.0% | 80 |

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


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**11**
- **全局 batch**(DP=1 × per-DP):**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.333 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.97 |
| **tokens/s/gpu(单卡吞吐)** | **362.6** |
| tokens/s(整集群 / 单 decode worker) | 23208.7 |
| seq/s(请求速率) | 116.627 |
| seq/s/gpu | 1.8220 |

### 在 max_bs=11 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 83.51 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **92.32** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=11 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=11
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
| 单 decode step 延时(= TPOT) | **30.333 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.334 ms |
| TPOT(decode 平均每 token) | 30.333 ms |
| tokens/s/gpu | 362.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.134 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 27.780 ms |
| MFU(Σ sol_math / 每步实测) | 13.63% |
| MBU(Σ sol_mem / 每步实测)  | 91.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 83.51 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.32** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26.332 | 86.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.554 | 8.4% | 8 |
| GEMM | 0.847 | 2.8% | 32 |
| MoE 计算 | 0.591 | 1.9% | 8 |
| Elementwise / Norm | 0.010 | 0.0% | 24 |
| **合计** | **30.334** | 100.0% | 80 |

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


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**17**
- **全局 batch**(DP=1 × per-DP):**17**

### 在 max_bs=17 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 44.750 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.35 |
| **tokens/s/gpu(单卡吞吐)** | **379.9** |
| tokens/s(整集群 / 单 decode worker) | 24312.8 |
| seq/s(请求速率) | 122.175 |
| seq/s/gpu | 1.9090 |

### 在 max_bs=17 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 129.06 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **137.87** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=17 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=17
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
| 单 decode step 延时(= TPOT) | **44.750 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 44.750 ms |
| TPOT(decode 平均每 token) | 44.750 ms |
| tokens/s/gpu | 379.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.848 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 42.156 ms |
| MFU(Σ sol_math / 每步实测) | 10.83% |
| MBU(Σ sol_mem / 每步实测)  | 94.20% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 129.06 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **137.87** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 40.695 | 90.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.594 | 5.8% | 8 |
| GEMM | 0.850 | 1.9% | 32 |
| MoE 计算 | 0.596 | 1.3% | 8 |
| Elementwise / Norm | 0.015 | 0.0% | 24 |
| **合计** | **44.750** | 100.0% | 80 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | rtx4090_48gb | rtx_pro_5000 | h20 | h200_sxm | ascend_950pr | rtx5090 | b200_sxm | gb200 | h20_96gb | b300_sxm | mi308x | l20 | rtx4090 | gb300 | rtx_pro_6000 | mi355x | ppu_m530 | h100_sxm | ppu_m890l | h800_sxm | ppu_m890p | 对比(vs rtx4090_48gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 48 GiB | 72 GiB | 141 GiB | 141 GiB | 128 GiB | 32 GiB | 180 GiB | 185 GiB | 96 GiB | 288 GiB | 192 GiB | 48 GiB | 24 GiB | 278 GiB | 96 GiB | 288 GiB | 64 GiB | 80 GiB | 96 GiB | 80 GiB | 144 GiB | rtx_pro_5000=1.50×, h20=2.94×, h200_sxm=2.94×, ascend_950pr=2.67×, rtx5090=0.67×, b200_sxm=3.75×, gb200=3.85×, h20_96gb=2.00×, b300_sxm=6.00×, mi308x=4.00×, l20=1.00×, rtx4090=0.50×, gb300=5.78×, rtx_pro_6000=2.00×, mi355x=6.00×, ppu_m530=1.33×, h100_sxm=1.67×, ppu_m890l=2.00×, h800_sxm=1.67×, ppu_m890p=3.00× |
| HBM 带宽 | 1.0 TB/s | 1.3 TB/s | 4.1 TB/s | 4.8 TB/s | 1.6 TB/s | 1.8 TB/s | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 5.3 TB/s | 0.9 TB/s | 1.0 TB/s | 8.0 TB/s | 1.6 TB/s | 8.0 TB/s | 2.4 TB/s | 3.4 TB/s | 3.4 TB/s | 3.4 TB/s | 3.4 TB/s | rtx_pro_5000=1.33×, h20=4.07×, h200_sxm=4.76×, ascend_950pr=1.59×, rtx5090=1.79×, b200_sxm=7.94×, gb200=7.94×, h20_96gb=4.07×, b300_sxm=7.94×, mi308x=5.26×, l20=0.86×, rtx4090=1.00×, gb300=7.94×, rtx_pro_6000=1.58×, mi355x=7.94×, ppu_m530=2.38×, h100_sxm=3.32×, ppu_m890l=3.37×, h800_sxm=3.32×, ppu_m890p=3.37× |
| BF16/FP16 TFLOPS | 330 TFLOPS | 274 TFLOPS | 148 TFLOPS | 989 TFLOPS | 425 TFLOPS | 419 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 203 TFLOPS | 239 TFLOPS | 330 TFLOPS | 2500 TFLOPS | 468 TFLOPS | 2517 TFLOPS | 246 TFLOPS | 989 TFLOPS | 383 TFLOPS | 989 TFLOPS | 415 TFLOPS | rtx_pro_5000=0.83×, h20=0.45×, h200_sxm=3.00×, ascend_950pr=1.29×, rtx5090=1.27×, b200_sxm=6.82×, gb200=7.58×, h20_96gb=0.45×, b300_sxm=6.82×, mi308x=0.62×, l20=0.72×, rtx4090=1.00×, gb300=7.58×, rtx_pro_6000=1.42×, mi355x=7.63×, ppu_m530=0.75×, h100_sxm=3.00×, ppu_m890l=1.16×, h800_sxm=3.00×, ppu_m890p=1.26× |
| FP8 TFLOPS | 661 TFLOPS | 549 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 838 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 406 TFLOPS | 478 TFLOPS | 661 TFLOPS | 5000 TFLOPS | 1000 TFLOPS | 5033 TFLOPS | 491 TFLOPS | 1978 TFLOPS | 766 TFLOPS | 1979 TFLOPS | 830 TFLOPS | rtx_pro_5000=0.83×, h20=0.45×, h200_sxm=2.99×, ascend_950pr=1.21×, rtx5090=1.27×, b200_sxm=6.81×, gb200=7.56×, h20_96gb=0.45×, b300_sxm=6.81×, mi308x=0.61×, l20=0.72×, rtx4090=1.00×, gb300=7.56×, rtx_pro_6000=1.51×, mi355x=7.61×, ppu_m530=0.74×, h100_sxm=2.99×, ppu_m890l=1.16×, h800_sxm=2.99×, ppu_m890p=1.26× |
| FP4 TFLOPS | — | 1098 TFLOPS | — | — | 1600 TFLOPS | 1678 TFLOPS | 9000 TFLOPS | 10000 TFLOPS | — | 13125 TFLOPS | — | — | — | 15000 TFLOPS | 2000 TFLOPS | 10066 TFLOPS | 982 TFLOPS | — | 1532 TFLOPS | — | 1660 TFLOPS | rtx_pro_5000=—, h20=—, h200_sxm=—, ascend_950pr=—, rtx5090=—, b200_sxm=—, gb200=—, h20_96gb=—, b300_sxm=—, mi308x=—, l20=—, rtx4090=—, gb300=—, rtx_pro_6000=—, mi355x=—, ppu_m530=—, h100_sxm=—, ppu_m890l=—, h800_sxm=—, ppu_m890p=— |
| TDP | 450 W | 250 W | 400 W | 700 W | 600 W | 575 W | 1000 W | 1200 W | 500 W | 1400 W | 650 W | 275 W | 450 W | 1400 W | 600 W | 750 W | 450 W | 700 W | 850 W | 700 W | 1000 W | rtx_pro_5000=0.56×, h20=0.89×, h200_sxm=1.56×, ascend_950pr=1.33×, rtx5090=1.28×, b200_sxm=2.22×, gb200=2.67×, h20_96gb=1.11×, b300_sxm=3.11×, mi308x=1.44×, l20=0.61×, rtx4090=1.00×, gb300=3.11×, rtx_pro_6000=1.33×, mi355x=1.67×, ppu_m530=1.00×, h100_sxm=1.56×, ppu_m890l=1.89×, h800_sxm=1.56×, ppu_m890p=2.22× |
| SM 架构版本 | 89 | 100 | 90 | 90 | 0 | 100 | 100 | 100 | 90 | 103 | 0 | 89 | 89 | 103 | 100 | 0 | 0 | 90 | 0 | 90 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 64 | 8 | 64 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 28 GB/s | 48 GB/s | 450 GB/s | 450 GB/s | 150 GB/s | 48 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 448 GB/s | 25 GB/s | 28 GB/s | 900 GB/s | 48 GB/s | 538 GB/s | 400 GB/s | 450 GB/s | 800 GB/s | 200 GB/s | 800 GB/s | rtx_pro_5000=1.71×, h20=16.07×, h200_sxm=16.07×, ascend_950pr=5.36×, rtx5090=1.71×, b200_sxm=32.14×, gb200=32.14×, h20_96gb=16.07×, b300_sxm=32.14×, mi308x=16.00×, l20=0.89×, rtx4090=1.00×, gb300=32.14×, rtx_pro_6000=1.71×, mi355x=19.20×, ppu_m530=14.29×, h100_sxm=16.07×, ppu_m890l=28.57×, h800_sxm=7.14×, ppu_m890p=28.57× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 800 GB/s | rtx_pro_5000=1.00×, h20=1.00×, h200_sxm=1.00×, ascend_950pr=1.00×, rtx5090=1.00×, b200_sxm=2.00×, gb200=18.00×, h20_96gb=1.00×, b300_sxm=2.00×, mi308x=1.00×, l20=1.00×, rtx4090=1.00×, gb300=18.00×, rtx_pro_6000=1.00×, mi355x=1.00×, ppu_m530=8.00×, h100_sxm=1.00×, ppu_m890l=16.00×, h800_sxm=1.00×, ppu_m890p=16.00× |
| 互联拓扑 | pcie | pcie | nvswitch | nvswitch | fullmesh | pcie | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | pcie | pcie | nvswitch | pcie | fullmesh | icn_switch | nvswitch | icn_switch | nvswitch | icn_switch | — |
| PCIe 带宽 | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | rtx_pro_5000=2.00×, h20=2.00×, h200_sxm=2.00×, ascend_950pr=2.00×, rtx5090=2.00×, b200_sxm=4.00×, gb200=2.00×, h20_96gb=2.00×, b300_sxm=4.00×, mi308x=2.00×, l20=1.00×, rtx4090=1.00×, gb300=2.00×, rtx_pro_6000=2.00×, mi355x=2.00×, ppu_m530=4.00×, h100_sxm=2.00×, ppu_m890l=4.00×, h800_sxm=2.00×, ppu_m890p=4.00× |

## 端到端对比

| 指标 | rtx4090_48gb | rtx_pro_5000 | h20 | h200_sxm | ascend_950pr | rtx5090 | b200_sxm | gb200 | h20_96gb | b300_sxm | mi308x | l20 | rtx4090 | gb300 | rtx_pro_6000 | mi355x | ppu_m530 | h100_sxm | ppu_m890l | h800_sxm | ppu_m890p | 对比(vs rtx4090_48gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **3** | **36** | **157** | **214** | **33** | **20** | **318** | **354** | **124** | **428** | **198** | **3** | **1** | **451** | **45** | **379** | **111** | **92** | **175** | **92** | **193** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 24 | 288 | 1256 | 1712 | 132 | 160 | 2544 | 22656 | 992 | 3424 | 1584 | 24 | 8 | 28864 | 360 | 3032 | 7104 | 736 | 11200 | 736 | 12352 | — |
| 单 decode step 延时(= TPOT) | 40.855 ms | 49.368 ms | 49.767 ms | 49.340 ms | 49.673 ms | 31.039 ms | 39.534 ms | 40.920 ms | 42.034 ms | 49.993 ms | 49.992 ms | 46.514 ms | 21.355 ms | 49.997 ms | 49.554 ms | 49.987 ms | 43.420 ms | 38.684 ms | 46.160 ms | 41.433 ms | 49.932 ms | rtx_pro_5000=1.21×, h20=1.22×, h200_sxm=1.21×, ascend_950pr=1.22×, rtx5090=0.76×, b200_sxm=0.97×, gb200=1.00×, h20_96gb=1.03×, b300_sxm=1.22×, mi308x=1.22×, l20=1.14×, rtx4090=0.52×, gb300=1.22×, rtx_pro_6000=1.21×, mi355x=1.22×, ppu_m530=1.06×, h100_sxm=0.95×, ppu_m890l=1.13×, h800_sxm=1.01×, ppu_m890p=1.22×  (越低越好) |
| tokens/s/gpu | 73.431 | 729.218 | 3154.688 | 4337.243 | 664.343 | 644.341 | 8043.639 | 8651.001 | 2949.978 | 8561.158 | 3960.605 | 64.496 | 46.827 | 9020.495 | 908.099 | 7582.026 | 2556.432 | 2378.231 | 3791.123 | 2220.460 | 3865.264 | rtx_pro_5000=9.93×, h20=42.96×, h200_sxm=59.07×, ascend_950pr=9.05×, rtx5090=8.77×, b200_sxm=109.54×, gb200=117.81×, h20_96gb=40.17×, b300_sxm=116.59×, mi308x=53.94×, l20=0.88×, rtx4090=0.64×, gb300=122.84×, rtx_pro_6000=12.37×, mi355x=103.25×, ppu_m530=34.81×, h100_sxm=32.39×, ppu_m890l=51.63×, h800_sxm=30.24×, ppu_m890p=52.64×  (越高越好) |
| Σ sol_math(SDK 口径) | 3.185 ms | 7.736 ms | 19.412 ms | 8.108 ms | 4.679 ms | 5.165 ms | 5.697 ms | 5.915 ms | 15.853 ms | 6.518 ms | 19.209 ms | 3.303 ms | 2.715 ms | 6.562 ms | 8.368 ms | 8.488 ms | 8.184 ms | 4.900 ms | 7.913 ms | 6.273 ms | 8.110 ms | rtx_pro_5000=2.43×, h20=6.09×, h200_sxm=2.55×, ascend_950pr=1.47×, rtx5090=1.62×, b200_sxm=1.79×, gb200=1.86×, h20_96gb=4.98×, b300_sxm=2.05×, mi308x=6.03×, l20=1.04×, rtx4090=0.85×, gb300=2.06×, rtx_pro_6000=2.63×, mi355x=2.66×, ppu_m530=2.57×, h100_sxm=1.54×, ppu_m890l=2.48×, h800_sxm=1.97×, ppu_m890p=2.55×  (越低越好) |
| Σ sol_mem(SDK 口径) | 26.502 ms | 28.030 ms | 28.174 ms | 30.371 ms | 32.429 ms | 16.235 ms | 23.326 ms | 23.974 ms | 23.899 ms | 30.587 ms | 25.902 ms | 30.919 ms | 11.518 ms | 30.378 ms | 26.566 ms | 27.352 ms | 26.441 ms | 24.178 ms | 28.606 ms | 24.178 ms | 31.402 ms | rtx_pro_5000=1.06×, h20=1.06×, h200_sxm=1.15×, ascend_950pr=1.22×, rtx5090=0.61×, b200_sxm=0.88×, gb200=0.90×, h20_96gb=0.90×, b300_sxm=1.15×, mi308x=0.98×, l20=1.17×, rtx4090=0.43×, gb300=1.15×, rtx_pro_6000=1.00×, mi355x=1.03×, ppu_m530=1.00×, h100_sxm=0.91×, ppu_m890l=1.08×, h800_sxm=0.91×, ppu_m890p=1.18×  (越低越好) |
| MFU | 7.80 % | 15.67 % | 39.00 % | 16.43 % | 9.42 % | 16.64 % | 14.41 % | 14.45 % | 37.71 % | 13.04 % | 38.42 % | 7.10 % | 12.71 % | 13.12 % | 16.89 % | 16.98 % | 18.85 % | 12.67 % | 17.14 % | 15.14 % | 16.24 % | rtx_pro_5000=2.01×, h20=5.00×, h200_sxm=2.11×, ascend_950pr=1.21×, rtx5090=2.13×, b200_sxm=1.85×, gb200=1.85×, h20_96gb=4.84×, b300_sxm=1.67×, mi308x=4.93×, l20=0.91×, rtx4090=1.63×, gb300=1.68×, rtx_pro_6000=2.17×, mi355x=2.18×, ppu_m530=2.42×, h100_sxm=1.62×, ppu_m890l=2.20×, h800_sxm=1.94×, ppu_m890p=2.08×  (越高越好) |
| MBU | 64.87 % | 56.78 % | 56.61 % | 61.55 % | 65.28 % | 52.30 % | 59.00 % | 58.58 % | 56.85 % | 61.18 % | 51.81 % | 66.47 % | 53.93 % | 60.75 % | 53.61 % | 54.72 % | 60.89 % | 62.50 % | 61.97 % | 58.35 % | 62.88 % | rtx_pro_5000=0.88×, h20=0.87×, h200_sxm=0.95×, ascend_950pr=1.01×, rtx5090=0.81×, b200_sxm=0.91×, gb200=0.90×, h20_96gb=0.88×, b300_sxm=0.94×, mi308x=0.80×, l20=1.02×, rtx4090=0.83×, gb300=0.94×, rtx_pro_6000=0.83×, mi355x=0.84×, ppu_m530=0.94×, h100_sxm=0.96×, ppu_m890l=0.96×, h800_sxm=0.90×, ppu_m890p=0.97×  (越高越好) |
| 显存合计 / 容量 | 35.7 / 48 GiB (✅) | 39.6 / 72 GiB (✅) | 112.2 / 141 GiB (✅) | 140.5 / 141 GiB (✅) | 52.8 / 128 GiB (✅) | 31.6 / 32 GiB (✅) | 179.6 / 180 GiB (✅) | 184.7 / 185 GiB (✅) | 95.8 / 96 GiB (✅) | 234.3 / 288 GiB (✅) | 132.6 / 192 GiB (✅) | 35.7 / 48 GiB (✅) | 34.7 / 24 GiB (❌ OOM) | 232.9 / 278 GiB (✅) | 44.0 / 96 GiB (✅) | 210.0 / 288 GiB (✅) | 63.9 / 64 GiB (✅) | 79.9 / 80 GiB (✅) | 95.7 / 96 GiB (✅) | 79.9 / 80 GiB (✅) | 104.7 / 144 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | rtx4090_48gb | rtx_pro_5000 | h20 | h200_sxm | ascend_950pr | rtx5090 | b200_sxm | gb200 | h20_96gb | b300_sxm | mi308x | l20 | rtx4090 | gb300 | rtx_pro_6000 | mi355x | ppu_m530 | h100_sxm | ppu_m890l | h800_sxm | ppu_m890p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=3  TPOT=40.85ms  tok/s/gpu=73.4 | max_bs=36  TPOT=49.37ms  tok/s/gpu=729.2 | max_bs=157  TPOT=49.77ms  tok/s/gpu=3154.7 | max_bs=214  TPOT=49.34ms  tok/s/gpu=4337.2 | max_bs=33  TPOT=49.67ms  tok/s/gpu=664.3 | max_bs=20  TPOT=31.04ms  tok/s/gpu=644.3 | max_bs=318  TPOT=39.53ms  tok/s/gpu=8043.6 | max_bs=354  TPOT=40.92ms  tok/s/gpu=8651.0 | max_bs=124  TPOT=42.03ms  tok/s/gpu=2950.0 | max_bs=428  TPOT=49.99ms  tok/s/gpu=8561.2 | max_bs=198  TPOT=49.99ms  tok/s/gpu=3960.6 | max_bs=3  TPOT=46.51ms  tok/s/gpu=64.5 | — | max_bs=451  TPOT=50.00ms  tok/s/gpu=9020.5 | max_bs=45  TPOT=49.55ms  tok/s/gpu=908.1 | max_bs=379  TPOT=49.99ms  tok/s/gpu=7582.0 | max_bs=111  TPOT=43.42ms  tok/s/gpu=2556.4 | max_bs=92  TPOT=38.68ms  tok/s/gpu=2378.2 | max_bs=175  TPOT=46.16ms  tok/s/gpu=3791.1 | max_bs=92  TPOT=41.43ms  tok/s/gpu=2220.5 | max_bs=193  TPOT=49.93ms  tok/s/gpu=3865.3 |

## 大类耗时对比

| 算子大类 | rtx4090_48gb | rtx_pro_5000 | h20 | h200_sxm | ascend_950pr | rtx5090 | b200_sxm | gb200 | h20_96gb | b300_sxm | mi308x | l20 | rtx4090 | gb300 | rtx_pro_6000 | mi355x | ppu_m530 | h100_sxm | ppu_m890l | h800_sxm | ppu_m890p | 差值(vs rtx4090_48gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 2.247 ms | 17.429 ms | 24.916 ms | 29.009 ms | 13.420 ms | 7.230 ms | 25.864 ms | 28.792 ms | 19.679 ms | 34.811 ms | 24.308 ms | 2.569 ms | 0.957 ms | 36.682 ms | 18.335 ms | 30.826 ms | 30.094 ms | 17.869 ms | 33.491 ms | 17.869 ms | 36.935 ms | +15.182 ms | 7.76× |
| MoE 计算 | 26.141 ms | 14.793 ms | 9.310 ms | 7.611 ms | 24.761 ms | 11.012 ms | 2.927 ms | 0.931 ms | 8.764 ms | 2.979 ms | 8.560 ms | 30.497 ms | 8.714 ms | 0.838 ms | 12.471 ms | 2.956 ms | 2.294 ms | 10.663 ms | 2.315 ms | 10.663 ms | 2.351 ms | -11.347 ms | 0.57× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.112 ms | 13.027 ms | 8.713 ms | 10.075 ms | 7.833 ms | 9.442 ms | 8.760 ms | 9.191 ms | 7.924 ms | 10.075 ms | 10.732 ms | 6.251 ms | 5.344 ms | 10.350 ms | 15.043 ms | 14.169 ms | 7.945 ms | 7.159 ms | 7.313 ms | 9.908 ms | 7.555 ms | +6.914 ms | 2.13× |
| GEMM | 5.969 ms | 3.644 ms | 6.310 ms | 2.103 ms | 3.206 ms | 2.939 ms | 1.458 ms | 1.465 ms | 5.179 ms | 1.553 ms | 5.877 ms | 6.809 ms | 5.964 ms | 1.542 ms | 3.225 ms | 1.483 ms | 2.539 ms | 2.516 ms | 2.474 ms | 2.516 ms | 2.503 ms | -2.325 ms | 0.61× |
| Elementwise / Norm | 0.386 ms | 0.477 ms | 0.521 ms | 0.545 ms | 0.454 ms | 0.417 ms | 0.527 ms | 0.544 ms | 0.490 ms | 0.579 ms | 0.518 ms | 0.388 ms | 0.379 ms | 0.590 ms | 0.483 ms | 0.556 ms | 0.552 ms | 0.480 ms | 0.571 ms | 0.480 ms | 0.592 ms | +0.091 ms | 1.24× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`rtx4090_48gb` 单卡吞吐(tokens/s/gpu)= **73.4**,`rtx_pro_5000` = **729.2**,后者高 **9.93×**。问:为什么 `rtx4090_48gb` 吞吐更低?

### 第一步:`rtx4090_48gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `rtx4090_48gb` 的 TPOT?

| 算子大类 | `rtx4090_48gb` ms(占比) | `rtx_pro_5000` ms(占比) |
|---|---|---|
| MoE 计算 | 26.141  (64.0%) | 14.793  (30.0%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.112  (15.0%) | 13.027  (26.4%) |
| GEMM | 5.969  (14.6%) | 3.644  (7.4%) |
| Attention | 2.247  (5.5%) | 17.429  (35.3%) |

### 第三步:根因 —— 哪个硬件轴让 `rtx4090_48gb` 受限?

- **MoE 计算**(`rtx4090_48gb` 耗 **26.14 ms**,占 64%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `rtx4090_48gb` 此轴 = 1.008e+12,`rtx_pro_5000` = 1.344e+12(差 **1.33×**)。  若 `rtx4090_48gb` 拥有 `rtx_pro_5000` 的 mem_bw,这段延时会降到 ≈ 19.61 ms(省 6.54 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`rtx4090_48gb` 耗 **6.11 ms**,占 15%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `rtx4090_48gb` 此轴 = 6.610e+14,`rtx_pro_5000` = 5.490e+14(差 **0.83×**)。  若 `rtx4090_48gb` 拥有 `rtx_pro_5000` 的 tc_flops,这段延时会降到 ≈ 7.36 ms(省 -1.25 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`rtx4090_48gb` 耗 **5.97 ms**,占 15%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `rtx4090_48gb` 此轴 = 1.008e+12,`rtx_pro_5000` = 1.344e+12(差 **1.33×**)。  若 `rtx4090_48gb` 拥有 `rtx_pro_5000` 的 mem_bw,这段延时会降到 ≈ 4.48 ms(省 1.49 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**3**
- **全局 batch**(DP=1 × per-DP):**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.855 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.48 |
| **tokens/s/gpu(单卡吞吐)** | **73.4** |
| tokens/s(整集群 / 单 decode worker) | 587.4 |
| seq/s(请求速率) | 2.952 |
| seq/s/gpu | 0.3690 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 1.49 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **35.73** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=3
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
| 单 decode step 延时(= TPOT) | **40.855 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.855 ms |
| TPOT(decode 平均每 token) | 40.855 ms |
| tokens/s/gpu | 73.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.185 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.502 ms |
| MFU(Σ sol_math / 每步实测) | 7.80% |
| MBU(Σ sol_mem / 每步实测)  | 64.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 1.49 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **35.73** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 26.141 | 64.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.112 | 15.0% | 8 |
| GEMM | 5.969 | 14.6% | 32 |
| Attention | 2.247 | 5.5% | 8 |
| Elementwise / Norm | 0.386 | 0.9% | 24 |
| **合计** | **40.855** | 100.0% | 80 |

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


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**36**
- **全局 batch**(DP=1 × per-DP):**36**

### 在 max_bs=36 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.368 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.26 |
| **tokens/s/gpu(单卡吞吐)** | **729.2** |
| tokens/s(整集群 / 单 decode worker) | 5833.7 |
| seq/s(请求速率) | 29.315 |
| seq/s/gpu | 3.6640 |

### 在 max_bs=36 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 17.88 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **39.56** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=36 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=36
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
| 单 decode step 延时(= TPOT) | **49.368 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.370 ms |
| TPOT(decode 平均每 token) | 49.368 ms |
| tokens/s/gpu | 729.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.736 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.030 ms |
| MFU(Σ sol_math / 每步实测) | 15.67% |
| MBU(Σ sol_mem / 每步实测)  | 56.78% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 17.88 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **39.56** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17.429 | 35.3% | 8 |
| MoE 计算 | 14.793 | 30.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 13.027 | 26.4% | 8 |
| GEMM | 3.644 | 7.4% | 32 |
| Elementwise / Norm | 0.477 | 1.0% | 24 |
| **合计** | **49.370** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0513369` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.172197` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.172197` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**157**
- **全局 batch**(DP=1 × per-DP):**157**

### 在 max_bs=157 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.767 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.09 |
| **tokens/s/gpu(单卡吞吐)** | **3154.7** |
| tokens/s(整集群 / 单 decode worker) | 25237.5 |
| seq/s(请求速率) | 126.822 |
| seq/s/gpu | 15.8530 |

### 在 max_bs=157 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 77.98 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **112.21** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=157 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=157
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
| 单 decode step 延时(= TPOT) | **49.767 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.770 ms |
| TPOT(decode 平均每 token) | 49.767 ms |
| tokens/s/gpu | 3154.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 19.412 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.174 ms |
| MFU(Σ sol_math / 每步实测) | 39.00% |
| MBU(Σ sol_mem / 每步实测)  | 56.61% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 77.98 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **112.21** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 24.916 | 50.1% | 8 |
| MoE 计算 | 9.310 | 18.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.713 | 17.5% | 8 |
| GEMM | 6.310 | 12.7% | 32 |
| Elementwise / Norm | 0.521 | 1.0% | 24 |
| **合计** | **49.770** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.071422` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.225336` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.225336` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**214**
- **全局 batch**(DP=1 × per-DP):**214**

### 在 max_bs=214 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.340 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.27 |
| **tokens/s/gpu(单卡吞吐)** | **4337.2** |
| tokens/s(整集群 / 单 decode worker) | 34697.9 |
| seq/s(请求速率) | 174.362 |
| seq/s/gpu | 21.7950 |

### 在 max_bs=214 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 106.29 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.52** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=214 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=214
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
| 单 decode step 延时(= TPOT) | **49.340 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.343 ms |
| TPOT(decode 平均每 token) | 49.340 ms |
| tokens/s/gpu | 4337.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.108 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.371 ms |
| MFU(Σ sol_math / 每步实测) | 16.43% |
| MBU(Σ sol_mem / 每步实测)  | 61.55% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 106.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.52** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.009 | 58.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 10.075 | 20.4% | 8 |
| MoE 计算 | 7.611 | 15.4% | 8 |
| GEMM | 2.103 | 4.3% | 32 |
| Elementwise / Norm | 0.545 | 1.1% | 24 |
| **合计** | **49.343** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0819531` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.250751` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.250751` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**33**
- **全局 batch**(DP=1 × per-DP):**33**

### 在 max_bs=33 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.673 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.13 |
| **tokens/s/gpu(单卡吞吐)** | **664.3** |
| tokens/s(整集群 / 单 decode worker) | 2657.4 |
| seq/s(请求速率) | 13.354 |
| seq/s/gpu | 3.3380 |

### 在 max_bs=33 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 32.09 |
| KV cache         | 16.39 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **52.78** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=33 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=200, BS=33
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
| 单 decode step 延时(= TPOT) | **49.673 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.675 ms |
| TPOT(decode 平均每 token) | 49.673 ms |
| tokens/s/gpu | 664.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.679 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 32.429 ms |
| MFU(Σ sol_math / 每步实测) | 9.42% |
| MBU(Σ sol_mem / 每步实测)  | 65.28% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 32.09 |
| KV cache          | 16.39 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **52.78** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 24.761 | 49.8% | 8 |
| Attention | 13.420 | 27.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.833 | 15.8% | 8 |
| GEMM | 3.206 | 6.5% | 32 |
| Elementwise / Norm | 0.454 | 0.9% | 24 |
| **合计** | **49.675** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0401216` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.139498` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.139498` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**20**
- **全局 batch**(DP=1 × per-DP):**20**

### 在 max_bs=20 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 31.039 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.22 |
| **tokens/s/gpu(单卡吞吐)** | **644.3** |
| tokens/s(整集群 / 单 decode worker) | 5154.7 |
| seq/s(请求速率) | 25.903 |
| seq/s/gpu | 3.2380 |

### 在 max_bs=20 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 9.93 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **31.61** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=20 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=20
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
| 单 decode step 延时(= TPOT) | **31.039 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 31.040 ms |
| TPOT(decode 平均每 token) | 31.039 ms |
| tokens/s/gpu | 644.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.165 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16.235 ms |
| MFU(Σ sol_math / 每步实测) | 16.64% |
| MBU(Σ sol_mem / 每步实测)  | 52.30% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 9.93 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **31.61** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 11.012 | 35.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 9.442 | 30.4% | 8 |
| Attention | 7.230 | 23.3% | 8 |
| GEMM | 2.939 | 9.5% | 32 |
| Elementwise / Norm | 0.417 | 1.3% | 24 |
| **合计** | **31.040** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0221262` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0817239` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0817239` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**318**
- **全局 batch**(DP=1 × per-DP):**318**

### 在 max_bs=318 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 39.534 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.29 |
| **tokens/s/gpu(单卡吞吐)** | **8043.6** |
| tokens/s(整集群 / 单 decode worker) | 64349.1 |
| seq/s(请求速率) | 323.362 |
| seq/s/gpu | 40.4200 |

### 在 max_bs=318 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 157.94 |
| 激活 activations | 0.12 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.64** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=318 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=318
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
| 单 decode step 延时(= TPOT) | **39.534 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 39.537 ms |
| TPOT(decode 平均每 token) | 39.534 ms |
| tokens/s/gpu | 8043.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.697 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.326 ms |
| MFU(Σ sol_math / 每步实测) | 14.41% |
| MBU(Σ sol_mem / 每步实测)  | 59.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 157.94 |
| 激活 activations  | 0.12 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.64** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25.864 | 65.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.760 | 22.2% | 8 |
| MoE 计算 | 2.927 | 7.4% | 8 |
| GEMM | 1.458 | 3.7% | 32 |
| Elementwise / Norm | 0.527 | 1.3% | 24 |
| **合计** | **39.537** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0738891` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.231431` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.231431` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**354**
- **全局 batch**(DP=1 × per-DP):**354**

### 在 max_bs=354 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.920 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.44 |
| **tokens/s/gpu(单卡吞吐)** | **8651.0** |
| tokens/s(整集群 / 单 decode worker) | 553664.0 |
| seq/s(请求速率) | 2782.231 |
| seq/s/gpu | 43.4720 |

### 在 max_bs=354 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 175.82 |
| 激活 activations | 0.13 |
| NCCL / 其他       | 4.20 |
| **合计**          | **184.66** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=354 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=354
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
| 单 decode step 延时(= TPOT) | **40.920 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.923 ms |
| TPOT(decode 平均每 token) | 40.920 ms |
| tokens/s/gpu | 8651.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.915 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.974 ms |
| MFU(Σ sol_math / 每步实测) | 14.45% |
| MBU(Σ sol_mem / 每步实测)  | 58.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 175.82 |
| 激活 activations  | 0.13 |
| NCCL / 其他        | 4.20 |
| **合计**           | **184.66** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 28.792 | 70.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 9.191 | 22.5% | 8 |
| GEMM | 1.465 | 3.6% | 32 |
| MoE 计算 | 0.931 | 2.3% | 8 |
| Elementwise / Norm | 0.544 | 1.3% | 24 |
| **合计** | **40.923** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0814027` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.24946` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.24946` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**124**
- **全局 batch**(DP=1 × per-DP):**124**

### 在 max_bs=124 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 42.034 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.79 |
| **tokens/s/gpu(单卡吞吐)** | **2950.0** |
| tokens/s(整集群 / 单 decode worker) | 23599.8 |
| seq/s(请求速率) | 118.592 |
| seq/s/gpu | 14.8240 |

### 在 max_bs=124 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 61.59 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.82** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=124 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=124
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
| 单 decode step 延时(= TPOT) | **42.034 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 42.036 ms |
| TPOT(decode 平均每 token) | 42.034 ms |
| tokens/s/gpu | 2950.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15.853 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.899 ms |
| MFU(Σ sol_math / 每步实测) | 37.71% |
| MBU(Σ sol_mem / 每步实测)  | 56.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 61.59 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.82** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19.679 | 46.8% | 8 |
| MoE 计算 | 8.764 | 20.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.924 | 18.8% | 8 |
| GEMM | 5.179 | 12.3% | 32 |
| Elementwise / Norm | 0.490 | 1.2% | 24 |
| **合计** | **42.036** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0574885` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.189172` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.189172` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**428**
- **全局 batch**(DP=1 × per-DP):**428**

### 在 max_bs=428 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.993 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **8561.2** |
| tokens/s(整集群 / 单 decode worker) | 68489.3 |
| seq/s(请求速率) | 344.167 |
| seq/s/gpu | 43.0210 |

### 在 max_bs=428 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 212.58 |
| 激活 activations | 0.16 |
| NCCL / 其他       | 4.20 |
| **合计**          | **234.31** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=428 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=428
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
| 单 decode step 延时(= TPOT) | **49.993 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.997 ms |
| TPOT(decode 平均每 token) | 49.993 ms |
| tokens/s/gpu | 8561.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.518 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.587 ms |
| MFU(Σ sol_math / 每步实测) | 13.04% |
| MBU(Σ sol_mem / 每步实测)  | 61.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 212.58 |
| 激活 activations  | 0.16 |
| NCCL / 其他        | 4.20 |
| **合计**           | **234.31** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.811 | 69.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 10.075 | 20.2% | 8 |
| MoE 计算 | 2.979 | 6.0% | 8 |
| GEMM | 1.553 | 3.1% | 32 |
| Elementwise / Norm | 0.579 | 1.2% | 24 |
| **合计** | **49.997** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0963693` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.283151` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.283151` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**198**
- **全局 batch**(DP=1 × per-DP):**198**

### 在 max_bs=198 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.992 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **3960.6** |
| tokens/s(整集群 / 单 decode worker) | 31684.8 |
| seq/s(请求速率) | 159.220 |
| seq/s/gpu | 19.9030 |

### 在 max_bs=198 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 98.34 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **132.58** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=198 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=198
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
| 单 decode step 延时(= TPOT) | **49.992 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.995 ms |
| TPOT(decode 平均每 token) | 49.992 ms |
| tokens/s/gpu | 3960.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 19.209 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 25.902 ms |
| MFU(Σ sol_math / 每步实测) | 38.42% |
| MBU(Σ sol_mem / 每步实测)  | 51.81% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 98.34 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **132.58** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 24.308 | 48.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 10.732 | 21.5% | 8 |
| MoE 计算 | 8.560 | 17.1% | 8 |
| GEMM | 5.877 | 11.8% | 32 |
| Elementwise / Norm | 0.518 | 1.0% | 24 |
| **合计** | **49.995** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0698316` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.221359` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.221359` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**3**
- **全局 batch**(DP=1 × per-DP):**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 46.514 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.50 |
| **tokens/s/gpu(单卡吞吐)** | **64.5** |
| tokens/s(整集群 / 单 decode worker) | 516.0 |
| seq/s(请求速率) | 2.593 |
| seq/s/gpu | 0.3240 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 1.49 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **35.73** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=3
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
| 单 decode step 延时(= TPOT) | **46.514 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 46.514 ms |
| TPOT(decode 平均每 token) | 46.514 ms |
| tokens/s/gpu | 64.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.303 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.919 ms |
| MFU(Σ sol_math / 每步实测) | 7.10% |
| MBU(Σ sol_mem / 每步实测)  | 66.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 1.49 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **35.73** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 30.497 | 65.6% | 8 |
| GEMM | 6.809 | 14.6% | 32 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.251 | 13.4% | 8 |
| Attention | 2.569 | 5.5% | 8 |
| Elementwise / Norm | 0.388 | 0.8% | 24 |
| **合计** | **46.514** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00704846` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0274678` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0274678` | `final = sol_time / scale` |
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
- **模型**:`MiniMaxAI/MiniMax-M2.7`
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
| 单 decode step 延时(= TPOT) | **21.355 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 21.357 ms |
| TPOT(decode 平均每 token) | 21.355 ms |
| tokens/s/gpu | 46.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.715 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.518 ms |
| MFU(Σ sol_math / 每步实测) | 12.71% |
| MBU(Σ sol_mem / 每步实测)  | 53.93% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 0.50 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **34.73** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.714 | 40.8% | 7 |
| GEMM | 5.964 | 27.9% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.344 | 25.0% | 7 |
| Attention | 0.957 | 4.5% | 7 |
| Elementwise / Norm | 0.379 | 1.8% | 21 |
| **合计** | **21.357** | 100.0% | 70 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0020266` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00804525` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00804525` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**451**
- **全局 batch**(DP=1 × per-DP):**451**

### 在 max_bs=451 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.997 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **9020.5** |
| tokens/s(整集群 / 单 decode worker) | 577311.7 |
| seq/s(请求速率) | 2901.064 |
| seq/s/gpu | 45.3290 |

### 在 max_bs=451 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 224.00 |
| 激活 activations | 0.17 |
| NCCL / 其他       | 4.20 |
| **合计**          | **232.87** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=451 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=451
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
| 单 decode step 延时(= TPOT) | **49.997 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 50.001 ms |
| TPOT(decode 平均每 token) | 49.997 ms |
| tokens/s/gpu | 9020.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.562 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.378 ms |
| MFU(Σ sol_math / 每步实测) | 13.12% |
| MBU(Σ sol_mem / 每步实测)  | 60.75% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 224.00 |
| 激活 activations  | 0.17 |
| NCCL / 其他        | 4.20 |
| **合计**           | **232.87** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.682 | 73.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 10.350 | 20.7% | 8 |
| GEMM | 1.542 | 3.1% | 32 |
| MoE 计算 | 0.838 | 1.7% | 8 |
| Elementwise / Norm | 0.590 | 1.2% | 24 |
| **合计** | **50.001** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.100895` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.292798` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.292798` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**45**
- **全局 batch**(DP=1 × per-DP):**45**

### 在 max_bs=45 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.554 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.18 |
| **tokens/s/gpu(单卡吞吐)** | **908.1** |
| tokens/s(整集群 / 单 decode worker) | 7264.8 |
| seq/s(请求速率) | 36.507 |
| seq/s/gpu | 4.5630 |

### 在 max_bs=45 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 22.35 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **44.03** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=45 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=45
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
| 单 decode step 延时(= TPOT) | **49.554 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.556 ms |
| TPOT(decode 平均每 token) | 49.554 ms |
| tokens/s/gpu | 908.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.368 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.566 ms |
| MFU(Σ sol_math / 每步实测) | 16.89% |
| MBU(Σ sol_mem / 每步实测)  | 53.61% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 22.35 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.03** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 18.335 | 37.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 15.043 | 30.4% | 8 |
| MoE 计算 | 12.471 | 25.2% | 8 |
| GEMM | 3.225 | 6.5% | 32 |
| Elementwise / Norm | 0.483 | 1.0% | 24 |
| **合计** | **49.556** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0538255` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.179143` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.179143` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**379**
- **全局 batch**(DP=1 × per-DP):**379**

### 在 max_bs=379 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.987 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **7582.0** |
| tokens/s(整集群 / 单 decode worker) | 60656.2 |
| seq/s(请求速率) | 304.805 |
| seq/s/gpu | 38.1010 |

### 在 max_bs=379 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 188.24 |
| 激活 activations | 0.14 |
| NCCL / 其他       | 4.20 |
| **合计**          | **209.96** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=379 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=379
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
| 单 decode step 延时(= TPOT) | **49.987 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.990 ms |
| TPOT(decode 平均每 token) | 49.987 ms |
| tokens/s/gpu | 7582.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.488 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 27.352 ms |
| MFU(Σ sol_math / 每步实测) | 16.98% |
| MBU(Σ sol_mem / 每步实测)  | 54.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 188.24 |
| 激活 activations  | 0.14 |
| NCCL / 其他        | 4.20 |
| **合计**           | **209.96** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30.826 | 61.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14.169 | 28.3% | 8 |
| MoE 计算 | 2.956 | 5.9% | 8 |
| GEMM | 1.483 | 3.0% | 32 |
| Elementwise / Norm | 0.556 | 1.1% | 24 |
| **合计** | **49.990** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0865297` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.261323` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.261323` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**111**
- **全局 batch**(DP=1 × per-DP):**111**

### 在 max_bs=111 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 43.420 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.03 |
| **tokens/s/gpu(单卡吞吐)** | **2556.4** |
| tokens/s(整集群 / 单 decode worker) | 163611.6 |
| seq/s(请求速率) | 822.169 |
| seq/s/gpu | 12.8460 |

### 在 max_bs=111 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 55.13 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **63.94** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=111 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=111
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
| 单 decode step 延时(= TPOT) | **43.420 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 43.423 ms |
| TPOT(decode 平均每 token) | 43.420 ms |
| tokens/s/gpu | 2556.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.184 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.441 ms |
| MFU(Σ sol_math / 每步实测) | 18.85% |
| MBU(Σ sol_mem / 每步实测)  | 60.89% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 55.13 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.94** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30.094 | 69.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.945 | 18.3% | 8 |
| GEMM | 2.539 | 5.8% | 32 |
| MoE 计算 | 2.294 | 5.3% | 8 |
| Elementwise / Norm | 0.552 | 1.3% | 24 |
| **合计** | **43.423** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0846924` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.257112` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.257112` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**92**
- **全局 batch**(DP=1 × per-DP):**92**

### 在 max_bs=92 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 38.684 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.85 |
| **tokens/s/gpu(单卡吞吐)** | **2378.2** |
| tokens/s(整集群 / 单 decode worker) | 19025.9 |
| seq/s(请求速率) | 95.607 |
| seq/s/gpu | 11.9510 |

### 在 max_bs=92 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 45.69 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.93** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=92 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=92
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
| 单 decode step 延时(= TPOT) | **38.684 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.686 ms |
| TPOT(decode 平均每 token) | 38.684 ms |
| tokens/s/gpu | 2378.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.900 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.178 ms |
| MFU(Σ sol_math / 每步实测) | 12.67% |
| MBU(Σ sol_mem / 每步实测)  | 62.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 45.69 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.93** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17.869 | 46.2% | 8 |
| MoE 计算 | 10.663 | 27.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.159 | 18.5% | 8 |
| GEMM | 2.516 | 6.5% | 32 |
| Elementwise / Norm | 0.480 | 1.2% | 24 |
| **合计** | **38.686** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0525491` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.175594` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.175594` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**175**
- **全局 batch**(DP=1 × per-DP):**175**

### 在 max_bs=175 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 46.160 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.66 |
| **tokens/s/gpu(单卡吞吐)** | **3791.1** |
| tokens/s(整集群 / 单 decode worker) | 242631.8 |
| seq/s(请求速率) | 1219.255 |
| seq/s/gpu | 19.0510 |

### 在 max_bs=175 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 86.92 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.72** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=175 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=175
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
| 单 decode step 延时(= TPOT) | **46.160 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 46.164 ms |
| TPOT(decode 平均每 token) | 46.160 ms |
| tokens/s/gpu | 3791.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.913 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.606 ms |
| MFU(Σ sol_math / 每步实测) | 17.14% |
| MBU(Σ sol_mem / 每步实测)  | 61.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 86.92 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.72** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 33.491 | 72.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.313 | 15.8% | 8 |
| GEMM | 2.474 | 5.4% | 32 |
| MoE 计算 | 2.315 | 5.0% | 8 |
| Elementwise / Norm | 0.571 | 1.2% | 24 |
| **合计** | **46.164** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0931393` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.276117` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.276117` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**92**
- **全局 batch**(DP=1 × per-DP):**92**

### 在 max_bs=92 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 41.433 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.14 |
| **tokens/s/gpu(单卡吞吐)** | **2220.5** |
| tokens/s(整集群 / 单 decode worker) | 17763.7 |
| seq/s(请求速率) | 89.265 |
| seq/s/gpu | 11.1580 |

### 在 max_bs=92 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 45.69 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.93** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=92 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=92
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
| 单 decode step 延时(= TPOT) | **41.433 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 41.435 ms |
| TPOT(decode 平均每 token) | 41.433 ms |
| tokens/s/gpu | 2220.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.273 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.178 ms |
| MFU(Σ sol_math / 每步实测) | 15.14% |
| MBU(Σ sol_mem / 每步实测)  | 58.35% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 45.69 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.93** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17.869 | 43.1% | 8 |
| MoE 计算 | 10.663 | 25.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 9.908 | 23.9% | 8 |
| GEMM | 2.516 | 6.1% | 32 |
| Elementwise / Norm | 0.480 | 1.2% | 24 |
| **合计** | **41.435** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0525491` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.175594` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.175594` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**193**
- **全局 batch**(DP=1 × per-DP):**193**

### 在 max_bs=193 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.932 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.03 |
| **tokens/s/gpu(单卡吞吐)** | **3865.3** |
| tokens/s(整集群 / 单 decode worker) | 247376.9 |
| seq/s(请求速率) | 1243.100 |
| seq/s/gpu | 19.4230 |

### 在 max_bs=193 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 95.86 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **104.66** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=193 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=193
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
| 单 decode step 延时(= TPOT) | **49.932 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.936 ms |
| TPOT(decode 平均每 token) | 49.932 ms |
| tokens/s/gpu | 3865.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.110 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.402 ms |
| MFU(Σ sol_math / 每步实测) | 16.24% |
| MBU(Σ sol_mem / 每步实测)  | 62.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 95.86 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **104.66** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.935 | 74.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.555 | 15.1% | 8 |
| GEMM | 2.503 | 5.0% | 32 |
| MoE 计算 | 2.351 | 4.7% | 8 |
| Elementwise / Norm | 0.592 | 1.2% | 24 |
| **合计** | **49.936** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.101504` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.294078` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.294078` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b200_sxm | b300_sxm | gb300 | h20_96gb | rtx_pro_6000 | l20 | h800_sxm | gb200 | mi308x | mi355x | rtx4090_48gb | h100_sxm | h200_sxm | ascend_950pr | ppu_m530 | rtx_pro_5000 | ppu_m890p | rtx5090 | ppu_m890l | rtx4090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 180 GiB | 288 GiB | 278 GiB | 96 GiB | 96 GiB | 48 GiB | 80 GiB | 185 GiB | 192 GiB | 288 GiB | 48 GiB | 80 GiB | 141 GiB | 128 GiB | 64 GiB | 72 GiB | 144 GiB | 32 GiB | 96 GiB | 24 GiB | b200_sxm=1.28×, b300_sxm=2.04×, gb300=1.97×, h20_96gb=0.68×, rtx_pro_6000=0.68×, l20=0.34×, h800_sxm=0.57×, gb200=1.31×, mi308x=1.36×, mi355x=2.04×, rtx4090_48gb=0.34×, h100_sxm=0.57×, h200_sxm=1.00×, ascend_950pr=0.91×, ppu_m530=0.45×, rtx_pro_5000=0.51×, ppu_m890p=1.02×, rtx5090=0.23×, ppu_m890l=0.68×, rtx4090=0.17× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 1.6 TB/s | 0.9 TB/s | 3.4 TB/s | 8.0 TB/s | 5.3 TB/s | 8.0 TB/s | 1.0 TB/s | 3.4 TB/s | 4.8 TB/s | 1.6 TB/s | 2.4 TB/s | 1.3 TB/s | 3.4 TB/s | 1.8 TB/s | 3.4 TB/s | 1.0 TB/s | b200_sxm=1.95×, b300_sxm=1.95×, gb300=1.95×, h20_96gb=1.00×, rtx_pro_6000=0.39×, l20=0.21×, h800_sxm=0.82×, gb200=1.95×, mi308x=1.29×, mi355x=1.95×, rtx4090_48gb=0.25×, h100_sxm=0.82×, h200_sxm=1.17×, ascend_950pr=0.39×, ppu_m530=0.59×, rtx_pro_5000=0.33×, ppu_m890p=0.83×, rtx5090=0.44×, ppu_m890l=0.83×, rtx4090=0.25× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 468 TFLOPS | 239 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 203 TFLOPS | 2517 TFLOPS | 330 TFLOPS | 989 TFLOPS | 989 TFLOPS | 425 TFLOPS | 246 TFLOPS | 274 TFLOPS | 415 TFLOPS | 419 TFLOPS | 383 TFLOPS | 330 TFLOPS | b200_sxm=15.20×, b300_sxm=15.20×, gb300=16.89×, h20_96gb=1.00×, rtx_pro_6000=3.16×, l20=1.61×, h800_sxm=6.68×, gb200=16.89×, mi308x=1.37×, mi355x=17.00×, rtx4090_48gb=2.23×, h100_sxm=6.68×, h200_sxm=6.68×, ascend_950pr=2.87×, ppu_m530=1.66×, rtx_pro_5000=1.85×, ppu_m890p=2.80×, rtx5090=2.83×, ppu_m890l=2.59×, rtx4090=2.23× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 1000 TFLOPS | 478 TFLOPS | 1979 TFLOPS | 5000 TFLOPS | 406 TFLOPS | 5033 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 491 TFLOPS | 549 TFLOPS | 830 TFLOPS | 838 TFLOPS | 766 TFLOPS | 661 TFLOPS | b200_sxm=15.20×, b300_sxm=15.20×, gb300=16.89×, h20_96gb=1.00×, rtx_pro_6000=3.38×, l20=1.61×, h800_sxm=6.69×, gb200=16.89×, mi308x=1.37×, mi355x=17.00×, rtx4090_48gb=2.23×, h100_sxm=6.68×, h200_sxm=6.68×, ascend_950pr=2.70×, ppu_m530=1.66×, rtx_pro_5000=1.85×, ppu_m890p=2.80×, rtx5090=2.83×, ppu_m890l=2.59×, rtx4090=2.23× |
| FP4 TFLOPS | — | 9000 TFLOPS | 13125 TFLOPS | 15000 TFLOPS | — | 2000 TFLOPS | — | — | 10000 TFLOPS | — | 10066 TFLOPS | — | — | — | 1600 TFLOPS | 982 TFLOPS | 1098 TFLOPS | 1660 TFLOPS | 1678 TFLOPS | 1532 TFLOPS | — | b200_sxm=—, b300_sxm=—, gb300=—, h20_96gb=—, rtx_pro_6000=—, l20=—, h800_sxm=—, gb200=—, mi308x=—, mi355x=—, rtx4090_48gb=—, h100_sxm=—, h200_sxm=—, ascend_950pr=—, ppu_m530=—, rtx_pro_5000=—, ppu_m890p=—, rtx5090=—, ppu_m890l=—, rtx4090=— |
| TDP | 400 W | 1000 W | 1400 W | 1400 W | 500 W | 600 W | 275 W | 700 W | 1200 W | 650 W | 750 W | 450 W | 700 W | 700 W | 600 W | 450 W | 250 W | 1000 W | 575 W | 850 W | 450 W | b200_sxm=2.50×, b300_sxm=3.50×, gb300=3.50×, h20_96gb=1.25×, rtx_pro_6000=1.50×, l20=0.69×, h800_sxm=1.75×, gb200=3.00×, mi308x=1.62×, mi355x=1.88×, rtx4090_48gb=1.12×, h100_sxm=1.75×, h200_sxm=1.75×, ascend_950pr=1.50×, ppu_m530=1.12×, rtx_pro_5000=0.62×, ppu_m890p=2.50×, rtx5090=1.44×, ppu_m890l=2.12×, rtx4090=1.12× |
| SM 架构版本 | 90 | 100 | 103 | 103 | 90 | 100 | 89 | 90 | 100 | 0 | 0 | 89 | 90 | 90 | 0 | 0 | 100 | 0 | 100 | 0 | 89 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 4 | 64 | 8 | 64 | 8 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 48 GB/s | 25 GB/s | 200 GB/s | 900 GB/s | 448 GB/s | 538 GB/s | 28 GB/s | 450 GB/s | 450 GB/s | 150 GB/s | 400 GB/s | 48 GB/s | 800 GB/s | 48 GB/s | 800 GB/s | 28 GB/s | b200_sxm=2.00×, b300_sxm=2.00×, gb300=2.00×, h20_96gb=1.00×, rtx_pro_6000=0.11×, l20=0.06×, h800_sxm=0.44×, gb200=2.00×, mi308x=1.00×, mi355x=1.19×, rtx4090_48gb=0.06×, h100_sxm=1.00×, h200_sxm=1.00×, ascend_950pr=0.33×, ppu_m530=0.89×, rtx_pro_5000=0.11×, ppu_m890p=1.78×, rtx5090=0.11×, ppu_m890l=1.78×, rtx4090=0.06× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | b200_sxm=2.00×, b300_sxm=2.00×, gb300=18.00×, h20_96gb=1.00×, rtx_pro_6000=1.00×, l20=1.00×, h800_sxm=1.00×, gb200=18.00×, mi308x=1.00×, mi355x=1.00×, rtx4090_48gb=1.00×, h100_sxm=1.00×, h200_sxm=1.00×, ascend_950pr=1.00×, ppu_m530=8.00×, rtx_pro_5000=1.00×, ppu_m890p=16.00×, rtx5090=1.00×, ppu_m890l=16.00×, rtx4090=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | pcie | nvswitch | nvswitch | fullmesh | fullmesh | pcie | nvswitch | nvswitch | fullmesh | icn_switch | pcie | icn_switch | pcie | icn_switch | pcie | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | b200_sxm=2.00×, b300_sxm=2.00×, gb300=1.00×, h20_96gb=1.00×, rtx_pro_6000=1.00×, l20=0.50×, h800_sxm=1.00×, gb200=1.00×, mi308x=1.00×, mi355x=1.00×, rtx4090_48gb=0.50×, h100_sxm=1.00×, h200_sxm=1.00×, ascend_950pr=1.00×, ppu_m530=2.00×, rtx_pro_5000=1.00×, ppu_m890p=2.00×, rtx5090=1.00×, ppu_m890l=2.00×, rtx4090=0.50× |

## 端到端对比

| 指标 | h20 | b200_sxm | b300_sxm | gb300 | h20_96gb | rtx_pro_6000 | l20 | h800_sxm | gb200 | mi308x | mi355x | rtx4090_48gb | h100_sxm | h200_sxm | ascend_950pr | ppu_m530 | rtx_pro_5000 | ppu_m890p | rtx5090 | ppu_m890l | rtx4090 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **26** | **41** | **62** | **65** | **16** | **8** | **2** | **12** | **46** | **36** | **61** | **2** | **12** | **28** | **6** | **14** | **6** | **27** | **2** | **22** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 208 | 328 | 496 | 4160 | 128 | 64 | 16 | 96 | 2944 | 288 | 488 | 16 | 96 | 224 | 24 | 896 | 48 | 1728 | 16 | 1408 | 8 | — |
| 单 decode step 延时(= TPOT) | 49.077 ms | 36.140 ms | 49.790 ms | 49.580 ms | 36.380 ms | 48.233 ms | 45.135 ms | 37.201 ms | 37.230 ms | 49.590 ms | 49.893 ms | 39.613 ms | 36.842 ms | 45.100 ms | 46.678 ms | 39.246 ms | 47.752 ms | 49.250 ms | 19.858 ms | 41.677 ms | 25.454 ms | b200_sxm=0.74×, b300_sxm=1.01×, gb300=1.01×, h20_96gb=0.74×, rtx_pro_6000=0.98×, l20=0.92×, h800_sxm=0.76×, gb200=0.76×, mi308x=1.01×, mi355x=1.02×, rtx4090_48gb=0.81×, h100_sxm=0.75×, h200_sxm=0.92×, ascend_950pr=0.95×, ppu_m530=0.80×, rtx_pro_5000=0.97×, ppu_m890p=1.00×, rtx5090=0.40×, ppu_m890l=0.85×, rtx4090=0.52×  (越低越好) |
| tokens/s/gpu | 529.778 | 1134.479 | 1245.241 | 1311.022 | 439.802 | 165.863 | 44.311 | 322.576 | 1235.563 | 725.951 | 1222.622 | 50.488 | 325.715 | 620.836 | 128.541 | 356.727 | 125.650 | 548.222 | 100.716 | 527.873 | 39.286 | b200_sxm=2.14×, b300_sxm=2.35×, gb300=2.47×, h20_96gb=0.83×, rtx_pro_6000=0.31×, l20=0.08×, h800_sxm=0.61×, gb200=2.33×, mi308x=1.37×, mi355x=2.31×, rtx4090_48gb=0.10×, h100_sxm=0.61×, h200_sxm=1.17×, ascend_950pr=0.24×, ppu_m530=0.67×, rtx_pro_5000=0.24×, ppu_m890p=1.03×, rtx5090=0.19×, ppu_m890l=1.00×, rtx4090=0.07×  (越高越好) |
| Σ sol_math(SDK 口径) | 9.032 ms | 3.283 ms | 3.653 ms | 3.623 ms | 6.512 ms | 3.868 ms | 3.208 ms | 3.233 ms | 3.319 ms | 9.305 ms | 3.964 ms | 3.079 ms | 3.054 ms | 3.820 ms | 3.200 ms | 4.416 ms | 3.822 ms | 4.656 ms | 2.850 ms | 4.388 ms | 2.780 ms | b200_sxm=0.36×, b300_sxm=0.40×, gb300=0.40×, h20_96gb=0.72×, rtx_pro_6000=0.43×, l20=0.36×, h800_sxm=0.36×, gb200=0.37×, mi308x=1.03×, mi355x=0.44×, rtx4090_48gb=0.34×, h100_sxm=0.34×, h200_sxm=0.42×, ascend_950pr=0.35×, ppu_m530=0.49×, rtx_pro_5000=0.42×, ppu_m890p=0.52×, rtx5090=0.32×, ppu_m890l=0.49×, rtx4090=0.31×  (越低越好) |
| Σ sol_mem(SDK 口径) | 33.753 ms | 23.260 ms | 33.979 ms | 33.783 ms | 23.786 ms | 32.140 ms | 30.408 ms | 24.232 ms | 24.085 ms | 33.821 ms | 33.469 ms | 26.064 ms | 24.232 ms | 30.533 ms | 31.913 ms | 25.836 ms | 32.114 ms | 33.850 ms | 10.516 ms | 27.845 ms | 15.046 ms | b200_sxm=0.69×, b300_sxm=1.01×, gb300=1.00×, h20_96gb=0.70×, rtx_pro_6000=0.95×, l20=0.90×, h800_sxm=0.72×, gb200=0.71×, mi308x=1.00×, mi355x=0.99×, rtx4090_48gb=0.77×, h100_sxm=0.72×, h200_sxm=0.90×, ascend_950pr=0.95×, ppu_m530=0.77×, rtx_pro_5000=0.95×, ppu_m890p=1.00×, rtx5090=0.31×, ppu_m890l=0.82×, rtx4090=0.45×  (越低越好) |
| MFU | 18.40 % | 9.09 % | 7.34 % | 7.31 % | 17.90 % | 8.02 % | 7.11 % | 8.69 % | 8.91 % | 18.76 % | 7.95 % | 7.77 % | 8.29 % | 8.47 % | 6.85 % | 11.25 % | 8.00 % | 9.45 % | 14.35 % | 10.53 % | 10.92 % | b200_sxm=0.49×, b300_sxm=0.40×, gb300=0.40×, h20_96gb=0.97×, rtx_pro_6000=0.44×, l20=0.39×, h800_sxm=0.47×, gb200=0.48×, mi308x=1.02×, mi355x=0.43×, rtx4090_48gb=0.42×, h100_sxm=0.45×, h200_sxm=0.46×, ascend_950pr=0.37×, ppu_m530=0.61×, rtx_pro_5000=0.43×, ppu_m890p=0.51×, rtx5090=0.78×, ppu_m890l=0.57×, rtx4090=0.59×  (越高越好) |
| MBU | 68.77 % | 64.36 % | 68.25 % | 68.14 % | 65.38 % | 66.64 % | 67.37 % | 65.14 % | 64.69 % | 68.20 % | 67.08 % | 65.80 % | 65.77 % | 67.70 % | 68.37 % | 65.83 % | 67.25 % | 68.73 % | 52.96 % | 66.81 % | 59.10 % | b200_sxm=0.94×, b300_sxm=0.99×, gb300=0.99×, h20_96gb=0.95×, rtx_pro_6000=0.97×, l20=0.98×, h800_sxm=0.95×, gb200=0.94×, mi308x=0.99×, mi355x=0.98×, rtx4090_48gb=0.96×, h100_sxm=0.96×, h200_sxm=0.98×, ascend_950pr=0.99×, ppu_m530=0.96×, rtx_pro_5000=0.98×, ppu_m890p=1.00×, rtx5090=0.77×, ppu_m890l=0.97×, rtx4090=0.86×  (越高越好) |
| 显存合计 / 容量 | 133.2 / 141 GiB (✅) | 177.8 / 180 GiB (✅) | 257.8 / 288 GiB (✅) | 256.3 / 278 GiB (✅) | 95.2 / 96 GiB (✅) | 52.1 / 96 GiB (✅) | 41.9 / 48 GiB (✅) | 79.9 / 80 GiB (✅) | 184.0 / 185 GiB (✅) | 171.3 / 192 GiB (✅) | 254.0 / 288 GiB (✅) | 41.9 / 48 GiB (✅) | 79.9 / 80 GiB (✅) | 140.9 / 141 GiB (✅) | 59.2 / 128 GiB (✅) | 62.1 / 64 GiB (✅) | 44.5 / 72 GiB (✅) | 111.6 / 144 GiB (✅) | 29.3 / 32 GiB (✅) | 92.6 / 96 GiB (✅) | 38.0 / 24 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | h20 | b200_sxm | b300_sxm | gb300 | h20_96gb | rtx_pro_6000 | l20 | h800_sxm | gb200 | mi308x | mi355x | rtx4090_48gb | h100_sxm | h200_sxm | ascend_950pr | ppu_m530 | rtx_pro_5000 | ppu_m890p | rtx5090 | ppu_m890l | rtx4090 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=26  TPOT=49.08ms  tok/s/gpu=529.8 | max_bs=41  TPOT=36.14ms  tok/s/gpu=1134.5 | max_bs=62  TPOT=49.79ms  tok/s/gpu=1245.2 | max_bs=65  TPOT=49.58ms  tok/s/gpu=1311.0 | max_bs=16  TPOT=36.38ms  tok/s/gpu=439.8 | max_bs=8  TPOT=48.23ms  tok/s/gpu=165.9 | max_bs=2  TPOT=45.13ms  tok/s/gpu=44.3 | max_bs=12  TPOT=37.20ms  tok/s/gpu=322.6 | max_bs=46  TPOT=37.23ms  tok/s/gpu=1235.6 | max_bs=36  TPOT=49.59ms  tok/s/gpu=726.0 | max_bs=61  TPOT=49.89ms  tok/s/gpu=1222.6 | max_bs=2  TPOT=39.61ms  tok/s/gpu=50.5 | max_bs=12  TPOT=36.84ms  tok/s/gpu=325.7 | max_bs=28  TPOT=45.10ms  tok/s/gpu=620.8 | max_bs=6  TPOT=46.68ms  tok/s/gpu=128.5 | max_bs=14  TPOT=39.25ms  tok/s/gpu=356.7 | max_bs=6  TPOT=47.75ms  tok/s/gpu=125.7 | max_bs=27  TPOT=49.25ms  tok/s/gpu=548.2 | max_bs=2  TPOT=19.86ms  tok/s/gpu=100.7 | max_bs=22  TPOT=41.68ms  tok/s/gpu=527.9 | — |

## 大类耗时对比

| 算子大类 | h20 | b200_sxm | b300_sxm | gb300 | h20_96gb | rtx_pro_6000 | l20 | h800_sxm | gb200 | mi308x | mi355x | rtx4090_48gb | h100_sxm | h200_sxm | ascend_950pr | ppu_m530 | rtx_pro_5000 | ppu_m890p | rtx5090 | ppu_m890l | rtx4090 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 32.309 ms | 26.111 ms | 39.485 ms | 41.396 ms | 19.882 ms | 25.522 ms | 11.794 ms | 18.250 ms | 29.295 ms | 34.606 ms | 38.848 ms | 10.109 ms | 18.250 ms | 29.720 ms | 19.106 ms | 29.720 ms | 22.745 ms | 40.459 ms | 5.661 ms | 32.967 ms | 5.056 ms | -6.198 ms | 0.81× |
| MoE 计算 | 8.605 ms | 2.798 ms | 2.807 ms | 0.649 ms | 8.589 ms | 12.384 ms | 20.332 ms | 10.503 ms | 0.640 ms | 6.669 ms | 2.807 ms | 17.427 ms | 10.503 ms | 7.353 ms | 18.527 ms | 1.360 ms | 14.710 ms | 1.066 ms | 5.490 ms | 1.060 ms | 8.714 ms | -5.807 ms | 0.33× |
| GEMM | 2.184 ms | 1.387 ms | 1.392 ms | 1.393 ms | 2.177 ms | 3.180 ms | 6.806 ms | 2.453 ms | 1.388 ms | 1.905 ms | 1.392 ms | 5.966 ms | 2.453 ms | 2.002 ms | 3.174 ms | 2.432 ms | 3.601 ms | 1.998 ms | 2.920 ms | 1.995 ms | 5.964 ms | -0.796 ms | 0.64× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.581 ms | 5.450 ms | 5.701 ms | 5.737 ms | 5.342 ms | 6.753 ms | 5.820 ms | 5.605 ms | 5.510 ms | 6.009 ms | 6.442 ms | 5.728 ms | 5.247 ms | 5.629 ms | 5.482 ms | 5.336 ms | 6.304 ms | 5.323 ms | 5.408 ms | 5.256 ms | 5.344 ms | -0.131 ms | 0.98× |
| Elementwise / Norm | 0.399 ms | 0.395 ms | 0.405 ms | 0.406 ms | 0.390 ms | 0.394 ms | 0.384 ms | 0.389 ms | 0.397 ms | 0.401 ms | 0.404 ms | 0.383 ms | 0.389 ms | 0.397 ms | 0.389 ms | 0.397 ms | 0.392 ms | 0.405 ms | 0.379 ms | 0.400 ms | 0.379 ms | -0.005 ms | 0.99× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **529.8**,`b200_sxm` = **1134.5**,后者高 **2.14×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| Attention | 32.309  (65.8%) | 26.111  (72.2%) |
| MoE 计算 | 8.605  (17.5%) | 2.798  (7.7%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.581  (11.4%) | 5.450  (15.1%) |
| GEMM | 2.184  (4.4%) | 1.387  (3.8%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **32.31 ms**,占 66%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 16.56 ms(省 15.75 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **8.60 ms**,占 18%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 4.41 ms(省 4.19 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **5.58 ms**,占 11%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 0.37 ms(省 5.21 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**26**
- **全局 batch**(DP=1 × per-DP):**26**

### 在 max_bs=26 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.077 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.38 |
| **tokens/s/gpu(单卡吞吐)** | **529.8** |
| tokens/s(整集群 / 单 decode worker) | 4238.2 |
| seq/s(请求速率) | 21.298 |
| seq/s/gpu | 2.6620 |

### 在 max_bs=26 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 99.00 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **133.24** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=26 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **49.077 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.078 ms |
| TPOT(decode 平均每 token) | 49.077 ms |
| tokens/s/gpu | 529.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9.032 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.753 ms |
| MFU(Σ sol_math / 每步实测) | 18.40% |
| MBU(Σ sol_mem / 每步实测)  | 68.77% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 99.00 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **133.24** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 32.309 | 65.8% | 8 |
| MoE 计算 | 8.605 | 17.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.581 | 11.4% | 8 |
| GEMM | 2.184 | 4.4% | 32 |
| Elementwise / Norm | 0.399 | 0.8% | 24 |
| **合计** | **49.078** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0127798` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0487816` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0487816` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**41**
- **全局 batch**(DP=1 × per-DP):**41**

### 在 max_bs=41 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 36.140 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 27.67 |
| **tokens/s/gpu(单卡吞吐)** | **1134.5** |
| tokens/s(整集群 / 单 decode worker) | 9075.8 |
| seq/s(请求速率) | 45.607 |
| seq/s/gpu | 5.7010 |

### 在 max_bs=41 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 156.12 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **177.80** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=41 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=41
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
| 单 decode step 延时(= TPOT) | **36.140 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 36.140 ms |
| TPOT(decode 平均每 token) | 36.140 ms |
| tokens/s/gpu | 1134.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.283 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.260 ms |
| MFU(Σ sol_math / 每步实测) | 9.09% |
| MBU(Σ sol_mem / 每步实测)  | 64.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 156.12 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **177.80** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26.111 | 72.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.450 | 15.1% | 8 |
| MoE 计算 | 2.798 | 7.7% | 8 |
| GEMM | 1.387 | 3.8% | 32 |
| Elementwise / Norm | 0.395 | 1.1% | 24 |
| **合计** | **36.140** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0103601` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0398905` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0398905` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**62**
- **全局 batch**(DP=1 × per-DP):**62**

### 在 max_bs=62 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.790 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.09 |
| **tokens/s/gpu(单卡吞吐)** | **1245.2** |
| tokens/s(整集群 / 单 decode worker) | 9961.9 |
| seq/s(请求速率) | 50.060 |
| seq/s/gpu | 6.2570 |

### 在 max_bs=62 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 236.09 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **257.77** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=62 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=62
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
| 单 decode step 延时(= TPOT) | **49.790 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.790 ms |
| TPOT(decode 平均每 token) | 49.790 ms |
| tokens/s/gpu | 1245.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.653 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.979 ms |
| MFU(Σ sol_math / 每步实测) | 7.34% |
| MBU(Σ sol_mem / 每步实测)  | 68.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 236.09 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **257.77** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 39.485 | 79.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.701 | 11.4% | 8 |
| MoE 计算 | 2.807 | 5.6% | 8 |
| GEMM | 1.392 | 2.8% | 32 |
| Elementwise / Norm | 0.405 | 0.8% | 24 |
| **合计** | **49.790** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0155632` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.05882` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.05882` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**65**
- **全局 batch**(DP=1 × per-DP):**65**

### 在 max_bs=65 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.580 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.17 |
| **tokens/s/gpu(单卡吞吐)** | **1311.0** |
| tokens/s(整集群 / 单 decode worker) | 83905.4 |
| seq/s(请求速率) | 421.635 |
| seq/s/gpu | 6.5880 |

### 在 max_bs=65 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 247.51 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **256.32** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=65 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=65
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
| 单 decode step 延时(= TPOT) | **49.580 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.580 ms |
| TPOT(decode 平均每 token) | 49.580 ms |
| tokens/s/gpu | 1311.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.623 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.783 ms |
| MFU(Σ sol_math / 每步实测) | 7.31% |
| MBU(Σ sol_mem / 每步实测)  | 68.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 247.51 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **256.32** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 41.396 | 83.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.737 | 11.6% | 8 |
| GEMM | 1.393 | 2.8% | 32 |
| MoE 计算 | 0.649 | 1.3% | 8 |
| Elementwise / Norm | 0.406 | 0.8% | 24 |
| **合计** | **49.580** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0163009` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0614476` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0614476` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**16**
- **全局 batch**(DP=1 × per-DP):**16**

### 在 max_bs=16 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 36.380 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 27.49 |
| **tokens/s/gpu(单卡吞吐)** | **439.8** |
| tokens/s(整集群 / 单 decode worker) | 3518.4 |
| seq/s(请求速率) | 17.680 |
| seq/s/gpu | 2.2100 |

### 在 max_bs=16 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 60.93 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.16** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=16 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=16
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
| 单 decode step 延时(= TPOT) | **36.380 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 36.380 ms |
| TPOT(decode 平均每 token) | 36.380 ms |
| tokens/s/gpu | 439.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.512 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.786 ms |
| MFU(Σ sol_math / 每步实测) | 17.90% |
| MBU(Σ sol_mem / 每步实测)  | 65.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 60.93 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.16** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19.882 | 54.7% | 8 |
| MoE 计算 | 8.589 | 23.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.342 | 14.7% | 8 |
| GEMM | 2.177 | 6.0% | 32 |
| Elementwise / Norm | 0.390 | 1.1% | 24 |
| **合计** | **36.380** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00791314` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0307404` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0307404` | `final = sol_time / scale` |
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
| 实测 TPOT | 48.233 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.73 |
| **tokens/s/gpu(单卡吞吐)** | **165.9** |
| tokens/s(整集群 / 单 decode worker) | 1326.9 |
| seq/s(请求速率) | 6.668 |
| seq/s/gpu | 0.8330 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 30.46 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **52.14** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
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
| 单 decode step 延时(= TPOT) | **48.233 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.233 ms |
| TPOT(decode 平均每 token) | 48.233 ms |
| tokens/s/gpu | 165.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.868 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 32.140 ms |
| MFU(Σ sol_math / 每步实测) | 8.02% |
| MBU(Σ sol_mem / 每步实测)  | 66.64% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 30.46 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **52.14** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25.522 | 52.9% | 8 |
| MoE 计算 | 12.384 | 25.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.753 | 14.0% | 8 |
| GEMM | 3.180 | 6.6% | 32 |
| Elementwise / Norm | 0.394 | 0.8% | 24 |
| **合计** | **48.233** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0101293` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0390346` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0390346` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 45.135 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.16 |
| **tokens/s/gpu(单卡吞吐)** | **44.3** |
| tokens/s(整集群 / 单 decode worker) | 354.5 |
| seq/s(请求速率) | 1.781 |
| seq/s/gpu | 0.2230 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 7.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **41.85** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=2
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
| 单 decode step 延时(= TPOT) | **45.135 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 45.135 ms |
| TPOT(decode 平均每 token) | 45.135 ms |
| tokens/s/gpu | 44.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.208 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.408 ms |
| MFU(Σ sol_math / 每步实测) | 7.11% |
| MBU(Σ sol_mem / 每步实测)  | 67.37% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.85** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 20.332 | 45.0% | 8 |
| Attention | 11.794 | 26.1% | 8 |
| GEMM | 6.806 | 15.1% | 32 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.820 | 12.9% | 8 |
| Elementwise / Norm | 0.384 | 0.9% | 24 |
| **合计** | **45.135** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**12**
- **全局 batch**(DP=1 × per-DP):**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 37.201 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.88 |
| **tokens/s/gpu(单卡吞吐)** | **322.6** |
| tokens/s(整集群 / 单 decode worker) | 2580.6 |
| seq/s(请求速率) | 12.968 |
| seq/s/gpu | 1.6210 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 45.69 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.93** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=12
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
| 单 decode step 延时(= TPOT) | **37.201 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.201 ms |
| TPOT(decode 平均每 token) | 37.201 ms |
| tokens/s/gpu | 322.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.233 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.232 ms |
| MFU(Σ sol_math / 每步实测) | 8.69% |
| MBU(Σ sol_mem / 每步实测)  | 65.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 45.69 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.93** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 18.250 | 49.1% | 8 |
| MoE 计算 | 10.503 | 28.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.605 | 15.1% | 8 |
| GEMM | 2.453 | 6.6% | 32 |
| Elementwise / Norm | 0.389 | 1.0% | 24 |
| **合计** | **37.201** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00726946` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0283062` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0283062` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**46**
- **全局 batch**(DP=1 × per-DP):**46**

### 在 max_bs=46 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 37.230 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.86 |
| **tokens/s/gpu(单卡吞吐)** | **1235.6** |
| tokens/s(整集群 / 单 decode worker) | 79076.1 |
| seq/s(请求速率) | 397.367 |
| seq/s/gpu | 6.2090 |

### 在 max_bs=46 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 175.16 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **183.97** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=46 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=46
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
| 单 decode step 延时(= TPOT) | **37.230 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.230 ms |
| TPOT(decode 平均每 token) | 37.230 ms |
| tokens/s/gpu | 1235.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.319 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.085 ms |
| MFU(Σ sol_math / 每步实测) | 8.91% |
| MBU(Σ sol_mem / 每步实测)  | 64.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 175.16 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **183.97** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.295 | 78.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.510 | 14.8% | 8 |
| GEMM | 1.388 | 3.7% | 32 |
| MoE 计算 | 0.640 | 1.7% | 8 |
| Elementwise / Norm | 0.397 | 1.1% | 24 |
| **合计** | **37.230** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0116052` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0444847` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0444847` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**36**
- **全局 batch**(DP=1 × per-DP):**36**

### 在 max_bs=36 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.590 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.16 |
| **tokens/s/gpu(单卡吞吐)** | **726.0** |
| tokens/s(整集群 / 单 decode worker) | 5807.6 |
| seq/s(请求速率) | 29.184 |
| seq/s/gpu | 3.6480 |

### 在 max_bs=36 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 137.08 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **171.32** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=36 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=36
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
| 单 decode step 延时(= TPOT) | **49.590 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.591 ms |
| TPOT(decode 平均每 token) | 49.590 ms |
| tokens/s/gpu | 726.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9.305 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.821 ms |
| MFU(Σ sol_math / 每步实测) | 18.76% |
| MBU(Σ sol_mem / 每步实测)  | 68.20% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 137.08 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **171.32** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.606 | 69.8% | 8 |
| MoE 计算 | 6.669 | 13.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.009 | 12.1% | 8 |
| GEMM | 1.905 | 3.8% | 32 |
| Elementwise / Norm | 0.401 | 0.8% | 24 |
| **合计** | **49.591** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0136732` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0520252` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0520252` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**61**
- **全局 batch**(DP=1 × per-DP):**61**

### 在 max_bs=61 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.893 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.04 |
| **tokens/s/gpu(单卡吞吐)** | **1222.6** |
| tokens/s(整集群 / 单 decode worker) | 9781.0 |
| seq/s(请求速率) | 49.151 |
| seq/s/gpu | 6.1440 |

### 在 max_bs=61 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 232.28 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **253.96** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=61 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=61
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
| 单 decode step 延时(= TPOT) | **49.893 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.893 ms |
| TPOT(decode 平均每 token) | 49.893 ms |
| tokens/s/gpu | 1222.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.964 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.469 ms |
| MFU(Σ sol_math / 每步实测) | 7.95% |
| MBU(Σ sol_mem / 每步实测)  | 67.08% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 232.28 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **253.96** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 38.848 | 77.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.442 | 12.9% | 8 |
| MoE 计算 | 2.807 | 5.6% | 8 |
| GEMM | 1.392 | 2.8% | 32 |
| Elementwise / Norm | 0.404 | 0.8% | 24 |
| **合计** | **49.893** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.015317` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.05794` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.05794` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 39.613 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.24 |
| **tokens/s/gpu(单卡吞吐)** | **50.5** |
| tokens/s(整集群 / 单 decode worker) | 403.9 |
| seq/s(请求速率) | 2.030 |
| seq/s/gpu | 0.2540 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 7.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **41.85** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=2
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
| 单 decode step 延时(= TPOT) | **39.613 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 39.613 ms |
| TPOT(decode 平均每 token) | 39.613 ms |
| tokens/s/gpu | 50.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.079 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 26.064 ms |
| MFU(Σ sol_math / 每步实测) | 7.77% |
| MBU(Σ sol_mem / 每步实测)  | 65.80% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.85** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 17.427 | 44.0% | 8 |
| Attention | 10.109 | 25.5% | 8 |
| GEMM | 5.966 | 15.1% | 32 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.728 | 14.5% | 8 |
| Elementwise / Norm | 0.383 | 1.0% | 24 |
| **合计** | **39.613** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0159303` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0159303` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**12**
- **全局 batch**(DP=1 × per-DP):**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 36.842 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 27.14 |
| **tokens/s/gpu(单卡吞吐)** | **325.7** |
| tokens/s(整集群 / 单 decode worker) | 2605.7 |
| seq/s(请求速率) | 13.094 |
| seq/s/gpu | 1.6370 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 45.69 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.93** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=12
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
| 单 decode step 延时(= TPOT) | **36.842 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 36.842 ms |
| TPOT(decode 平均每 token) | 36.842 ms |
| tokens/s/gpu | 325.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.054 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.232 ms |
| MFU(Σ sol_math / 每步实测) | 8.29% |
| MBU(Σ sol_mem / 每步实测)  | 65.77% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 45.69 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.93** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 18.250 | 49.5% | 8 |
| MoE 计算 | 10.503 | 28.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.247 | 14.2% | 8 |
| GEMM | 2.453 | 6.7% | 32 |
| Elementwise / Norm | 0.389 | 1.1% | 24 |
| **合计** | **36.842** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00726946` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0283062` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0283062` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**28**
- **全局 batch**(DP=1 × per-DP):**28**

### 在 max_bs=28 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 45.100 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.17 |
| **tokens/s/gpu(单卡吞吐)** | **620.8** |
| tokens/s(整集群 / 单 decode worker) | 4966.7 |
| seq/s(请求速率) | 24.958 |
| seq/s/gpu | 3.1200 |

### 在 max_bs=28 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 106.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.86** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=28 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=28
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
| 单 decode step 延时(= TPOT) | **45.100 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 45.101 ms |
| TPOT(decode 平均每 token) | 45.100 ms |
| tokens/s/gpu | 620.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.820 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.533 ms |
| MFU(Σ sol_math / 每步实测) | 8.47% |
| MBU(Σ sol_mem / 每步实测)  | 67.70% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 106.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.86** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.720 | 65.9% | 8 |
| MoE 计算 | 7.353 | 16.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.629 | 12.5% | 8 |
| GEMM | 2.002 | 4.4% | 32 |
| Elementwise / Norm | 0.397 | 0.9% | 24 |
| **合计** | **45.101** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0117709` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0450931` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0450931` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**6**
- **全局 batch**(DP=1 × per-DP):**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 46.678 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.42 |
| **tokens/s/gpu(单卡吞吐)** | **128.5** |
| tokens/s(整集群 / 单 decode worker) | 514.2 |
| seq/s(请求速率) | 2.584 |
| seq/s/gpu | 0.6460 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 32.09 |
| KV cache         | 22.85 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **59.24** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=32000, OSL=200, BS=6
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
| 单 decode step 延时(= TPOT) | **46.678 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 46.678 ms |
| TPOT(decode 平均每 token) | 46.678 ms |
| tokens/s/gpu | 128.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.200 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.913 ms |
| MFU(Σ sol_math / 每步实测) | 6.85% |
| MBU(Σ sol_mem / 每步实测)  | 68.37% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 32.09 |
| KV cache          | 22.85 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.24** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19.106 | 40.9% | 8 |
| MoE 计算 | 18.527 | 39.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.482 | 11.7% | 8 |
| GEMM | 3.174 | 6.8% | 32 |
| Elementwise / Norm | 0.389 | 0.8% | 24 |
| **合计** | **46.678** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00760697` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.029584` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.029584` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**14**
- **全局 batch**(DP=1 × per-DP):**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 39.246 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.48 |
| **tokens/s/gpu(单卡吞吐)** | **356.7** |
| tokens/s(整集群 / 单 decode worker) | 22830.5 |
| seq/s(请求速率) | 114.726 |
| seq/s/gpu | 1.7930 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 53.31 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **62.12** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=14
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
| 单 decode step 延时(= TPOT) | **39.246 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 39.246 ms |
| TPOT(decode 平均每 token) | 39.246 ms |
| tokens/s/gpu | 356.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.416 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 25.836 ms |
| MFU(Σ sol_math / 每步实测) | 11.25% |
| MBU(Σ sol_mem / 每步实测)  | 65.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 53.31 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **62.12** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.720 | 75.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.336 | 13.6% | 8 |
| GEMM | 2.432 | 6.2% | 32 |
| MoE 计算 | 1.360 | 3.5% | 8 |
| Elementwise / Norm | 0.397 | 1.0% | 24 |
| **合计** | **39.246** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0117709` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0450931` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0450931` | `final = sol_time / scale` |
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
| 实测 TPOT | 47.752 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.94 |
| **tokens/s/gpu(单卡吞吐)** | **125.7** |
| tokens/s(整集群 / 单 decode worker) | 1005.2 |
| seq/s(请求速率) | 5.051 |
| seq/s/gpu | 0.6310 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 22.85 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **44.53** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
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
| 单 decode step 延时(= TPOT) | **47.752 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.752 ms |
| TPOT(decode 平均每 token) | 47.752 ms |
| tokens/s/gpu | 125.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.822 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 32.114 ms |
| MFU(Σ sol_math / 每步实测) | 8.00% |
| MBU(Σ sol_mem / 每步实测)  | 67.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 22.85 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.53** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.745 | 47.6% | 8 |
| MoE 计算 | 14.710 | 30.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.304 | 13.2% | 8 |
| GEMM | 3.601 | 7.5% | 32 |
| Elementwise / Norm | 0.392 | 0.8% | 24 |
| **合计** | **47.752** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00903955` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0349727` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0349727` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**27**
- **全局 batch**(DP=1 × per-DP):**27**

### 在 max_bs=27 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.250 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.30 |
| **tokens/s/gpu(单卡吞吐)** | **548.2** |
| tokens/s(整集群 / 单 decode worker) | 35086.2 |
| seq/s(请求速率) | 176.312 |
| seq/s/gpu | 2.7550 |

### 在 max_bs=27 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 102.81 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **111.62** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=27 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=27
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
| 单 decode step 延时(= TPOT) | **49.250 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.251 ms |
| TPOT(decode 平均每 token) | 49.250 ms |
| tokens/s/gpu | 548.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.656 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.850 ms |
| MFU(Σ sol_math / 每步实测) | 9.45% |
| MBU(Σ sol_mem / 每步实测)  | 68.73% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 102.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **111.62** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 40.459 | 82.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.323 | 10.8% | 8 |
| GEMM | 1.998 | 4.1% | 32 |
| MoE 计算 | 1.066 | 2.2% | 8 |
| Elementwise / Norm | 0.405 | 0.8% | 24 |
| **合计** | **49.251** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0159395` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0601619` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0601619` | `final = sol_time / scale` |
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
| 实测 TPOT | 19.858 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 50.36 |
| **tokens/s/gpu(单卡吞吐)** | **100.7** |
| tokens/s(整集群 / 单 decode worker) | 805.7 |
| seq/s(请求速率) | 4.049 |
| seq/s/gpu | 0.5060 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 7.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **29.30** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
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
| 单 decode step 延时(= TPOT) | **19.858 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 19.858 ms |
| TPOT(decode 平均每 token) | 19.858 ms |
| tokens/s/gpu | 100.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.850 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.516 ms |
| MFU(Σ sol_math / 每步实测) | 14.35% |
| MBU(Σ sol_mem / 每步实测)  | 52.96% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 7.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **29.30** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 5.661 | 28.5% | 8 |
| MoE 计算 | 5.490 | 27.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.408 | 27.2% | 8 |
| GEMM | 2.920 | 14.7% | 32 |
| Elementwise / Norm | 0.379 | 1.9% | 24 |
| **合计** | **19.858** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0022691` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00899982` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00899982` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**22**
- **全局 batch**(DP=1 × per-DP):**22**

### 在 max_bs=22 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 41.677 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.99 |
| **tokens/s/gpu(单卡吞吐)** | **527.9** |
| tokens/s(整集群 / 单 decode worker) | 33783.9 |
| seq/s(请求速率) | 169.768 |
| seq/s/gpu | 2.6530 |

### 在 max_bs=22 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 83.77 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **92.58** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=22 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=22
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
| 单 decode step 延时(= TPOT) | **41.677 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 41.677 ms |
| TPOT(decode 平均每 token) | 41.677 ms |
| tokens/s/gpu | 527.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.388 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 27.845 ms |
| MFU(Σ sol_math / 每步实测) | 10.53% |
| MBU(Σ sol_mem / 每步实测)  | 66.81% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 83.77 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.58** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 32.967 | 79.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.256 | 12.6% | 8 |
| GEMM | 1.995 | 4.8% | 32 |
| MoE 计算 | 1.060 | 2.5% | 8 |
| Elementwise / Norm | 0.400 | 1.0% | 24 |
| **合计** | **41.677** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0130358` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0497131` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0497131` | `final = sol_time / scale` |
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
- **模型**:`MiniMaxAI/MiniMax-M2.7`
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
| 单 decode step 延时(= TPOT) | **25.454 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 25.456 ms |
| TPOT(decode 平均每 token) | 25.454 ms |
| tokens/s/gpu | 39.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.780 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.046 ms |
| MFU(Σ sol_math / 每步实测) | 10.92% |
| MBU(Σ sol_mem / 每步实测)  | 59.10% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 3.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **38.04** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.714 | 34.2% | 7 |
| GEMM | 5.964 | 23.4% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.344 | 21.0% | 7 |
| Attention | 5.056 | 19.9% | 7 |
| Elementwise / Norm | 0.379 | 1.5% | 21 |
| **合计** | **25.456** | 100.0% | 70 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0020266` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00804525` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00804525` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | gb200 | rtx4090_48gb | rtx_pro_6000 | b200_sxm | h200_sxm | gb300 | mi308x | rtx_pro_5000 | ppu_m530 | h100_sxm | ascend_950pr | h20_96gb | l20 | h20 | h800_sxm | mi355x | ppu_m890p | rtx5090 | ppu_m890l | b300_sxm | rtx4090 | 对比(vs gb200) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 185 GiB | 48 GiB | 96 GiB | 180 GiB | 141 GiB | 278 GiB | 192 GiB | 72 GiB | 64 GiB | 80 GiB | 128 GiB | 96 GiB | 48 GiB | 141 GiB | 80 GiB | 288 GiB | 144 GiB | 32 GiB | 96 GiB | 288 GiB | 24 GiB | rtx4090_48gb=0.26×, rtx_pro_6000=0.52×, b200_sxm=0.97×, h200_sxm=0.76×, gb300=1.50×, mi308x=1.04×, rtx_pro_5000=0.39×, ppu_m530=0.35×, h100_sxm=0.43×, ascend_950pr=0.69×, h20_96gb=0.52×, l20=0.26×, h20=0.76×, h800_sxm=0.43×, mi355x=1.56×, ppu_m890p=0.78×, rtx5090=0.17×, ppu_m890l=0.52×, b300_sxm=1.56×, rtx4090=0.13× |
| HBM 带宽 | 8.0 TB/s | 1.0 TB/s | 1.6 TB/s | 8.0 TB/s | 4.8 TB/s | 8.0 TB/s | 5.3 TB/s | 1.3 TB/s | 2.4 TB/s | 3.4 TB/s | 1.6 TB/s | 4.1 TB/s | 0.9 TB/s | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 3.4 TB/s | 1.8 TB/s | 3.4 TB/s | 8.0 TB/s | 1.0 TB/s | rtx4090_48gb=0.13×, rtx_pro_6000=0.20×, b200_sxm=1.00×, h200_sxm=0.60×, gb300=1.00×, mi308x=0.66×, rtx_pro_5000=0.17×, ppu_m530=0.30×, h100_sxm=0.42×, ascend_950pr=0.20×, h20_96gb=0.51×, l20=0.11×, h20=0.51×, h800_sxm=0.42×, mi355x=1.00×, ppu_m890p=0.42×, rtx5090=0.23×, ppu_m890l=0.42×, b300_sxm=1.00×, rtx4090=0.13× |
| BF16/FP16 TFLOPS | 2500 TFLOPS | 330 TFLOPS | 468 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 203 TFLOPS | 274 TFLOPS | 246 TFLOPS | 989 TFLOPS | 425 TFLOPS | 148 TFLOPS | 239 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 415 TFLOPS | 419 TFLOPS | 383 TFLOPS | 2250 TFLOPS | 330 TFLOPS | rtx4090_48gb=0.13×, rtx_pro_6000=0.19×, b200_sxm=0.90×, h200_sxm=0.40×, gb300=1.00×, mi308x=0.08×, rtx_pro_5000=0.11×, ppu_m530=0.10×, h100_sxm=0.40×, ascend_950pr=0.17×, h20_96gb=0.06×, l20=0.10×, h20=0.06×, h800_sxm=0.40×, mi355x=1.01×, ppu_m890p=0.17×, rtx5090=0.17×, ppu_m890l=0.15×, b300_sxm=0.90×, rtx4090=0.13× |
| FP8 TFLOPS | 5000 TFLOPS | 661 TFLOPS | 1000 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 406 TFLOPS | 549 TFLOPS | 491 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 296 TFLOPS | 478 TFLOPS | 296 TFLOPS | 1979 TFLOPS | 5033 TFLOPS | 830 TFLOPS | 838 TFLOPS | 766 TFLOPS | 4500 TFLOPS | 661 TFLOPS | rtx4090_48gb=0.13×, rtx_pro_6000=0.20×, b200_sxm=0.90×, h200_sxm=0.40×, gb300=1.00×, mi308x=0.08×, rtx_pro_5000=0.11×, ppu_m530=0.10×, h100_sxm=0.40×, ascend_950pr=0.16×, h20_96gb=0.06×, l20=0.10×, h20=0.06×, h800_sxm=0.40×, mi355x=1.01×, ppu_m890p=0.17×, rtx5090=0.17×, ppu_m890l=0.15×, b300_sxm=0.90×, rtx4090=0.13× |
| FP4 TFLOPS | 10000 TFLOPS | — | 2000 TFLOPS | 9000 TFLOPS | — | 15000 TFLOPS | — | 1098 TFLOPS | 982 TFLOPS | — | 1600 TFLOPS | — | — | — | — | 10066 TFLOPS | 1660 TFLOPS | 1678 TFLOPS | 1532 TFLOPS | 13125 TFLOPS | — | rtx4090_48gb=—, rtx_pro_6000=0.20×, b200_sxm=0.90×, h200_sxm=—, gb300=1.50×, mi308x=—, rtx_pro_5000=0.11×, ppu_m530=0.10×, h100_sxm=—, ascend_950pr=0.16×, h20_96gb=—, l20=—, h20=—, h800_sxm=—, mi355x=1.01×, ppu_m890p=0.17×, rtx5090=0.17×, ppu_m890l=0.15×, b300_sxm=1.31×, rtx4090=— |
| TDP | 1200 W | 450 W | 600 W | 1000 W | 700 W | 1400 W | 650 W | 250 W | 450 W | 700 W | 600 W | 500 W | 275 W | 400 W | 700 W | 750 W | 1000 W | 575 W | 850 W | 1400 W | 450 W | rtx4090_48gb=0.38×, rtx_pro_6000=0.50×, b200_sxm=0.83×, h200_sxm=0.58×, gb300=1.17×, mi308x=0.54×, rtx_pro_5000=0.21×, ppu_m530=0.38×, h100_sxm=0.58×, ascend_950pr=0.50×, h20_96gb=0.42×, l20=0.23×, h20=0.33×, h800_sxm=0.58×, mi355x=0.62×, ppu_m890p=0.83×, rtx5090=0.48×, ppu_m890l=0.71×, b300_sxm=1.17×, rtx4090=0.38× |
| SM 架构版本 | 100 | 89 | 100 | 100 | 90 | 103 | 0 | 100 | 0 | 90 | 0 | 90 | 89 | 90 | 90 | 0 | 0 | 100 | 0 | 103 | 89 | — |
| 每节点 GPU 数 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 64 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 64 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 28 GB/s | 48 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 448 GB/s | 48 GB/s | 400 GB/s | 450 GB/s | 150 GB/s | 450 GB/s | 25 GB/s | 450 GB/s | 200 GB/s | 538 GB/s | 800 GB/s | 48 GB/s | 800 GB/s | 900 GB/s | 28 GB/s | rtx4090_48gb=0.03×, rtx_pro_6000=0.05×, b200_sxm=1.00×, h200_sxm=0.50×, gb300=1.00×, mi308x=0.50×, rtx_pro_5000=0.05×, ppu_m530=0.44×, h100_sxm=0.50×, ascend_950pr=0.17×, h20_96gb=0.50×, l20=0.03×, h20=0.50×, h800_sxm=0.22×, mi355x=0.60×, ppu_m890p=0.89×, rtx5090=0.05×, ppu_m890l=0.89×, b300_sxm=1.00×, rtx4090=0.03× |
| 节点间单 GPU 带宽 | 900 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 800 GB/s | 100 GB/s | 50 GB/s | rtx4090_48gb=0.06×, rtx_pro_6000=0.06×, b200_sxm=0.11×, h200_sxm=0.06×, gb300=1.00×, mi308x=0.06×, rtx_pro_5000=0.06×, ppu_m530=0.44×, h100_sxm=0.06×, ascend_950pr=0.06×, h20_96gb=0.06×, l20=0.06×, h20=0.06×, h800_sxm=0.06×, mi355x=0.06×, ppu_m890p=0.89×, rtx5090=0.06×, ppu_m890l=0.89×, b300_sxm=0.11×, rtx4090=0.06× |
| 互联拓扑 | nvswitch | pcie | pcie | nvswitch | nvswitch | nvswitch | fullmesh | pcie | icn_switch | nvswitch | fullmesh | nvswitch | pcie | nvswitch | nvswitch | fullmesh | icn_switch | pcie | icn_switch | nvswitch | pcie | — |
| PCIe 带宽 | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 32 GB/s | rtx4090_48gb=0.50×, rtx_pro_6000=1.00×, b200_sxm=2.00×, h200_sxm=1.00×, gb300=1.00×, mi308x=1.00×, rtx_pro_5000=1.00×, ppu_m530=2.00×, h100_sxm=1.00×, ascend_950pr=1.00×, h20_96gb=1.00×, l20=0.50×, h20=1.00×, h800_sxm=1.00×, mi355x=1.00×, ppu_m890p=2.00×, rtx5090=1.00×, ppu_m890l=2.00×, b300_sxm=2.00×, rtx4090=0.50× |

## 端到端对比

| 指标 | gb200 | rtx4090_48gb | rtx_pro_6000 | b200_sxm | h200_sxm | gb300 | mi308x | rtx_pro_5000 | ppu_m530 | h100_sxm | ascend_950pr | h20_96gb | l20 | h20 | h800_sxm | mi355x | ppu_m890p | rtx5090 | ppu_m890l | b300_sxm | rtx4090 | 对比(vs gb200) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **23** | **1** | **4** | **20** | **14** | **33** | **18** | **3** | **7** | **6** | **4** | **8** | **1** | **13** | **6** | **31** | **13** | **1** | **11** | **31** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 1472 | 8 | 32 | 160 | 112 | 2112 | 144 | 24 | 448 | 48 | 16 | 64 | 8 | 104 | 48 | 248 | 832 | 8 | 704 | 248 | 8 | — |
| 单 decode step 延时(= TPOT) | 36.883 ms | 30.493 ms | 47.273 ms | 35.188 ms | 44.682 ms | 49.731 ms | 48.967 ms | 43.350 ms | 38.984 ms | 36.647 ms | 46.650 ms | 36.133 ms | 34.513 ms | 48.675 ms | 36.826 ms | 49.704 ms | 47.464 ms | 17.187 ms | 41.447 ms | 49.321 ms | 30.493 ms | rtx4090_48gb=0.83×, rtx_pro_6000=1.28×, b200_sxm=0.95×, h200_sxm=1.21×, gb300=1.35×, mi308x=1.33×, rtx_pro_5000=1.18×, ppu_m530=1.06×, h100_sxm=0.99×, ascend_950pr=1.26×, h20_96gb=0.98×, l20=0.94×, h20=1.32×, h800_sxm=1.00×, mi355x=1.35×, ppu_m890p=1.29×, rtx5090=0.47×, ppu_m890l=1.12×, b300_sxm=1.34×, rtx4090=0.83×  (越低越好) |
| tokens/s/gpu | 623.599 | 32.794 | 84.615 | 568.377 | 313.327 | 663.567 | 367.591 | 69.204 | 179.561 | 163.724 | 85.745 | 221.407 | 28.974 | 267.077 | 162.927 | 623.690 | 273.890 | 58.183 | 265.398 | 628.530 | 32.795 | rtx4090_48gb=0.05×, rtx_pro_6000=0.14×, b200_sxm=0.91×, h200_sxm=0.50×, gb300=1.06×, mi308x=0.59×, rtx_pro_5000=0.11×, ppu_m530=0.29×, h100_sxm=0.26×, ascend_950pr=0.14×, h20_96gb=0.36×, l20=0.05×, h20=0.43×, h800_sxm=0.26×, mi355x=1.00×, ppu_m890p=0.44×, rtx5090=0.09×, ppu_m890l=0.43×, b300_sxm=1.01×, rtx4090=0.05×  (越高越好) |
| Σ sol_math(SDK 口径) | 3.124 ms | 2.853 ms | 3.369 ms | 3.089 ms | 3.495 ms | 3.382 ms | 8.054 ms | 3.418 ms | 4.143 ms | 2.915 ms | 3.204 ms | 5.814 ms | 2.946 ms | 7.897 ms | 3.005 ms | 3.534 ms | 4.291 ms | 2.723 ms | 4.134 ms | 3.402 ms | 2.853 ms | rtx4090_48gb=0.91×, rtx_pro_6000=1.08×, b200_sxm=0.99×, h200_sxm=1.12×, gb300=1.08×, mi308x=2.58×, rtx_pro_5000=1.09×, ppu_m530=1.33×, h100_sxm=0.93×, ascend_950pr=1.03×, h20_96gb=1.86×, l20=0.94×, h20=2.53×, h800_sxm=0.96×, mi355x=1.13×, ppu_m890p=1.37×, rtx5090=0.87×, ppu_m890l=1.32×, b300_sxm=1.09×, rtx4090=0.91×  (越低越好) |
| Σ sol_mem(SDK 口径) | 24.026 ms | 19.075 ms | 32.090 ms | 22.699 ms | 30.466 ms | 34.210 ms | 33.742 ms | 29.130 ms | 25.777 ms | 24.191 ms | 32.029 ms | 23.741 ms | 22.255 ms | 33.680 ms | 24.191 ms | 33.901 ms | 32.572 ms | 8.310 ms | 27.780 ms | 33.901 ms | 19.077 ms | rtx4090_48gb=0.79×, rtx_pro_6000=1.34×, b200_sxm=0.94×, h200_sxm=1.27×, gb300=1.42×, mi308x=1.40×, rtx_pro_5000=1.21×, ppu_m530=1.07×, h100_sxm=1.01×, ascend_950pr=1.33×, h20_96gb=0.99×, l20=0.93×, h20=1.40×, h800_sxm=1.01×, mi355x=1.41×, ppu_m890p=1.36×, rtx5090=0.35×, ppu_m890l=1.16×, b300_sxm=1.41×, rtx4090=0.79×  (越低越好) |
| MFU | 8.47 % | 9.36 % | 7.13 % | 8.78 % | 7.82 % | 6.80 % | 16.45 % | 7.88 % | 10.63 % | 7.95 % | 6.87 % | 16.09 % | 8.54 % | 16.22 % | 8.16 % | 7.11 % | 9.04 % | 15.85 % | 9.97 % | 6.90 % | 9.36 % | rtx4090_48gb=1.10×, rtx_pro_6000=0.84×, b200_sxm=1.04×, h200_sxm=0.92×, gb300=0.80×, mi308x=1.94×, rtx_pro_5000=0.93×, ppu_m530=1.25×, h100_sxm=0.94×, ascend_950pr=0.81×, h20_96gb=1.90×, l20=1.01×, h20=1.92×, h800_sxm=0.96×, mi355x=0.84×, ppu_m890p=1.07×, rtx5090=1.87×, ppu_m890l=1.18×, b300_sxm=0.81×, rtx4090=1.10×  (越高越好) |
| MBU | 65.14 % | 62.56 % | 67.88 % | 64.51 % | 68.18 % | 68.79 % | 68.91 % | 67.20 % | 66.12 % | 66.01 % | 68.66 % | 65.71 % | 64.48 % | 69.19 % | 65.69 % | 68.21 % | 68.62 % | 48.35 % | 67.02 % | 68.73 % | 62.56 % | rtx4090_48gb=0.96×, rtx_pro_6000=1.04×, b200_sxm=0.99×, h200_sxm=1.05×, gb300=1.06×, mi308x=1.06×, rtx_pro_5000=1.03×, ppu_m530=1.02×, h100_sxm=1.01×, ascend_950pr=1.05×, h20_96gb=1.01×, l20=0.99×, h20=1.06×, h800_sxm=1.01×, mi355x=1.05×, ppu_m890p=1.05×, rtx5090=0.74×, ppu_m890l=1.03×, b300_sxm=1.06×, rtx4090=0.96×  (越高越好) |
| 显存合计 / 容量 | 183.4 / 185 GiB (✅) | 41.8 / 48 GiB (✅) | 52.0 / 96 GiB (✅) | 173.5 / 180 GiB (✅) | 140.5 / 141 GiB (✅) | 259.3 / 278 GiB (✅) | 170.9 / 192 GiB (✅) | 44.5 / 72 GiB (✅) | 62.0 / 64 GiB (✅) | 79.8 / 80 GiB (✅) | 66.8 / 128 GiB (✅) | 95.0 / 96 GiB (✅) | 41.8 / 48 GiB (✅) | 132.9 / 141 GiB (✅) | 79.8 / 80 GiB (✅) | 257.0 / 288 GiB (✅) | 107.5 / 144 GiB (✅) | 29.3 / 32 GiB (✅) | 92.3 / 96 GiB (✅) | 257.0 / 288 GiB (✅) | 41.8 / 24 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | gb200 | rtx4090_48gb | rtx_pro_6000 | b200_sxm | h200_sxm | gb300 | mi308x | rtx_pro_5000 | ppu_m530 | h100_sxm | ascend_950pr | h20_96gb | l20 | h20 | h800_sxm | mi355x | ppu_m890p | rtx5090 | ppu_m890l | b300_sxm | rtx4090 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=23  TPOT=36.88ms  tok/s/gpu=623.6 | max_bs=1  TPOT=30.49ms  tok/s/gpu=32.8 | max_bs=4  TPOT=47.27ms  tok/s/gpu=84.6 | max_bs=20  TPOT=35.19ms  tok/s/gpu=568.4 | max_bs=14  TPOT=44.68ms  tok/s/gpu=313.3 | max_bs=33  TPOT=49.73ms  tok/s/gpu=663.6 | max_bs=18  TPOT=48.97ms  tok/s/gpu=367.6 | max_bs=3  TPOT=43.35ms  tok/s/gpu=69.2 | max_bs=7  TPOT=38.98ms  tok/s/gpu=179.6 | max_bs=6  TPOT=36.65ms  tok/s/gpu=163.7 | max_bs=4  TPOT=46.65ms  tok/s/gpu=85.7 | max_bs=8  TPOT=36.13ms  tok/s/gpu=221.4 | max_bs=1  TPOT=34.51ms  tok/s/gpu=29.0 | max_bs=13  TPOT=48.67ms  tok/s/gpu=267.1 | max_bs=6  TPOT=36.83ms  tok/s/gpu=162.9 | max_bs=31  TPOT=49.70ms  tok/s/gpu=623.7 | max_bs=13  TPOT=47.46ms  tok/s/gpu=273.9 | max_bs=1  TPOT=17.19ms  tok/s/gpu=58.2 | max_bs=11  TPOT=41.45ms  tok/s/gpu=265.4 | max_bs=31  TPOT=49.32ms  tok/s/gpu=628.5 | — |

## 大类耗时对比

| 算子大类 | gb200 | rtx4090_48gb | rtx_pro_6000 | b200_sxm | h200_sxm | gb300 | mi308x | rtx_pro_5000 | ppu_m530 | h100_sxm | ascend_950pr | h20_96gb | l20 | h20 | h800_sxm | mi355x | ppu_m890p | rtx5090 | ppu_m890l | b300_sxm | rtx4090 | 差值(vs gb200) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 29.250 ms | 10.093 ms | 25.482 ms | 25.435 ms | 29.674 ms | 41.967 ms | 34.553 ms | 22.710 ms | 29.674 ms | 18.222 ms | 25.435 ms | 19.851 ms | 11.775 ms | 32.259 ms | 18.222 ms | 39.424 ms | 38.900 ms | 5.652 ms | 32.915 ms | 39.424 ms | 10.094 ms | -19.157 ms | 0.35× |
| MoE 计算 | 0.629 ms | 8.714 ms | 12.375 ms | 2.788 ms | 7.333 ms | 0.634 ms | 6.646 ms | 11.028 ms | 1.349 ms | 10.491 ms | 12.351 ms | 8.576 ms | 10.166 ms | 8.584 ms | 10.491 ms | 2.793 ms | 1.050 ms | 3.055 ms | 1.048 ms | 2.793 ms | 8.714 ms | +8.084 ms | 13.85× |
| GEMM | 1.383 ms | 5.964 ms | 3.175 ms | 1.382 ms | 1.994 ms | 1.385 ms | 1.896 ms | 3.597 ms | 2.427 ms | 2.449 ms | 3.171 ms | 2.172 ms | 6.803 ms | 2.175 ms | 2.449 ms | 1.385 ms | 1.990 ms | 2.919 ms | 1.989 ms | 1.385 ms | 5.964 ms | +4.581 ms | 4.31× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.235 ms | 5.344 ms | 5.856 ms | 5.199 ms | 5.295 ms | 5.354 ms | 5.485 ms | 5.632 ms | 5.148 ms | 5.103 ms | 5.308 ms | 5.151 ms | 5.390 ms | 5.271 ms | 5.283 ms | 5.713 ms | 5.135 ms | 5.184 ms | 5.108 ms | 5.330 ms | 5.344 ms | +0.109 ms | 1.02× |
| Elementwise / Norm | 0.386 ms | 0.379 ms | 0.385 ms | 0.385 ms | 0.386 ms | 0.391 ms | 0.388 ms | 0.384 ms | 0.386 ms | 0.382 ms | 0.385 ms | 0.382 ms | 0.379 ms | 0.387 ms | 0.382 ms | 0.390 ms | 0.390 ms | 0.377 ms | 0.387 ms | 0.390 ms | 0.379 ms | -0.007 ms | 0.98× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`rtx4090_48gb` 单卡吞吐(tokens/s/gpu)= **32.8**,`gb200` = **623.6**,后者高 **19.02×**。问:为什么 `rtx4090_48gb` 吞吐更低?

### 第一步:`rtx4090_48gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `rtx4090_48gb` 的 TPOT?

| 算子大类 | `rtx4090_48gb` ms(占比) | `gb200` ms(占比) |
|---|---|---|
| Attention | 10.093  (33.1%) | 29.250  (79.3%) |
| MoE 计算 | 8.714  (28.6%) | 0.629  (1.7%) |
| GEMM | 5.964  (19.6%) | 1.383  (3.7%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.344  (17.5%) | 5.235  (14.2%) |
| Elementwise / Norm | 0.379  (1.2%) | 0.386  (1.0%) |

### 第三步:根因 —— 哪个硬件轴让 `rtx4090_48gb` 受限?

- **Attention**(`rtx4090_48gb` 耗 **10.09 ms**,占 33%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `rtx4090_48gb` 此轴 = 8.000e+12,`gb200` = 1.008e+12(差 **0.13×**)。  若 `rtx4090_48gb` 拥有 `gb200` 的 mem_bw,这段延时会降到 ≈ 80.10 ms(省 -70.01 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 计算**(`rtx4090_48gb` 耗 **8.71 ms**,占 29%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `rtx4090_48gb` 此轴 = 8.000e+12,`gb200` = 1.008e+12(差 **0.13×**)。  若 `rtx4090_48gb` 拥有 `gb200` 的 mem_bw,这段延时会降到 ≈ 69.16 ms(省 -60.44 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`rtx4090_48gb` 耗 **5.96 ms**,占 20%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `rtx4090_48gb` 此轴 = 8.000e+12,`gb200` = 1.008e+12(差 **0.13×**)。  若 `rtx4090_48gb` 拥有 `gb200` 的 mem_bw,这段延时会降到 ≈ 47.33 ms(省 -41.37 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**23**
- **全局 batch**(DP=1 × per-DP):**23**

### 在 max_bs=23 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 36.883 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 27.11 |
| **tokens/s/gpu(单卡吞吐)** | **623.6** |
| tokens/s(整集群 / 单 decode worker) | 39910.4 |
| seq/s(请求速率) | 200.555 |
| seq/s/gpu | 3.1340 |

### 在 max_bs=23 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 174.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **183.42** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=23 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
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
| 单 decode step 延时(= TPOT) | **36.883 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 36.883 ms |
| TPOT(decode 平均每 token) | 36.883 ms |
| tokens/s/gpu | 623.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.124 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.026 ms |
| MFU(Σ sol_math / 每步实测) | 8.47% |
| MBU(Σ sol_mem / 每步实测)  | 65.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 174.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **183.42** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.250 | 79.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.235 | 14.2% | 8 |
| GEMM | 1.383 | 3.7% | 32 |
| MoE 计算 | 0.629 | 1.7% | 8 |
| Elementwise / Norm | 0.386 | 1.0% | 24 |
| **合计** | **36.883** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00584498` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0228785` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0228785` | `final = sol_time / scale` |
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
| 实测 TPOT | 30.493 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.79 |
| **tokens/s/gpu(单卡吞吐)** | **32.8** |
| tokens/s(整集群 / 单 decode worker) | 262.4 |
| seq/s(请求速率) | 1.318 |
| seq/s/gpu | 0.1650 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 7.59 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **41.83** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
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
| 单 decode step 延时(= TPOT) | **30.493 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.493 ms |
| TPOT(decode 平均每 token) | 30.493 ms |
| tokens/s/gpu | 32.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.853 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 19.075 ms |
| MFU(Σ sol_math / 每步实测) | 9.36% |
| MBU(Σ sol_mem / 每步实测)  | 62.56% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.59 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.83** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 10.093 | 33.1% | 8 |
| MoE 计算 | 8.714 | 28.6% | 8 |
| GEMM | 5.964 | 19.6% | 32 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.344 | 17.5% | 8 |
| Elementwise / Norm | 0.379 | 1.2% | 24 |
| **合计** | **30.493** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0020266` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00804525` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00804525` | `final = sol_time / scale` |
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
| 实测 TPOT | 47.273 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.15 |
| **tokens/s/gpu(单卡吞吐)** | **84.6** |
| tokens/s(整集群 / 单 decode worker) | 676.9 |
| seq/s(请求速率) | 3.402 |
| seq/s/gpu | 0.4250 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 30.37 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **52.05** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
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
| 单 decode step 延时(= TPOT) | **47.273 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.273 ms |
| TPOT(decode 平均每 token) | 47.273 ms |
| tokens/s/gpu | 84.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.369 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 32.090 ms |
| MFU(Σ sol_math / 每步实测) | 7.13% |
| MBU(Σ sol_mem / 每步实测)  | 67.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 30.37 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **52.05** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25.482 | 53.9% | 8 |
| MoE 计算 | 12.375 | 26.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.856 | 12.4% | 8 |
| GEMM | 3.175 | 6.7% | 32 |
| Elementwise / Norm | 0.385 | 0.8% | 24 |
| **合计** | **47.273** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00509694` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0200054` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0200054` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**20**
- **全局 batch**(DP=1 × per-DP):**20**

### 在 max_bs=20 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 35.188 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 28.42 |
| **tokens/s/gpu(单卡吞吐)** | **568.4** |
| tokens/s(整集群 / 单 decode worker) | 4547.0 |
| seq/s(请求速率) | 22.849 |
| seq/s/gpu | 2.8560 |

### 在 max_bs=20 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 151.84 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **173.52** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=20 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=20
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
| 单 decode step 延时(= TPOT) | **35.188 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 35.188 ms |
| TPOT(decode 平均每 token) | 35.188 ms |
| tokens/s/gpu | 568.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.089 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.699 ms |
| MFU(Σ sol_math / 每步实测) | 8.78% |
| MBU(Σ sol_mem / 每步实测)  | 64.51% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 151.84 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **173.52** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25.435 | 72.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.199 | 14.8% | 8 |
| MoE 计算 | 2.788 | 7.9% | 8 |
| GEMM | 1.382 | 3.9% | 32 |
| Elementwise / Norm | 0.385 | 1.1% | 24 |
| **合计** | **35.188** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**14**
- **全局 batch**(DP=1 × per-DP):**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 44.682 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.38 |
| **tokens/s/gpu(单卡吞吐)** | **313.3** |
| tokens/s(整集群 / 单 decode worker) | 2506.6 |
| seq/s(请求速率) | 12.596 |
| seq/s/gpu | 1.5750 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 106.29 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.52** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=14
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
| 单 decode step 延时(= TPOT) | **44.682 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 44.682 ms |
| TPOT(decode 平均每 token) | 44.682 ms |
| tokens/s/gpu | 313.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.495 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.466 ms |
| MFU(Σ sol_math / 每步实测) | 7.82% |
| MBU(Σ sol_mem / 每步实测)  | 68.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 106.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.52** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.674 | 66.4% | 8 |
| MoE 计算 | 7.333 | 16.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.295 | 11.8% | 8 |
| GEMM | 1.994 | 4.5% | 32 |
| Elementwise / Norm | 0.386 | 0.9% | 24 |
| **合计** | **44.682** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00592906` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0232004` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0232004` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**33**
- **全局 batch**(DP=1 × per-DP):**33**

### 在 max_bs=33 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.731 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.11 |
| **tokens/s/gpu(单卡吞吐)** | **663.6** |
| tokens/s(整集群 / 单 decode worker) | 42468.3 |
| seq/s(请求速率) | 213.408 |
| seq/s/gpu | 3.3350 |

### 在 max_bs=33 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 250.54 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **259.34** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=33 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=33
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
| 单 decode step 延时(= TPOT) | **49.731 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.732 ms |
| TPOT(decode 平均每 token) | 49.731 ms |
| tokens/s/gpu | 663.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.382 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 34.210 ms |
| MFU(Σ sol_math / 每步实测) | 6.80% |
| MBU(Σ sol_mem / 每步实测)  | 68.79% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 250.54 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **259.34** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 41.967 | 84.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.354 | 10.8% | 8 |
| GEMM | 1.385 | 2.8% | 32 |
| MoE 计算 | 0.634 | 1.3% | 8 |
| Elementwise / Norm | 0.391 | 0.8% | 24 |
| **合计** | **49.732** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00835972` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0324225` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0324225` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**18**
- **全局 batch**(DP=1 × per-DP):**18**

### 在 max_bs=18 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.967 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.42 |
| **tokens/s/gpu(单卡吞吐)** | **367.6** |
| tokens/s(整集群 / 单 decode worker) | 2940.7 |
| seq/s(请求速率) | 14.778 |
| seq/s/gpu | 1.8470 |

### 在 max_bs=18 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 136.66 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **170.89** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=18 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=18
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
| 单 decode step 延时(= TPOT) | **48.967 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.968 ms |
| TPOT(decode 平均每 token) | 48.967 ms |
| tokens/s/gpu | 367.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8.054 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.742 ms |
| MFU(Σ sol_math / 每步实测) | 16.45% |
| MBU(Σ sol_mem / 每步实测)  | 68.91% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 136.66 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **170.89** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.553 | 70.6% | 8 |
| MoE 计算 | 6.646 | 13.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.485 | 11.2% | 8 |
| GEMM | 1.896 | 3.9% | 32 |
| Elementwise / Norm | 0.388 | 0.8% | 24 |
| **合计** | **48.968** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00689552` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0268868` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0268868` | `final = sol_time / scale` |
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
| 实测 TPOT | 43.350 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.07 |
| **tokens/s/gpu(单卡吞吐)** | **69.2** |
| tokens/s(整集群 / 单 decode worker) | 553.6 |
| seq/s(请求速率) | 2.782 |
| seq/s/gpu | 0.3480 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 22.78 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **44.46** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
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
| 单 decode step 延时(= TPOT) | **43.350 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 43.350 ms |
| TPOT(decode 平均每 token) | 43.350 ms |
| tokens/s/gpu | 69.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.418 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.130 ms |
| MFU(Σ sol_math / 每步实测) | 7.88% |
| MBU(Σ sol_mem / 每步实测)  | 67.20% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 22.78 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.46** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.710 | 52.4% | 8 |
| MoE 计算 | 11.028 | 25.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.632 | 13.0% | 8 |
| GEMM | 3.597 | 8.3% | 32 |
| Elementwise / Norm | 0.384 | 0.9% | 24 |
| **合计** | **43.350** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00454545` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0178771` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0178771` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**7**
- **全局 batch**(DP=1 × per-DP):**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 38.984 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.65 |
| **tokens/s/gpu(单卡吞吐)** | **179.6** |
| tokens/s(整集群 / 单 decode worker) | 11491.9 |
| seq/s(请求速率) | 57.748 |
| seq/s/gpu | 0.9020 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 53.14 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **61.95** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=7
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
| 单 decode step 延时(= TPOT) | **38.984 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.984 ms |
| TPOT(decode 平均每 token) | 38.984 ms |
| tokens/s/gpu | 179.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.143 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 25.777 ms |
| MFU(Σ sol_math / 每步实测) | 10.63% |
| MBU(Σ sol_mem / 每步实测)  | 66.12% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 53.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **61.95** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.674 | 76.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.148 | 13.2% | 8 |
| GEMM | 2.427 | 6.2% | 32 |
| MoE 计算 | 1.349 | 3.5% | 8 |
| Elementwise / Norm | 0.386 | 1.0% | 24 |
| **合计** | **38.984** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00592906` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0232004` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0232004` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**6**
- **全局 batch**(DP=1 × per-DP):**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 36.647 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 27.29 |
| **tokens/s/gpu(单卡吞吐)** | **163.7** |
| tokens/s(整集群 / 单 decode worker) | 1309.8 |
| seq/s(请求速率) | 6.582 |
| seq/s/gpu | 0.8230 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 45.55 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.79** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=6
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
| 单 decode step 延时(= TPOT) | **36.647 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 36.647 ms |
| TPOT(decode 平均每 token) | 36.647 ms |
| tokens/s/gpu | 163.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.915 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.191 ms |
| MFU(Σ sol_math / 每步实测) | 7.95% |
| MBU(Σ sol_mem / 每步实测)  | 66.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 45.55 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.79** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 18.222 | 49.7% | 8 |
| MoE 计算 | 10.491 | 28.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.103 | 13.9% | 8 |
| GEMM | 2.449 | 6.7% | 32 |
| Elementwise / Norm | 0.382 | 1.0% | 24 |
| **合计** | **36.647** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00365132` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.014408` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.014408` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**4**
- **全局 batch**(DP=1 × per-DP):**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 46.650 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.44 |
| **tokens/s/gpu(单卡吞吐)** | **85.7** |
| tokens/s(整集群 / 单 decode worker) | 343.0 |
| seq/s(请求速率) | 1.724 |
| seq/s/gpu | 0.4310 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 32.09 |
| KV cache         | 30.37 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **66.76** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=64000, OSL=200, BS=4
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
| 单 decode step 延时(= TPOT) | **46.650 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 46.650 ms |
| TPOT(decode 平均每 token) | 46.650 ms |
| tokens/s/gpu | 85.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.204 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 32.029 ms |
| MFU(Σ sol_math / 每步实测) | 6.87% |
| MBU(Σ sol_mem / 每步实测)  | 68.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 32.09 |
| KV cache          | 30.37 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **66.76** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25.435 | 54.5% | 8 |
| MoE 计算 | 12.351 | 26.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.308 | 11.4% | 8 |
| GEMM | 3.171 | 6.8% | 32 |
| Elementwise / Norm | 0.385 | 0.8% | 24 |
| **合计** | **46.650** | 100.0% | 80 |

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


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**8**
- **全局 batch**(DP=1 × per-DP):**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 36.133 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 27.68 |
| **tokens/s/gpu(单卡吞吐)** | **221.4** |
| tokens/s(整集群 / 单 decode worker) | 1771.3 |
| seq/s(请求速率) | 8.901 |
| seq/s/gpu | 1.1130 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 60.74 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.97** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=8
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
| 单 decode step 延时(= TPOT) | **36.133 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 36.133 ms |
| TPOT(decode 平均每 token) | 36.133 ms |
| tokens/s/gpu | 221.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.814 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.741 ms |
| MFU(Σ sol_math / 每步实测) | 16.09% |
| MBU(Σ sol_mem / 每步实测)  | 65.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 60.74 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.97** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19.851 | 54.9% | 8 |
| MoE 计算 | 8.576 | 23.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.151 | 14.3% | 8 |
| GEMM | 2.172 | 6.0% | 32 |
| Elementwise / Norm | 0.382 | 1.1% | 24 |
| **合计** | **36.133** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00397624` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0156713` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0156713` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1**
- **全局 batch**(DP=1 × per-DP):**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 34.513 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 28.97 |
| **tokens/s/gpu(单卡吞吐)** | **29.0** |
| tokens/s(整集群 / 单 decode worker) | 231.8 |
| seq/s(请求速率) | 1.165 |
| seq/s/gpu | 0.1460 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 7.59 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **41.83** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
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
| 单 decode step 延时(= TPOT) | **34.513 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 34.514 ms |
| TPOT(decode 平均每 token) | 34.513 ms |
| tokens/s/gpu | 29.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.946 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 22.255 ms |
| MFU(Σ sol_math / 每步实测) | 8.54% |
| MBU(Σ sol_mem / 每步实测)  | 64.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.59 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.83** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 11.775 | 34.1% | 8 |
| MoE 计算 | 10.166 | 29.5% | 8 |
| GEMM | 6.803 | 19.7% | 32 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.390 | 15.6% | 8 |
| Elementwise / Norm | 0.379 | 1.1% | 24 |
| **合计** | **34.514** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00236337` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00937042` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00937042` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**13**
- **全局 batch**(DP=1 × per-DP):**13**

### 在 max_bs=13 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.675 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.54 |
| **tokens/s/gpu(单卡吞吐)** | **267.1** |
| tokens/s(整集群 / 单 decode worker) | 2136.6 |
| seq/s(请求速率) | 10.737 |
| seq/s/gpu | 1.3420 |

### 在 max_bs=13 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 98.70 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **132.93** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=13 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| 单 decode step 延时(= TPOT) | **48.675 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.675 ms |
| TPOT(decode 平均每 token) | 48.675 ms |
| tokens/s/gpu | 267.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.897 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.680 ms |
| MFU(Σ sol_math / 每步实测) | 16.22% |
| MBU(Σ sol_mem / 每步实测)  | 69.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 98.70 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **132.93** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 32.259 | 66.3% | 8 |
| MoE 计算 | 8.584 | 17.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.271 | 10.8% | 8 |
| GEMM | 2.175 | 4.5% | 32 |
| Elementwise / Norm | 0.387 | 0.8% | 24 |
| **合计** | **48.675** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00644137` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0251578` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0251578` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**6**
- **全局 batch**(DP=1 × per-DP):**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 36.826 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 27.16 |
| **tokens/s/gpu(单卡吞吐)** | **162.9** |
| tokens/s(整集群 / 单 decode worker) | 1303.4 |
| seq/s(请求速率) | 6.550 |
| seq/s/gpu | 0.8190 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 29.93 |
| KV cache         | 45.55 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.79** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=6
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
| 单 decode step 延时(= TPOT) | **36.826 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 36.826 ms |
| TPOT(decode 平均每 token) | 36.826 ms |
| tokens/s/gpu | 162.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.005 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.191 ms |
| MFU(Σ sol_math / 每步实测) | 8.16% |
| MBU(Σ sol_mem / 每步实测)  | 65.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 45.55 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.79** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 18.222 | 49.5% | 8 |
| MoE 计算 | 10.491 | 28.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.283 | 14.3% | 8 |
| GEMM | 2.449 | 6.6% | 32 |
| Elementwise / Norm | 0.382 | 1.0% | 24 |
| **合计** | **36.826** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00365132` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.014408` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.014408` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**31**
- **全局 batch**(DP=1 × per-DP):**31**

### 在 max_bs=31 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.704 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.12 |
| **tokens/s/gpu(单卡吞吐)** | **623.7** |
| tokens/s(整集群 / 单 decode worker) | 4989.5 |
| seq/s(请求速率) | 25.073 |
| seq/s/gpu | 3.1340 |

### 在 max_bs=31 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 235.35 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **257.03** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=31 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=31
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
| 单 decode step 延时(= TPOT) | **49.704 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.704 ms |
| TPOT(decode 平均每 token) | 49.704 ms |
| tokens/s/gpu | 623.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.534 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.901 ms |
| MFU(Σ sol_math / 每步实测) | 7.11% |
| MBU(Σ sol_mem / 每步实测)  | 68.21% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 235.35 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **257.03** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 39.424 | 79.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.713 | 11.5% | 8 |
| MoE 计算 | 2.793 | 5.6% | 8 |
| GEMM | 1.385 | 2.8% | 32 |
| Elementwise / Norm | 0.390 | 0.8% | 24 |
| **合计** | **49.704** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00785805` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0305325` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0305325` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**13**
- **全局 batch**(DP=1 × per-DP):**13**

### 在 max_bs=13 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.464 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.07 |
| **tokens/s/gpu(单卡吞吐)** | **273.9** |
| tokens/s(整集群 / 单 decode worker) | 17529.0 |
| seq/s(请求速率) | 88.085 |
| seq/s/gpu | 1.3760 |

### 在 max_bs=13 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 98.70 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **107.50** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=13 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| 单 decode step 延时(= TPOT) | **47.464 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.465 ms |
| TPOT(decode 平均每 token) | 47.464 ms |
| tokens/s/gpu | 273.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.291 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 32.572 ms |
| MFU(Σ sol_math / 每步实测) | 9.04% |
| MBU(Σ sol_mem / 每步实测)  | 68.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 98.70 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **107.50** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 38.900 | 82.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.135 | 10.8% | 8 |
| GEMM | 1.990 | 4.2% | 32 |
| MoE 计算 | 1.050 | 2.2% | 8 |
| Elementwise / Norm | 0.390 | 0.8% | 24 |
| **合计** | **47.465** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00775468` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0301422` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0301422` | `final = sol_time / scale` |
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
| 实测 TPOT | 17.187 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 58.18 |
| **tokens/s/gpu(单卡吞吐)** | **58.2** |
| tokens/s(整集群 / 单 decode worker) | 465.5 |
| seq/s(请求速率) | 2.339 |
| seq/s/gpu | 0.2920 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 7.59 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **29.27** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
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
| 单 decode step 延时(= TPOT) | **17.187 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 17.187 ms |
| TPOT(decode 平均每 token) | 17.187 ms |
| tokens/s/gpu | 58.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.723 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8.310 ms |
| MFU(Σ sol_math / 每步实测) | 15.85% |
| MBU(Σ sol_mem / 每步实测)  | 48.35% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 7.59 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **29.27** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 5.652 | 32.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.184 | 30.2% | 8 |
| MoE 计算 | 3.055 | 17.8% | 8 |
| GEMM | 2.919 | 17.0% | 32 |
| Elementwise / Norm | 0.377 | 2.2% | 24 |
| **合计** | **17.187** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00113616` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00452537` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00452537` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**11**
- **全局 batch**(DP=1 × per-DP):**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 41.447 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.13 |
| **tokens/s/gpu(单卡吞吐)** | **265.4** |
| tokens/s(整集群 / 单 decode worker) | 16985.4 |
| seq/s(请求速率) | 85.354 |
| seq/s/gpu | 1.3340 |

### 在 max_bs=11 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 83.51 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **92.32** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=11 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=11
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
| 单 decode step 延时(= TPOT) | **41.447 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 41.447 ms |
| TPOT(decode 平均每 token) | 41.447 ms |
| tokens/s/gpu | 265.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.134 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 27.780 ms |
| MFU(Σ sol_math / 每步实测) | 9.97% |
| MBU(Σ sol_mem / 每步实测)  | 67.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 83.51 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **92.32** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 32.915 | 79.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.108 | 12.3% | 8 |
| GEMM | 1.989 | 4.8% | 32 |
| MoE 计算 | 1.048 | 2.5% | 8 |
| Elementwise / Norm | 0.387 | 0.9% | 24 |
| **合计** | **41.447** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00657146` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0256536` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0256536` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**31**
- **全局 batch**(DP=1 × per-DP):**31**

### 在 max_bs=31 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.321 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.27 |
| **tokens/s/gpu(单卡吞吐)** | **628.5** |
| tokens/s(整集群 / 单 decode worker) | 5028.2 |
| seq/s(请求速率) | 25.268 |
| seq/s/gpu | 3.1580 |

### 在 max_bs=31 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.38 |
| KV cache         | 235.35 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **257.03** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=31 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`MiniMaxAI/MiniMax-M2.7`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=31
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
| 单 decode step 延时(= TPOT) | **49.321 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.322 ms |
| TPOT(decode 平均每 token) | 49.321 ms |
| tokens/s/gpu | 628.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.402 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 33.901 ms |
| MFU(Σ sol_math / 每步实测) | 6.90% |
| MBU(Σ sol_mem / 每步实测)  | 68.73% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.38 |
| KV cache          | 235.35 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **257.03** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 39.424 | 79.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.330 | 10.8% | 8 |
| MoE 计算 | 2.793 | 5.7% | 8 |
| GEMM | 1.385 | 2.8% | 32 |
| Elementwise / Norm | 0.390 | 0.8% | 24 |
| **合计** | **49.322** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00785805` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0305325` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0305325` | `final = sol_time / scale` |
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
- **模型**:`MiniMaxAI/MiniMax-M2.7`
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
| 单 decode step 延时(= TPOT) | **30.493 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.495 ms |
| TPOT(decode 平均每 token) | 30.493 ms |
| tokens/s/gpu | 32.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.853 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 19.077 ms |
| MFU(Σ sol_math / 每步实测) | 9.36% |
| MBU(Σ sol_mem / 每步实测)  | 62.56% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 29.93 |
| KV cache          | 7.59 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.83** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 10.094 | 33.1% | 7 |
| MoE 计算 | 8.714 | 28.6% | 7 |
| GEMM | 5.964 | 19.6% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.344 | 17.5% | 7 |
| Elementwise / Norm | 0.379 | 1.2% | 21 |
| **合计** | **30.495** | 100.0% | 70 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0020266` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00804525` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00804525` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

