# Decode 拆解分析 (KV cache hit=50%)

```bash
python -m tools.decode_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e vera_rubin --model MiniMaxAI/MiniMax-M2.5 --best-parallel --quant best --db-mode sol empirical --tpot-slo 50 --osl 200 --isl 4000 32000 64000 --kv-cache-hit-ratio 0.5 --wordy --report results/custom/llm-decode-MiniMax-M2.5-8dae05.md
```

> **KV cache hit ratio = 0.50** → prefix = floor(ISL × 0.50) tokens(每个 ISL 单独折算);仅减少 prefill 计算量,decode KV 长度仍按完整序列计。

# 紧凑汇总

> **模型**:MiniMaxAI/MiniMax-M2.5  **量化**:`fp8`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20` | `SOL` | 1/8/8 | 214 | **4423** | 52.8% | 1.00x | 28 | **726** | 24.7% | 1.00x | 14 | **365** | 21.7% | 1.00x |
| `h20_96gb` | `SOL` | 1/8/8 | 124 | **4105** | 52.5% | 0.93x | 16 | **605** | 24.6% | 0.83x | 8 | **304** | 22.1% | 0.83x |
| `b200_sxm` | `SOL` | 1/8/8 | 318 | **11477** | 20.6% | 2.59x | 41 | **1578** | 12.6% | 2.17x | 20 | **791** | 12.2% | 2.16x |
| `b300_sxm` | `SOL` | 1/8/8 | 536 | **12320** | 17.3% | 2.79x | 69 | **1706** | 9.4% | 2.35x | 35 | **861** | 8.7% | 2.36x |
| `gb200` | `SOL` | 1/64/64 | 354 | **12340** | 20.6% | 2.79x | 46 | **1714** | 12.4% | 2.36x | 23 | **863** | 11.7% | 2.36x |
| `gb300` | `SOL` | 1/64/64 | 540 | **12828** | 17.5% | 2.90x | 70 | **1784** | 9.5% | 2.46x | 35 | **899** | 8.8% | 2.46x |
| `h100_sxm` | `SOL` | 1/8/8 | 92 | **3315** | 17.7% | 0.75x | 12 | **447** | 11.4% | 0.62x | 6 | **224** | 10.9% | 0.61x |
| `h800_sxm` | `SOL` | 1/8/8 | 92 | **3158** | 21.5% | 0.71x | 12 | **444** | 12.0% | 0.61x | 6 | **224** | 11.2% | 0.61x |
| `ascend_950pr` | `SOL` | 1/4/4 | 69 | **1386** | 14.2% | 0.31x | 10 | **200** | 7.4% | 0.28x | 6 | **120** | 7.1% | 0.33x |
| `h200_sxm` | `SOL` | 1/8/8 | 214 | **6044** | 22.9% | 1.37x | 28 | **840** | 11.5% | 1.16x | 14 | **423** | 10.6% | 1.16x |
| `l20` | `SOL` | 1/8/8 | 12 | **242** | 11.6% | 0.05x | 3 | **65** | 7.7% | 0.09x | 1 | **40** | 11.8% | 0.11x |
| `mi308x` | `SOL` | 1/8/8 | 282 | **5659** | 52.8% | 1.28x | 41 | **1005** | 25.1% | 1.38x | 20 | **505** | 21.9% | 1.38x |
| `mi355x` | `SOL` | 1/8/8 | 536 | **11444** | 23.4% | 2.59x | 69 | **1688** | 10.2% | 2.33x | 35 | **856** | 9.0% | 2.34x |
| `rtx4090` | `SOL` | 1/8/8 | 1 | **70** | 19.1% | 0.02x | 1 | **56** | 15.7% | 0.08x | 1 | **46** | 13.1% | 0.13x |
| `rtx4090_48gb` | `SOL` | 1/8/8 | 21 | **425** | 15.0% | 0.10x | 3 | **75** | 8.4% | 0.10x | 1 | **46** | 13.1% | 0.13x |
| `rtx5090` | `SOL` | 1/8/8 | 20 | **954** | 24.6% | 0.22x | 2 | **151** | 21.6% | 0.21x | 1 | **92** | 25.0% | 0.25x |
| `rtx_pro_5000` | `SOL` | 1/8/8 | 66 | **1328** | 24.4% | 0.30x | 10 | **209** | 9.9% | 0.29x | 5 | **106** | 8.6% | 0.29x |
| `rtx_pro_6000` | `SOL` | 1/8/8 | 80 | **1614** | 26.1% | 0.36x | 13 | **266** | 9.7% | 0.37x | 6 | **132** | 8.4% | 0.36x |
| `vera_rubin` | `SOL` | 1/64/64 | 561 | **31421** | 26.1% | 7.10x | 73 | **4433** | 17.9% | 6.10x | 36 | **2231** | 17.4% | 6.10x |
| `h20` | `EMPIRICAL` | 1/8/8 | 157 | **3155** | 39.0% | 1.00x | 26 | **530** | 18.4% | 1.00x | 13 | **267** | 16.2% | 1.00x |
| `h20_96gb` | `EMPIRICAL` | 1/8/8 | 124 | **2950** | 37.7% | 0.94x | 16 | **440** | 17.9% | 0.83x | 8 | **221** | 16.1% | 0.83x |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 318 | **8044** | 14.4% | 2.55x | 41 | **1134** | 9.1% | 2.14x | 20 | **568** | 8.8% | 2.13x |
| `b300_sxm` | `EMPIRICAL` | 1/8/8 | 428 | **8561** | 13.0% | 2.71x | 62 | **1245** | 7.3% | 2.35x | 31 | **629** | 6.9% | 2.35x |
| `gb200` | `EMPIRICAL` | 1/64/64 | 354 | **8651** | 14.5% | 2.74x | 46 | **1236** | 8.9% | 2.33x | 23 | **624** | 8.5% | 2.33x |
| `gb300` | `EMPIRICAL` | 1/64/64 | 451 | **9020** | 13.1% | 2.86x | 65 | **1311** | 7.3% | 2.47x | 33 | **664** | 6.8% | 2.48x |
| `h100_sxm` | `EMPIRICAL` | 1/8/8 | 92 | **2378** | 12.7% | 0.75x | 12 | **326** | 8.3% | 0.61x | 6 | **164** | 8.0% | 0.61x |
| `h800_sxm` | `EMPIRICAL` | 1/8/8 | 92 | **2220** | 15.1% | 0.70x | 12 | **323** | 8.7% | 0.61x | 6 | **163** | 8.2% | 0.61x |
| `ascend_950pr` | `EMPIRICAL` | 1/4/4 | 33 | **664** | 9.4% | 0.21x | 6 | **129** | 6.9% | 0.24x | 4 | **86** | 6.9% | 0.32x |
| `h200_sxm` | `EMPIRICAL` | 1/8/8 | 214 | **4337** | 16.4% | 1.37x | 28 | **621** | 8.5% | 1.17x | 14 | **313** | 7.8% | 1.17x |
| `l20` | `EMPIRICAL` | 1/8/8 | 3 | **64** | 7.1% | 0.02x | 2 | **44** | 7.1% | 0.08x | 1 | **29** | 8.5% | 0.11x |
| `mi308x` | `EMPIRICAL` | 1/8/8 | 198 | **3961** | 38.4% | 1.26x | 36 | **726** | 18.8% | 1.37x | 18 | **368** | 16.4% | 1.38x |
| `mi355x` | `EMPIRICAL` | 1/8/8 | 379 | **7582** | 17.0% | 2.40x | 61 | **1223** | 7.9% | 2.31x | 31 | **624** | 7.1% | 2.34x |
| `rtx4090` | `EMPIRICAL` | 1/8/8 | 1 | **47** | 12.7% | 0.01x | 1 | **39** | 10.9% | 0.07x | 1 | **33** | 9.4% | 0.12x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/8/8 | 3 | **73** | 7.8% | 0.02x | 2 | **50** | 7.8% | 0.10x | 1 | **33** | 9.4% | 0.12x |
| `rtx5090` | `EMPIRICAL` | 1/8/8 | 20 | **644** | 16.6% | 0.20x | 2 | **101** | 14.4% | 0.19x | 1 | **58** | 15.8% | 0.22x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/8/8 | 36 | **729** | 15.7% | 0.23x | 6 | **126** | 8.0% | 0.24x | 3 | **69** | 7.9% | 0.26x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/8/8 | 45 | **908** | 16.9% | 0.29x | 8 | **166** | 8.0% | 0.31x | 4 | **85** | 7.1% | 0.32x |
| `vera_rubin` | `EMPIRICAL` | 1/64/64 | 561 | **20739** | 17.2% | 6.57x | 73 | **3014** | 12.1% | 5.69x | 36 | **1517** | 11.8% | 5.68x |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (decode)

> **模型**:MiniMaxAI/MiniMax-M2.5  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`fp8` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TPOT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TPOT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TPOT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20` | `SOL` | 214 | 48.4 ms | **4423** | 28 | 38.6 ms | **726** | 14 | 38.3 ms | **365** |
| `h20_96gb` | `SOL` | 124 | 30.2 ms | **4105** | 16 | 26.5 ms | **605** | 8 | 26.3 ms | **304** |
| `b200_sxm` | `SOL` | 318 | 27.7 ms | **11477** | 41 | 26.0 ms | **1578** | 20 | 25.3 ms | **791** |
| `b300_sxm` | `SOL` | 536 | 43.5 ms | **12320** | 69 | 40.4 ms | **1706** | 35 | 40.7 ms | **861** |
| `gb200` | `SOL` | 354 | 28.7 ms | **12340** | 46 | 26.8 ms | **1714** | 23 | 26.6 ms | **863** |
| `gb300` | `SOL` | 540 | 42.1 ms | **12828** | 70 | 39.2 ms | **1784** | 35 | 38.9 ms | **899** |
| `h100_sxm` | `SOL` | 92 | 27.8 ms | **3315** | 12 | 26.9 ms | **447** | 6 | 26.7 ms | **224** |
| `h800_sxm` | `SOL` | 92 | 29.1 ms | **3158** | 12 | 27.0 ms | **444** | 6 | 26.8 ms | **224** |
| `ascend_950pr` | `SOL` | 69 | 49.8 ms | **1386** | 10 | 50.0 ms | **200** | 6 | 49.9 ms | **120** |
| `h200_sxm` | `SOL` | 214 | 35.4 ms | **6044** | 28 | 33.3 ms | **840** | 14 | 33.1 ms | **423** |
| `l20` | `SOL` | 12 | 49.6 ms | **242** | 3 | 46.4 ms | **65** | 1 | 24.9 ms | **40** |
| `mi308x` | `SOL` | 282 | 49.8 ms | **5659** | 41 | 40.8 ms | **1005** | 20 | 39.6 ms | **505** |
| `mi355x` | `SOL` | 536 | 46.8 ms | **11444** | 69 | 40.9 ms | **1688** | 35 | 40.9 ms | **856** |
| `rtx4090` | `SOL` | 1 | 14.2 ms | **70** | 1 | 17.7 ms | **56** | 1 | 21.7 ms | **46** |
| `rtx4090_48gb` | `SOL` | 21 | 49.5 ms | **425** | 3 | 40.1 ms | **75** | 1 | 21.7 ms | **46** |
| `rtx5090` | `SOL` | 20 | 21.0 ms | **954** | 2 | 13.2 ms | **151** | 1 | 10.9 ms | **92** |
| `rtx_pro_5000` | `SOL` | 66 | 49.7 ms | **1328** | 10 | 47.9 ms | **209** | 5 | 47.2 ms | **106** |
| `rtx_pro_6000` | `SOL` | 80 | 49.6 ms | **1614** | 13 | 48.9 ms | **266** | 6 | 45.4 ms | **132** |
| `vera_rubin` | `SOL` | 561 | 17.9 ms | **31421** | 73 | 16.5 ms | **4433** | 36 | 16.1 ms | **2231** |
| `h20` | `EMPIRICAL` | 157 | 49.8 ms | **3155** | 26 | 49.1 ms | **530** | 13 | 48.7 ms | **267** |
| `h20_96gb` | `EMPIRICAL` | 124 | 42.0 ms | **2950** | 16 | 36.4 ms | **440** | 8 | 36.1 ms | **221** |
| `b200_sxm` | `EMPIRICAL` | 318 | 39.5 ms | **8044** | 41 | 36.1 ms | **1134** | 20 | 35.2 ms | **568** |
| `b300_sxm` | `EMPIRICAL` | 428 | 50.0 ms | **8561** | 62 | 49.8 ms | **1245** | 31 | 49.3 ms | **629** |
| `gb200` | `EMPIRICAL` | 354 | 40.9 ms | **8651** | 46 | 37.2 ms | **1236** | 23 | 36.9 ms | **624** |
| `gb300` | `EMPIRICAL` | 451 | 50.0 ms | **9020** | 65 | 49.6 ms | **1311** | 33 | 49.7 ms | **664** |
| `h100_sxm` | `EMPIRICAL` | 92 | 38.7 ms | **2378** | 12 | 36.8 ms | **326** | 6 | 36.6 ms | **164** |
| `h800_sxm` | `EMPIRICAL` | 92 | 41.4 ms | **2220** | 12 | 37.2 ms | **323** | 6 | 36.8 ms | **163** |
| `ascend_950pr` | `EMPIRICAL` | 33 | 49.7 ms | **664** | 6 | 46.7 ms | **129** | 4 | 46.6 ms | **86** |
| `h200_sxm` | `EMPIRICAL` | 214 | 49.3 ms | **4337** | 28 | 45.1 ms | **621** | 14 | 44.7 ms | **313** |
| `l20` | `EMPIRICAL` | 3 | 46.5 ms | **64** | 2 | 45.1 ms | **44** | 1 | 34.5 ms | **29** |
| `mi308x` | `EMPIRICAL` | 198 | 50.0 ms | **3961** | 36 | 49.6 ms | **726** | 18 | 49.0 ms | **368** |
| `mi355x` | `EMPIRICAL` | 379 | 50.0 ms | **7582** | 61 | 49.9 ms | **1223** | 31 | 49.7 ms | **624** |
| `rtx4090` | `EMPIRICAL` | 1 | 21.4 ms | **47** | 1 | 25.5 ms | **39** | 1 | 30.5 ms | **33** |
| `rtx4090_48gb` | `EMPIRICAL` | 3 | 40.9 ms | **73** | 2 | 39.6 ms | **50** | 1 | 30.5 ms | **33** |
| `rtx5090` | `EMPIRICAL` | 20 | 31.0 ms | **644** | 2 | 19.9 ms | **101** | 1 | 17.2 ms | **58** |
| `rtx_pro_5000` | `EMPIRICAL` | 36 | 49.4 ms | **729** | 6 | 47.8 ms | **126** | 3 | 43.4 ms | **69** |
| `rtx_pro_6000` | `EMPIRICAL` | 45 | 49.6 ms | **908** | 8 | 48.2 ms | **166** | 4 | 47.3 ms | **85** |
| `vera_rubin` | `EMPIRICAL` | 561 | 27.1 ms | **20739** | 73 | 24.2 ms | **3014** | 36 | 23.7 ms | **1517** |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20` | `SOL` | 52.8% | 73.5% | 0% | 24.7% | 92.7% | 0% | 21.7% | 93.1% | 0% |
| `h20_96gb` | `SOL` | 52.5% | 79.1% | 0% | 24.6% | 89.9% | 0% | 22.1% | 90.2% | 0% |
| `b200_sxm` | `SOL` | 20.6% | 84.2% | 0% | 12.6% | 89.5% | 0% | 12.2% | 89.7% | 0% |
| `b300_sxm` | `SOL` | 17.3% | 86.7% | 0% | 9.4% | 92.8% | 0% | 8.7% | 93.4% | 0% |
| `gb200` | `SOL` | 20.6% | 83.6% | 0% | 12.4% | 89.7% | 0% | 11.7% | 90.2% | 0% |
| `gb300` | `SOL` | 17.5% | 86.1% | 0% | 9.5% | 92.6% | 0% | 8.8% | 93.1% | 0% |
| `h100_sxm` | `SOL` | 17.7% | 87.1% | 0% | 11.4% | 90.2% | 0% | 10.9% | 90.5% | 0% |
| `h800_sxm` | `SOL` | 21.5% | 83.0% | 0% | 12.0% | 89.6% | 0% | 11.2% | 90.2% | 0% |
| `ascend_950pr` | `SOL` | 14.2% | 89.0% | 0% | 7.4% | 94.2% | 0% | 7.1% | 94.5% | 0% |
| `h200_sxm` | `SOL` | 22.9% | 85.8% | 0% | 11.5% | 91.6% | 0% | 10.6% | 92.0% | 0% |
| `l20` | `SOL` | 11.6% | 89.8% | 0% | 7.7% | 93.3% | 0% | 11.8% | 89.2% | 0% |
| `mi308x` | `SOL` | 52.8% | 68.9% | 0% | 25.1% | 92.4% | 0% | 21.9% | 93.0% | 0% |
| `mi355x` | `SOL` | 23.4% | 80.5% | 0% | 10.2% | 91.9% | 0% | 9.0% | 92.9% | 0% |
| `rtx4090` | `SOL` | 19.1% | 81.2% | 0% | 15.7% | 84.9% | 0% | 13.1% | 87.7% | 0% |
| `rtx4090_48gb` | `SOL` | 15.0% | 86.8% | 0% | 8.4% | 92.4% | 0% | 13.1% | 87.7% | 0% |
| `rtx5090` | `SOL` | 24.6% | 77.5% | 0% | 21.6% | 79.5% | 0% | 25.0% | 76.2% | 0% |
| `rtx_pro_5000` | `SOL` | 24.4% | 80.1% | 0% | 9.9% | 92.5% | 0% | 8.6% | 93.6% | 0% |
| `rtx_pro_6000` | `SOL` | 26.1% | 76.9% | 0% | 9.7% | 91.9% | 0% | 8.4% | 93.1% | 0% |
| `vera_rubin` | `SOL` | 26.1% | 76.7% | 0% | 17.9% | 83.6% | 0% | 17.4% | 84.0% | 0% |
| `h20` | `EMPIRICAL` | 39.0% | 56.6% | 0% | 18.4% | 68.8% | 0% | 16.2% | 69.2% | 0% |
| `h20_96gb` | `EMPIRICAL` | 37.7% | 56.9% | 0% | 17.9% | 65.4% | 0% | 16.1% | 65.7% | 0% |
| `b200_sxm` | `EMPIRICAL` | 14.4% | 59.0% | 0% | 9.1% | 64.4% | 0% | 8.8% | 64.5% | 0% |
| `b300_sxm` | `EMPIRICAL` | 13.0% | 61.2% | 0% | 7.3% | 68.2% | 0% | 6.9% | 68.7% | 0% |
| `gb200` | `EMPIRICAL` | 14.5% | 58.6% | 0% | 8.9% | 64.7% | 0% | 8.5% | 65.1% | 0% |
| `gb300` | `EMPIRICAL` | 13.1% | 60.8% | 0% | 7.3% | 68.1% | 0% | 6.8% | 68.8% | 0% |
| `h100_sxm` | `EMPIRICAL` | 12.7% | 62.5% | 0% | 8.3% | 65.8% | 0% | 8.0% | 66.0% | 0% |
| `h800_sxm` | `EMPIRICAL` | 15.1% | 58.4% | 0% | 8.7% | 65.1% | 0% | 8.2% | 65.7% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 9.4% | 65.3% | 0% | 6.9% | 68.4% | 0% | 6.9% | 68.7% | 0% |
| `h200_sxm` | `EMPIRICAL` | 16.4% | 61.5% | 0% | 8.5% | 67.7% | 0% | 7.8% | 68.2% | 0% |
| `l20` | `EMPIRICAL` | 7.1% | 66.5% | 0% | 7.1% | 67.4% | 0% | 8.5% | 64.5% | 0% |
| `mi308x` | `EMPIRICAL` | 38.4% | 51.8% | 0% | 18.8% | 68.2% | 0% | 16.4% | 68.9% | 0% |
| `mi355x` | `EMPIRICAL` | 17.0% | 54.7% | 0% | 7.9% | 67.1% | 0% | 7.1% | 68.2% | 0% |
| `rtx4090` | `EMPIRICAL` | 12.7% | 53.9% | 0% | 10.9% | 59.1% | 0% | 9.4% | 62.6% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 7.8% | 64.9% | 0% | 7.8% | 65.8% | 0% | 9.4% | 62.6% | 0% |
| `rtx5090` | `EMPIRICAL` | 16.6% | 52.3% | 0% | 14.4% | 53.0% | 0% | 15.8% | 48.4% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 15.7% | 56.8% | 0% | 8.0% | 67.3% | 0% | 7.9% | 67.2% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 16.9% | 53.6% | 0% | 8.0% | 66.6% | 0% | 7.1% | 67.9% | 0% |
| `vera_rubin` | `EMPIRICAL` | 17.2% | 50.6% | 0% | 12.1% | 56.8% | 0% | 11.8% | 57.1% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `h20` (SOL) BS | `h20` (SOL) TPOT ms | `h20` (SOL) tok/s/gpu | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TPOT ms | `h20_96gb` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TPOT ms | `b200_sxm` (SOL) tok/s/gpu | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TPOT ms | `b300_sxm` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TPOT ms | `gb200` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TPOT ms | `gb300` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TPOT ms | `h100_sxm` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TPOT ms | `h800_sxm` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TPOT ms | `ascend_950pr` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TPOT ms | `h200_sxm` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TPOT ms | `l20` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TPOT ms | `mi308x` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TPOT ms | `mi355x` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TPOT ms | `rtx4090` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TPOT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TPOT ms | `rtx5090` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TPOT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TPOT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `vera_rubin` (SOL) BS | `vera_rubin` (SOL) TPOT ms | `vera_rubin` (SOL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TPOT ms | `h20` (EMPIRICAL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TPOT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TPOT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TPOT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TPOT ms | `gb200` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TPOT ms | `gb300` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TPOT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TPOT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TPOT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TPOT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TPOT ms | `l20` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TPOT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TPOT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TPOT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TPOT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TPOT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TPOT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TPOT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu | `vera_rubin` (EMPIRICAL) BS | `vera_rubin` (EMPIRICAL) TPOT ms | `vera_rubin` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 214 | 48.4 | **4423** | 124 | 30.2 | **4105** | 318 | 27.7 | **11477** | 536 | 43.5 | **12320** | 354 | 28.7 | **12340** | 540 | 42.1 | **12828** | 92 | 27.8 | **3315** | 92 | 29.1 | **3158** | 69 | 49.8 | **1386** | 214 | 35.4 | **6044** | 12 | 49.6 | **242** | 282 | 49.8 | **5659** | 536 | 46.8 | **11444** | 1 | 14.2 | **70** | 21 | 49.5 | **425** | 20 | 21.0 | **954** | 66 | 49.7 | **1328** | 80 | 49.6 | **1614** | 561 | 17.9 | **31421** | 157 | 49.8 | **3155** | 124 | 42.0 | **2950** | 318 | 39.5 | **8044** | 428 | 50.0 | **8561** | 354 | 40.9 | **8651** | 451 | 50.0 | **9020** | 92 | 38.7 | **2378** | 92 | 41.4 | **2220** | 33 | 49.7 | **664** | 214 | 49.3 | **4337** | 3 | 46.5 | **64** | 198 | 50.0 | **3961** | 379 | 50.0 | **7582** | 1 | 21.4 | **47** | 3 | 40.9 | **73** | 20 | 31.0 | **644** | 36 | 49.4 | **729** | 45 | 49.6 | **908** | 561 | 27.1 | **20739** |
| 32000 | 28 | 38.6 | **726** | 16 | 26.5 | **605** | 41 | 26.0 | **1578** | 69 | 40.4 | **1706** | 46 | 26.8 | **1714** | 70 | 39.2 | **1784** | 12 | 26.9 | **447** | 12 | 27.0 | **444** | 10 | 50.0 | **200** | 28 | 33.3 | **840** | 3 | 46.4 | **65** | 41 | 40.8 | **1005** | 69 | 40.9 | **1688** | 1 | 17.7 | **56** | 3 | 40.1 | **75** | 2 | 13.2 | **151** | 10 | 47.9 | **209** | 13 | 48.9 | **266** | 73 | 16.5 | **4433** | 26 | 49.1 | **530** | 16 | 36.4 | **440** | 41 | 36.1 | **1134** | 62 | 49.8 | **1245** | 46 | 37.2 | **1236** | 65 | 49.6 | **1311** | 12 | 36.8 | **326** | 12 | 37.2 | **323** | 6 | 46.7 | **129** | 28 | 45.1 | **621** | 2 | 45.1 | **44** | 36 | 49.6 | **726** | 61 | 49.9 | **1223** | 1 | 25.5 | **39** | 2 | 39.6 | **50** | 2 | 19.9 | **101** | 6 | 47.8 | **126** | 8 | 48.2 | **166** | 73 | 24.2 | **3014** |
| 64000 | 14 | 38.3 | **365** | 8 | 26.3 | **304** | 20 | 25.3 | **791** | 35 | 40.7 | **861** | 23 | 26.6 | **863** | 35 | 38.9 | **899** | 6 | 26.7 | **224** | 6 | 26.8 | **224** | 6 | 49.9 | **120** | 14 | 33.1 | **423** | 1 | 24.9 | **40** | 20 | 39.6 | **505** | 35 | 40.9 | **856** | 1 | 21.7 | **46** | 1 | 21.7 | **46** | 1 | 10.9 | **92** | 5 | 47.2 | **106** | 6 | 45.4 | **132** | 36 | 16.1 | **2231** | 13 | 48.7 | **267** | 8 | 36.1 | **221** | 20 | 35.2 | **568** | 31 | 49.3 | **629** | 23 | 36.9 | **624** | 33 | 49.7 | **664** | 6 | 36.6 | **164** | 6 | 36.8 | **163** | 4 | 46.6 | **86** | 14 | 44.7 | **313** | 1 | 34.5 | **29** | 18 | 49.0 | **368** | 31 | 49.7 | **624** | 1 | 30.5 | **33** | 1 | 30.5 | **33** | 1 | 17.2 | **58** | 3 | 43.4 | **69** | 4 | 47.3 | **85** | 36 | 23.7 | **1517** |
# 各 ISL 详细拆解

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.39 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.21 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:27.71 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:43.51 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:28.69 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:42.10 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:27.76 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:29.13 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.80 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:35.41 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.64 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.84 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:46.84 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:14.19 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.46 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:20.96 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.69 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.58 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `vera_rubin` (SOL), BS=561, TPOT=17.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.362 | 74.8% | `generation_attention` (query_generation_attention, memory): attn b=561 s=4176 n=48/n_kv=8 h=128  → 单次 **0.2141 ms** × 62 层 = **13.274 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 561×8192×3072 (nvfp4)  → 单次 **0.0008 ms** × 62 层 = **0.050 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 561×3072×6144 (nvfp4)  → 单次 **0.0006 ms** × 62 层 = **0.038 ms** |
| Logits + Other | 0.079 | 0.4% | `generation_logits_gemm` (query_gemm, compute): GEMM 561×200064×3072 (float16)  → 单次 **0.0788 ms** × 1 层 = **0.079 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 3,446,784B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.078 | 0.4% | `generation_add_norm_1` (query_mem_op, memory): mem-op 13,787,136B  → 单次 **0.0006 ms** × 62 层 = **0.039 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 13,787,136B  → 单次 **0.0006 ms** × 62 层 = **0.039 ms** |
| * GEMM | 0.015 | 0.1% | `generation_router_gemm` (query_gemm, memory): GEMM 561×256×3072 (float16)  → 单次 **0.0002 ms** × 62 层 = **0.015 ms** |
| * MoE Communication | 4.156 | 23.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=561·topk=8, H=3072, D+C=13,787,136+27,574,272B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **0.0670 ms** × 62 层 = **4.156 ms** |
| * MoE Compute | 0.166 | 0.9% | `generation_moe` (query_moe, memory): MoE tok=35904·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0027 ms** × 62 层 = **0.166 ms** |
| **总计** | **17.856** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:17.86 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:38.56 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:26.46 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:25.99 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:40.44 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:26.84 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:39.23 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:26.86 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:27.04 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.97 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:33.35 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:46.39 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:40.79 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:40.87 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:17.72 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:40.14 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:13.22 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:47.87 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.86 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `vera_rubin` (SOL), BS=73, TPOT=16.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.597 | 82.6% | `generation_attention` (query_generation_attention, memory): attn b=73 s=32176 n=48/n_kv=8 h=128  → 单次 **0.2181 ms** × 62 层 = **13.524 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 73×8192×3072 (nvfp4)  → 单次 **0.0007 ms** × 62 层 = **0.041 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 73×3072×6144 (nvfp4)  → 单次 **0.0005 ms** × 62 层 = **0.031 ms** |
| Logits + Other | 0.057 | 0.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 73×200064×3072 (float16)  → 单次 **0.0572 ms** × 1 层 = **0.057 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 448,512B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.010 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,794,048B  → 单次 **0.0001 ms** × 62 层 = **0.005 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,794,048B  → 单次 **0.0001 ms** × 62 层 = **0.005 ms** |
| * GEMM | 0.006 | 0.0% | `generation_router_gemm` (query_gemm, memory): GEMM 73×256×3072 (float16)  → 单次 **0.0001 ms** × 62 层 = **0.006 ms** |
| * MoE Communication | 2.698 | 16.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=73·topk=8, H=3072, D+C=1,794,048+3,588,096B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **0.0435 ms** × 62 层 = **2.698 ms** |
| * MoE Compute | 0.100 | 0.6% | `generation_moe` (query_moe, memory): MoE tok=4672·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0016 ms** × 62 层 = **0.100 ms** |
| **总计** | **16.468** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:16.47 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:38.31 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:26.32 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:25.30 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:40.66 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:26.64 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:38.94 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:26.74 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:26.83 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.89 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:33.11 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:24.95 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:39.59 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:40.88 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:21.75 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:21.75 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:10.90 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:47.23 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:45.44 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `vera_rubin` (SOL), BS=36, TPOT=16.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.390 | 83.0% | `generation_attention` (query_generation_attention, memory): attn b=36 s=64176 n=48/n_kv=8 h=128  → 单次 **0.2148 ms** × 62 层 = **13.319 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 36×8192×3072 (nvfp4)  → 单次 **0.0007 ms** × 62 层 = **0.041 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 36×3072×6144 (nvfp4)  → 单次 **0.0005 ms** × 62 层 = **0.030 ms** |
| Logits + Other | 0.057 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 36×200064×3072 (float16)  → 单次 **0.0565 ms** × 1 层 = **0.057 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 221,184B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 884,736B  → 单次 **0.0000 ms** × 62 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 884,736B  → 单次 **0.0000 ms** × 62 层 = **0.002 ms** |
| * GEMM | 0.005 | 0.0% | `generation_router_gemm` (query_gemm, memory): GEMM 36×256×3072 (float16)  → 单次 **0.0001 ms** × 62 层 = **0.005 ms** |
| * MoE Communication | 2.588 | 16.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=36·topk=8, H=3072, D+C=884,736+1,769,472B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **0.0417 ms** × 62 层 = **2.588 ms** |
| * MoE Compute | 0.095 | 0.6% | `generation_moe` (query_moe, memory): MoE tok=2304·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0015 ms** × 62 层 = **0.095 ms** |
| **总计** | **16.138** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:16.14 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.77 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:42.04 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:39.54 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:50.00 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:40.92 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:50.00 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:38.69 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:41.43 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.67 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.34 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:46.51 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.99 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.99 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:21.36 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:40.85 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:31.04 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.37 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.56 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `vera_rubin` (EMPIRICAL), BS=561, TPOT=27.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.322 | 64.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=561 s=4176 n=48/n_kv=8 h=128  → 单次 **0.2676 ms** × 62 层 = **16.592 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 561×8192×3072 (nvfp4)  → 单次 **0.0060 ms** × 62 层 = **0.372 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 561×3072×6144 (nvfp4)  → 单次 **0.0058 ms** × 62 层 = **0.358 ms** |
| Logits + Other | 0.102 | 0.4% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 561×200064×3072 (float16)  → 单次 **0.0985 ms** × 1 层 = **0.099 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.049): mem-op 3,446,784B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.469 | 1.7% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.17): mem-op 13,787,136B  → 单次 **0.0038 ms** × 62 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.17): mem-op 13,787,136B  → 单次 **0.0038 ms** × 62 层 = **0.235 ms** |
| * GEMM | 0.329 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 561×256×3072 (float16)  → 单次 **0.0053 ms** × 62 层 = **0.329 ms** |
| * MoE Communication | 8.312 | 30.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=561·topk=8, H=3072, D+C=13,787,136+27,574,272B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **0.1341 ms** × 62 层 = **8.312 ms** |
| * MoE Compute | 0.518 | 1.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=35904·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0084 ms** × 62 层 = **0.518 ms** |
| **总计** | **27.052** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:27.05 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.08 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:36.38 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:36.14 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.79 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:37.23 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.58 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:36.84 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:37.20 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:46.68 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:45.10 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:45.14 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.59 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.89 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:25.46 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:39.61 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:19.86 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:47.75 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.23 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `vera_rubin` (EMPIRICAL), BS=73, TPOT=24.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.616 | 72.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=73 s=32176 n=48/n_kv=8 h=128  → 单次 **0.2727 ms** × 62 层 = **16.906 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 73×8192×3072 (nvfp4)  → 单次 **0.0058 ms** × 62 层 = **0.361 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 73×3072×6144 (nvfp4)  → 单次 **0.0056 ms** × 62 层 = **0.349 ms** |
| Logits + Other | 0.075 | 0.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 73×200064×3072 (float16)  → 单次 **0.0715 ms** × 1 层 = **0.072 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0067): mem-op 448,512B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.385 | 1.6% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.026): mem-op 1,794,048B  → 单次 **0.0031 ms** × 62 层 = **0.192 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.026): mem-op 1,794,048B  → 单次 **0.0031 ms** × 62 层 = **0.192 ms** |
| * GEMM | 0.317 | 1.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 73×256×3072 (float16)  → 单次 **0.0051 ms** × 62 层 = **0.317 ms** |
| * MoE Communication | 5.396 | 22.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=73·topk=8, H=3072, D+C=1,794,048+3,588,096B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **0.0870 ms** × 62 层 = **5.396 ms** |
| * MoE Compute | 0.435 | 1.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4672·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0070 ms** × 62 层 = **0.435 ms** |
| **总计** | **24.223** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:24.22 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.68 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:36.13 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:35.19 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.32 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:36.88 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.73 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:36.65 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:36.83 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:46.65 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:44.68 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:34.51 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.97 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.70 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.49 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.49 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:17.19 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:43.35 ms(100.0%)  — 通信/计算 = 0.00×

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

> 通信合计:0.00 ms(0.0%)  — 计算合计:47.27 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `vera_rubin` (EMPIRICAL), BS=36, TPOT=23.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.357 | 73.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=36 s=64176 n=48/n_kv=8 h=128  → 单次 **0.2685 ms** × 62 层 = **16.648 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×8192×3072 (nvfp4)  → 单次 **0.0058 ms** × 62 层 = **0.361 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×3072×6144 (nvfp4)  → 单次 **0.0056 ms** × 62 层 = **0.348 ms** |
| Logits + Other | 0.074 | 0.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×200064×3072 (float16)  → 单次 **0.0707 ms** × 1 层 = **0.071 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0033): mem-op 221,184B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.378 | 1.6% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.013): mem-op 884,736B  → 单次 **0.0031 ms** × 62 层 = **0.189 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.013): mem-op 884,736B  → 单次 **0.0031 ms** × 62 层 = **0.189 ms** |
| * GEMM | 0.316 | 1.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×256×3072 (float16)  → 单次 **0.0051 ms** × 62 层 = **0.316 ms** |
| * MoE Communication | 5.175 | 21.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=36·topk=8, H=3072, D+C=884,736+1,769,472B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **0.0835 ms** × 62 层 = **5.175 ms** |
| * MoE Compute | 0.428 | 1.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2304·topk=8, H=3072, I=1536, E=256/EP=64  → 单次 **0.0069 ms** × 62 层 = **0.428 ms** |
| **总计** | **23.729** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.73 ms(100.0%)  — 通信/计算 = 0.00×

## 通信 vs 计算汇总


**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 48.39 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 38.56 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 38.31 | 100.0% | 0.00× |

**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 30.21 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 26.46 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 26.32 | 100.0% | 0.00× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 27.71 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 25.99 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 25.30 | 100.0% | 0.00× |

**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 43.51 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 40.44 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 40.66 | 100.0% | 0.00× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 28.69 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 26.84 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 26.64 | 100.0% | 0.00× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 42.10 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 39.23 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 38.94 | 100.0% | 0.00× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 27.76 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 26.86 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 26.74 | 100.0% | 0.00× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 29.13 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 27.04 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 26.83 | 100.0% | 0.00× |

**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.80 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 49.97 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 49.89 | 100.0% | 0.00× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 35.41 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 33.35 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 33.11 | 100.0% | 0.00× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.64 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 46.39 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 24.95 | 100.0% | 0.00× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.84 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 40.79 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 39.59 | 100.0% | 0.00× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 46.84 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 40.87 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 40.88 | 100.0% | 0.00× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 14.19 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 17.72 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 21.75 | 100.0% | 0.00× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.46 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 40.14 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 21.75 | 100.0% | 0.00× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 20.96 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 13.22 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 10.90 | 100.0% | 0.00× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.69 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 47.87 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 47.23 | 100.0% | 0.00× |

**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.58 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 48.86 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 45.44 | 100.0% | 0.00× |

**`vera_rubin` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 17.86 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 16.47 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 16.14 | 100.0% | 0.00× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.77 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 49.08 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 48.68 | 100.0% | 0.00× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 42.04 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 36.38 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 36.13 | 100.0% | 0.00× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 39.54 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 36.14 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 35.19 | 100.0% | 0.00× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 50.00 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 49.79 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 49.32 | 100.0% | 0.00× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 40.92 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 37.23 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 36.88 | 100.0% | 0.00× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 50.00 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 49.58 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 49.73 | 100.0% | 0.00× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 38.69 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 36.84 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 36.65 | 100.0% | 0.00× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 41.43 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 37.20 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 36.83 | 100.0% | 0.00× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.67 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 46.68 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 46.65 | 100.0% | 0.00× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.34 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 45.10 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 44.68 | 100.0% | 0.00× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 46.51 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 45.14 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 34.51 | 100.0% | 0.00× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.99 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 49.59 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 48.97 | 100.0% | 0.00× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.99 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 49.89 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 49.70 | 100.0% | 0.00× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 21.36 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 25.46 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 30.49 | 100.0% | 0.00× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 40.85 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 39.61 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 30.49 | 100.0% | 0.00× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 31.04 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 19.86 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 17.19 | 100.0% | 0.00× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.37 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 47.75 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 43.35 | 100.0% | 0.00× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.56 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 48.23 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 47.27 | 100.0% | 0.00× |

**`vera_rubin` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 27.05 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 24.22 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 23.73 | 100.0% | 0.00× |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 180 GiB | 288 GiB | 185 GiB | 278 GiB | 80 GiB | 80 GiB | 128 GiB | 141 GiB | 48 GiB | 192 GiB | 288 GiB | 24 GiB | 48 GiB | 32 GiB | 72 GiB | 96 GiB | 288 GiB | h20_96gb=0.68×, b200_sxm=1.28×, b300_sxm=2.04×, gb200=1.31×, gb300=1.97×, h100_sxm=0.57×, h800_sxm=0.57×, ascend_950pr=0.91×, h200_sxm=1.00×, l20=0.34×, mi308x=1.36×, mi355x=2.04×, rtx4090=0.17×, rtx4090_48gb=0.34×, rtx5090=0.23×, rtx_pro_5000=0.51×, rtx_pro_6000=0.68×, vera_rubin=2.04× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 3.4 TB/s | 1.6 TB/s | 4.8 TB/s | 0.9 TB/s | 5.3 TB/s | 8.0 TB/s | 1.0 TB/s | 1.0 TB/s | 1.8 TB/s | 1.3 TB/s | 1.6 TB/s | 22.0 TB/s | h20_96gb=1.00×, b200_sxm=1.95×, b300_sxm=1.95×, gb200=1.95×, gb300=1.95×, h100_sxm=0.82×, h800_sxm=0.82×, ascend_950pr=0.39×, h200_sxm=1.17×, l20=0.21×, mi308x=1.29×, mi355x=1.95×, rtx4090=0.25×, rtx4090_48gb=0.25×, rtx5090=0.44×, rtx_pro_5000=0.33×, rtx_pro_6000=0.39×, vera_rubin=5.37× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 989 TFLOPS | 425 TFLOPS | 989 TFLOPS | 239 TFLOPS | 203 TFLOPS | 2517 TFLOPS | 330 TFLOPS | 330 TFLOPS | 419 TFLOPS | 274 TFLOPS | 468 TFLOPS | 8750 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, gb300=16.89×, h100_sxm=6.68×, h800_sxm=6.68×, ascend_950pr=2.87×, h200_sxm=6.68×, l20=1.61×, mi308x=1.37×, mi355x=17.00×, rtx4090=2.23×, rtx4090_48gb=2.23×, rtx5090=2.83×, rtx_pro_5000=1.85×, rtx_pro_6000=3.16×, vera_rubin=59.12× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 1979 TFLOPS | 800 TFLOPS | 1978 TFLOPS | 478 TFLOPS | 406 TFLOPS | 5033 TFLOPS | 661 TFLOPS | 661 TFLOPS | 838 TFLOPS | 549 TFLOPS | 1000 TFLOPS | 17500 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, gb300=16.89×, h100_sxm=6.68×, h800_sxm=6.69×, ascend_950pr=2.70×, h200_sxm=6.68×, l20=1.61×, mi308x=1.37×, mi355x=17.00×, rtx4090=2.23×, rtx4090_48gb=2.23×, rtx5090=2.83×, rtx_pro_5000=1.85×, rtx_pro_6000=3.38×, vera_rubin=59.12× |
| FP4 TFLOPS | — | — | 9000 TFLOPS | 13125 TFLOPS | 10000 TFLOPS | 15000 TFLOPS | — | — | 1600 TFLOPS | — | — | — | 10066 TFLOPS | — | — | 1678 TFLOPS | 1098 TFLOPS | 2000 TFLOPS | 50000 TFLOPS | h20_96gb=—, b200_sxm=—, b300_sxm=—, gb200=—, gb300=—, h100_sxm=—, h800_sxm=—, ascend_950pr=—, h200_sxm=—, l20=—, mi308x=—, mi355x=—, rtx4090=—, rtx4090_48gb=—, rtx5090=—, rtx_pro_5000=—, rtx_pro_6000=—, vera_rubin=— |
| TDP | 400 W | 500 W | 1000 W | 1400 W | 1200 W | 1400 W | 700 W | 700 W | 600 W | 700 W | 275 W | 650 W | 750 W | 450 W | 450 W | 575 W | 250 W | 600 W | 1600 W | h20_96gb=1.25×, b200_sxm=2.50×, b300_sxm=3.50×, gb200=3.00×, gb300=3.50×, h100_sxm=1.75×, h800_sxm=1.75×, ascend_950pr=1.50×, h200_sxm=1.75×, l20=0.69×, mi308x=1.62×, mi355x=1.88×, rtx4090=1.12×, rtx4090_48gb=1.12×, rtx5090=1.44×, rtx_pro_5000=0.62×, rtx_pro_6000=1.50×, vera_rubin=4.00× |
| SM 架构版本 | 90 | 90 | 100 | 103 | 100 | 103 | 90 | 90 | 0 | 90 | 89 | 0 | 0 | 89 | 89 | 100 | 100 | 100 | 110 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 200 GB/s | 150 GB/s | 450 GB/s | 25 GB/s | 448 GB/s | 538 GB/s | 28 GB/s | 28 GB/s | 48 GB/s | 48 GB/s | 48 GB/s | 1800 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=2.00×, gb300=2.00×, h100_sxm=1.00×, h800_sxm=0.44×, ascend_950pr=0.33×, h200_sxm=1.00×, l20=0.06×, mi308x=1.00×, mi355x=1.19×, rtx4090=0.06×, rtx4090_48gb=0.06×, rtx5090=0.11×, rtx_pro_5000=0.11×, rtx_pro_6000=0.11×, vera_rubin=4.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 100 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=18.00×, gb300=18.00×, h100_sxm=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, l20=1.00×, mi308x=1.00×, mi355x=1.00×, rtx4090=1.00×, rtx4090_48gb=1.00×, rtx5090=1.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, vera_rubin=36.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | fullmesh | fullmesh | pcie | pcie | pcie | pcie | pcie | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=1.00×, gb300=1.00×, h100_sxm=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, l20=0.50×, mi308x=1.00×, mi355x=1.00×, rtx4090=0.50×, rtx4090_48gb=0.50×, rtx5090=1.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, vera_rubin=2.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **214** | **124** | **318** | **536** | **354** | **540** | **92** | **92** | **69** | **214** | **12** | **282** | **536** | **1** | **21** | **20** | **66** | **80** | **561** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 1712 | 992 | 2544 | 4288 | 22656 | 34560 | 736 | 736 | 276 | 1712 | 96 | 2256 | 4288 | 8 | 168 | 160 | 528 | 640 | 35904 | — |
| 单 decode step 延时(= TPOT) | 48.382 ms | 30.206 ms | 27.707 ms | 43.508 ms | 28.687 ms | 42.097 ms | 27.756 ms | 29.130 ms | 49.793 ms | 35.406 ms | 49.637 ms | 49.836 ms | 46.837 ms | 14.189 ms | 49.462 ms | 20.955 ms | 49.691 ms | 49.581 ms | 17.854 ms | h20_96gb=0.62×, b200_sxm=0.57×, b300_sxm=0.90×, gb200=0.59×, gb300=0.87×, h100_sxm=0.57×, h800_sxm=0.60×, ascend_950pr=1.03×, h200_sxm=0.73×, l20=1.03×, mi308x=1.03×, mi355x=0.97×, rtx4090=0.29×, rtx4090_48gb=1.02×, rtx5090=0.43×, rtx_pro_5000=1.03×, rtx_pro_6000=1.02×, vera_rubin=0.37×  (越低越好) |
| tokens/s/gpu | 4423.103 | 4105.113 | 11477.087 | 12319.601 | 12340.112 | 12827.629 | 3314.636 | 3158.254 | 1385.729 | 6044.240 | 241.753 | 5658.518 | 11443.939 | 70.477 | 424.567 | 954.421 | 1328.216 | 1613.529 | 31421.012 | h20_96gb=0.93×, b200_sxm=2.59×, b300_sxm=2.79×, gb200=2.79×, gb300=2.90×, h100_sxm=0.75×, h800_sxm=0.71×, ascend_950pr=0.31×, h200_sxm=1.37×, l20=0.05×, mi308x=1.28×, mi355x=2.59×, rtx4090=0.02×, rtx4090_48gb=0.10×, rtx5090=0.22×, rtx_pro_5000=0.30×, rtx_pro_6000=0.36×, vera_rubin=7.10×  (越高越好) |
| Σ sol_math(SDK 口径) | 25.559 ms | 15.853 ms | 5.697 ms | 7.537 ms | 5.915 ms | 7.368 ms | 4.900 ms | 6.273 ms | 7.078 ms | 8.108 ms | 5.774 ms | 26.306 ms | 10.976 ms | 2.715 ms | 7.415 ms | 5.165 ms | 12.115 ms | 12.948 ms | 4.660 ms | h20_96gb=0.62×, b200_sxm=0.22×, b300_sxm=0.29×, gb200=0.23×, gb300=0.29×, h100_sxm=0.19×, h800_sxm=0.25×, ascend_950pr=0.28×, h200_sxm=0.32×, l20=0.23×, mi308x=1.03×, mi355x=0.43×, rtx4090=0.11×, rtx4090_48gb=0.29×, rtx5090=0.20×, rtx_pro_5000=0.47×, rtx_pro_6000=0.51×, vera_rubin=0.18×  (越低越好) |
| Σ sol_mem(SDK 口径) | 35.556 ms | 23.899 ms | 23.326 ms | 37.717 ms | 23.974 ms | 36.253 ms | 24.178 ms | 24.178 ms | 44.312 ms | 30.371 ms | 44.577 ms | 34.318 ms | 37.717 ms | 11.518 ms | 42.950 ms | 16.235 ms | 39.819 ms | 38.141 ms | 13.687 ms | h20_96gb=0.67×, b200_sxm=0.66×, b300_sxm=1.06×, gb200=0.67×, gb300=1.02×, h100_sxm=0.68×, h800_sxm=0.68×, ascend_950pr=1.25×, h200_sxm=0.85×, l20=1.25×, mi308x=0.97×, mi355x=1.06×, rtx4090=0.32×, rtx4090_48gb=1.21×, rtx5090=0.46×, rtx_pro_5000=1.12×, rtx_pro_6000=1.07×, vera_rubin=0.38×  (越低越好) |
| MFU | 52.82 % | 52.48 % | 20.56 % | 17.32 % | 20.62 % | 17.50 % | 17.65 % | 21.53 % | 14.21 % | 22.90 % | 11.63 % | 52.78 % | 23.43 % | 19.13 % | 14.99 % | 24.65 % | 24.38 % | 26.11 % | 26.10 % | h20_96gb=0.99×, b200_sxm=0.39×, b300_sxm=0.33×, gb200=0.39×, gb300=0.33×, h100_sxm=0.33×, h800_sxm=0.41×, ascend_950pr=0.27×, h200_sxm=0.43×, l20=0.22×, mi308x=1.00×, mi355x=0.44×, rtx4090=0.36×, rtx4090_48gb=0.28×, rtx5090=0.47×, rtx_pro_5000=0.46×, rtx_pro_6000=0.49×, vera_rubin=0.49×  (越高越好) |
| MBU | 73.48 % | 79.12 % | 84.18 % | 86.68 % | 83.56 % | 86.11 % | 87.10 % | 83.00 % | 88.99 % | 85.77 % | 89.80 % | 68.86 % | 80.52 % | 81.17 % | 86.83 % | 77.47 % | 80.13 % | 76.92 % | 76.65 % | h20_96gb=1.08×, b200_sxm=1.15×, b300_sxm=1.18×, gb200=1.14×, gb300=1.17×, h100_sxm=1.19×, h800_sxm=1.13×, ascend_950pr=1.21×, h200_sxm=1.17×, l20=1.22×, mi308x=0.94×, mi355x=1.10×, rtx4090=1.10×, rtx4090_48gb=1.18×, rtx5090=1.05×, rtx_pro_5000=1.09×, rtx_pro_6000=1.05×, vera_rubin=1.04×  (越高越好) |
| 显存合计 / 容量 | 140.5 / 141 GiB (✅) | 95.8 / 96 GiB (✅) | 179.6 / 180 GiB (✅) | 288.0 / 288 GiB (✅) | 184.7 / 185 GiB (✅) | 277.1 / 278 GiB (✅) | 79.9 / 80 GiB (✅) | 79.9 / 80 GiB (✅) | 70.7 / 128 GiB (✅) | 140.5 / 141 GiB (✅) | 40.2 / 48 GiB (✅) | 174.3 / 192 GiB (✅) | 288.0 / 288 GiB (✅) | 34.7 / 24 GiB (❌ OOM) | 44.7 / 48 GiB (✅) | 31.6 / 32 GiB (✅) | 54.5 / 72 GiB (✅) | 61.4 / 96 GiB (✅) | 287.5 / 288 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=214  TPOT=48.38ms  tok/s/gpu=4423.1 | max_bs=124  TPOT=30.21ms  tok/s/gpu=4105.1 | max_bs=318  TPOT=27.71ms  tok/s/gpu=11477.1 | max_bs=536  TPOT=43.51ms  tok/s/gpu=12319.6 | max_bs=354  TPOT=28.69ms  tok/s/gpu=12340.1 | max_bs=540  TPOT=42.10ms  tok/s/gpu=12827.6 | max_bs=92  TPOT=27.76ms  tok/s/gpu=3314.6 | max_bs=92  TPOT=29.13ms  tok/s/gpu=3158.3 | max_bs=69  TPOT=49.79ms  tok/s/gpu=1385.7 | — | max_bs=214  TPOT=35.41ms  tok/s/gpu=6044.2 | max_bs=12  TPOT=49.64ms  tok/s/gpu=241.8 | max_bs=282  TPOT=49.84ms  tok/s/gpu=5658.5 | max_bs=536  TPOT=46.84ms  tok/s/gpu=11443.9 | — | max_bs=21  TPOT=49.46ms  tok/s/gpu=424.6 | max_bs=20  TPOT=20.95ms  tok/s/gpu=954.4 | max_bs=66  TPOT=49.69ms  tok/s/gpu=1328.2 | max_bs=80  TPOT=49.58ms  tok/s/gpu=1613.5 | — | — | — | — | — | — | max_bs=561  TPOT=17.85ms  tok/s/gpu=31421.0 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 27.170 ms | 15.743 ms | 20.691 ms | 34.876 ms | 23.034 ms | 35.136 ms | 14.295 ms | 14.295 ms | 22.448 ms | 23.207 ms | 7.230 ms | 27.697 ms | 34.876 ms | 0.517 ms | 10.845 ms | 5.784 ms | 25.562 ms | 26.076 ms | 13.274 ms | -11.426 ms | 0.58× |
| MoE 计算 | 10.152 ms | 7.011 ms | 2.094 ms | 2.176 ms | 0.497 ms | 0.506 ms | 8.530 ms | 8.530 ms | 19.877 ms | 6.089 ms | 32.580 ms | 9.754 ms | 2.176 ms | 6.971 ms | 27.973 ms | 8.810 ms | 11.902 ms | 10.042 ms | 0.166 ms | -3.141 ms | 0.69× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.037 ms | 3.962 ms | 4.380 ms | 5.683 ms | 4.595 ms | 5.707 ms | 3.579 ms | 4.954 ms | 5.484 ms | 5.037 ms | 5.061 ms | 6.591 ms | 8.992 ms | 2.672 ms | 6.513 ms | 4.721 ms | 9.874 ms | 11.443 ms | 4.156 ms | -1.076 ms | 0.79× |
| GEMM | 5.866 ms | 3.399 ms | 0.423 ms | 0.573 ms | 0.428 ms | 0.546 ms | 1.268 ms | 1.268 ms | 1.855 ms | 0.938 ms | 4.725 ms | 5.636 ms | 0.592 ms | 4.027 ms | 4.069 ms | 1.607 ms | 2.205 ms | 1.869 ms | 0.182 ms | -2.467 ms | 0.58× |
| Elementwise / Norm | 0.159 ms | 0.092 ms | 0.121 ms | 0.205 ms | 0.135 ms | 0.206 ms | 0.084 ms | 0.084 ms | 0.132 ms | 0.136 ms | 0.042 ms | 0.162 ms | 0.205 ms | 0.003 ms | 0.064 ms | 0.034 ms | 0.150 ms | 0.153 ms | 0.078 ms | -0.067 ms | 0.58× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **4105.1**,`h20` = **4423.1**,后者高 **1.08×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- **显存限制**:`h20_96gb` 在 bs=124 时已经占用 **95.8 / 96 GiB**,再加 batch 会 OOM。
  - weights = 29.93 GiB,KV cache = 61.59 GiB,占合计 96%
  - HBM 容量差异:`h20_96gb` = 96 GiB,`h20` = 141 GiB

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TPOT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 15.743  (52.1%) | 27.170  (56.2%) |
| MoE 计算 | 7.011  (23.2%) | 10.152  (21.0%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.962  (13.1%) | 5.037  (10.4%) |
| GEMM | 3.399  (11.3%) | 5.866  (12.1%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **15.74 ms**,占 52%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 15.74 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **7.01 ms**,占 23%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 7.01 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20_96gb` 耗 **3.96 ms**,占 13%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 3.96 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=214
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=124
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=318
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=536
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=354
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=540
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=92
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=92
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=200, BS=69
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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=214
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=12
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=282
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=536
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


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=21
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=20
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=66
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=80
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


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**561**
- **全局 batch**(DP=1 × per-DP):**561**

### 在 max_bs=561 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 17.854 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 56.01 |
| **tokens/s/gpu(单卡吞吐)** | **31421.0** |
| tokens/s(整集群 / 单 decode worker) | 2010944.8 |
| seq/s(请求速率) | 10105.250 |
| seq/s/gpu | 157.8950 |

### 在 max_bs=561 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 278.63 |
| 激活 activations | 0.21 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.55** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=561 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=561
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **17.854 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 17.856 ms |
| TPOT(decode 平均每 token) | 17.854 ms |
| tokens/s/gpu | 31421.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.660 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.687 ms |
| MFU(Σ sol_math / 每步实测) | 26.10% |
| MBU(Σ sol_mem / 每步实测)  | 76.65% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 278.63 |
| 激活 activations  | 0.21 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.55** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13.274 | 74.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.156 | 23.3% | 8 |
| GEMM | 0.182 | 1.0% | 32 |
| MoE 计算 | 0.166 | 0.9% | 8 |
| Elementwise / Norm | 0.078 | 0.4% | 24 |
| **合计** | **17.856** | 100.0% | 80 |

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
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `1,800,000,000,000` |
| `inter_bw_Bps` | `1.800e+12` |
| `inter_rack_bw_Bps` | `200000.00M` |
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

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 180 GiB | 288 GiB | 185 GiB | 278 GiB | 80 GiB | 80 GiB | 128 GiB | 141 GiB | 48 GiB | 192 GiB | 288 GiB | 24 GiB | 48 GiB | 32 GiB | 72 GiB | 96 GiB | 288 GiB | h20_96gb=0.68×, b200_sxm=1.28×, b300_sxm=2.04×, gb200=1.31×, gb300=1.97×, h100_sxm=0.57×, h800_sxm=0.57×, ascend_950pr=0.91×, h200_sxm=1.00×, l20=0.34×, mi308x=1.36×, mi355x=2.04×, rtx4090=0.17×, rtx4090_48gb=0.34×, rtx5090=0.23×, rtx_pro_5000=0.51×, rtx_pro_6000=0.68×, vera_rubin=2.04× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 3.4 TB/s | 1.6 TB/s | 4.8 TB/s | 0.9 TB/s | 5.3 TB/s | 8.0 TB/s | 1.0 TB/s | 1.0 TB/s | 1.8 TB/s | 1.3 TB/s | 1.6 TB/s | 22.0 TB/s | h20_96gb=1.00×, b200_sxm=1.95×, b300_sxm=1.95×, gb200=1.95×, gb300=1.95×, h100_sxm=0.82×, h800_sxm=0.82×, ascend_950pr=0.39×, h200_sxm=1.17×, l20=0.21×, mi308x=1.29×, mi355x=1.95×, rtx4090=0.25×, rtx4090_48gb=0.25×, rtx5090=0.44×, rtx_pro_5000=0.33×, rtx_pro_6000=0.39×, vera_rubin=5.37× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 989 TFLOPS | 425 TFLOPS | 989 TFLOPS | 239 TFLOPS | 203 TFLOPS | 2517 TFLOPS | 330 TFLOPS | 330 TFLOPS | 419 TFLOPS | 274 TFLOPS | 468 TFLOPS | 8750 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, gb300=16.89×, h100_sxm=6.68×, h800_sxm=6.68×, ascend_950pr=2.87×, h200_sxm=6.68×, l20=1.61×, mi308x=1.37×, mi355x=17.00×, rtx4090=2.23×, rtx4090_48gb=2.23×, rtx5090=2.83×, rtx_pro_5000=1.85×, rtx_pro_6000=3.16×, vera_rubin=59.12× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 1979 TFLOPS | 800 TFLOPS | 1978 TFLOPS | 478 TFLOPS | 406 TFLOPS | 5033 TFLOPS | 661 TFLOPS | 661 TFLOPS | 838 TFLOPS | 549 TFLOPS | 1000 TFLOPS | 17500 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, gb300=16.89×, h100_sxm=6.68×, h800_sxm=6.69×, ascend_950pr=2.70×, h200_sxm=6.68×, l20=1.61×, mi308x=1.37×, mi355x=17.00×, rtx4090=2.23×, rtx4090_48gb=2.23×, rtx5090=2.83×, rtx_pro_5000=1.85×, rtx_pro_6000=3.38×, vera_rubin=59.12× |
| FP4 TFLOPS | — | — | 9000 TFLOPS | 13125 TFLOPS | 10000 TFLOPS | 15000 TFLOPS | — | — | 1600 TFLOPS | — | — | — | 10066 TFLOPS | — | — | 1678 TFLOPS | 1098 TFLOPS | 2000 TFLOPS | 50000 TFLOPS | h20_96gb=—, b200_sxm=—, b300_sxm=—, gb200=—, gb300=—, h100_sxm=—, h800_sxm=—, ascend_950pr=—, h200_sxm=—, l20=—, mi308x=—, mi355x=—, rtx4090=—, rtx4090_48gb=—, rtx5090=—, rtx_pro_5000=—, rtx_pro_6000=—, vera_rubin=— |
| TDP | 400 W | 500 W | 1000 W | 1400 W | 1200 W | 1400 W | 700 W | 700 W | 600 W | 700 W | 275 W | 650 W | 750 W | 450 W | 450 W | 575 W | 250 W | 600 W | 1600 W | h20_96gb=1.25×, b200_sxm=2.50×, b300_sxm=3.50×, gb200=3.00×, gb300=3.50×, h100_sxm=1.75×, h800_sxm=1.75×, ascend_950pr=1.50×, h200_sxm=1.75×, l20=0.69×, mi308x=1.62×, mi355x=1.88×, rtx4090=1.12×, rtx4090_48gb=1.12×, rtx5090=1.44×, rtx_pro_5000=0.62×, rtx_pro_6000=1.50×, vera_rubin=4.00× |
| SM 架构版本 | 90 | 90 | 100 | 103 | 100 | 103 | 90 | 90 | 0 | 90 | 89 | 0 | 0 | 89 | 89 | 100 | 100 | 100 | 110 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 200 GB/s | 150 GB/s | 450 GB/s | 25 GB/s | 448 GB/s | 538 GB/s | 28 GB/s | 28 GB/s | 48 GB/s | 48 GB/s | 48 GB/s | 1800 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=2.00×, gb300=2.00×, h100_sxm=1.00×, h800_sxm=0.44×, ascend_950pr=0.33×, h200_sxm=1.00×, l20=0.06×, mi308x=1.00×, mi355x=1.19×, rtx4090=0.06×, rtx4090_48gb=0.06×, rtx5090=0.11×, rtx_pro_5000=0.11×, rtx_pro_6000=0.11×, vera_rubin=4.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 100 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=18.00×, gb300=18.00×, h100_sxm=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, l20=1.00×, mi308x=1.00×, mi355x=1.00×, rtx4090=1.00×, rtx4090_48gb=1.00×, rtx5090=1.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, vera_rubin=36.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | fullmesh | fullmesh | pcie | pcie | pcie | pcie | pcie | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=1.00×, gb300=1.00×, h100_sxm=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, l20=0.50×, mi308x=1.00×, mi355x=1.00×, rtx4090=0.50×, rtx4090_48gb=0.50×, rtx5090=1.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, vera_rubin=2.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **28** | **16** | **41** | **69** | **46** | **70** | **12** | **12** | **10** | **28** | **3** | **41** | **69** | **1** | **3** | **2** | **10** | **13** | **73** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 224 | 128 | 328 | 552 | 2944 | 4480 | 96 | 96 | 40 | 224 | 24 | 328 | 552 | 8 | 24 | 16 | 80 | 104 | 4672 | — |
| 单 decode step 延时(= TPOT) | 38.561 ms | 26.457 ms | 25.985 ms | 40.444 ms | 26.839 ms | 39.233 ms | 26.856 ms | 27.035 ms | 49.973 ms | 33.348 ms | 46.389 ms | 40.793 ms | 40.870 ms | 17.716 ms | 40.139 ms | 13.220 ms | 47.867 ms | 48.861 ms | 16.467 ms | h20_96gb=0.69×, b200_sxm=0.67×, b300_sxm=1.05×, gb200=0.70×, gb300=1.02×, h100_sxm=0.70×, h800_sxm=0.70×, ascend_950pr=1.30×, h200_sxm=0.86×, l20=1.20×, mi308x=1.06×, mi355x=1.06×, rtx4090=0.46×, rtx4090_48gb=1.04×, rtx5090=0.34×, rtx_pro_5000=1.24×, rtx_pro_6000=1.27×, vera_rubin=0.43×  (越低越好) |
| tokens/s/gpu | 726.131 | 604.749 | 1577.836 | 1706.056 | 1713.920 | 1784.228 | 446.835 | 443.872 | 200.108 | 839.641 | 64.670 | 1005.080 | 1688.274 | 56.446 | 74.740 | 151.288 | 208.912 | 266.060 | 4432.992 | h20_96gb=0.83×, b200_sxm=2.17×, b300_sxm=2.35×, gb200=2.36×, gb300=2.46×, h100_sxm=0.62×, h800_sxm=0.61×, ascend_950pr=0.28×, h200_sxm=1.16×, l20=0.09×, mi308x=1.38×, mi355x=2.33×, rtx4090=0.08×, rtx4090_48gb=0.10×, rtx5090=0.21×, rtx_pro_5000=0.29×, rtx_pro_6000=0.37×, vera_rubin=6.10×  (越高越好) |
| Σ sol_math(SDK 口径) | 9.535 ms | 6.512 ms | 3.283 ms | 3.785 ms | 3.319 ms | 3.711 ms | 3.054 ms | 3.233 ms | 3.680 ms | 3.820 ms | 3.571 ms | 10.253 ms | 4.159 ms | 2.780 ms | 3.379 ms | 2.850 ms | 4.717 ms | 4.736 ms | 2.942 ms | h20_96gb=0.68×, b200_sxm=0.34×, b300_sxm=0.40×, gb200=0.35×, gb300=0.39×, h100_sxm=0.32×, h800_sxm=0.34×, ascend_950pr=0.39×, h200_sxm=0.40×, l20=0.37×, mi308x=1.08×, mi355x=0.44×, rtx4090=0.29×, rtx4090_48gb=0.35×, rtx5090=0.30×, rtx_pro_5000=0.49×, rtx_pro_6000=0.50×, vera_rubin=0.31×  (越低越好) |
| Σ sol_mem(SDK 口径) | 35.746 ms | 23.786 ms | 23.260 ms | 37.552 ms | 24.085 ms | 36.335 ms | 24.232 ms | 24.232 ms | 47.058 ms | 30.533 ms | 43.264 ms | 37.676 ms | 37.552 ms | 15.046 ms | 37.083 ms | 10.516 ms | 44.267 ms | 44.925 ms | 13.770 ms | h20_96gb=0.67×, b200_sxm=0.65×, b300_sxm=1.05×, gb200=0.67×, gb300=1.02×, h100_sxm=0.68×, h800_sxm=0.68×, ascend_950pr=1.32×, h200_sxm=0.85×, l20=1.21×, mi308x=1.05×, mi355x=1.05×, rtx4090=0.42×, rtx4090_48gb=1.04×, rtx5090=0.29×, rtx_pro_5000=1.24×, rtx_pro_6000=1.26×, vera_rubin=0.39×  (越低越好) |
| MFU | 24.73 % | 24.61 % | 12.64 % | 9.36 % | 12.37 % | 9.46 % | 11.37 % | 11.96 % | 7.36 % | 11.46 % | 7.70 % | 25.13 % | 10.18 % | 15.69 % | 8.42 % | 21.56 % | 9.85 % | 9.69 % | 17.86 % | h20_96gb=1.00×, b200_sxm=0.51×, b300_sxm=0.38×, gb200=0.50×, gb300=0.38×, h100_sxm=0.46×, h800_sxm=0.48×, ascend_950pr=0.30×, h200_sxm=0.46×, l20=0.31×, mi308x=1.02×, mi355x=0.41×, rtx4090=0.63×, rtx4090_48gb=0.34×, rtx5090=0.87×, rtx_pro_5000=0.40×, rtx_pro_6000=0.39×, vera_rubin=0.72×  (越高越好) |
| MBU | 92.70 % | 89.90 % | 89.51 % | 92.85 % | 89.74 % | 92.61 % | 90.23 % | 89.63 % | 94.17 % | 91.56 % | 93.26 % | 92.36 % | 91.88 % | 84.92 % | 92.39 % | 79.55 % | 92.48 % | 91.94 % | 83.62 % | h20_96gb=0.97×, b200_sxm=0.97×, b300_sxm=1.00×, gb200=0.97×, gb300=1.00×, h100_sxm=0.97×, h800_sxm=0.97×, ascend_950pr=1.02×, h200_sxm=0.99×, l20=1.01×, mi308x=1.00×, mi355x=0.99×, rtx4090=0.92×, rtx4090_48gb=1.00×, rtx5090=0.86×, rtx_pro_5000=1.00×, rtx_pro_6000=0.99×, vera_rubin=0.90×  (越高越好) |
| 显存合计 / 容量 | 140.9 / 141 GiB (✅) | 95.2 / 96 GiB (✅) | 177.8 / 180 GiB (✅) | 284.4 / 288 GiB (✅) | 184.0 / 185 GiB (✅) | 275.4 / 278 GiB (✅) | 79.9 / 80 GiB (✅) | 79.9 / 80 GiB (✅) | 74.5 / 128 GiB (✅) | 140.9 / 141 GiB (✅) | 45.7 / 48 GiB (✅) | 190.4 / 192 GiB (✅) | 284.4 / 288 GiB (✅) | 38.0 / 24 GiB (❌ OOM) | 45.7 / 48 GiB (✅) | 29.3 / 32 GiB (✅) | 59.8 / 72 GiB (✅) | 71.2 / 96 GiB (✅) | 286.8 / 288 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=28  TPOT=38.56ms  tok/s/gpu=726.1 | max_bs=16  TPOT=26.46ms  tok/s/gpu=604.7 | max_bs=41  TPOT=25.98ms  tok/s/gpu=1577.8 | max_bs=69  TPOT=40.44ms  tok/s/gpu=1706.1 | max_bs=46  TPOT=26.84ms  tok/s/gpu=1713.9 | max_bs=70  TPOT=39.23ms  tok/s/gpu=1784.2 | max_bs=12  TPOT=26.86ms  tok/s/gpu=446.8 | max_bs=12  TPOT=27.04ms  tok/s/gpu=443.9 | max_bs=10  TPOT=49.97ms  tok/s/gpu=200.1 | — | max_bs=28  TPOT=33.35ms  tok/s/gpu=839.6 | max_bs=3  TPOT=46.39ms  tok/s/gpu=64.7 | max_bs=41  TPOT=40.79ms  tok/s/gpu=1005.1 | max_bs=69  TPOT=40.87ms  tok/s/gpu=1688.3 | — | max_bs=3  TPOT=40.14ms  tok/s/gpu=74.7 | max_bs=2  TPOT=13.22ms  tok/s/gpu=151.3 | max_bs=10  TPOT=47.87ms  tok/s/gpu=208.9 | max_bs=13  TPOT=48.86ms  tok/s/gpu=266.1 | — | — | — | — | — | — | max_bs=73  TPOT=16.47ms  tok/s/gpu=4433.0 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 27.835 ms | 15.906 ms | 20.889 ms | 35.154 ms | 23.436 ms | 35.664 ms | 14.600 ms | 14.600 ms | 25.474 ms | 23.776 ms | 14.152 ms | 31.530 ms | 35.154 ms | 4.045 ms | 12.131 ms | 4.529 ms | 30.326 ms | 33.179 ms | 13.524 ms | -11.929 ms | 0.57× |
| MoE 计算 | 6.886 ms | 6.871 ms | 1.990 ms | 2.001 ms | 0.264 ms | 0.273 ms | 8.403 ms | 8.403 ms | 19.766 ms | 5.882 ms | 24.398 ms | 5.340 ms | 2.001 ms | 6.971 ms | 20.912 ms | 4.392 ms | 11.777 ms | 9.917 ms | 0.100 ms | -0.016 ms | 1.00× |
| GEMM | 1.004 ms | 0.998 ms | 0.366 ms | 0.371 ms | 0.367 ms | 0.371 ms | 1.219 ms | 1.219 ms | 1.799 ms | 0.857 ms | 4.703 ms | 0.821 ms | 0.371 ms | 4.027 ms | 4.031 ms | 1.592 ms | 2.141 ms | 1.805 ms | 0.135 ms | -0.006 ms | 0.99× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.815 ms | 2.671 ms | 2.725 ms | 2.892 ms | 2.755 ms | 2.898 ms | 2.623 ms | 2.803 ms | 2.915 ms | 2.815 ms | 3.125 ms | 3.078 ms | 3.318 ms | 2.672 ms | 3.056 ms | 2.704 ms | 3.600 ms | 3.936 ms | 2.698 ms | -0.143 ms | 0.95× |
| Elementwise / Norm | 0.021 ms | 0.012 ms | 0.016 ms | 0.026 ms | 0.018 ms | 0.027 ms | 0.011 ms | 0.011 ms | 0.019 ms | 0.018 ms | 0.011 ms | 0.024 ms | 0.026 ms | 0.003 ms | 0.009 ms | 0.003 ms | 0.023 ms | 0.025 ms | 0.010 ms | -0.009 ms | 0.57× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **604.7**,`h20` = **726.1**,后者高 **1.20×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- **显存限制**:`h20_96gb` 在 bs=16 时已经占用 **95.2 / 96 GiB**,再加 batch 会 OOM。
  - weights = 29.93 GiB,KV cache = 60.93 GiB,占合计 95%
  - HBM 容量差异:`h20_96gb` = 96 GiB,`h20` = 141 GiB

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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=28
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=16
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=41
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=69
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=46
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=70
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=12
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=12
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=32000, OSL=200, BS=10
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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=28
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=3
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=41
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=69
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


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=3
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=2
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=10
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=13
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


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**73**
- **全局 batch**(DP=1 × per-DP):**73**

### 在 max_bs=73 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 16.467 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 60.73 |
| **tokens/s/gpu(单卡吞吐)** | **4433.0** |
| tokens/s(整集群 / 单 decode worker) | 283711.5 |
| seq/s(请求速率) | 1425.686 |
| seq/s/gpu | 22.2760 |

### 在 max_bs=73 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 277.97 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **286.78** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=73 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=73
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **16.467 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.468 ms |
| TPOT(decode 平均每 token) | 16.467 ms |
| tokens/s/gpu | 4433.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.942 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.770 ms |
| MFU(Σ sol_math / 每步实测) | 17.86% |
| MBU(Σ sol_mem / 每步实测)  | 83.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 277.97 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **286.78** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13.524 | 82.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.698 | 16.4% | 8 |
| GEMM | 0.135 | 0.8% | 32 |
| MoE 计算 | 0.100 | 0.6% | 8 |
| Elementwise / Norm | 0.010 | 0.1% | 24 |
| **合计** | **16.468** | 100.0% | 80 |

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
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `1,800,000,000,000` |
| `inter_bw_Bps` | `1.800e+12` |
| `inter_rack_bw_Bps` | `200000.00M` |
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

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 180 GiB | 288 GiB | 185 GiB | 278 GiB | 80 GiB | 80 GiB | 128 GiB | 141 GiB | 48 GiB | 192 GiB | 288 GiB | 24 GiB | 48 GiB | 32 GiB | 72 GiB | 96 GiB | 288 GiB | h20_96gb=0.68×, b200_sxm=1.28×, b300_sxm=2.04×, gb200=1.31×, gb300=1.97×, h100_sxm=0.57×, h800_sxm=0.57×, ascend_950pr=0.91×, h200_sxm=1.00×, l20=0.34×, mi308x=1.36×, mi355x=2.04×, rtx4090=0.17×, rtx4090_48gb=0.34×, rtx5090=0.23×, rtx_pro_5000=0.51×, rtx_pro_6000=0.68×, vera_rubin=2.04× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 3.4 TB/s | 1.6 TB/s | 4.8 TB/s | 0.9 TB/s | 5.3 TB/s | 8.0 TB/s | 1.0 TB/s | 1.0 TB/s | 1.8 TB/s | 1.3 TB/s | 1.6 TB/s | 22.0 TB/s | h20_96gb=1.00×, b200_sxm=1.95×, b300_sxm=1.95×, gb200=1.95×, gb300=1.95×, h100_sxm=0.82×, h800_sxm=0.82×, ascend_950pr=0.39×, h200_sxm=1.17×, l20=0.21×, mi308x=1.29×, mi355x=1.95×, rtx4090=0.25×, rtx4090_48gb=0.25×, rtx5090=0.44×, rtx_pro_5000=0.33×, rtx_pro_6000=0.39×, vera_rubin=5.37× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 989 TFLOPS | 425 TFLOPS | 989 TFLOPS | 239 TFLOPS | 203 TFLOPS | 2517 TFLOPS | 330 TFLOPS | 330 TFLOPS | 419 TFLOPS | 274 TFLOPS | 468 TFLOPS | 8750 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, gb300=16.89×, h100_sxm=6.68×, h800_sxm=6.68×, ascend_950pr=2.87×, h200_sxm=6.68×, l20=1.61×, mi308x=1.37×, mi355x=17.00×, rtx4090=2.23×, rtx4090_48gb=2.23×, rtx5090=2.83×, rtx_pro_5000=1.85×, rtx_pro_6000=3.16×, vera_rubin=59.12× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 1979 TFLOPS | 800 TFLOPS | 1978 TFLOPS | 478 TFLOPS | 406 TFLOPS | 5033 TFLOPS | 661 TFLOPS | 661 TFLOPS | 838 TFLOPS | 549 TFLOPS | 1000 TFLOPS | 17500 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, gb300=16.89×, h100_sxm=6.68×, h800_sxm=6.69×, ascend_950pr=2.70×, h200_sxm=6.68×, l20=1.61×, mi308x=1.37×, mi355x=17.00×, rtx4090=2.23×, rtx4090_48gb=2.23×, rtx5090=2.83×, rtx_pro_5000=1.85×, rtx_pro_6000=3.38×, vera_rubin=59.12× |
| FP4 TFLOPS | — | — | 9000 TFLOPS | 13125 TFLOPS | 10000 TFLOPS | 15000 TFLOPS | — | — | 1600 TFLOPS | — | — | — | 10066 TFLOPS | — | — | 1678 TFLOPS | 1098 TFLOPS | 2000 TFLOPS | 50000 TFLOPS | h20_96gb=—, b200_sxm=—, b300_sxm=—, gb200=—, gb300=—, h100_sxm=—, h800_sxm=—, ascend_950pr=—, h200_sxm=—, l20=—, mi308x=—, mi355x=—, rtx4090=—, rtx4090_48gb=—, rtx5090=—, rtx_pro_5000=—, rtx_pro_6000=—, vera_rubin=— |
| TDP | 400 W | 500 W | 1000 W | 1400 W | 1200 W | 1400 W | 700 W | 700 W | 600 W | 700 W | 275 W | 650 W | 750 W | 450 W | 450 W | 575 W | 250 W | 600 W | 1600 W | h20_96gb=1.25×, b200_sxm=2.50×, b300_sxm=3.50×, gb200=3.00×, gb300=3.50×, h100_sxm=1.75×, h800_sxm=1.75×, ascend_950pr=1.50×, h200_sxm=1.75×, l20=0.69×, mi308x=1.62×, mi355x=1.88×, rtx4090=1.12×, rtx4090_48gb=1.12×, rtx5090=1.44×, rtx_pro_5000=0.62×, rtx_pro_6000=1.50×, vera_rubin=4.00× |
| SM 架构版本 | 90 | 90 | 100 | 103 | 100 | 103 | 90 | 90 | 0 | 90 | 89 | 0 | 0 | 89 | 89 | 100 | 100 | 100 | 110 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 200 GB/s | 150 GB/s | 450 GB/s | 25 GB/s | 448 GB/s | 538 GB/s | 28 GB/s | 28 GB/s | 48 GB/s | 48 GB/s | 48 GB/s | 1800 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=2.00×, gb300=2.00×, h100_sxm=1.00×, h800_sxm=0.44×, ascend_950pr=0.33×, h200_sxm=1.00×, l20=0.06×, mi308x=1.00×, mi355x=1.19×, rtx4090=0.06×, rtx4090_48gb=0.06×, rtx5090=0.11×, rtx_pro_5000=0.11×, rtx_pro_6000=0.11×, vera_rubin=4.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 100 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=18.00×, gb300=18.00×, h100_sxm=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, l20=1.00×, mi308x=1.00×, mi355x=1.00×, rtx4090=1.00×, rtx4090_48gb=1.00×, rtx5090=1.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, vera_rubin=36.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | fullmesh | fullmesh | pcie | pcie | pcie | pcie | pcie | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=1.00×, gb300=1.00×, h100_sxm=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, l20=0.50×, mi308x=1.00×, mi355x=1.00×, rtx4090=0.50×, rtx4090_48gb=0.50×, rtx5090=1.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, vera_rubin=2.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **14** | **8** | **20** | **35** | **23** | **35** | **6** | **6** | **6** | **14** | **1** | **20** | **35** | **1** | **1** | **1** | **5** | **6** | **36** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 112 | 64 | 160 | 280 | 1472 | 2240 | 48 | 48 | 24 | 112 | 8 | 160 | 280 | 8 | 8 | 8 | 40 | 48 | 2304 | — |
| 单 decode step 延时(= TPOT) | 38.315 ms | 26.317 ms | 25.299 ms | 40.663 ms | 26.644 ms | 38.935 ms | 26.743 ms | 26.832 ms | 49.891 ms | 33.113 ms | 24.950 ms | 39.589 ms | 40.879 ms | 21.747 ms | 21.747 ms | 10.902 ms | 47.232 ms | 45.444 ms | 16.138 ms | h20_96gb=0.69×, b200_sxm=0.66×, b300_sxm=1.06×, gb200=0.70×, gb300=1.02×, h100_sxm=0.70×, h800_sxm=0.70×, ascend_950pr=1.30×, h200_sxm=0.86×, l20=0.65×, mi308x=1.03×, mi355x=1.07×, rtx4090=0.57×, rtx4090_48gb=0.57×, rtx5090=0.28×, rtx_pro_5000=1.23×, rtx_pro_6000=1.19×, vera_rubin=0.42×  (越低越好) |
| tokens/s/gpu | 365.397 | 303.990 | 790.556 | 860.729 | 863.245 | 898.927 | 224.361 | 223.612 | 120.263 | 422.794 | 40.081 | 505.191 | 856.179 | 45.983 | 45.982 | 91.723 | 105.861 | 132.030 | 2230.721 | h20_96gb=0.83×, b200_sxm=2.16×, b300_sxm=2.36×, gb200=2.36×, gb300=2.46×, h100_sxm=0.61×, h800_sxm=0.61×, ascend_950pr=0.33×, h200_sxm=1.16×, l20=0.11×, mi308x=1.38×, mi355x=2.34×, rtx4090=0.13×, rtx4090_48gb=0.13×, rtx5090=0.25×, rtx_pro_5000=0.29×, rtx_pro_6000=0.36×, vera_rubin=6.10×  (越高越好) |
| Σ sol_math(SDK 口径) | 8.314 ms | 5.814 ms | 3.089 ms | 3.521 ms | 3.124 ms | 3.437 ms | 2.915 ms | 3.005 ms | 3.565 ms | 3.495 ms | 2.946 ms | 8.673 ms | 3.671 ms | 2.853 ms | 2.853 ms | 2.723 ms | 4.043 ms | 3.814 ms | 2.808 ms | h20_96gb=0.70×, b200_sxm=0.37×, b300_sxm=0.42×, gb200=0.38×, gb300=0.41×, h100_sxm=0.35×, h800_sxm=0.36×, ascend_950pr=0.43×, h200_sxm=0.42×, l20=0.35×, mi308x=1.04×, mi355x=0.44×, rtx4090=0.34×, rtx4090_48gb=0.34×, rtx5090=0.33×, rtx_pro_5000=0.49×, rtx_pro_6000=0.46×, vera_rubin=0.34×  (越低越好) |
| Σ sol_mem(SDK 口径) | 35.667 ms | 23.741 ms | 22.699 ms | 37.974 ms | 24.026 ms | 36.246 ms | 24.191 ms | 24.191 ms | 47.150 ms | 30.466 ms | 22.255 ms | 36.818 ms | 37.974 ms | 19.077 ms | 19.075 ms | 8.310 ms | 44.192 ms | 42.292 ms | 13.551 ms | h20_96gb=0.67×, b200_sxm=0.64×, b300_sxm=1.06×, gb200=0.67×, gb300=1.02×, h100_sxm=0.68×, h800_sxm=0.68×, ascend_950pr=1.32×, h200_sxm=0.85×, l20=0.62×, mi308x=1.03×, mi355x=1.06×, rtx4090=0.53×, rtx4090_48gb=0.53×, rtx5090=0.23×, rtx_pro_5000=1.24×, rtx_pro_6000=1.19×, vera_rubin=0.38×  (越低越好) |
| MFU | 21.70 % | 22.09 % | 12.21 % | 8.66 % | 11.72 % | 8.83 % | 10.90 % | 11.20 % | 7.15 % | 10.56 % | 11.81 % | 21.91 % | 8.98 % | 13.12 % | 13.12 % | 24.98 % | 8.56 % | 8.39 % | 17.40 % | h20_96gb=1.02×, b200_sxm=0.56×, b300_sxm=0.40×, gb200=0.54×, gb300=0.41×, h100_sxm=0.50×, h800_sxm=0.52×, ascend_950pr=0.33×, h200_sxm=0.49×, l20=0.54×, mi308x=1.01×, mi355x=0.41×, rtx4090=0.60×, rtx4090_48gb=0.60×, rtx5090=1.15×, rtx_pro_5000=0.39×, rtx_pro_6000=0.39×, vera_rubin=0.80×  (越高越好) |
| MBU | 93.09 % | 90.21 % | 89.72 % | 93.39 % | 90.18 % | 93.09 % | 90.46 % | 90.16 % | 94.51 % | 92.01 % | 89.20 % | 93.00 % | 92.89 % | 87.71 % | 87.71 % | 76.23 % | 93.56 % | 93.06 % | 83.97 % | h20_96gb=0.97×, b200_sxm=0.96×, b300_sxm=1.00×, gb200=0.97×, gb300=1.00×, h100_sxm=0.97×, h800_sxm=0.97×, ascend_950pr=1.02×, h200_sxm=0.99×, l20=0.96×, mi308x=1.00×, mi355x=1.00×, rtx4090=0.94×, rtx4090_48gb=0.94×, rtx5090=0.82×, rtx_pro_5000=1.01×, rtx_pro_6000=1.00×, vera_rubin=0.90×  (越高越好) |
| 显存合计 / 容量 | 140.5 / 141 GiB (✅) | 95.0 / 96 GiB (✅) | 173.5 / 180 GiB (✅) | 287.4 / 288 GiB (✅) | 183.4 / 185 GiB (✅) | 274.5 / 278 GiB (✅) | 79.8 / 80 GiB (✅) | 79.8 / 80 GiB (✅) | 81.9 / 128 GiB (✅) | 140.5 / 141 GiB (✅) | 41.8 / 48 GiB (✅) | 186.1 / 192 GiB (✅) | 287.4 / 288 GiB (✅) | 41.8 / 24 GiB (❌ OOM) | 41.8 / 48 GiB (✅) | 29.3 / 32 GiB (✅) | 59.6 / 72 GiB (✅) | 67.2 / 96 GiB (✅) | 282.1 / 288 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=14  TPOT=38.31ms  tok/s/gpu=365.4 | max_bs=8  TPOT=26.32ms  tok/s/gpu=304.0 | max_bs=20  TPOT=25.30ms  tok/s/gpu=790.6 | max_bs=35  TPOT=40.66ms  tok/s/gpu=860.7 | max_bs=23  TPOT=26.64ms  tok/s/gpu=863.2 | max_bs=35  TPOT=38.94ms  tok/s/gpu=898.9 | max_bs=6  TPOT=26.74ms  tok/s/gpu=224.4 | max_bs=6  TPOT=26.83ms  tok/s/gpu=223.6 | max_bs=6  TPOT=49.89ms  tok/s/gpu=120.3 | — | max_bs=14  TPOT=33.11ms  tok/s/gpu=422.8 | max_bs=1  TPOT=24.95ms  tok/s/gpu=40.1 | max_bs=20  TPOT=39.59ms  tok/s/gpu=505.2 | max_bs=35  TPOT=40.88ms  tok/s/gpu=856.2 | — | max_bs=1  TPOT=21.75ms  tok/s/gpu=46.0 | max_bs=1  TPOT=10.90ms  tok/s/gpu=91.7 | max_bs=5  TPOT=47.23ms  tok/s/gpu=105.9 | max_bs=6  TPOT=45.44ms  tok/s/gpu=132.0 | — | — | — | — | — | — | max_bs=36  TPOT=16.14ms  tok/s/gpu=2230.7 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 27.792 ms | 15.881 ms | 20.348 ms | 35.609 ms | 23.400 ms | 35.609 ms | 14.577 ms | 14.577 ms | 30.522 ms | 23.739 ms | 9.420 ms | 30.714 ms | 35.609 ms | 8.076 ms | 8.075 ms | 4.522 ms | 30.279 ms | 30.579 ms | 13.319 ms | -11.911 ms | 0.57× |
| MoE 计算 | 6.868 ms | 6.860 ms | 1.982 ms | 1.988 ms | 0.255 ms | 0.260 ms | 8.393 ms | 8.393 ms | 14.822 ms | 5.867 ms | 8.133 ms | 5.319 ms | 1.988 ms | 6.971 ms | 6.971 ms | 2.196 ms | 11.766 ms | 9.903 ms | 0.095 ms | -0.008 ms | 1.00× |
| GEMM | 0.997 ms | 0.994 ms | 0.362 ms | 0.365 ms | 0.362 ms | 0.365 ms | 1.215 ms | 1.215 ms | 1.795 ms | 0.851 ms | 4.698 ms | 0.773 ms | 0.365 ms | 4.027 ms | 4.027 ms | 1.591 ms | 2.136 ms | 1.798 ms | 0.133 ms | -0.003 ms | 1.00× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.647 ms | 2.576 ms | 2.600 ms | 2.689 ms | 2.617 ms | 2.689 ms | 2.552 ms | 2.641 ms | 2.741 ms | 2.647 ms | 2.695 ms | 2.772 ms | 2.905 ms | 2.672 ms | 2.672 ms | 2.592 ms | 3.040 ms | 3.152 ms | 2.588 ms | -0.072 ms | 0.97× |
| Elementwise / Norm | 0.010 ms | 0.006 ms | 0.008 ms | 0.013 ms | 0.009 ms | 0.013 ms | 0.005 ms | 0.005 ms | 0.011 ms | 0.009 ms | 0.004 ms | 0.012 ms | 0.013 ms | 0.003 ms | 0.003 ms | 0.002 ms | 0.011 ms | 0.011 ms | 0.005 ms | -0.004 ms | 0.57× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **304.0**,`h20` = **365.4**,后者高 **1.20×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- **显存限制**:`h20_96gb` 在 bs=8 时已经占用 **95.0 / 96 GiB**,再加 batch 会 OOM。
  - weights = 29.93 GiB,KV cache = 60.74 GiB,占合计 95%
  - HBM 容量差异:`h20_96gb` = 96 GiB,`h20` = 141 GiB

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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=14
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=8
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=20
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=35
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=23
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=35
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=6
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=6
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=64000, OSL=200, BS=6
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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=14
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=20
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=35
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


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=5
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=6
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


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**36**
- **全局 batch**(DP=1 × per-DP):**36**

### 在 max_bs=36 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 16.138 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 61.96 |
| **tokens/s/gpu(单卡吞吐)** | **2230.7** |
| tokens/s(整集群 / 单 decode worker) | 142766.1 |
| seq/s(请求速率) | 717.418 |
| seq/s/gpu | 11.2100 |

### 在 max_bs=36 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 273.31 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **282.12** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=36 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=36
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **16.138 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.138 ms |
| TPOT(decode 平均每 token) | 16.138 ms |
| tokens/s/gpu | 2230.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.808 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.551 ms |
| MFU(Σ sol_math / 每步实测) | 17.40% |
| MBU(Σ sol_mem / 每步实测)  | 83.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 273.31 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **282.12** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13.319 | 82.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.588 | 16.0% | 8 |
| GEMM | 0.133 | 0.8% | 32 |
| MoE 计算 | 0.095 | 0.6% | 8 |
| Elementwise / Norm | 0.005 | 0.0% | 24 |
| **合计** | **16.138** | 100.0% | 80 |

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
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `1,800,000,000,000` |
| `inter_bw_Bps` | `1.800e+12` |
| `inter_rack_bw_Bps` | `200000.00M` |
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

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 180 GiB | 288 GiB | 185 GiB | 278 GiB | 80 GiB | 80 GiB | 128 GiB | 141 GiB | 48 GiB | 192 GiB | 288 GiB | 24 GiB | 48 GiB | 32 GiB | 72 GiB | 96 GiB | 288 GiB | h20_96gb=0.68×, b200_sxm=1.28×, b300_sxm=2.04×, gb200=1.31×, gb300=1.97×, h100_sxm=0.57×, h800_sxm=0.57×, ascend_950pr=0.91×, h200_sxm=1.00×, l20=0.34×, mi308x=1.36×, mi355x=2.04×, rtx4090=0.17×, rtx4090_48gb=0.34×, rtx5090=0.23×, rtx_pro_5000=0.51×, rtx_pro_6000=0.68×, vera_rubin=2.04× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 3.4 TB/s | 1.6 TB/s | 4.8 TB/s | 0.9 TB/s | 5.3 TB/s | 8.0 TB/s | 1.0 TB/s | 1.0 TB/s | 1.8 TB/s | 1.3 TB/s | 1.6 TB/s | 22.0 TB/s | h20_96gb=1.00×, b200_sxm=1.95×, b300_sxm=1.95×, gb200=1.95×, gb300=1.95×, h100_sxm=0.82×, h800_sxm=0.82×, ascend_950pr=0.39×, h200_sxm=1.17×, l20=0.21×, mi308x=1.29×, mi355x=1.95×, rtx4090=0.25×, rtx4090_48gb=0.25×, rtx5090=0.44×, rtx_pro_5000=0.33×, rtx_pro_6000=0.39×, vera_rubin=5.37× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 989 TFLOPS | 425 TFLOPS | 989 TFLOPS | 239 TFLOPS | 203 TFLOPS | 2517 TFLOPS | 330 TFLOPS | 330 TFLOPS | 419 TFLOPS | 274 TFLOPS | 468 TFLOPS | 8750 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, gb300=16.89×, h100_sxm=6.68×, h800_sxm=6.68×, ascend_950pr=2.87×, h200_sxm=6.68×, l20=1.61×, mi308x=1.37×, mi355x=17.00×, rtx4090=2.23×, rtx4090_48gb=2.23×, rtx5090=2.83×, rtx_pro_5000=1.85×, rtx_pro_6000=3.16×, vera_rubin=59.12× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 1979 TFLOPS | 800 TFLOPS | 1978 TFLOPS | 478 TFLOPS | 406 TFLOPS | 5033 TFLOPS | 661 TFLOPS | 661 TFLOPS | 838 TFLOPS | 549 TFLOPS | 1000 TFLOPS | 17500 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, gb300=16.89×, h100_sxm=6.68×, h800_sxm=6.69×, ascend_950pr=2.70×, h200_sxm=6.68×, l20=1.61×, mi308x=1.37×, mi355x=17.00×, rtx4090=2.23×, rtx4090_48gb=2.23×, rtx5090=2.83×, rtx_pro_5000=1.85×, rtx_pro_6000=3.38×, vera_rubin=59.12× |
| FP4 TFLOPS | — | — | 9000 TFLOPS | 13125 TFLOPS | 10000 TFLOPS | 15000 TFLOPS | — | — | 1600 TFLOPS | — | — | — | 10066 TFLOPS | — | — | 1678 TFLOPS | 1098 TFLOPS | 2000 TFLOPS | 50000 TFLOPS | h20_96gb=—, b200_sxm=—, b300_sxm=—, gb200=—, gb300=—, h100_sxm=—, h800_sxm=—, ascend_950pr=—, h200_sxm=—, l20=—, mi308x=—, mi355x=—, rtx4090=—, rtx4090_48gb=—, rtx5090=—, rtx_pro_5000=—, rtx_pro_6000=—, vera_rubin=— |
| TDP | 400 W | 500 W | 1000 W | 1400 W | 1200 W | 1400 W | 700 W | 700 W | 600 W | 700 W | 275 W | 650 W | 750 W | 450 W | 450 W | 575 W | 250 W | 600 W | 1600 W | h20_96gb=1.25×, b200_sxm=2.50×, b300_sxm=3.50×, gb200=3.00×, gb300=3.50×, h100_sxm=1.75×, h800_sxm=1.75×, ascend_950pr=1.50×, h200_sxm=1.75×, l20=0.69×, mi308x=1.62×, mi355x=1.88×, rtx4090=1.12×, rtx4090_48gb=1.12×, rtx5090=1.44×, rtx_pro_5000=0.62×, rtx_pro_6000=1.50×, vera_rubin=4.00× |
| SM 架构版本 | 90 | 90 | 100 | 103 | 100 | 103 | 90 | 90 | 0 | 90 | 89 | 0 | 0 | 89 | 89 | 100 | 100 | 100 | 110 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 200 GB/s | 150 GB/s | 450 GB/s | 25 GB/s | 448 GB/s | 538 GB/s | 28 GB/s | 28 GB/s | 48 GB/s | 48 GB/s | 48 GB/s | 1800 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=2.00×, gb300=2.00×, h100_sxm=1.00×, h800_sxm=0.44×, ascend_950pr=0.33×, h200_sxm=1.00×, l20=0.06×, mi308x=1.00×, mi355x=1.19×, rtx4090=0.06×, rtx4090_48gb=0.06×, rtx5090=0.11×, rtx_pro_5000=0.11×, rtx_pro_6000=0.11×, vera_rubin=4.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 100 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=18.00×, gb300=18.00×, h100_sxm=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, l20=1.00×, mi308x=1.00×, mi355x=1.00×, rtx4090=1.00×, rtx4090_48gb=1.00×, rtx5090=1.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, vera_rubin=36.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | fullmesh | fullmesh | pcie | pcie | pcie | pcie | pcie | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=1.00×, gb300=1.00×, h100_sxm=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, l20=0.50×, mi308x=1.00×, mi355x=1.00×, rtx4090=0.50×, rtx4090_48gb=0.50×, rtx5090=1.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, vera_rubin=2.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **157** | **124** | **318** | **428** | **354** | **451** | **92** | **92** | **33** | **214** | **3** | **198** | **379** | **1** | **3** | **20** | **36** | **45** | **561** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 1256 | 992 | 2544 | 3424 | 22656 | 28864 | 736 | 736 | 132 | 1712 | 24 | 1584 | 3032 | 8 | 24 | 160 | 288 | 360 | 35904 | — |
| 单 decode step 延时(= TPOT) | 49.767 ms | 42.034 ms | 39.534 ms | 49.993 ms | 40.920 ms | 49.997 ms | 38.684 ms | 41.433 ms | 49.673 ms | 49.340 ms | 46.514 ms | 49.992 ms | 49.987 ms | 21.355 ms | 40.855 ms | 31.039 ms | 49.368 ms | 49.554 ms | 27.050 ms | h20_96gb=0.84×, b200_sxm=0.79×, b300_sxm=1.00×, gb200=0.82×, gb300=1.00×, h100_sxm=0.78×, h800_sxm=0.83×, ascend_950pr=1.00×, h200_sxm=0.99×, l20=0.93×, mi308x=1.00×, mi355x=1.00×, rtx4090=0.43×, rtx4090_48gb=0.82×, rtx5090=0.62×, rtx_pro_5000=0.99×, rtx_pro_6000=1.00×, vera_rubin=0.54×  (越低越好) |
| tokens/s/gpu | 3154.688 | 2949.978 | 8043.639 | 8561.158 | 8651.001 | 9020.495 | 2378.231 | 2220.460 | 664.343 | 4337.243 | 64.496 | 3960.605 | 7582.026 | 46.827 | 73.431 | 644.341 | 729.218 | 908.099 | 20739.425 | h20_96gb=0.94×, b200_sxm=2.55×, b300_sxm=2.71×, gb200=2.74×, gb300=2.86×, h100_sxm=0.75×, h800_sxm=0.70×, ascend_950pr=0.21×, h200_sxm=1.37×, l20=0.02×, mi308x=1.26×, mi355x=2.40×, rtx4090=0.01×, rtx4090_48gb=0.02×, rtx5090=0.20×, rtx_pro_5000=0.23×, rtx_pro_6000=0.29×, vera_rubin=6.57×  (越高越好) |
| Σ sol_math(SDK 口径) | 19.412 ms | 15.853 ms | 5.697 ms | 6.518 ms | 5.915 ms | 6.562 ms | 4.900 ms | 6.273 ms | 4.679 ms | 8.108 ms | 3.303 ms | 19.209 ms | 8.488 ms | 2.715 ms | 3.185 ms | 5.165 ms | 7.736 ms | 8.368 ms | 4.660 ms | h20_96gb=0.82×, b200_sxm=0.29×, b300_sxm=0.34×, gb200=0.30×, gb300=0.34×, h100_sxm=0.25×, h800_sxm=0.32×, ascend_950pr=0.24×, h200_sxm=0.42×, l20=0.17×, mi308x=0.99×, mi355x=0.44×, rtx4090=0.14×, rtx4090_48gb=0.16×, rtx5090=0.27×, rtx_pro_5000=0.40×, rtx_pro_6000=0.43×, vera_rubin=0.24×  (越低越好) |
| Σ sol_mem(SDK 口径) | 28.174 ms | 23.899 ms | 23.326 ms | 30.587 ms | 23.974 ms | 30.378 ms | 24.178 ms | 24.178 ms | 32.429 ms | 30.371 ms | 30.919 ms | 25.902 ms | 27.352 ms | 11.518 ms | 26.502 ms | 16.235 ms | 28.030 ms | 26.566 ms | 13.687 ms | h20_96gb=0.85×, b200_sxm=0.83×, b300_sxm=1.09×, gb200=0.85×, gb300=1.08×, h100_sxm=0.86×, h800_sxm=0.86×, ascend_950pr=1.15×, h200_sxm=1.08×, l20=1.10×, mi308x=0.92×, mi355x=0.97×, rtx4090=0.41×, rtx4090_48gb=0.94×, rtx5090=0.58×, rtx_pro_5000=0.99×, rtx_pro_6000=0.94×, vera_rubin=0.49×  (越低越好) |
| MFU | 39.00 % | 37.71 % | 14.41 % | 13.04 % | 14.45 % | 13.12 % | 12.67 % | 15.14 % | 9.42 % | 16.43 % | 7.10 % | 38.42 % | 16.98 % | 12.71 % | 7.80 % | 16.64 % | 15.67 % | 16.89 % | 17.22 % | h20_96gb=0.97×, b200_sxm=0.37×, b300_sxm=0.33×, gb200=0.37×, gb300=0.34×, h100_sxm=0.32×, h800_sxm=0.39×, ascend_950pr=0.24×, h200_sxm=0.42×, l20=0.18×, mi308x=0.99×, mi355x=0.44×, rtx4090=0.33×, rtx4090_48gb=0.20×, rtx5090=0.43×, rtx_pro_5000=0.40×, rtx_pro_6000=0.43×, vera_rubin=0.44×  (越高越好) |
| MBU | 56.61 % | 56.85 % | 59.00 % | 61.18 % | 58.58 % | 60.75 % | 62.50 % | 58.35 % | 65.28 % | 61.55 % | 66.47 % | 51.81 % | 54.72 % | 53.93 % | 64.87 % | 52.30 % | 56.78 % | 53.61 % | 50.60 % | h20_96gb=1.00×, b200_sxm=1.04×, b300_sxm=1.08×, gb200=1.03×, gb300=1.07×, h100_sxm=1.10×, h800_sxm=1.03×, ascend_950pr=1.15×, h200_sxm=1.09×, l20=1.17×, mi308x=0.92×, mi355x=0.97×, rtx4090=0.95×, rtx4090_48gb=1.15×, rtx5090=0.92×, rtx_pro_5000=1.00×, rtx_pro_6000=0.95×, vera_rubin=0.89×  (越高越好) |
| 显存合计 / 容量 | 112.2 / 141 GiB (✅) | 95.8 / 96 GiB (✅) | 179.6 / 180 GiB (✅) | 234.3 / 288 GiB (✅) | 184.7 / 185 GiB (✅) | 232.9 / 278 GiB (✅) | 79.9 / 80 GiB (✅) | 79.9 / 80 GiB (✅) | 52.8 / 128 GiB (✅) | 140.5 / 141 GiB (✅) | 35.7 / 48 GiB (✅) | 132.6 / 192 GiB (✅) | 210.0 / 288 GiB (✅) | 34.7 / 24 GiB (❌ OOM) | 35.7 / 48 GiB (✅) | 31.6 / 32 GiB (✅) | 39.6 / 72 GiB (✅) | 44.0 / 96 GiB (✅) | 287.5 / 288 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=157  TPOT=49.77ms  tok/s/gpu=3154.7 | max_bs=124  TPOT=42.03ms  tok/s/gpu=2950.0 | max_bs=318  TPOT=39.53ms  tok/s/gpu=8043.6 | max_bs=428  TPOT=49.99ms  tok/s/gpu=8561.2 | max_bs=354  TPOT=40.92ms  tok/s/gpu=8651.0 | max_bs=451  TPOT=50.00ms  tok/s/gpu=9020.5 | max_bs=92  TPOT=38.68ms  tok/s/gpu=2378.2 | max_bs=92  TPOT=41.43ms  tok/s/gpu=2220.5 | max_bs=33  TPOT=49.67ms  tok/s/gpu=664.3 | — | max_bs=214  TPOT=49.34ms  tok/s/gpu=4337.2 | max_bs=3  TPOT=46.51ms  tok/s/gpu=64.5 | max_bs=198  TPOT=49.99ms  tok/s/gpu=3960.6 | max_bs=379  TPOT=49.99ms  tok/s/gpu=7582.0 | — | max_bs=3  TPOT=40.85ms  tok/s/gpu=73.4 | max_bs=20  TPOT=31.04ms  tok/s/gpu=644.3 | max_bs=36  TPOT=49.37ms  tok/s/gpu=729.2 | max_bs=45  TPOT=49.55ms  tok/s/gpu=908.1 | — | — | — | — | — | — | max_bs=561  TPOT=27.05ms  tok/s/gpu=20739.4 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 24.916 ms | 19.679 ms | 25.864 ms | 34.811 ms | 28.792 ms | 36.682 ms | 17.869 ms | 17.869 ms | 13.420 ms | 29.009 ms | 2.569 ms | 24.308 ms | 30.826 ms | 0.957 ms | 2.247 ms | 7.230 ms | 17.429 ms | 18.335 ms | 16.592 ms | -5.237 ms | 0.79× |
| MoE 计算 | 9.310 ms | 8.764 ms | 2.927 ms | 2.979 ms | 0.931 ms | 0.838 ms | 10.663 ms | 10.663 ms | 24.761 ms | 7.611 ms | 30.497 ms | 8.560 ms | 2.956 ms | 8.714 ms | 26.141 ms | 11.012 ms | 14.793 ms | 12.471 ms | 0.518 ms | -0.546 ms | 0.94× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.713 ms | 7.924 ms | 8.760 ms | 10.075 ms | 9.191 ms | 10.350 ms | 7.159 ms | 9.908 ms | 7.833 ms | 10.075 ms | 6.251 ms | 10.732 ms | 14.169 ms | 5.344 ms | 6.112 ms | 9.442 ms | 13.027 ms | 15.043 ms | 8.312 ms | -0.789 ms | 0.91× |
| GEMM | 6.310 ms | 5.179 ms | 1.458 ms | 1.553 ms | 1.465 ms | 1.542 ms | 2.516 ms | 2.516 ms | 3.206 ms | 2.103 ms | 6.809 ms | 5.877 ms | 1.483 ms | 5.964 ms | 5.969 ms | 2.939 ms | 3.644 ms | 3.225 ms | 1.157 ms | -1.131 ms | 0.82× |
| Elementwise / Norm | 0.521 ms | 0.490 ms | 0.527 ms | 0.579 ms | 0.544 ms | 0.590 ms | 0.480 ms | 0.480 ms | 0.454 ms | 0.545 ms | 0.388 ms | 0.518 ms | 0.556 ms | 0.379 ms | 0.386 ms | 0.417 ms | 0.477 ms | 0.483 ms | 0.472 ms | -0.031 ms | 0.94× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **2950.0**,`h20` = **3154.7**,后者高 **1.07×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- **显存限制**:`h20_96gb` 在 bs=124 时已经占用 **95.8 / 96 GiB**,再加 batch 会 OOM。
  - weights = 29.93 GiB,KV cache = 61.59 GiB,占合计 96%
  - HBM 容量差异:`h20_96gb` = 96 GiB,`h20` = 141 GiB

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TPOT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 19.679  (46.8%) | 24.916  (50.1%) |
| MoE 计算 | 8.764  (20.8%) | 9.310  (18.7%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.924  (18.8%) | 8.713  (17.5%) |
| GEMM | 5.179  (12.3%) | 6.310  (12.7%) |
| Elementwise / Norm | 0.490  (1.2%) | 0.521  (1.0%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **19.68 ms**,占 47%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 19.68 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **8.76 ms**,占 21%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 8.76 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20_96gb` 耗 **7.92 ms**,占 19%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 7.92 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=157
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=124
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=318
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=428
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=354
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=451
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=92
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=92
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=200, BS=33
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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=214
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=3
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=198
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=379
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


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=3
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=20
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=36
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=45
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


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**561**
- **全局 batch**(DP=1 × per-DP):**561**

### 在 max_bs=561 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 27.050 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 36.97 |
| **tokens/s/gpu(单卡吞吐)** | **20739.4** |
| tokens/s(整集群 / 单 decode worker) | 1327323.2 |
| seq/s(请求速率) | 6669.966 |
| seq/s/gpu | 104.2180 |

### 在 max_bs=561 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 278.63 |
| 激活 activations | 0.21 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.55** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=561 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=561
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **27.050 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 27.052 ms |
| TPOT(decode 平均每 token) | 27.050 ms |
| tokens/s/gpu | 20739.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.660 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.687 ms |
| MFU(Σ sol_math / 每步实测) | 17.22% |
| MBU(Σ sol_mem / 每步实测)  | 50.60% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 278.63 |
| 激活 activations  | 0.21 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.55** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 16.592 | 61.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.312 | 30.7% | 8 |
| GEMM | 1.157 | 4.3% | 32 |
| MoE 计算 | 0.518 | 1.9% | 8 |
| Elementwise / Norm | 0.472 | 1.7% | 24 |
| **合计** | **27.052** | 100.0% | 80 |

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
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `1,800,000,000,000` |
| `inter_bw_Bps` | `1.800e+12` |
| `inter_rack_bw_Bps` | `200000.00M` |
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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0490237` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.165643` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.165643` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 180 GiB | 288 GiB | 185 GiB | 278 GiB | 80 GiB | 80 GiB | 128 GiB | 141 GiB | 48 GiB | 192 GiB | 288 GiB | 24 GiB | 48 GiB | 32 GiB | 72 GiB | 96 GiB | 288 GiB | h20_96gb=0.68×, b200_sxm=1.28×, b300_sxm=2.04×, gb200=1.31×, gb300=1.97×, h100_sxm=0.57×, h800_sxm=0.57×, ascend_950pr=0.91×, h200_sxm=1.00×, l20=0.34×, mi308x=1.36×, mi355x=2.04×, rtx4090=0.17×, rtx4090_48gb=0.34×, rtx5090=0.23×, rtx_pro_5000=0.51×, rtx_pro_6000=0.68×, vera_rubin=2.04× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 3.4 TB/s | 1.6 TB/s | 4.8 TB/s | 0.9 TB/s | 5.3 TB/s | 8.0 TB/s | 1.0 TB/s | 1.0 TB/s | 1.8 TB/s | 1.3 TB/s | 1.6 TB/s | 22.0 TB/s | h20_96gb=1.00×, b200_sxm=1.95×, b300_sxm=1.95×, gb200=1.95×, gb300=1.95×, h100_sxm=0.82×, h800_sxm=0.82×, ascend_950pr=0.39×, h200_sxm=1.17×, l20=0.21×, mi308x=1.29×, mi355x=1.95×, rtx4090=0.25×, rtx4090_48gb=0.25×, rtx5090=0.44×, rtx_pro_5000=0.33×, rtx_pro_6000=0.39×, vera_rubin=5.37× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 989 TFLOPS | 425 TFLOPS | 989 TFLOPS | 239 TFLOPS | 203 TFLOPS | 2517 TFLOPS | 330 TFLOPS | 330 TFLOPS | 419 TFLOPS | 274 TFLOPS | 468 TFLOPS | 8750 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, gb300=16.89×, h100_sxm=6.68×, h800_sxm=6.68×, ascend_950pr=2.87×, h200_sxm=6.68×, l20=1.61×, mi308x=1.37×, mi355x=17.00×, rtx4090=2.23×, rtx4090_48gb=2.23×, rtx5090=2.83×, rtx_pro_5000=1.85×, rtx_pro_6000=3.16×, vera_rubin=59.12× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 1979 TFLOPS | 800 TFLOPS | 1978 TFLOPS | 478 TFLOPS | 406 TFLOPS | 5033 TFLOPS | 661 TFLOPS | 661 TFLOPS | 838 TFLOPS | 549 TFLOPS | 1000 TFLOPS | 17500 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, gb300=16.89×, h100_sxm=6.68×, h800_sxm=6.69×, ascend_950pr=2.70×, h200_sxm=6.68×, l20=1.61×, mi308x=1.37×, mi355x=17.00×, rtx4090=2.23×, rtx4090_48gb=2.23×, rtx5090=2.83×, rtx_pro_5000=1.85×, rtx_pro_6000=3.38×, vera_rubin=59.12× |
| FP4 TFLOPS | — | — | 9000 TFLOPS | 13125 TFLOPS | 10000 TFLOPS | 15000 TFLOPS | — | — | 1600 TFLOPS | — | — | — | 10066 TFLOPS | — | — | 1678 TFLOPS | 1098 TFLOPS | 2000 TFLOPS | 50000 TFLOPS | h20_96gb=—, b200_sxm=—, b300_sxm=—, gb200=—, gb300=—, h100_sxm=—, h800_sxm=—, ascend_950pr=—, h200_sxm=—, l20=—, mi308x=—, mi355x=—, rtx4090=—, rtx4090_48gb=—, rtx5090=—, rtx_pro_5000=—, rtx_pro_6000=—, vera_rubin=— |
| TDP | 400 W | 500 W | 1000 W | 1400 W | 1200 W | 1400 W | 700 W | 700 W | 600 W | 700 W | 275 W | 650 W | 750 W | 450 W | 450 W | 575 W | 250 W | 600 W | 1600 W | h20_96gb=1.25×, b200_sxm=2.50×, b300_sxm=3.50×, gb200=3.00×, gb300=3.50×, h100_sxm=1.75×, h800_sxm=1.75×, ascend_950pr=1.50×, h200_sxm=1.75×, l20=0.69×, mi308x=1.62×, mi355x=1.88×, rtx4090=1.12×, rtx4090_48gb=1.12×, rtx5090=1.44×, rtx_pro_5000=0.62×, rtx_pro_6000=1.50×, vera_rubin=4.00× |
| SM 架构版本 | 90 | 90 | 100 | 103 | 100 | 103 | 90 | 90 | 0 | 90 | 89 | 0 | 0 | 89 | 89 | 100 | 100 | 100 | 110 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 200 GB/s | 150 GB/s | 450 GB/s | 25 GB/s | 448 GB/s | 538 GB/s | 28 GB/s | 28 GB/s | 48 GB/s | 48 GB/s | 48 GB/s | 1800 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=2.00×, gb300=2.00×, h100_sxm=1.00×, h800_sxm=0.44×, ascend_950pr=0.33×, h200_sxm=1.00×, l20=0.06×, mi308x=1.00×, mi355x=1.19×, rtx4090=0.06×, rtx4090_48gb=0.06×, rtx5090=0.11×, rtx_pro_5000=0.11×, rtx_pro_6000=0.11×, vera_rubin=4.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 100 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=18.00×, gb300=18.00×, h100_sxm=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, l20=1.00×, mi308x=1.00×, mi355x=1.00×, rtx4090=1.00×, rtx4090_48gb=1.00×, rtx5090=1.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, vera_rubin=36.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | fullmesh | fullmesh | pcie | pcie | pcie | pcie | pcie | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=1.00×, gb300=1.00×, h100_sxm=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, l20=0.50×, mi308x=1.00×, mi355x=1.00×, rtx4090=0.50×, rtx4090_48gb=0.50×, rtx5090=1.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, vera_rubin=2.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **26** | **16** | **41** | **62** | **46** | **65** | **12** | **12** | **6** | **28** | **2** | **36** | **61** | **1** | **2** | **2** | **6** | **8** | **73** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 208 | 128 | 328 | 496 | 2944 | 4160 | 96 | 96 | 24 | 224 | 16 | 288 | 488 | 8 | 16 | 16 | 48 | 64 | 4672 | — |
| 单 decode step 延时(= TPOT) | 49.077 ms | 36.380 ms | 36.140 ms | 49.790 ms | 37.230 ms | 49.580 ms | 36.842 ms | 37.201 ms | 46.678 ms | 45.100 ms | 45.135 ms | 49.590 ms | 49.893 ms | 25.454 ms | 39.613 ms | 19.858 ms | 47.752 ms | 48.233 ms | 24.223 ms | h20_96gb=0.74×, b200_sxm=0.74×, b300_sxm=1.01×, gb200=0.76×, gb300=1.01×, h100_sxm=0.75×, h800_sxm=0.76×, ascend_950pr=0.95×, h200_sxm=0.92×, l20=0.92×, mi308x=1.01×, mi355x=1.02×, rtx4090=0.52×, rtx4090_48gb=0.81×, rtx5090=0.40×, rtx_pro_5000=0.97×, rtx_pro_6000=0.98×, vera_rubin=0.49×  (越低越好) |
| tokens/s/gpu | 529.778 | 439.802 | 1134.479 | 1245.241 | 1235.563 | 1311.022 | 325.715 | 322.576 | 128.541 | 620.836 | 44.311 | 725.951 | 1222.622 | 39.286 | 50.488 | 100.716 | 125.650 | 165.863 | 3013.681 | h20_96gb=0.83×, b200_sxm=2.14×, b300_sxm=2.35×, gb200=2.33×, gb300=2.47×, h100_sxm=0.61×, h800_sxm=0.61×, ascend_950pr=0.24×, h200_sxm=1.17×, l20=0.08×, mi308x=1.37×, mi355x=2.31×, rtx4090=0.07×, rtx4090_48gb=0.10×, rtx5090=0.19×, rtx_pro_5000=0.24×, rtx_pro_6000=0.31×, vera_rubin=5.69×  (越高越好) |
| Σ sol_math(SDK 口径) | 9.032 ms | 6.512 ms | 3.283 ms | 3.653 ms | 3.319 ms | 3.623 ms | 3.054 ms | 3.233 ms | 3.200 ms | 3.820 ms | 3.208 ms | 9.305 ms | 3.964 ms | 2.780 ms | 3.079 ms | 2.850 ms | 3.822 ms | 3.868 ms | 2.942 ms | h20_96gb=0.72×, b200_sxm=0.36×, b300_sxm=0.40×, gb200=0.37×, gb300=0.40×, h100_sxm=0.34×, h800_sxm=0.36×, ascend_950pr=0.35×, h200_sxm=0.42×, l20=0.36×, mi308x=1.03×, mi355x=0.44×, rtx4090=0.31×, rtx4090_48gb=0.34×, rtx5090=0.32×, rtx_pro_5000=0.42×, rtx_pro_6000=0.43×, vera_rubin=0.33×  (越低越好) |
| Σ sol_mem(SDK 口径) | 33.753 ms | 23.786 ms | 23.260 ms | 33.979 ms | 24.085 ms | 33.783 ms | 24.232 ms | 24.232 ms | 31.913 ms | 30.533 ms | 30.408 ms | 33.821 ms | 33.469 ms | 15.046 ms | 26.064 ms | 10.516 ms | 32.114 ms | 32.140 ms | 13.770 ms | h20_96gb=0.70×, b200_sxm=0.69×, b300_sxm=1.01×, gb200=0.71×, gb300=1.00×, h100_sxm=0.72×, h800_sxm=0.72×, ascend_950pr=0.95×, h200_sxm=0.90×, l20=0.90×, mi308x=1.00×, mi355x=0.99×, rtx4090=0.45×, rtx4090_48gb=0.77×, rtx5090=0.31×, rtx_pro_5000=0.95×, rtx_pro_6000=0.95×, vera_rubin=0.41×  (越低越好) |
| MFU | 18.40 % | 17.90 % | 9.09 % | 7.34 % | 8.91 % | 7.31 % | 8.29 % | 8.69 % | 6.85 % | 8.47 % | 7.11 % | 18.76 % | 7.95 % | 10.92 % | 7.77 % | 14.35 % | 8.00 % | 8.02 % | 12.14 % | h20_96gb=0.97×, b200_sxm=0.49×, b300_sxm=0.40×, gb200=0.48×, gb300=0.40×, h100_sxm=0.45×, h800_sxm=0.47×, ascend_950pr=0.37×, h200_sxm=0.46×, l20=0.39×, mi308x=1.02×, mi355x=0.43×, rtx4090=0.59×, rtx4090_48gb=0.42×, rtx5090=0.78×, rtx_pro_5000=0.43×, rtx_pro_6000=0.44×, vera_rubin=0.66×  (越高越好) |
| MBU | 68.77 % | 65.38 % | 64.36 % | 68.25 % | 64.69 % | 68.14 % | 65.77 % | 65.14 % | 68.37 % | 67.70 % | 67.37 % | 68.20 % | 67.08 % | 59.10 % | 65.80 % | 52.96 % | 67.25 % | 66.64 % | 56.84 % | h20_96gb=0.95×, b200_sxm=0.94×, b300_sxm=0.99×, gb200=0.94×, gb300=0.99×, h100_sxm=0.96×, h800_sxm=0.95×, ascend_950pr=0.99×, h200_sxm=0.98×, l20=0.98×, mi308x=0.99×, mi355x=0.98×, rtx4090=0.86×, rtx4090_48gb=0.96×, rtx5090=0.77×, rtx_pro_5000=0.98×, rtx_pro_6000=0.97×, vera_rubin=0.83×  (越高越好) |
| 显存合计 / 容量 | 133.2 / 141 GiB (✅) | 95.2 / 96 GiB (✅) | 177.8 / 180 GiB (✅) | 257.8 / 288 GiB (✅) | 184.0 / 185 GiB (✅) | 256.3 / 278 GiB (✅) | 79.9 / 80 GiB (✅) | 79.9 / 80 GiB (✅) | 59.2 / 128 GiB (✅) | 140.9 / 141 GiB (✅) | 41.9 / 48 GiB (✅) | 171.3 / 192 GiB (✅) | 254.0 / 288 GiB (✅) | 38.0 / 24 GiB (❌ OOM) | 41.9 / 48 GiB (✅) | 29.3 / 32 GiB (✅) | 44.5 / 72 GiB (✅) | 52.1 / 96 GiB (✅) | 286.8 / 288 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=26  TPOT=49.08ms  tok/s/gpu=529.8 | max_bs=16  TPOT=36.38ms  tok/s/gpu=439.8 | max_bs=41  TPOT=36.14ms  tok/s/gpu=1134.5 | max_bs=62  TPOT=49.79ms  tok/s/gpu=1245.2 | max_bs=46  TPOT=37.23ms  tok/s/gpu=1235.6 | max_bs=65  TPOT=49.58ms  tok/s/gpu=1311.0 | max_bs=12  TPOT=36.84ms  tok/s/gpu=325.7 | max_bs=12  TPOT=37.20ms  tok/s/gpu=322.6 | max_bs=6  TPOT=46.68ms  tok/s/gpu=128.5 | — | max_bs=28  TPOT=45.10ms  tok/s/gpu=620.8 | max_bs=2  TPOT=45.13ms  tok/s/gpu=44.3 | max_bs=36  TPOT=49.59ms  tok/s/gpu=726.0 | max_bs=61  TPOT=49.89ms  tok/s/gpu=1222.6 | — | max_bs=2  TPOT=39.61ms  tok/s/gpu=50.5 | max_bs=2  TPOT=19.86ms  tok/s/gpu=100.7 | max_bs=6  TPOT=47.75ms  tok/s/gpu=125.7 | max_bs=8  TPOT=48.23ms  tok/s/gpu=165.9 | — | — | — | — | — | — | max_bs=73  TPOT=24.22ms  tok/s/gpu=3013.7 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 32.309 ms | 19.882 ms | 26.111 ms | 39.485 ms | 29.295 ms | 41.396 ms | 18.250 ms | 18.250 ms | 19.106 ms | 29.720 ms | 11.794 ms | 34.606 ms | 38.848 ms | 5.056 ms | 10.109 ms | 5.661 ms | 22.745 ms | 25.522 ms | 16.906 ms | -12.426 ms | 0.62× |
| MoE 计算 | 8.605 ms | 8.589 ms | 2.798 ms | 2.807 ms | 0.640 ms | 0.649 ms | 10.503 ms | 10.503 ms | 18.527 ms | 7.353 ms | 20.332 ms | 6.669 ms | 2.807 ms | 8.714 ms | 17.427 ms | 5.490 ms | 14.710 ms | 12.384 ms | 0.435 ms | -0.016 ms | 1.00× |
| GEMM | 2.184 ms | 2.177 ms | 1.387 ms | 1.392 ms | 1.388 ms | 1.393 ms | 2.453 ms | 2.453 ms | 3.174 ms | 2.002 ms | 6.806 ms | 1.905 ms | 1.392 ms | 5.964 ms | 5.966 ms | 2.920 ms | 3.601 ms | 3.180 ms | 1.099 ms | -0.006 ms | 1.00× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.581 ms | 5.342 ms | 5.450 ms | 5.701 ms | 5.510 ms | 5.737 ms | 5.247 ms | 5.605 ms | 5.482 ms | 5.629 ms | 5.820 ms | 6.009 ms | 6.442 ms | 5.344 ms | 5.728 ms | 5.408 ms | 6.304 ms | 6.753 ms | 5.396 ms | -0.239 ms | 0.96× |
| Elementwise / Norm | 0.399 ms | 0.390 ms | 0.395 ms | 0.405 ms | 0.397 ms | 0.406 ms | 0.389 ms | 0.389 ms | 0.389 ms | 0.397 ms | 0.384 ms | 0.401 ms | 0.404 ms | 0.379 ms | 0.383 ms | 0.379 ms | 0.392 ms | 0.394 ms | 0.388 ms | -0.009 ms | 0.98× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **439.8**,`h20` = **529.8**,后者高 **1.20×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- **显存限制**:`h20_96gb` 在 bs=16 时已经占用 **95.2 / 96 GiB**,再加 batch 会 OOM。
  - weights = 29.93 GiB,KV cache = 60.93 GiB,占合计 95%
  - HBM 容量差异:`h20_96gb` = 96 GiB,`h20` = 141 GiB

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TPOT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 19.882  (54.7%) | 32.309  (65.8%) |
| MoE 计算 | 8.589  (23.6%) | 8.605  (17.5%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.342  (14.7%) | 5.581  (11.4%) |
| GEMM | 2.177  (6.0%) | 2.184  (4.4%) |
| Elementwise / Norm | 0.390  (1.1%) | 0.399  (0.8%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **19.88 ms**,占 55%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 19.88 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **8.59 ms**,占 24%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 8.59 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20_96gb` 耗 **5.34 ms**,占 15%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 5.34 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=26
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=16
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=41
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=62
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=46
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=65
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=12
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=12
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=32000, OSL=200, BS=6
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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=28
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=2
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=36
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=61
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


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=2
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=2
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=6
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=8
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


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**73**
- **全局 batch**(DP=1 × per-DP):**73**

### 在 max_bs=73 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 24.223 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 41.28 |
| **tokens/s/gpu(单卡吞吐)** | **3013.7** |
| tokens/s(整集群 / 单 decode worker) | 192875.6 |
| seq/s(请求速率) | 969.224 |
| seq/s/gpu | 15.1440 |

### 在 max_bs=73 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 277.97 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **286.78** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=73 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=73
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **24.223 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 24.223 ms |
| TPOT(decode 平均每 token) | 24.223 ms |
| tokens/s/gpu | 3013.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.942 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.770 ms |
| MFU(Σ sol_math / 每步实测) | 12.14% |
| MBU(Σ sol_mem / 每步实测)  | 56.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 277.97 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **286.78** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 16.906 | 69.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.396 | 22.3% | 8 |
| GEMM | 1.099 | 4.5% | 32 |
| MoE 计算 | 0.435 | 1.8% | 8 |
| Elementwise / Norm | 0.388 | 1.6% | 24 |
| **合计** | **24.223** | 100.0% | 80 |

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
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `1,800,000,000,000` |
| `inter_bw_Bps` | `1.800e+12` |
| `inter_rack_bw_Bps` | `200000.00M` |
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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0067384` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0262893` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0262893` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 180 GiB | 288 GiB | 185 GiB | 278 GiB | 80 GiB | 80 GiB | 128 GiB | 141 GiB | 48 GiB | 192 GiB | 288 GiB | 24 GiB | 48 GiB | 32 GiB | 72 GiB | 96 GiB | 288 GiB | h20_96gb=0.68×, b200_sxm=1.28×, b300_sxm=2.04×, gb200=1.31×, gb300=1.97×, h100_sxm=0.57×, h800_sxm=0.57×, ascend_950pr=0.91×, h200_sxm=1.00×, l20=0.34×, mi308x=1.36×, mi355x=2.04×, rtx4090=0.17×, rtx4090_48gb=0.34×, rtx5090=0.23×, rtx_pro_5000=0.51×, rtx_pro_6000=0.68×, vera_rubin=2.04× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 3.4 TB/s | 1.6 TB/s | 4.8 TB/s | 0.9 TB/s | 5.3 TB/s | 8.0 TB/s | 1.0 TB/s | 1.0 TB/s | 1.8 TB/s | 1.3 TB/s | 1.6 TB/s | 22.0 TB/s | h20_96gb=1.00×, b200_sxm=1.95×, b300_sxm=1.95×, gb200=1.95×, gb300=1.95×, h100_sxm=0.82×, h800_sxm=0.82×, ascend_950pr=0.39×, h200_sxm=1.17×, l20=0.21×, mi308x=1.29×, mi355x=1.95×, rtx4090=0.25×, rtx4090_48gb=0.25×, rtx5090=0.44×, rtx_pro_5000=0.33×, rtx_pro_6000=0.39×, vera_rubin=5.37× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 989 TFLOPS | 425 TFLOPS | 989 TFLOPS | 239 TFLOPS | 203 TFLOPS | 2517 TFLOPS | 330 TFLOPS | 330 TFLOPS | 419 TFLOPS | 274 TFLOPS | 468 TFLOPS | 8750 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, gb300=16.89×, h100_sxm=6.68×, h800_sxm=6.68×, ascend_950pr=2.87×, h200_sxm=6.68×, l20=1.61×, mi308x=1.37×, mi355x=17.00×, rtx4090=2.23×, rtx4090_48gb=2.23×, rtx5090=2.83×, rtx_pro_5000=1.85×, rtx_pro_6000=3.16×, vera_rubin=59.12× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 1979 TFLOPS | 800 TFLOPS | 1978 TFLOPS | 478 TFLOPS | 406 TFLOPS | 5033 TFLOPS | 661 TFLOPS | 661 TFLOPS | 838 TFLOPS | 549 TFLOPS | 1000 TFLOPS | 17500 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, gb300=16.89×, h100_sxm=6.68×, h800_sxm=6.69×, ascend_950pr=2.70×, h200_sxm=6.68×, l20=1.61×, mi308x=1.37×, mi355x=17.00×, rtx4090=2.23×, rtx4090_48gb=2.23×, rtx5090=2.83×, rtx_pro_5000=1.85×, rtx_pro_6000=3.38×, vera_rubin=59.12× |
| FP4 TFLOPS | — | — | 9000 TFLOPS | 13125 TFLOPS | 10000 TFLOPS | 15000 TFLOPS | — | — | 1600 TFLOPS | — | — | — | 10066 TFLOPS | — | — | 1678 TFLOPS | 1098 TFLOPS | 2000 TFLOPS | 50000 TFLOPS | h20_96gb=—, b200_sxm=—, b300_sxm=—, gb200=—, gb300=—, h100_sxm=—, h800_sxm=—, ascend_950pr=—, h200_sxm=—, l20=—, mi308x=—, mi355x=—, rtx4090=—, rtx4090_48gb=—, rtx5090=—, rtx_pro_5000=—, rtx_pro_6000=—, vera_rubin=— |
| TDP | 400 W | 500 W | 1000 W | 1400 W | 1200 W | 1400 W | 700 W | 700 W | 600 W | 700 W | 275 W | 650 W | 750 W | 450 W | 450 W | 575 W | 250 W | 600 W | 1600 W | h20_96gb=1.25×, b200_sxm=2.50×, b300_sxm=3.50×, gb200=3.00×, gb300=3.50×, h100_sxm=1.75×, h800_sxm=1.75×, ascend_950pr=1.50×, h200_sxm=1.75×, l20=0.69×, mi308x=1.62×, mi355x=1.88×, rtx4090=1.12×, rtx4090_48gb=1.12×, rtx5090=1.44×, rtx_pro_5000=0.62×, rtx_pro_6000=1.50×, vera_rubin=4.00× |
| SM 架构版本 | 90 | 90 | 100 | 103 | 100 | 103 | 90 | 90 | 0 | 90 | 89 | 0 | 0 | 89 | 89 | 100 | 100 | 100 | 110 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 200 GB/s | 150 GB/s | 450 GB/s | 25 GB/s | 448 GB/s | 538 GB/s | 28 GB/s | 28 GB/s | 48 GB/s | 48 GB/s | 48 GB/s | 1800 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=2.00×, gb300=2.00×, h100_sxm=1.00×, h800_sxm=0.44×, ascend_950pr=0.33×, h200_sxm=1.00×, l20=0.06×, mi308x=1.00×, mi355x=1.19×, rtx4090=0.06×, rtx4090_48gb=0.06×, rtx5090=0.11×, rtx_pro_5000=0.11×, rtx_pro_6000=0.11×, vera_rubin=4.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 100 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=18.00×, gb300=18.00×, h100_sxm=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, l20=1.00×, mi308x=1.00×, mi355x=1.00×, rtx4090=1.00×, rtx4090_48gb=1.00×, rtx5090=1.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, vera_rubin=36.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | fullmesh | fullmesh | pcie | pcie | pcie | pcie | pcie | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, gb200=1.00×, gb300=1.00×, h100_sxm=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, l20=0.50×, mi308x=1.00×, mi355x=1.00×, rtx4090=0.50×, rtx4090_48gb=0.50×, rtx5090=1.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, vera_rubin=2.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **13** | **8** | **20** | **31** | **23** | **33** | **6** | **6** | **4** | **14** | **1** | **18** | **31** | **1** | **1** | **1** | **3** | **4** | **36** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 104 | 64 | 160 | 248 | 1472 | 2112 | 48 | 48 | 16 | 112 | 8 | 144 | 248 | 8 | 8 | 8 | 24 | 32 | 2304 | — |
| 单 decode step 延时(= TPOT) | 48.675 ms | 36.133 ms | 35.188 ms | 49.321 ms | 36.883 ms | 49.731 ms | 36.647 ms | 36.826 ms | 46.650 ms | 44.682 ms | 34.513 ms | 48.967 ms | 49.704 ms | 30.493 ms | 30.493 ms | 17.187 ms | 43.350 ms | 47.273 ms | 23.729 ms | h20_96gb=0.74×, b200_sxm=0.72×, b300_sxm=1.01×, gb200=0.76×, gb300=1.02×, h100_sxm=0.75×, h800_sxm=0.76×, ascend_950pr=0.96×, h200_sxm=0.92×, l20=0.71×, mi308x=1.01×, mi355x=1.02×, rtx4090=0.63×, rtx4090_48gb=0.63×, rtx5090=0.35×, rtx_pro_5000=0.89×, rtx_pro_6000=0.97×, vera_rubin=0.49×  (越低越好) |
| tokens/s/gpu | 267.077 | 221.407 | 568.377 | 628.530 | 623.599 | 663.567 | 163.724 | 162.927 | 85.745 | 313.327 | 28.974 | 367.591 | 623.690 | 32.795 | 32.794 | 58.183 | 69.204 | 84.615 | 1517.162 | h20_96gb=0.83×, b200_sxm=2.13×, b300_sxm=2.35×, gb200=2.33×, gb300=2.48×, h100_sxm=0.61×, h800_sxm=0.61×, ascend_950pr=0.32×, h200_sxm=1.17×, l20=0.11×, mi308x=1.38×, mi355x=2.34×, rtx4090=0.12×, rtx4090_48gb=0.12×, rtx5090=0.22×, rtx_pro_5000=0.26×, rtx_pro_6000=0.32×, vera_rubin=5.68×  (越高越好) |
| Σ sol_math(SDK 口径) | 7.897 ms | 5.814 ms | 3.089 ms | 3.402 ms | 3.124 ms | 3.382 ms | 2.915 ms | 3.005 ms | 3.204 ms | 3.495 ms | 2.946 ms | 8.054 ms | 3.534 ms | 2.853 ms | 2.853 ms | 2.723 ms | 3.418 ms | 3.369 ms | 2.808 ms | h20_96gb=0.74×, b200_sxm=0.39×, b300_sxm=0.43×, gb200=0.40×, gb300=0.43×, h100_sxm=0.37×, h800_sxm=0.38×, ascend_950pr=0.41×, h200_sxm=0.44×, l20=0.37×, mi308x=1.02×, mi355x=0.45×, rtx4090=0.36×, rtx4090_48gb=0.36×, rtx5090=0.34×, rtx_pro_5000=0.43×, rtx_pro_6000=0.43×, vera_rubin=0.36×  (越低越好) |
| Σ sol_mem(SDK 口径) | 33.680 ms | 23.741 ms | 22.699 ms | 33.901 ms | 24.026 ms | 34.210 ms | 24.191 ms | 24.191 ms | 32.029 ms | 30.466 ms | 22.255 ms | 33.742 ms | 33.901 ms | 19.077 ms | 19.075 ms | 8.310 ms | 29.130 ms | 32.090 ms | 13.551 ms | h20_96gb=0.70×, b200_sxm=0.67×, b300_sxm=1.01×, gb200=0.71×, gb300=1.02×, h100_sxm=0.72×, h800_sxm=0.72×, ascend_950pr=0.95×, h200_sxm=0.90×, l20=0.66×, mi308x=1.00×, mi355x=1.01×, rtx4090=0.57×, rtx4090_48gb=0.57×, rtx5090=0.25×, rtx_pro_5000=0.86×, rtx_pro_6000=0.95×, vera_rubin=0.40×  (越低越好) |
| MFU | 16.22 % | 16.09 % | 8.78 % | 6.90 % | 8.47 % | 6.80 % | 7.95 % | 8.16 % | 6.87 % | 7.82 % | 8.54 % | 16.45 % | 7.11 % | 9.36 % | 9.36 % | 15.85 % | 7.88 % | 7.13 % | 11.83 % | h20_96gb=0.99×, b200_sxm=0.54×, b300_sxm=0.43×, gb200=0.52×, gb300=0.42×, h100_sxm=0.49×, h800_sxm=0.50×, ascend_950pr=0.42×, h200_sxm=0.48×, l20=0.53×, mi308x=1.01×, mi355x=0.44×, rtx4090=0.58×, rtx4090_48gb=0.58×, rtx5090=0.98×, rtx_pro_5000=0.49×, rtx_pro_6000=0.44×, vera_rubin=0.73×  (越高越好) |
| MBU | 69.19 % | 65.71 % | 64.51 % | 68.73 % | 65.14 % | 68.79 % | 66.01 % | 65.69 % | 68.66 % | 68.18 % | 64.48 % | 68.91 % | 68.21 % | 62.56 % | 62.56 % | 48.35 % | 67.20 % | 67.88 % | 57.11 % | h20_96gb=0.95×, b200_sxm=0.93×, b300_sxm=0.99×, gb200=0.94×, gb300=0.99×, h100_sxm=0.95×, h800_sxm=0.95×, ascend_950pr=0.99×, h200_sxm=0.99×, l20=0.93×, mi308x=1.00×, mi355x=0.99×, rtx4090=0.90×, rtx4090_48gb=0.90×, rtx5090=0.70×, rtx_pro_5000=0.97×, rtx_pro_6000=0.98×, vera_rubin=0.83×  (越高越好) |
| 显存合计 / 容量 | 132.9 / 141 GiB (✅) | 95.0 / 96 GiB (✅) | 173.5 / 180 GiB (✅) | 257.0 / 288 GiB (✅) | 183.4 / 185 GiB (✅) | 259.3 / 278 GiB (✅) | 79.8 / 80 GiB (✅) | 79.8 / 80 GiB (✅) | 66.8 / 128 GiB (✅) | 140.5 / 141 GiB (✅) | 41.8 / 48 GiB (✅) | 170.9 / 192 GiB (✅) | 257.0 / 288 GiB (✅) | 41.8 / 24 GiB (❌ OOM) | 41.8 / 48 GiB (✅) | 29.3 / 32 GiB (✅) | 44.5 / 72 GiB (✅) | 52.0 / 96 GiB (✅) | 282.1 / 288 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=13  TPOT=48.67ms  tok/s/gpu=267.1 | max_bs=8  TPOT=36.13ms  tok/s/gpu=221.4 | max_bs=20  TPOT=35.19ms  tok/s/gpu=568.4 | max_bs=31  TPOT=49.32ms  tok/s/gpu=628.5 | max_bs=23  TPOT=36.88ms  tok/s/gpu=623.6 | max_bs=33  TPOT=49.73ms  tok/s/gpu=663.6 | max_bs=6  TPOT=36.65ms  tok/s/gpu=163.7 | max_bs=6  TPOT=36.83ms  tok/s/gpu=162.9 | max_bs=4  TPOT=46.65ms  tok/s/gpu=85.7 | — | max_bs=14  TPOT=44.68ms  tok/s/gpu=313.3 | max_bs=1  TPOT=34.51ms  tok/s/gpu=29.0 | max_bs=18  TPOT=48.97ms  tok/s/gpu=367.6 | max_bs=31  TPOT=49.70ms  tok/s/gpu=623.7 | — | max_bs=1  TPOT=30.49ms  tok/s/gpu=32.8 | max_bs=1  TPOT=17.19ms  tok/s/gpu=58.2 | max_bs=3  TPOT=43.35ms  tok/s/gpu=69.2 | max_bs=4  TPOT=47.27ms  tok/s/gpu=84.6 | — | — | — | — | — | — | max_bs=36  TPOT=23.73ms  tok/s/gpu=1517.2 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 32.259 ms | 19.851 ms | 25.435 ms | 39.424 ms | 29.250 ms | 41.967 ms | 18.222 ms | 18.222 ms | 25.435 ms | 29.674 ms | 11.775 ms | 34.553 ms | 39.424 ms | 10.094 ms | 10.093 ms | 5.652 ms | 22.710 ms | 25.482 ms | 16.648 ms | -12.407 ms | 0.62× |
| MoE 计算 | 8.584 ms | 8.576 ms | 2.788 ms | 2.793 ms | 0.629 ms | 0.634 ms | 10.491 ms | 10.491 ms | 12.351 ms | 7.333 ms | 10.166 ms | 6.646 ms | 2.793 ms | 8.714 ms | 8.714 ms | 3.055 ms | 11.028 ms | 12.375 ms | 0.428 ms | -0.008 ms | 1.00× |
| GEMM | 2.175 ms | 2.172 ms | 1.382 ms | 1.385 ms | 1.383 ms | 1.385 ms | 2.449 ms | 2.449 ms | 3.171 ms | 1.994 ms | 6.803 ms | 1.896 ms | 1.385 ms | 5.964 ms | 5.964 ms | 2.919 ms | 3.597 ms | 3.175 ms | 1.096 ms | -0.003 ms | 1.00× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.271 ms | 5.151 ms | 5.199 ms | 5.330 ms | 5.235 ms | 5.354 ms | 5.103 ms | 5.283 ms | 5.308 ms | 5.295 ms | 5.390 ms | 5.485 ms | 5.713 ms | 5.344 ms | 5.344 ms | 5.184 ms | 5.632 ms | 5.856 ms | 5.175 ms | -0.120 ms | 0.98× |
| Elementwise / Norm | 0.387 ms | 0.382 ms | 0.385 ms | 0.390 ms | 0.386 ms | 0.391 ms | 0.382 ms | 0.382 ms | 0.385 ms | 0.386 ms | 0.379 ms | 0.388 ms | 0.390 ms | 0.379 ms | 0.379 ms | 0.377 ms | 0.384 ms | 0.385 ms | 0.381 ms | -0.005 ms | 0.99× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **221.4**,`h20` = **267.1**,后者高 **1.21×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- **显存限制**:`h20_96gb` 在 bs=8 时已经占用 **95.0 / 96 GiB**,再加 batch 会 OOM。
  - weights = 29.93 GiB,KV cache = 60.74 GiB,占合计 95%
  - HBM 容量差异:`h20_96gb` = 96 GiB,`h20` = 141 GiB

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TPOT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 19.851  (54.9%) | 32.259  (66.3%) |
| MoE 计算 | 8.576  (23.7%) | 8.584  (17.6%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.151  (14.3%) | 5.271  (10.8%) |
| GEMM | 2.172  (6.0%) | 2.175  (4.5%) |
| Elementwise / Norm | 0.382  (1.1%) | 0.387  (0.8%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **19.85 ms**,占 55%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 19.85 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **8.58 ms**,占 24%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 8.58 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20_96gb` 耗 **5.15 ms**,占 14%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 5.15 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=13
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=8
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=20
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=31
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=23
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=33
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=6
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=6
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=64000, OSL=200, BS=4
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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=14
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=18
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=31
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


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=3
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
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=4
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


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**36**
- **全局 batch**(DP=1 × per-DP):**36**

### 在 max_bs=36 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.729 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 42.14 |
| **tokens/s/gpu(单卡吞吐)** | **1517.2** |
| tokens/s(整集群 / 单 decode worker) | 97098.3 |
| seq/s(请求速率) | 487.931 |
| seq/s/gpu | 7.6240 |

### 在 max_bs=36 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.51 |
| KV cache         | 273.31 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **282.12** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=36 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`MiniMaxAI/MiniMax-M2.5`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=36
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

## 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **23.729 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.729 ms |
| TPOT(decode 平均每 token) | 23.729 ms |
| tokens/s/gpu | 1517.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.808 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.551 ms |
| MFU(Σ sol_math / 每步实测) | 11.83% |
| MBU(Σ sol_mem / 每步实测)  | 57.11% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.51 |
| KV cache          | 273.31 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **282.12** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 16.648 | 70.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.175 | 21.8% | 8 |
| GEMM | 1.096 | 4.6% | 32 |
| MoE 计算 | 0.428 | 1.8% | 8 |
| Elementwise / Norm | 0.381 | 1.6% | 24 |
| **合计** | **23.729** | 100.0% | 80 |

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
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `1,800,000,000,000` |
| `inter_bw_Bps` | `1.800e+12` |
| `inter_rack_bw_Bps` | `200000.00M` |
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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00333729` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0131842` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0131842` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

