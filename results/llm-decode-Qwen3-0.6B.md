# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e vera_rubin --model Qwen/Qwen3-0.6B --best-parallel --quant best --db-mode sol empirical --tpot-slo 50 --osl 200 --isl 4000 32000 64000 --wordy --report results/llm-decode-Qwen3-0.6B.md
```
# 紧凑汇总

> **模型**:Qwen/Qwen3-0.6B  **量化**:`fp8`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20` | `SOL` | 1/1/1 | 605 | **15991** | 13.2% | 1.00x | 78 | **2202** | 6.6% | 1.00x | 39 | **1109** | 6.1% | 1.00x |
| `h20_96gb` | `SOL` | 1/1/1 | 404 | **15991** | 13.2% | 1.00x | 52 | **2202** | 6.6% | 1.00x | 26 | **1106** | 6.1% | 1.00x |
| `b200_sxm` | `SOL` | 1/1/1 | 779 | **33689** | 1.5% | 2.11x | 101 | **4331** | 0.8% | 1.97x | 51 | **2169** | 0.8% | 1.96x |
| `b300_sxm` | `SOL` | 1/1/1 | 1261 | **33724** | 1.4% | 2.11x | 164 | **4336** | 0.8% | 1.97x | 82 | **2172** | 0.8% | 1.96x |
| `gb200` | `SOL` | 1/1/1 | 802 | **33716** | 1.3% | 2.11x | 104 | **4331** | 0.7% | 1.97x | 52 | **2169** | 0.7% | 1.96x |
| `gb300` | `SOL` | 1/1/1 | 1214 | **33744** | 1.3% | 2.11x | 158 | **4335** | 0.7% | 1.97x | 79 | **2172** | 0.7% | 1.96x |
| `h100_sxm` | `SOL` | 1/1/1 | 333 | **14035** | 1.7% | 0.88x | 43 | **1802** | 0.8% | 0.82x | 21 | **902** | 0.7% | 0.81x |
| `h800_sxm` | `SOL` | 1/1/1 | 333 | **14035** | 1.7% | 0.88x | 43 | **1802** | 0.8% | 0.82x | 21 | **902** | 0.7% | 0.81x |
| `ascend_950pr` | `SOL` | 1/1/1 | 336 | **6727** | 1.7% | 0.42x | 43 | **863** | 0.9% | 0.39x | 21 | **432** | 0.8% | 0.39x |
| `h200_sxm` | `SOL` | 1/1/1 | 605 | **20065** | 2.5% | 1.25x | 78 | **2592** | 1.2% | 1.18x | 39 | **1299** | 1.1% | 1.17x |
| `l20` | `SOL` | 1/1/1 | 179 | **3591** | 1.8% | 0.22x | 23 | **461** | 0.9% | 0.21x | 11 | **231** | 0.8% | 0.21x |
| `mi308x` | `SOL` | 1/1/1 | 832 | **20768** | 12.5% | 1.30x | 108 | **2848** | 6.2% | 1.29x | 54 | **1434** | 5.7% | 1.29x |
| `mi355x` | `SOL` | 1/1/1 | 1261 | **33718** | 1.3% | 2.11x | 164 | **4336** | 0.7% | 1.97x | 82 | **2172** | 0.7% | 1.96x |
| `rtx4090` | `SOL` | 1/1/1 | 83 | **4106** | 1.5% | 0.26x | 10 | **526** | 0.7% | 0.24x | 5 | **263** | 0.6% | 0.24x |
| `rtx4090_48gb` | `SOL` | 1/1/1 | 190 | **4193** | 1.5% | 0.26x | 24 | **538** | 0.7% | 0.24x | 12 | **270** | 0.7% | 0.24x |
| `rtx5090` | `SOL` | 1/1/1 | 119 | **7472** | 1.8% | 0.47x | 15 | **958** | 1.0% | 0.44x | 7 | **479** | 0.9% | 0.43x |
| `rtx_pro_5000` | `SOL` | 1/1/1 | 282 | **5640** | 2.1% | 0.35x | 36 | **724** | 1.1% | 0.33x | 18 | **362** | 1.0% | 0.33x |
| `rtx_pro_6000` | `SOL` | 1/1/1 | 335 | **6714** | 1.4% | 0.42x | 43 | **861** | 0.7% | 0.39x | 21 | **431** | 0.7% | 0.39x |
| `vera_rubin` | `SOL` | 1/1/1 | 1261 | **92882** | 1.0% | 5.81x | 164 | **11923** | 0.6% | 5.41x | 82 | **5972** | 0.5% | 5.39x |
| `h20` | `EMPIRICAL` | 1/1/1 | 605 | **12576** | 10.4% | 1.00x | 78 | **1730** | 5.2% | 1.00x | 39 | **871** | 4.8% | 1.00x |
| `h20_96gb` | `EMPIRICAL` | 1/1/1 | 404 | **12471** | 10.3% | 0.99x | 52 | **1714** | 5.1% | 0.99x | 26 | **861** | 4.7% | 0.99x |
| `b200_sxm` | `EMPIRICAL` | 1/1/1 | 779 | **26212** | 1.2% | 2.08x | 101 | **3370** | 0.6% | 1.95x | 51 | **1689** | 0.6% | 1.94x |
| `b300_sxm` | `EMPIRICAL` | 1/1/1 | 1261 | **26517** | 1.1% | 2.11x | 164 | **3410** | 0.6% | 1.97x | 82 | **1708** | 0.6% | 1.96x |
| `gb200` | `EMPIRICAL` | 1/1/1 | 802 | **26253** | 1.1% | 2.09x | 104 | **3373** | 0.6% | 1.95x | 52 | **1690** | 0.5% | 1.94x |
| `gb300` | `EMPIRICAL` | 1/1/1 | 1214 | **26514** | 1.0% | 2.11x | 158 | **3407** | 0.6% | 1.97x | 79 | **1707** | 0.5% | 1.96x |
| `h100_sxm` | `EMPIRICAL` | 1/1/1 | 333 | **10928** | 1.3% | 0.87x | 43 | **1403** | 0.6% | 0.81x | 21 | **702** | 0.6% | 0.81x |
| `h800_sxm` | `EMPIRICAL` | 1/1/1 | 333 | **10928** | 1.3% | 0.87x | 43 | **1403** | 0.6% | 0.81x | 21 | **702** | 0.6% | 0.81x |
| `ascend_950pr` | `EMPIRICAL` | 1/1/1 | 264 | **5284** | 1.3% | 0.42x | 33 | **677** | 0.7% | 0.39x | 16 | **339** | 0.7% | 0.39x |
| `h200_sxm` | `EMPIRICAL` | 1/1/1 | 605 | **15712** | 1.9% | 1.25x | 78 | **2030** | 0.9% | 1.17x | 39 | **1017** | 0.8% | 1.17x |
| `l20` | `EMPIRICAL` | 1/1/1 | 140 | **2812** | 1.4% | 0.22x | 18 | **361** | 0.7% | 0.21x | 9 | **181** | 0.6% | 0.21x |
| `mi308x` | `EMPIRICAL` | 1/1/1 | 817 | **16344** | 9.8% | 1.30x | 108 | **2240** | 4.9% | 1.30x | 54 | **1128** | 4.5% | 1.29x |
| `mi355x` | `EMPIRICAL` | 1/1/1 | 1261 | **26512** | 1.1% | 2.11x | 164 | **3410** | 0.6% | 1.97x | 82 | **1708** | 0.5% | 1.96x |
| `rtx4090` | `EMPIRICAL` | 1/1/1 | 83 | **3182** | 1.2% | 0.25x | 10 | **407** | 0.5% | 0.24x | 5 | **204** | 0.5% | 0.23x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/1/1 | 164 | **3291** | 1.2% | 0.26x | 21 | **422** | 0.6% | 0.24x | 10 | **211** | 0.5% | 0.24x |
| `rtx5090` | `EMPIRICAL` | 1/1/1 | 119 | **5743** | 1.4% | 0.46x | 15 | **736** | 0.7% | 0.43x | 7 | **367** | 0.7% | 0.42x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/1/1 | 221 | **4431** | 1.6% | 0.35x | 28 | **568** | 0.9% | 0.33x | 14 | **284** | 0.8% | 0.33x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/1/1 | 263 | **5273** | 1.1% | 0.42x | 33 | **676** | 0.6% | 0.39x | 16 | **338** | 0.5% | 0.39x |
| `vera_rubin` | `EMPIRICAL` | 1/1/1 | 1261 | **70901** | 0.8% | 5.64x | 164 | **9104** | 0.4% | 5.26x | 82 | **4560** | 0.4% | 5.24x |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (decode)

> **模型**:Qwen/Qwen3-0.6B  **并行**:TP=1 DP=1 EP=1 MoE-TP=1  **量化 baseline**:`fp8` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TPOT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TPOT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TPOT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20` | `SOL` | 605 | 37.8 ms | **15991** | 78 | 35.4 ms | **2202** | 39 | 35.2 ms | **1109** |
| `h20_96gb` | `SOL` | 404 | 25.3 ms | **15991** | 52 | 23.6 ms | **2202** | 26 | 23.5 ms | **1106** |
| `b200_sxm` | `SOL` | 779 | 23.1 ms | **33689** | 101 | 23.3 ms | **4331** | 51 | 23.5 ms | **2169** |
| `b300_sxm` | `SOL` | 1261 | 37.4 ms | **33724** | 164 | 37.8 ms | **4336** | 82 | 37.8 ms | **2172** |
| `gb200` | `SOL` | 802 | 23.8 ms | **33716** | 104 | 24.0 ms | **4331** | 52 | 24.0 ms | **2169** |
| `gb300` | `SOL` | 1214 | 36.0 ms | **33744** | 158 | 36.4 ms | **4335** | 79 | 36.4 ms | **2172** |
| `h100_sxm` | `SOL` | 333 | 23.7 ms | **14035** | 43 | 23.9 ms | **1802** | 21 | 23.3 ms | **902** |
| `h800_sxm` | `SOL` | 333 | 23.7 ms | **14035** | 43 | 23.9 ms | **1802** | 21 | 23.3 ms | **902** |
| `ascend_950pr` | `SOL` | 336 | 49.9 ms | **6727** | 43 | 49.8 ms | **863** | 21 | 48.6 ms | **432** |
| `h200_sxm` | `SOL` | 605 | 30.2 ms | **20065** | 78 | 30.1 ms | **2592** | 39 | 30.0 ms | **1299** |
| `l20` | `SOL` | 179 | 49.9 ms | **3591** | 23 | 49.9 ms | **461** | 11 | 47.7 ms | **231** |
| `mi308x` | `SOL` | 832 | 40.1 ms | **20768** | 108 | 37.9 ms | **2848** | 54 | 37.7 ms | **1434** |
| `mi355x` | `SOL` | 1261 | 37.4 ms | **33718** | 164 | 37.8 ms | **4336** | 82 | 37.8 ms | **2172** |
| `rtx4090` | `SOL` | 83 | 20.2 ms | **4106** | 10 | 19.0 ms | **526** | 5 | 19.0 ms | **263** |
| `rtx4090_48gb` | `SOL` | 190 | 45.3 ms | **4193** | 24 | 44.6 ms | **538** | 12 | 44.5 ms | **270** |
| `rtx5090` | `SOL` | 119 | 15.9 ms | **7472** | 15 | 15.7 ms | **958** | 7 | 14.6 ms | **479** |
| `rtx_pro_5000` | `SOL` | 282 | 50.0 ms | **5640** | 36 | 49.8 ms | **724** | 18 | 49.7 ms | **362** |
| `rtx_pro_6000` | `SOL` | 335 | 49.9 ms | **6714** | 43 | 49.9 ms | **861** | 21 | 48.7 ms | **431** |
| `vera_rubin` | `SOL` | 1261 | 13.6 ms | **92882** | 164 | 13.8 ms | **11923** | 82 | 13.7 ms | **5972** |
| `h20` | `EMPIRICAL` | 605 | 48.1 ms | **12576** | 78 | 45.1 ms | **1730** | 39 | 44.8 ms | **871** |
| `h20_96gb` | `EMPIRICAL` | 404 | 32.4 ms | **12471** | 52 | 30.3 ms | **1714** | 26 | 30.2 ms | **861** |
| `b200_sxm` | `EMPIRICAL` | 779 | 29.7 ms | **26212** | 101 | 30.0 ms | **3370** | 51 | 30.2 ms | **1689** |
| `b300_sxm` | `EMPIRICAL` | 1261 | 47.6 ms | **26517** | 164 | 48.1 ms | **3410** | 82 | 48.0 ms | **1708** |
| `gb200` | `EMPIRICAL` | 802 | 30.5 ms | **26253** | 104 | 30.8 ms | **3373** | 52 | 30.8 ms | **1690** |
| `gb300` | `EMPIRICAL` | 1214 | 45.8 ms | **26514** | 158 | 46.4 ms | **3407** | 79 | 46.3 ms | **1707** |
| `h100_sxm` | `EMPIRICAL` | 333 | 30.5 ms | **10928** | 43 | 30.7 ms | **1403** | 21 | 29.9 ms | **702** |
| `h800_sxm` | `EMPIRICAL` | 333 | 30.5 ms | **10928** | 43 | 30.7 ms | **1403** | 21 | 29.9 ms | **702** |
| `ascend_950pr` | `EMPIRICAL` | 264 | 50.0 ms | **5284** | 33 | 48.7 ms | **677** | 16 | 47.2 ms | **339** |
| `h200_sxm` | `EMPIRICAL` | 605 | 38.5 ms | **15712** | 78 | 38.4 ms | **2030** | 39 | 38.4 ms | **1017** |
| `l20` | `EMPIRICAL` | 140 | 49.8 ms | **2812** | 18 | 49.9 ms | **361** | 9 | 49.8 ms | **181** |
| `mi308x` | `EMPIRICAL` | 817 | 50.0 ms | **16344** | 108 | 48.2 ms | **2240** | 54 | 47.9 ms | **1128** |
| `mi355x` | `EMPIRICAL` | 1261 | 47.6 ms | **26512** | 164 | 48.1 ms | **3410** | 82 | 48.0 ms | **1708** |
| `rtx4090` | `EMPIRICAL` | 83 | 26.1 ms | **3182** | 10 | 24.6 ms | **407** | 5 | 24.5 ms | **204** |
| `rtx4090_48gb` | `EMPIRICAL` | 164 | 49.8 ms | **3291** | 21 | 49.7 ms | **422** | 10 | 47.3 ms | **211** |
| `rtx5090` | `EMPIRICAL` | 119 | 20.7 ms | **5743** | 15 | 20.4 ms | **736** | 7 | 19.1 ms | **367** |
| `rtx_pro_5000` | `EMPIRICAL` | 221 | 49.9 ms | **4431** | 28 | 49.3 ms | **568** | 14 | 49.2 ms | **284** |
| `rtx_pro_6000` | `EMPIRICAL` | 263 | 49.9 ms | **5273** | 33 | 48.8 ms | **676** | 16 | 47.3 ms | **338** |
| `vera_rubin` | `EMPIRICAL` | 1261 | 17.8 ms | **70901** | 164 | 18.0 ms | **9104** | 82 | 18.0 ms | **4560** |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20` | `SOL` | 13.2% | 92.7% | 0% | 6.6% | 99.4% | 0% | 6.1% | 100.0% | 0% |
| `h20_96gb` | `SOL` | 13.2% | 92.9% | 0% | 6.6% | 99.7% | 0% | 6.1% | 100.0% | 0% |
| `b200_sxm` | `SOL` | 1.5% | 99.8% | 0% | 0.8% | 100.0% | 0% | 0.8% | 100.0% | 0% |
| `b300_sxm` | `SOL` | 1.4% | 99.8% | 0% | 0.8% | 100.0% | 0% | 0.8% | 100.0% | 0% |
| `gb200` | `SOL` | 1.3% | 99.8% | 0% | 0.7% | 100.0% | 0% | 0.7% | 100.0% | 0% |
| `gb300` | `SOL` | 1.3% | 99.8% | 0% | 0.7% | 100.0% | 0% | 0.7% | 100.0% | 0% |
| `h100_sxm` | `SOL` | 1.7% | 100.0% | 0% | 0.8% | 100.0% | 0% | 0.7% | 100.0% | 0% |
| `h800_sxm` | `SOL` | 1.7% | 100.0% | 0% | 0.8% | 100.0% | 0% | 0.7% | 100.0% | 0% |
| `ascend_950pr` | `SOL` | 1.7% | 100.0% | 0% | 0.9% | 100.0% | 0% | 0.8% | 100.0% | 0% |
| `h200_sxm` | `SOL` | 2.5% | 99.4% | 0% | 1.2% | 100.0% | 0% | 1.1% | 100.0% | 0% |
| `l20` | `SOL` | 1.8% | 100.0% | 0% | 0.9% | 100.0% | 0% | 0.8% | 100.0% | 0% |
| `mi308x` | `SOL` | 12.5% | 93.0% | 0% | 6.2% | 99.4% | 0% | 5.7% | 99.9% | 0% |
| `mi355x` | `SOL` | 1.3% | 99.7% | 0% | 0.7% | 100.0% | 0% | 0.7% | 100.0% | 0% |
| `rtx4090` | `SOL` | 1.5% | 100.0% | 0% | 0.7% | 100.0% | 0% | 0.6% | 100.0% | 0% |
| `rtx4090_48gb` | `SOL` | 1.5% | 100.0% | 0% | 0.7% | 100.0% | 0% | 0.7% | 100.0% | 0% |
| `rtx5090` | `SOL` | 1.8% | 100.0% | 0% | 1.0% | 100.0% | 0% | 0.9% | 100.0% | 0% |
| `rtx_pro_5000` | `SOL` | 2.1% | 100.0% | 0% | 1.1% | 100.0% | 0% | 1.0% | 100.0% | 0% |
| `rtx_pro_6000` | `SOL` | 1.4% | 100.0% | 0% | 0.7% | 100.0% | 0% | 0.7% | 100.0% | 0% |
| `vera_rubin` | `SOL` | 1.0% | 99.9% | 0% | 0.6% | 100.0% | 0% | 0.5% | 100.0% | 0% |
| `h20` | `EMPIRICAL` | 10.4% | 72.9% | 0% | 5.2% | 78.1% | 0% | 4.8% | 78.5% | 0% |
| `h20_96gb` | `EMPIRICAL` | 10.3% | 72.5% | 0% | 5.1% | 77.6% | 0% | 4.7% | 77.8% | 0% |
| `b200_sxm` | `EMPIRICAL` | 1.2% | 77.6% | 0% | 0.6% | 77.8% | 0% | 0.6% | 77.8% | 0% |
| `b300_sxm` | `EMPIRICAL` | 1.1% | 78.4% | 0% | 0.6% | 78.6% | 0% | 0.6% | 78.6% | 0% |
| `gb200` | `EMPIRICAL` | 1.1% | 77.7% | 0% | 0.6% | 77.9% | 0% | 0.5% | 77.9% | 0% |
| `gb300` | `EMPIRICAL` | 1.0% | 78.4% | 0% | 0.6% | 78.6% | 0% | 0.5% | 78.6% | 0% |
| `h100_sxm` | `EMPIRICAL` | 1.3% | 77.9% | 0% | 0.6% | 77.9% | 0% | 0.6% | 77.8% | 0% |
| `h800_sxm` | `EMPIRICAL` | 1.3% | 77.9% | 0% | 0.6% | 77.9% | 0% | 0.6% | 77.8% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 1.3% | 78.7% | 0% | 0.7% | 78.7% | 0% | 0.7% | 78.6% | 0% |
| `h200_sxm` | `EMPIRICAL` | 1.9% | 77.8% | 0% | 0.9% | 78.3% | 0% | 0.8% | 78.3% | 0% |
| `l20` | `EMPIRICAL` | 1.4% | 78.7% | 0% | 0.7% | 78.7% | 0% | 0.6% | 78.7% | 0% |
| `mi308x` | `EMPIRICAL` | 9.8% | 73.2% | 0% | 4.9% | 78.1% | 0% | 4.5% | 78.5% | 0% |
| `mi355x` | `EMPIRICAL` | 1.1% | 78.4% | 0% | 0.6% | 78.6% | 0% | 0.5% | 78.6% | 0% |
| `rtx4090` | `EMPIRICAL` | 1.2% | 77.5% | 0% | 0.5% | 77.3% | 0% | 0.5% | 77.3% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 1.2% | 78.7% | 0% | 0.6% | 78.7% | 0% | 0.5% | 78.6% | 0% |
| `rtx5090` | `EMPIRICAL` | 1.4% | 76.9% | 0% | 0.7% | 76.8% | 0% | 0.7% | 76.6% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 1.6% | 78.7% | 0% | 0.9% | 78.7% | 0% | 0.8% | 78.7% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 1.1% | 78.7% | 0% | 0.6% | 78.7% | 0% | 0.5% | 78.6% | 0% |
| `vera_rubin` | `EMPIRICAL` | 0.8% | 76.3% | 0% | 0.4% | 76.4% | 0% | 0.4% | 76.4% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `h20` (SOL) BS | `h20` (SOL) TPOT ms | `h20` (SOL) tok/s/gpu | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TPOT ms | `h20_96gb` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TPOT ms | `b200_sxm` (SOL) tok/s/gpu | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TPOT ms | `b300_sxm` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TPOT ms | `gb200` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TPOT ms | `gb300` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TPOT ms | `h100_sxm` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TPOT ms | `h800_sxm` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TPOT ms | `ascend_950pr` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TPOT ms | `h200_sxm` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TPOT ms | `l20` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TPOT ms | `mi308x` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TPOT ms | `mi355x` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TPOT ms | `rtx4090` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TPOT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TPOT ms | `rtx5090` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TPOT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TPOT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `vera_rubin` (SOL) BS | `vera_rubin` (SOL) TPOT ms | `vera_rubin` (SOL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TPOT ms | `h20` (EMPIRICAL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TPOT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TPOT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TPOT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TPOT ms | `gb200` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TPOT ms | `gb300` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TPOT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TPOT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TPOT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TPOT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TPOT ms | `l20` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TPOT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TPOT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TPOT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TPOT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TPOT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TPOT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TPOT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu | `vera_rubin` (EMPIRICAL) BS | `vera_rubin` (EMPIRICAL) TPOT ms | `vera_rubin` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 605 | 37.8 | **15991** | 404 | 25.3 | **15991** | 779 | 23.1 | **33689** | 1261 | 37.4 | **33724** | 802 | 23.8 | **33716** | 1214 | 36.0 | **33744** | 333 | 23.7 | **14035** | 333 | 23.7 | **14035** | 336 | 49.9 | **6727** | 605 | 30.2 | **20065** | 179 | 49.9 | **3591** | 832 | 40.1 | **20768** | 1261 | 37.4 | **33718** | 83 | 20.2 | **4106** | 190 | 45.3 | **4193** | 119 | 15.9 | **7472** | 282 | 50.0 | **5640** | 335 | 49.9 | **6714** | 1261 | 13.6 | **92882** | 605 | 48.1 | **12576** | 404 | 32.4 | **12471** | 779 | 29.7 | **26212** | 1261 | 47.6 | **26517** | 802 | 30.5 | **26253** | 1214 | 45.8 | **26514** | 333 | 30.5 | **10928** | 333 | 30.5 | **10928** | 264 | 50.0 | **5284** | 605 | 38.5 | **15712** | 140 | 49.8 | **2812** | 817 | 50.0 | **16344** | 1261 | 47.6 | **26512** | 83 | 26.1 | **3182** | 164 | 49.8 | **3291** | 119 | 20.7 | **5743** | 221 | 49.9 | **4431** | 263 | 49.9 | **5273** | 1261 | 17.8 | **70901** |
| 32000 | 78 | 35.4 | **2202** | 52 | 23.6 | **2202** | 101 | 23.3 | **4331** | 164 | 37.8 | **4336** | 104 | 24.0 | **4331** | 158 | 36.4 | **4335** | 43 | 23.9 | **1802** | 43 | 23.9 | **1802** | 43 | 49.8 | **863** | 78 | 30.1 | **2592** | 23 | 49.9 | **461** | 108 | 37.9 | **2848** | 164 | 37.8 | **4336** | 10 | 19.0 | **526** | 24 | 44.6 | **538** | 15 | 15.7 | **958** | 36 | 49.8 | **724** | 43 | 49.9 | **861** | 164 | 13.8 | **11923** | 78 | 45.1 | **1730** | 52 | 30.3 | **1714** | 101 | 30.0 | **3370** | 164 | 48.1 | **3410** | 104 | 30.8 | **3373** | 158 | 46.4 | **3407** | 43 | 30.7 | **1403** | 43 | 30.7 | **1403** | 33 | 48.7 | **677** | 78 | 38.4 | **2030** | 18 | 49.9 | **361** | 108 | 48.2 | **2240** | 164 | 48.1 | **3410** | 10 | 24.6 | **407** | 21 | 49.7 | **422** | 15 | 20.4 | **736** | 28 | 49.3 | **568** | 33 | 48.8 | **676** | 164 | 18.0 | **9104** |
| 64000 | 39 | 35.2 | **1109** | 26 | 23.5 | **1106** | 51 | 23.5 | **2169** | 82 | 37.8 | **2172** | 52 | 24.0 | **2169** | 79 | 36.4 | **2172** | 21 | 23.3 | **902** | 21 | 23.3 | **902** | 21 | 48.6 | **432** | 39 | 30.0 | **1299** | 11 | 47.7 | **231** | 54 | 37.7 | **1434** | 82 | 37.8 | **2172** | 5 | 19.0 | **263** | 12 | 44.5 | **270** | 7 | 14.6 | **479** | 18 | 49.7 | **362** | 21 | 48.7 | **431** | 82 | 13.7 | **5972** | 39 | 44.8 | **871** | 26 | 30.2 | **861** | 51 | 30.2 | **1689** | 82 | 48.0 | **1708** | 52 | 30.8 | **1690** | 79 | 46.3 | **1707** | 21 | 29.9 | **702** | 21 | 29.9 | **702** | 16 | 47.2 | **339** | 39 | 38.4 | **1017** | 9 | 49.8 | **181** | 54 | 47.9 | **1128** | 82 | 48.0 | **1708** | 5 | 24.5 | **204** | 10 | 47.3 | **211** | 7 | 19.1 | **367** | 14 | 49.2 | **284** | 16 | 47.3 | **338** | 82 | 18.0 | **4560** |
# 各 ISL 详细拆解

## ISL=4000, `h20` (SOL), BS=605, TPOT=37.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.341 | 93.4% | `generation_attention` (query_generation_attention, memory): attn b=605 s=4176 n=16/n_kv=8 h=128  → 单次 **1.2365 ms** × 28 层 = **34.621 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 605×4096×1024 (fp8)  → 单次 **0.0171 ms** × 28 层 = **0.480 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 605×1024×2048 (fp8)  → 单次 **0.0086 ms** × 28 层 = **0.240 ms** |
| Logits + Other | 1.272 | 3.4% | `generation_logits_gemm` (query_gemm, compute): GEMM 605×151936×1024 (float16)  → 单次 **1.2720 ms** × 1 层 = **1.272 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,239,040B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.144 | 0.4% | `generation_act_gate` (query_mem_op, memory): mem-op 11,151,360B  → 单次 **0.0027 ms** × 28 层 = **0.076 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 4,956,160B  → 单次 **0.0012 ms** × 28 层 = **0.034 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 4,956,160B  → 单次 **0.0012 ms** × 28 层 = **0.034 ms** |
| * GEMM | 1.080 | 2.9% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 605×6144×1024 (fp8)  → 单次 **0.0257 ms** × 28 层 = **0.720 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 605×1024×3072 (fp8)  → 单次 **0.0129 ms** × 28 层 = **0.360 ms** |
| **总计** | **37.838** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:37.84 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h20_96gb` (SOL), BS=404, TPOT=25.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.600 | 93.4% | `generation_attention` (query_generation_attention, memory): attn b=404 s=4176 n=16/n_kv=8 h=128  → 单次 **0.8257 ms** × 28 层 = **23.119 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 404×4096×1024 (fp8)  → 单次 **0.0114 ms** × 28 层 = **0.321 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 404×1024×2048 (fp8)  → 单次 **0.0057 ms** × 28 层 = **0.160 ms** |
| Logits + Other | 0.850 | 3.4% | `generation_logits_gemm` (query_gemm, compute): GEMM 404×151936×1024 (float16)  → 单次 **0.8494 ms** × 1 层 = **0.849 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 827,392B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.096 | 0.4% | `generation_act_gate` (query_mem_op, memory): mem-op 7,446,528B  → 单次 **0.0018 ms** × 28 层 = **0.051 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 3,309,568B  → 单次 **0.0008 ms** × 28 层 = **0.023 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 3,309,568B  → 单次 **0.0008 ms** × 28 层 = **0.023 ms** |
| * GEMM | 0.721 | 2.9% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 404×6144×1024 (fp8)  → 单次 **0.0172 ms** × 28 层 = **0.481 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 404×1024×3072 (fp8)  → 单次 **0.0086 ms** × 28 层 = **0.240 ms** |
| **总计** | **25.267** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:25.27 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b200_sxm` (SOL), BS=779, TPOT=23.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 22.877 | 98.9% | `generation_attention` (query_generation_attention, memory): attn b=779 s=4176 n=16/n_kv=8 h=128  → 单次 **0.8159 ms** × 28 层 = **22.846 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 779×4096×1024 (nvfp4)  → 单次 **0.0007 ms** × 28 层 = **0.020 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 779×1024×2048 (nvfp4)  → 单次 **0.0004 ms** × 28 层 = **0.010 ms** |
| Logits + Other | 0.108 | 0.5% | `generation_logits_gemm` (query_gemm, compute): GEMM 779×151936×1024 (float16)  → 单次 **0.1077 ms** × 1 层 = **0.108 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,595,392B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.095 | 0.4% | `generation_act_gate` (query_mem_op, memory): mem-op 14,358,528B  → 单次 **0.0018 ms** × 28 层 = **0.050 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 6,381,568B  → 单次 **0.0008 ms** × 28 层 = **0.022 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 6,381,568B  → 单次 **0.0008 ms** × 28 层 = **0.022 ms** |
| * GEMM | 0.046 | 0.2% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 779×6144×1024 (nvfp4)  → 单次 **0.0011 ms** × 28 层 = **0.030 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 779×1024×3072 (nvfp4)  → 单次 **0.0005 ms** × 28 层 = **0.015 ms** |
| **总计** | **23.126** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.13 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b300_sxm` (SOL), BS=1261, TPOT=37.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.017 | 99.0% | `generation_attention` (query_generation_attention, memory): attn b=1261 s=4176 n=16/n_kv=8 h=128  → 单次 **1.3208 ms** × 28 层 = **36.982 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 1261×4096×1024 (nvfp4)  → 单次 **0.0008 ms** × 28 层 = **0.023 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1261×1024×2048 (nvfp4)  → 单次 **0.0004 ms** × 28 层 = **0.012 ms** |
| Logits + Other | 0.175 | 0.5% | `generation_logits_gemm` (query_gemm, compute): GEMM 1261×151936×1024 (float16)  → 单次 **0.1744 ms** × 1 层 = **0.174 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,582,528B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.154 | 0.4% | `generation_act_gate` (query_mem_op, memory): mem-op 23,242,752B  → 单次 **0.0029 ms** × 28 层 = **0.081 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 10,330,112B  → 单次 **0.0013 ms** × 28 层 = **0.036 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 10,330,112B  → 单次 **0.0013 ms** × 28 层 = **0.036 ms** |
| * GEMM | 0.051 | 0.1% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 1261×6144×1024 (nvfp4)  → 单次 **0.0012 ms** × 28 层 = **0.034 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 1261×1024×3072 (nvfp4)  → 单次 **0.0006 ms** × 28 层 = **0.017 ms** |
| **总计** | **37.396** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:37.40 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb200` (SOL), BS=802, TPOT=23.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.549 | 99.0% | `generation_attention` (query_generation_attention, memory): attn b=802 s=4176 n=16/n_kv=8 h=128  → 单次 **0.8400 ms** × 28 层 = **23.521 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 802×4096×1024 (nvfp4)  → 单次 **0.0007 ms** × 28 层 = **0.019 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 802×1024×2048 (nvfp4)  → 单次 **0.0003 ms** × 28 层 = **0.009 ms** |
| Logits + Other | 0.100 | 0.4% | `generation_logits_gemm` (query_gemm, compute): GEMM 802×151936×1024 (float16)  → 单次 **0.0998 ms** × 1 层 = **0.100 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,642,496B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.098 | 0.4% | `generation_act_gate` (query_mem_op, memory): mem-op 14,782,464B  → 单次 **0.0018 ms** × 28 层 = **0.052 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 6,569,984B  → 单次 **0.0008 ms** × 28 层 = **0.023 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 6,569,984B  → 单次 **0.0008 ms** × 28 层 = **0.023 ms** |
| * GEMM | 0.042 | 0.2% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 802×6144×1024 (nvfp4)  → 单次 **0.0010 ms** × 28 层 = **0.028 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 802×1024×3072 (nvfp4)  → 单次 **0.0005 ms** × 28 层 = **0.014 ms** |
| **总计** | **23.789** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.79 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb300` (SOL), BS=1214, TPOT=36.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.636 | 99.0% | `generation_attention` (query_generation_attention, memory): attn b=1214 s=4176 n=16/n_kv=8 h=128  → 单次 **1.2716 ms** × 28 层 = **35.604 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 1214×4096×1024 (nvfp4)  → 单次 **0.0007 ms** × 28 层 = **0.020 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1214×1024×2048 (nvfp4)  → 单次 **0.0004 ms** × 28 层 = **0.011 ms** |
| Logits + Other | 0.151 | 0.4% | `generation_logits_gemm` (query_gemm, compute): GEMM 1214×151936×1024 (float16)  → 单次 **0.1511 ms** × 1 层 = **0.151 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,486,272B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.148 | 0.4% | `generation_act_gate` (query_mem_op, memory): mem-op 22,376,448B  → 单次 **0.0028 ms** × 28 层 = **0.078 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 9,945,088B  → 单次 **0.0012 ms** × 28 层 = **0.035 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 9,945,088B  → 单次 **0.0012 ms** × 28 层 = **0.035 ms** |
| * GEMM | 0.046 | 0.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1214×6144×1024 (nvfp4)  → 单次 **0.0011 ms** × 28 层 = **0.030 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1214×1024×3072 (nvfp4)  → 单次 **0.0006 ms** × 28 层 = **0.016 ms** |
| **总计** | **35.981** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:35.98 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h100_sxm` (SOL), BS=333, TPOT=23.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.398 | 98.6% | `generation_attention` (query_generation_attention, memory): attn b=333 s=4176 n=16/n_kv=8 h=128  → 单次 **0.8329 ms** × 28 层 = **23.322 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 333×4096×1024 (fp8)  → 单次 **0.0018 ms** × 28 层 = **0.049 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 333×1024×2048 (fp8)  → 单次 **0.0009 ms** × 28 层 = **0.026 ms** |
| Logits + Other | 0.123 | 0.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 333×151936×1024 (float16)  → 单次 **0.1233 ms** × 1 层 = **0.123 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 681,984B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.097 | 0.4% | `generation_act_gate` (query_mem_op, memory): mem-op 6,137,856B  → 单次 **0.0018 ms** × 28 层 = **0.051 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 2,727,936B  → 单次 **0.0008 ms** × 28 层 = **0.023 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 2,727,936B  → 单次 **0.0008 ms** × 28 层 = **0.023 ms** |
| * GEMM | 0.110 | 0.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 333×6144×1024 (fp8)  → 单次 **0.0026 ms** × 28 层 = **0.073 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 333×1024×3072 (fp8)  → 单次 **0.0013 ms** × 28 层 = **0.038 ms** |
| **总计** | **23.728** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.73 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h800_sxm` (SOL), BS=333, TPOT=23.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.398 | 98.6% | `generation_attention` (query_generation_attention, memory): attn b=333 s=4176 n=16/n_kv=8 h=128  → 单次 **0.8329 ms** × 28 层 = **23.322 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 333×4096×1024 (fp8)  → 单次 **0.0018 ms** × 28 层 = **0.049 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 333×1024×2048 (fp8)  → 单次 **0.0009 ms** × 28 层 = **0.026 ms** |
| Logits + Other | 0.123 | 0.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 333×151936×1024 (float16)  → 单次 **0.1233 ms** × 1 层 = **0.123 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 681,984B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.097 | 0.4% | `generation_act_gate` (query_mem_op, memory): mem-op 6,137,856B  → 单次 **0.0018 ms** × 28 层 = **0.051 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 2,727,936B  → 单次 **0.0008 ms** × 28 层 = **0.023 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 2,727,936B  → 单次 **0.0008 ms** × 28 层 = **0.023 ms** |
| * GEMM | 0.110 | 0.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 333×6144×1024 (fp8)  → 单次 **0.0026 ms** × 28 层 = **0.073 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 333×1024×3072 (fp8)  → 单次 **0.0013 ms** × 28 层 = **0.038 ms** |
| **总计** | **23.728** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.73 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ascend_950pr` (SOL), BS=336, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 49.360 | 98.8% | `generation_attention` (query_generation_attention, memory): attn b=336 s=4176 n=16/n_kv=8 h=128  → 单次 **1.7597 ms** × 28 层 = **49.271 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 336×4096×1024 (nvfp4)  → 单次 **0.0021 ms** × 28 层 = **0.058 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 336×1024×2048 (nvfp4)  → 单次 **0.0011 ms** × 28 层 = **0.031 ms** |
| Logits + Other | 0.259 | 0.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 336×151936×1024 (float16)  → 单次 **0.2587 ms** × 1 层 = **0.259 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 688,128B  → 单次 **0.0004 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.205 | 0.4% | `generation_act_gate` (query_mem_op, memory): mem-op 6,193,152B  → 单次 **0.0039 ms** × 28 层 = **0.108 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 2,752,512B  → 单次 **0.0017 ms** × 28 层 = **0.048 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 2,752,512B  → 单次 **0.0017 ms** × 28 层 = **0.048 ms** |
| * GEMM | 0.130 | 0.3% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 336×6144×1024 (nvfp4)  → 单次 **0.0031 ms** × 28 层 = **0.086 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 336×1024×3072 (nvfp4)  → 单次 **0.0016 ms** × 28 层 = **0.045 ms** |
| **总计** | **49.954** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.95 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h200_sxm` (SOL), BS=605, TPOT=30.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.680 | 98.4% | `generation_attention` (query_generation_attention, memory): attn b=605 s=4176 n=16/n_kv=8 h=128  → 单次 **1.0562 ms** × 28 层 = **29.572 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 605×4096×1024 (fp8)  → 单次 **0.0026 ms** × 28 层 = **0.072 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 605×1024×2048 (fp8)  → 单次 **0.0013 ms** × 28 层 = **0.036 ms** |
| Logits + Other | 0.191 | 0.6% | `generation_logits_gemm` (query_gemm, compute): GEMM 605×151936×1024 (float16)  → 单次 **0.1903 ms** × 1 层 = **0.190 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,239,040B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.123 | 0.4% | `generation_act_gate` (query_mem_op, memory): mem-op 11,151,360B  → 单次 **0.0023 ms** × 28 层 = **0.065 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 4,956,160B  → 单次 **0.0010 ms** × 28 层 = **0.029 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 4,956,160B  → 单次 **0.0010 ms** × 28 层 = **0.029 ms** |
| * GEMM | 0.162 | 0.5% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 605×6144×1024 (fp8)  → 单次 **0.0038 ms** × 28 层 = **0.108 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 605×1024×3072 (fp8)  → 单次 **0.0019 ms** × 28 层 = **0.054 ms** |
| **总计** | **30.155** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.16 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `l20` (SOL), BS=179, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 48.860 | 98.0% | `generation_attention` (query_generation_attention, memory): attn b=179 s=4176 n=16/n_kv=8 h=128  → 单次 **1.7360 ms** × 28 层 = **48.608 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 179×4096×1024 (fp8)  → 单次 **0.0059 ms** × 28 层 = **0.166 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 179×1024×2048 (fp8)  → 单次 **0.0031 ms** × 28 层 = **0.086 ms** |
| Logits + Other | 0.424 | 0.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 179×151936×1024 (float16)  → 单次 **0.4235 ms** × 1 层 = **0.424 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 366,592B  → 单次 **0.0004 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.202 | 0.4% | `generation_act_gate` (query_mem_op, memory): mem-op 3,299,328B  → 单次 **0.0038 ms** × 28 层 = **0.107 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 1,466,368B  → 单次 **0.0017 ms** × 28 层 = **0.048 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,466,368B  → 单次 **0.0017 ms** × 28 层 = **0.048 ms** |
| * GEMM | 0.371 | 0.7% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 179×6144×1024 (fp8)  → 单次 **0.0088 ms** × 28 层 = **0.245 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 179×1024×3072 (fp8)  → 单次 **0.0045 ms** × 28 层 = **0.126 ms** |
| **总计** | **49.857** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.86 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi308x` (SOL), BS=832, TPOT=40.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.553 | 93.7% | `generation_attention` (query_generation_attention, memory): attn b=832 s=4176 n=16/n_kv=8 h=128  → 单次 **1.3154 ms** × 28 层 = **36.831 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 832×4096×1024 (fp8)  → 单次 **0.0172 ms** × 28 层 = **0.481 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 832×1024×2048 (fp8)  → 单次 **0.0086 ms** × 28 层 = **0.241 ms** |
| Logits + Other | 1.276 | 3.2% | `generation_logits_gemm` (query_gemm, compute): GEMM 832×151936×1024 (float16)  → 单次 **1.2753 ms** × 1 层 = **1.275 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,703,936B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.153 | 0.4% | `generation_act_gate` (query_mem_op, memory): mem-op 15,335,424B  → 单次 **0.0029 ms** × 28 层 = **0.081 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 6,815,744B  → 单次 **0.0013 ms** × 28 层 = **0.036 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 6,815,744B  → 单次 **0.0013 ms** × 28 层 = **0.036 ms** |
| * GEMM | 1.083 | 2.7% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 832×6144×1024 (fp8)  → 单次 **0.0258 ms** × 28 层 = **0.722 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 832×1024×3072 (fp8)  → 单次 **0.0129 ms** × 28 层 = **0.361 ms** |
| **总计** | **40.065** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:40.07 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi355x` (SOL), BS=1261, TPOT=37.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.027 | 99.0% | `generation_attention` (query_generation_attention, memory): attn b=1261 s=4176 n=16/n_kv=8 h=128  → 单次 **1.3208 ms** × 28 层 = **36.982 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 1261×4096×1024 (nvfp4)  → 单次 **0.0011 ms** × 28 层 = **0.029 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 1261×1024×2048 (nvfp4)  → 单次 **0.0005 ms** × 28 层 = **0.015 ms** |
| Logits + Other | 0.156 | 0.4% | `generation_logits_gemm` (query_gemm, compute): GEMM 1261×151936×1024 (float16)  → 单次 **0.1559 ms** × 1 层 = **0.156 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,582,528B  → 单次 **0.0003 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.154 | 0.4% | `generation_act_gate` (query_mem_op, memory): mem-op 23,242,752B  → 单次 **0.0029 ms** × 28 层 = **0.081 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 10,330,112B  → 单次 **0.0013 ms** × 28 层 = **0.036 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 10,330,112B  → 单次 **0.0013 ms** × 28 层 = **0.036 ms** |
| * GEMM | 0.066 | 0.2% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 1261×6144×1024 (nvfp4)  → 单次 **0.0016 ms** × 28 层 = **0.044 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 1261×1024×3072 (nvfp4)  → 单次 **0.0008 ms** × 28 层 = **0.022 ms** |
| **总计** | **37.403** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:37.40 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090` (SOL), BS=83, TPOT=20.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.513 | 96.5% | `generation_attention` (query_generation_attention, memory): attn b=83 s=4176 n=16/n_kv=8 h=128  → 单次 **0.6900 ms** × 28 层 = **19.319 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 83×4096×1024 (fp8)  → 单次 **0.0046 ms** × 28 层 = **0.128 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 83×1024×2048 (fp8)  → 单次 **0.0023 ms** × 28 层 = **0.065 ms** |
| Logits + Other | 0.334 | 1.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 83×151936×1024 (float16)  → 单次 **0.3339 ms** × 1 层 = **0.334 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 169,984B  → 单次 **0.0002 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.080 | 0.4% | `generation_act_gate` (query_mem_op, memory): mem-op 1,529,856B  → 单次 **0.0015 ms** × 28 层 = **0.042 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 679,936B  → 单次 **0.0007 ms** × 28 层 = **0.019 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 679,936B  → 单次 **0.0007 ms** × 28 层 = **0.019 ms** |
| * GEMM | 0.288 | 1.4% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 83×6144×1024 (fp8)  → 单次 **0.0068 ms** × 28 层 = **0.191 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 83×1024×3072 (fp8)  → 单次 **0.0035 ms** × 28 层 = **0.097 ms** |
| **总计** | **20.215** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:20.22 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090_48gb` (SOL), BS=190, TPOT=45.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 44.443 | 98.1% | `generation_attention` (query_generation_attention, memory): attn b=190 s=4176 n=16/n_kv=8 h=128  → 单次 **1.5794 ms** × 28 层 = **44.225 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 190×4096×1024 (fp8)  → 单次 **0.0051 ms** × 28 层 = **0.144 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 190×1024×2048 (fp8)  → 单次 **0.0027 ms** × 28 层 = **0.074 ms** |
| Logits + Other | 0.367 | 0.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 190×151936×1024 (float16)  → 单次 **0.3664 ms** × 1 层 = **0.366 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 389,120B  → 单次 **0.0004 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.184 | 0.4% | `generation_act_gate` (query_mem_op, memory): mem-op 3,502,080B  → 单次 **0.0035 ms** × 28 层 = **0.097 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 1,556,480B  → 单次 **0.0015 ms** × 28 层 = **0.043 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,556,480B  → 单次 **0.0015 ms** × 28 层 = **0.043 ms** |
| * GEMM | 0.322 | 0.7% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 190×6144×1024 (fp8)  → 单次 **0.0076 ms** × 28 层 = **0.213 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 190×1024×3072 (fp8)  → 单次 **0.0039 ms** × 28 层 = **0.109 ms** |
| **总计** | **45.315** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:45.31 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx5090` (SOL), BS=119, TPOT=15.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.575 | 97.8% | `generation_attention` (query_generation_attention, memory): attn b=119 s=4176 n=16/n_kv=8 h=128  → 单次 **0.5540 ms** × 28 层 = **15.511 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 119×4096×1024 (nvfp4)  → 单次 **0.0015 ms** × 28 层 = **0.042 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 119×1024×2048 (nvfp4)  → 单次 **0.0008 ms** × 28 层 = **0.022 ms** |
| Logits + Other | 0.193 | 1.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 119×151936×1024 (float16)  → 单次 **0.1931 ms** × 1 层 = **0.193 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 243,712B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.064 | 0.4% | `generation_act_gate` (query_mem_op, memory): mem-op 2,193,408B  → 单次 **0.0012 ms** × 28 层 = **0.034 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 974,848B  → 单次 **0.0005 ms** × 28 层 = **0.015 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 974,848B  → 单次 **0.0005 ms** × 28 层 = **0.015 ms** |
| * GEMM | 0.094 | 0.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 119×6144×1024 (nvfp4)  → 单次 **0.0022 ms** × 28 层 = **0.063 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 119×1024×3072 (nvfp4)  → 单次 **0.0011 ms** × 28 层 = **0.032 ms** |
| **总计** | **15.927** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:15.93 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx_pro_5000` (SOL), BS=282, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 49.330 | 98.7% | `generation_attention` (query_generation_attention, memory): attn b=282 s=4176 n=16/n_kv=8 h=128  → 单次 **1.7582 ms** × 28 层 = **49.229 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 282×4096×1024 (nvfp4)  → 单次 **0.0024 ms** × 28 层 = **0.066 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 282×1024×2048 (nvfp4)  → 单次 **0.0012 ms** × 28 层 = **0.035 ms** |
| Logits + Other | 0.321 | 0.6% | `generation_logits_gemm` (query_gemm, compute): GEMM 282×151936×1024 (float16)  → 单次 **0.3203 ms** × 1 层 = **0.320 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 577,536B  → 单次 **0.0004 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.205 | 0.4% | `generation_act_gate` (query_mem_op, memory): mem-op 5,197,824B  → 单次 **0.0039 ms** × 28 层 = **0.108 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 2,310,144B  → 单次 **0.0017 ms** × 28 层 = **0.048 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 2,310,144B  → 单次 **0.0017 ms** × 28 层 = **0.048 ms** |
| * GEMM | 0.148 | 0.3% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 282×6144×1024 (nvfp4)  → 单次 **0.0035 ms** × 28 层 = **0.097 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 282×1024×3072 (nvfp4)  → 单次 **0.0018 ms** × 28 层 = **0.050 ms** |
| **总计** | **50.003** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:50.00 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx_pro_6000` (SOL), BS=335, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 49.306 | 98.8% | `generation_attention` (query_generation_attention, memory): attn b=335 s=4176 n=16/n_kv=8 h=128  → 单次 **1.7577 ms** × 28 层 = **49.216 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 335×4096×1024 (nvfp4)  → 单次 **0.0021 ms** × 28 层 = **0.058 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 335×1024×2048 (nvfp4)  → 单次 **0.0011 ms** × 28 层 = **0.031 ms** |
| Logits + Other | 0.259 | 0.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 335×151936×1024 (float16)  → 单次 **0.2590 ms** × 1 层 = **0.259 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 686,080B  → 单次 **0.0004 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.204 | 0.4% | `generation_act_gate` (query_mem_op, memory): mem-op 6,174,720B  → 单次 **0.0039 ms** × 28 层 = **0.108 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 2,744,320B  → 单次 **0.0017 ms** × 28 层 = **0.048 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 2,744,320B  → 单次 **0.0017 ms** × 28 层 = **0.048 ms** |
| * GEMM | 0.130 | 0.3% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 335×6144×1024 (nvfp4)  → 单次 **0.0031 ms** × 28 层 = **0.086 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 335×1024×3072 (nvfp4)  → 单次 **0.0016 ms** × 28 层 = **0.045 ms** |
| **总计** | **49.900** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.90 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `vera_rubin` (SOL), BS=1261, TPOT=13.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.460 | 99.1% | `generation_attention` (query_generation_attention, memory): attn b=1261 s=4176 n=16/n_kv=8 h=128  → 单次 **0.4803 ms** × 28 层 = **13.448 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 1261×4096×1024 (nvfp4)  → 单次 **0.0003 ms** × 28 层 = **0.008 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 1261×1024×2048 (nvfp4)  → 单次 **0.0002 ms** × 28 层 = **0.004 ms** |
| Logits + Other | 0.045 | 0.3% | `generation_logits_gemm` (query_gemm, compute): GEMM 1261×151936×1024 (float16)  → 单次 **0.0448 ms** × 1 层 = **0.045 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,582,528B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.056 | 0.4% | `generation_act_gate` (query_mem_op, memory): mem-op 23,242,752B  → 单次 **0.0011 ms** × 28 层 = **0.030 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 10,330,112B  → 单次 **0.0005 ms** × 28 层 = **0.013 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 10,330,112B  → 单次 **0.0005 ms** × 28 层 = **0.013 ms** |
| * GEMM | 0.017 | 0.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1261×6144×1024 (nvfp4)  → 单次 **0.0004 ms** × 28 层 = **0.011 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1261×1024×3072 (nvfp4)  → 单次 **0.0002 ms** × 28 层 = **0.006 ms** |
| **总计** | **13.578** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:13.58 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20` (SOL), BS=78, TPOT=35.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.103 | 99.1% | `generation_attention` (query_generation_attention, memory): attn b=78 s=32176 n=16/n_kv=8 h=128  → 单次 **1.2503 ms** × 28 层 = **35.010 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 78×4096×1024 (fp8)  → 单次 **0.0022 ms** × 28 层 = **0.062 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 78×1024×2048 (fp8)  → 单次 **0.0011 ms** × 28 层 = **0.031 ms** |
| Logits + Other | 0.164 | 0.5% | `generation_logits_gemm` (query_gemm, compute): GEMM 78×151936×1024 (float16)  → 单次 **0.1640 ms** × 1 层 = **0.164 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 159,744B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.019 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 1,437,696B  → 单次 **0.0004 ms** × 28 层 = **0.010 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 638,976B  → 单次 **0.0002 ms** × 28 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 638,976B  → 单次 **0.0002 ms** × 28 层 = **0.004 ms** |
| * GEMM | 0.139 | 0.4% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 78×6144×1024 (fp8)  → 单次 **0.0033 ms** × 28 层 = **0.093 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 78×1024×3072 (fp8)  → 单次 **0.0017 ms** × 28 层 = **0.046 ms** |
| **总计** | **35.424** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:35.42 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20_96gb` (SOL), BS=52, TPOT=23.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.402 | 99.1% | `generation_attention` (query_generation_attention, memory): attn b=52 s=32176 n=16/n_kv=8 h=128  → 单次 **0.8336 ms** × 28 层 = **23.340 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 52×4096×1024 (fp8)  → 单次 **0.0015 ms** × 28 层 = **0.041 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 52×1024×2048 (fp8)  → 单次 **0.0007 ms** × 28 层 = **0.021 ms** |
| Logits + Other | 0.109 | 0.5% | `generation_logits_gemm` (query_gemm, compute): GEMM 52×151936×1024 (float16)  → 单次 **0.1093 ms** × 1 层 = **0.109 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 106,496B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.012 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 958,464B  → 单次 **0.0002 ms** × 28 层 = **0.007 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 425,984B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 425,984B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms** |
| * GEMM | 0.093 | 0.4% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 52×6144×1024 (fp8)  → 单次 **0.0022 ms** × 28 层 = **0.062 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 52×1024×3072 (fp8)  → 单次 **0.0011 ms** × 28 层 = **0.031 ms** |
| **总计** | **23.616** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.62 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b200_sxm` (SOL), BS=101, TPOT=23.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.247 | 99.7% | `generation_attention` (query_generation_attention, memory): attn b=101 s=32176 n=16/n_kv=8 h=128  → 单次 **0.8298 ms** × 28 层 = **23.233 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 101×4096×1024 (nvfp4)  → 单次 **0.0003 ms** × 28 层 = **0.009 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 101×1024×2048 (nvfp4)  → 单次 **0.0002 ms** × 28 层 = **0.005 ms** |
| Logits + Other | 0.043 | 0.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 101×151936×1024 (float16)  → 单次 **0.0428 ms** × 1 层 = **0.043 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 206,848B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.012 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 1,861,632B  → 单次 **0.0002 ms** × 28 层 = **0.007 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 827,392B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 827,392B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms** |
| * GEMM | 0.021 | 0.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 101×6144×1024 (nvfp4)  → 单次 **0.0005 ms** × 28 层 = **0.014 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 101×1024×3072 (nvfp4)  → 单次 **0.0003 ms** × 28 层 = **0.007 ms** |
| **总计** | **23.323** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.32 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b300_sxm` (SOL), BS=164, TPOT=37.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.740 | 99.8% | `generation_attention` (query_generation_attention, memory): attn b=164 s=32176 n=16/n_kv=8 h=128  → 单次 **1.3473 ms** × 28 层 = **37.725 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 164×4096×1024 (nvfp4)  → 单次 **0.0004 ms** × 28 层 = **0.010 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 164×1024×2048 (nvfp4)  → 单次 **0.0002 ms** × 28 层 = **0.005 ms** |
| Logits + Other | 0.045 | 0.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 164×151936×1024 (float16)  → 单次 **0.0452 ms** × 1 层 = **0.045 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 335,872B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.020 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 3,022,848B  → 单次 **0.0004 ms** × 28 层 = **0.011 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 1,343,488B  → 单次 **0.0002 ms** × 28 层 = **0.005 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,343,488B  → 单次 **0.0002 ms** × 28 层 = **0.005 ms** |
| * GEMM | 0.022 | 0.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 164×6144×1024 (nvfp4)  → 单次 **0.0005 ms** × 28 层 = **0.015 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 164×1024×3072 (nvfp4)  → 单次 **0.0003 ms** × 28 层 = **0.008 ms** |
| **总计** | **37.828** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:37.83 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb200` (SOL), BS=104, TPOT=24.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.937 | 99.7% | `generation_attention` (query_generation_attention, memory): attn b=104 s=32176 n=16/n_kv=8 h=128  → 单次 **0.8544 ms** × 28 层 = **23.923 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 104×4096×1024 (nvfp4)  → 单次 **0.0003 ms** × 28 层 = **0.009 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 104×1024×2048 (nvfp4)  → 单次 **0.0002 ms** × 28 层 = **0.005 ms** |
| Logits + Other | 0.043 | 0.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 104×151936×1024 (float16)  → 单次 **0.0429 ms** × 1 层 = **0.043 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 212,992B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.013 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 1,916,928B  → 单次 **0.0002 ms** × 28 层 = **0.007 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 851,968B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 851,968B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms** |
| * GEMM | 0.021 | 0.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 104×6144×1024 (nvfp4)  → 单次 **0.0005 ms** × 28 层 = **0.014 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 104×1024×3072 (nvfp4)  → 单次 **0.0003 ms** × 28 层 = **0.007 ms** |
| **总计** | **24.014** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:24.01 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb300` (SOL), BS=158, TPOT=36.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 36.360 | 99.8% | `generation_attention` (query_generation_attention, memory): attn b=158 s=32176 n=16/n_kv=8 h=128  → 单次 **1.2980 ms** × 28 层 = **36.345 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 158×4096×1024 (nvfp4)  → 单次 **0.0004 ms** × 28 层 = **0.010 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 158×1024×2048 (nvfp4)  → 单次 **0.0002 ms** × 28 层 = **0.005 ms** |
| Logits + Other | 0.045 | 0.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 158×151936×1024 (float16)  → 单次 **0.0449 ms** × 1 层 = **0.045 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 323,584B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.019 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 2,912,256B  → 单次 **0.0004 ms** × 28 层 = **0.010 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 1,294,336B  → 单次 **0.0002 ms** × 28 层 = **0.005 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,294,336B  → 单次 **0.0002 ms** × 28 层 = **0.005 ms** |
| * GEMM | 0.022 | 0.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 158×6144×1024 (nvfp4)  → 单次 **0.0005 ms** × 28 层 = **0.015 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 158×1024×3072 (nvfp4)  → 单次 **0.0003 ms** × 28 层 = **0.007 ms** |
| **总计** | **36.446** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:36.45 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h100_sxm` (SOL), BS=43, TPOT=23.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.677 | 99.2% | `generation_attention` (query_generation_attention, memory): attn b=43 s=32176 n=16/n_kv=8 h=128  → 单次 **0.8436 ms** × 28 层 = **23.621 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 43×4096×1024 (fp8)  → 单次 **0.0013 ms** × 28 层 = **0.037 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 43×1024×2048 (fp8)  → 单次 **0.0007 ms** × 28 层 = **0.019 ms** |
| Logits + Other | 0.097 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 43×151936×1024 (float16)  → 单次 **0.0968 ms** × 1 层 = **0.097 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 88,064B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.013 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 792,576B  → 单次 **0.0002 ms** × 28 层 = **0.007 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 352,256B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 352,256B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms** |
| * GEMM | 0.083 | 0.3% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 43×6144×1024 (fp8)  → 单次 **0.0020 ms** × 28 层 = **0.055 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 43×1024×3072 (fp8)  → 单次 **0.0010 ms** × 28 层 = **0.028 ms** |
| **总计** | **23.869** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.87 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h800_sxm` (SOL), BS=43, TPOT=23.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.677 | 99.2% | `generation_attention` (query_generation_attention, memory): attn b=43 s=32176 n=16/n_kv=8 h=128  → 单次 **0.8436 ms** × 28 层 = **23.621 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 43×4096×1024 (fp8)  → 单次 **0.0013 ms** × 28 层 = **0.037 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 43×1024×2048 (fp8)  → 单次 **0.0007 ms** × 28 层 = **0.019 ms** |
| Logits + Other | 0.097 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 43×151936×1024 (float16)  → 单次 **0.0968 ms** × 1 层 = **0.097 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 88,064B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.013 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 792,576B  → 单次 **0.0002 ms** × 28 层 = **0.007 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 352,256B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 352,256B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms** |
| * GEMM | 0.083 | 0.3% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 43×6144×1024 (fp8)  → 单次 **0.0020 ms** × 28 层 = **0.055 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 43×1024×3072 (fp8)  → 单次 **0.0010 ms** × 28 层 = **0.028 ms** |
| **总计** | **23.869** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.87 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ascend_950pr` (SOL), BS=43, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 49.522 | 99.3% | `generation_attention` (query_generation_attention, memory): attn b=43 s=32176 n=16/n_kv=8 h=128  → 单次 **1.7663 ms** × 28 层 = **49.457 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 43×4096×1024 (nvfp4)  → 单次 **0.0016 ms** × 28 层 = **0.043 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 43×1024×2048 (nvfp4)  → 单次 **0.0008 ms** × 28 层 = **0.022 ms** |
| Logits + Other | 0.203 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 43×151936×1024 (float16)  → 单次 **0.2027 ms** × 1 层 = **0.203 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 88,064B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.026 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 792,576B  → 单次 **0.0005 ms** × 28 层 = **0.014 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 352,256B  → 单次 **0.0002 ms** × 28 层 = **0.006 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 352,256B  → 单次 **0.0002 ms** × 28 层 = **0.006 ms** |
| * GEMM | 0.098 | 0.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 43×6144×1024 (nvfp4)  → 单次 **0.0023 ms** × 28 层 = **0.065 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 43×1024×3072 (nvfp4)  → 单次 **0.0012 ms** × 28 层 = **0.033 ms** |
| **总计** | **49.849** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.85 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h200_sxm` (SOL), BS=78, TPOT=30.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.945 | 99.5% | `generation_attention` (query_generation_attention, memory): attn b=78 s=32176 n=16/n_kv=8 h=128  → 单次 **1.0680 ms** × 28 层 = **29.904 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 78×4096×1024 (fp8)  → 单次 **0.0010 ms** × 28 层 = **0.027 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 78×1024×2048 (fp8)  → 单次 **0.0005 ms** × 28 层 = **0.014 ms** |
| Logits + Other | 0.070 | 0.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 78×151936×1024 (float16)  → 单次 **0.0698 ms** × 1 层 = **0.070 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 159,744B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.016 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 1,437,696B  → 单次 **0.0003 ms** × 28 层 = **0.008 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 638,976B  → 单次 **0.0001 ms** × 28 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 638,976B  → 单次 **0.0001 ms** × 28 层 = **0.004 ms** |
| * GEMM | 0.060 | 0.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 78×6144×1024 (fp8)  → 单次 **0.0014 ms** × 28 层 = **0.040 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 78×1024×3072 (fp8)  → 单次 **0.0007 ms** × 28 层 = **0.020 ms** |
| **总计** | **30.090** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.09 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `l20` (SOL), BS=23, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 49.198 | 98.6% | `generation_attention` (query_generation_attention, memory): attn b=23 s=32176 n=16/n_kv=8 h=128  → 单次 **1.7496 ms** × 28 层 = **48.988 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 23×4096×1024 (fp8)  → 单次 **0.0050 ms** × 28 层 = **0.140 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 23×1024×2048 (fp8)  → 单次 **0.0025 ms** × 28 层 = **0.070 ms** |
| Logits + Other | 0.368 | 0.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 23×151936×1024 (float16)  → 单次 **0.3683 ms** × 1 层 = **0.368 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 47,104B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.026 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 423,936B  → 单次 **0.0005 ms** × 28 层 = **0.014 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 188,416B  → 单次 **0.0002 ms** × 28 层 = **0.006 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 188,416B  → 单次 **0.0002 ms** × 28 层 = **0.006 ms** |
| * GEMM | 0.314 | 0.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 23×6144×1024 (fp8)  → 单次 **0.0075 ms** × 28 层 = **0.209 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 23×1024×3072 (fp8)  → 单次 **0.0037 ms** × 28 层 = **0.105 ms** |
| **总计** | **49.907** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.91 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi308x` (SOL), BS=108, TPOT=37.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.593 | 99.1% | `generation_attention` (query_generation_attention, memory): attn b=108 s=32176 n=16/n_kv=8 h=128  → 单次 **1.3393 ms** × 28 层 = **37.500 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 108×4096×1024 (fp8)  → 单次 **0.0022 ms** × 28 层 = **0.062 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 108×1024×2048 (fp8)  → 单次 **0.0011 ms** × 28 层 = **0.031 ms** |
| Logits + Other | 0.166 | 0.4% | `generation_logits_gemm` (query_gemm, compute): GEMM 108×151936×1024 (float16)  → 单次 **0.1655 ms** × 1 层 = **0.166 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 221,184B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.020 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 1,990,656B  → 单次 **0.0004 ms** × 28 层 = **0.011 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 884,736B  → 单次 **0.0002 ms** × 28 层 = **0.005 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 884,736B  → 单次 **0.0002 ms** × 28 层 = **0.005 ms** |
| * GEMM | 0.141 | 0.4% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 108×6144×1024 (fp8)  → 单次 **0.0033 ms** × 28 层 = **0.094 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 108×1024×3072 (fp8)  → 单次 **0.0017 ms** × 28 层 = **0.047 ms** |
| **总计** | **37.919** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:37.92 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi355x` (SOL), BS=164, TPOT=37.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.740 | 99.8% | `generation_attention` (query_generation_attention, memory): attn b=164 s=32176 n=16/n_kv=8 h=128  → 单次 **1.3473 ms** × 28 层 = **37.725 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 164×4096×1024 (nvfp4)  → 单次 **0.0004 ms** × 28 层 = **0.010 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 164×1024×2048 (nvfp4)  → 单次 **0.0002 ms** × 28 层 = **0.005 ms** |
| Logits + Other | 0.045 | 0.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 164×151936×1024 (float16)  → 单次 **0.0452 ms** × 1 层 = **0.045 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 335,872B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.020 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 3,022,848B  → 单次 **0.0004 ms** × 28 层 = **0.011 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 1,343,488B  → 单次 **0.0002 ms** × 28 层 = **0.005 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,343,488B  → 单次 **0.0002 ms** × 28 层 = **0.005 ms** |
| * GEMM | 0.022 | 0.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 164×6144×1024 (nvfp4)  → 单次 **0.0005 ms** × 28 层 = **0.015 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 164×1024×3072 (nvfp4)  → 单次 **0.0003 ms** × 28 层 = **0.008 ms** |
| **总计** | **37.828** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:37.83 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090` (SOL), BS=10, TPOT=19.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18.434 | 96.9% | `generation_attention` (query_generation_attention, memory): attn b=10 s=32176 n=16/n_kv=8 h=128  → 单次 **0.6520 ms** × 28 层 = **18.256 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 10×4096×1024 (fp8)  → 单次 **0.0042 ms** × 28 层 = **0.118 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 10×1024×2048 (fp8)  → 单次 **0.0021 ms** × 28 层 = **0.059 ms** |
| Logits + Other | 0.312 | 1.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 10×151936×1024 (float16)  → 单次 **0.3117 ms** × 1 层 = **0.312 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 20,480B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.010 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 184,320B  → 单次 **0.0002 ms** × 28 层 = **0.005 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 81,920B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 81,920B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms** |
| * GEMM | 0.265 | 1.4% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 10×6144×1024 (fp8)  → 单次 **0.0063 ms** × 28 层 = **0.177 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 10×1024×3072 (fp8)  → 单次 **0.0032 ms** × 28 层 = **0.089 ms** |
| **总计** | **19.020** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:19.02 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090_48gb` (SOL), BS=24, TPOT=44.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 43.996 | 98.6% | `generation_attention` (query_generation_attention, memory): attn b=24 s=32176 n=16/n_kv=8 h=128  → 单次 **1.5648 ms** × 28 层 = **43.816 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 24×4096×1024 (fp8)  → 单次 **0.0043 ms** × 28 层 = **0.120 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 24×1024×2048 (fp8)  → 单次 **0.0022 ms** × 28 层 = **0.060 ms** |
| Logits + Other | 0.316 | 0.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 24×151936×1024 (float16)  → 单次 **0.3160 ms** × 1 层 = **0.316 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.023 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 442,368B  → 单次 **0.0004 ms** × 28 层 = **0.012 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 196,608B  → 单次 **0.0002 ms** × 28 层 = **0.005 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 196,608B  → 单次 **0.0002 ms** × 28 层 = **0.005 ms** |
| * GEMM | 0.270 | 0.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 24×6144×1024 (fp8)  → 单次 **0.0064 ms** × 28 层 = **0.180 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 24×1024×3072 (fp8)  → 单次 **0.0032 ms** × 28 层 = **0.090 ms** |
| **总计** | **44.605** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:44.60 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx5090` (SOL), BS=15, TPOT=15.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.392 | 98.3% | `generation_attention` (query_generation_attention, memory): attn b=15 s=32176 n=16/n_kv=8 h=128  → 单次 **0.5477 ms** × 28 层 = **15.335 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 15×4096×1024 (nvfp4)  → 单次 **0.0013 ms** × 28 层 = **0.037 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 15×1024×2048 (nvfp4)  → 单次 **0.0007 ms** × 28 层 = **0.019 ms** |
| Logits + Other | 0.175 | 1.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 15×151936×1024 (float16)  → 单次 **0.1754 ms** × 1 层 = **0.175 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 30,720B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.008 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 276,480B  → 单次 **0.0002 ms** × 28 层 = **0.004 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 122,880B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 122,880B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms** |
| * GEMM | 0.084 | 0.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 15×6144×1024 (nvfp4)  → 单次 **0.0020 ms** × 28 层 = **0.056 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 15×1024×3072 (nvfp4)  → 单次 **0.0010 ms** × 28 层 = **0.028 ms** |
| **总计** | **15.659** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:15.66 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_5000` (SOL), BS=36, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 49.370 | 99.2% | `generation_attention` (query_generation_attention, memory): attn b=36 s=32176 n=16/n_kv=8 h=128  → 单次 **1.7604 ms** × 28 层 = **49.293 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 36×4096×1024 (nvfp4)  → 单次 **0.0018 ms** × 28 层 = **0.051 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 36×1024×2048 (nvfp4)  → 单次 **0.0009 ms** × 28 层 = **0.026 ms** |
| Logits + Other | 0.240 | 0.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 36×151936×1024 (float16)  → 单次 **0.2397 ms** × 1 层 = **0.240 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 73,728B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.026 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 663,552B  → 单次 **0.0005 ms** × 28 层 = **0.014 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 294,912B  → 单次 **0.0002 ms** × 28 层 = **0.006 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 294,912B  → 单次 **0.0002 ms** × 28 层 = **0.006 ms** |
| * GEMM | 0.115 | 0.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 36×6144×1024 (nvfp4)  → 单次 **0.0027 ms** × 28 层 = **0.077 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 36×1024×3072 (nvfp4)  → 单次 **0.0014 ms** × 28 层 = **0.039 ms** |
| **总计** | **49.751** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.75 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_6000` (SOL), BS=43, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 49.615 | 99.3% | `generation_attention` (query_generation_attention, memory): attn b=43 s=32176 n=16/n_kv=8 h=128  → 单次 **1.7696 ms** × 28 层 = **49.550 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 43×4096×1024 (nvfp4)  → 单次 **0.0016 ms** × 28 层 = **0.044 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 43×1024×2048 (nvfp4)  → 单次 **0.0008 ms** × 28 层 = **0.022 ms** |
| Logits + Other | 0.203 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 43×151936×1024 (float16)  → 单次 **0.2031 ms** × 1 层 = **0.203 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 88,064B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.026 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 792,576B  → 单次 **0.0005 ms** × 28 层 = **0.014 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 352,256B  → 单次 **0.0002 ms** × 28 层 = **0.006 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 352,256B  → 单次 **0.0002 ms** × 28 层 = **0.006 ms** |
| * GEMM | 0.098 | 0.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 43×6144×1024 (nvfp4)  → 单次 **0.0023 ms** × 28 层 = **0.065 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 43×1024×3072 (nvfp4)  → 单次 **0.0012 ms** × 28 层 = **0.033 ms** |
| **总计** | **49.943** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.94 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `vera_rubin` (SOL), BS=164, TPOT=13.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.724 | 99.8% | `generation_attention` (query_generation_attention, memory): attn b=164 s=32176 n=16/n_kv=8 h=128  → 单次 **0.4899 ms** × 28 层 = **13.718 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 164×4096×1024 (nvfp4)  → 单次 **0.0001 ms** × 28 层 = **0.004 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 164×1024×2048 (nvfp4)  → 单次 **0.0001 ms** × 28 层 = **0.002 ms** |
| Logits + Other | 0.016 | 0.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 164×151936×1024 (float16)  → 单次 **0.0164 ms** × 1 层 = **0.016 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 335,872B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.007 | 0.1% | `generation_act_gate` (query_mem_op, memory): mem-op 3,022,848B  → 单次 **0.0001 ms** × 28 层 = **0.004 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 1,343,488B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,343,488B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms** |
| * GEMM | 0.008 | 0.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 164×6144×1024 (nvfp4)  → 单次 **0.0002 ms** × 28 层 = **0.005 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 164×1024×3072 (nvfp4)  → 单次 **0.0001 ms** × 28 层 = **0.003 ms** |
| **总计** | **13.756** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:13.76 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20` (SOL), BS=39, TPOT=35.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.006 | 99.5% | `generation_attention` (query_generation_attention, memory): attn b=39 s=64176 n=16/n_kv=8 h=128  → 单次 **1.2486 ms** × 28 层 = **34.960 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 39×4096×1024 (fp8)  → 单次 **0.0011 ms** × 28 层 = **0.031 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 39×1024×2048 (fp8)  → 单次 **0.0006 ms** × 28 层 = **0.015 ms** |
| Logits + Other | 0.082 | 0.2% | `generation_logits_gemm` (query_gemm, compute): GEMM 39×151936×1024 (float16)  → 单次 **0.0820 ms** × 1 层 = **0.082 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 79,872B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.009 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 718,848B  → 单次 **0.0002 ms** × 28 层 = **0.005 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 319,488B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 319,488B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms** |
| * GEMM | 0.070 | 0.2% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 39×6144×1024 (fp8)  → 单次 **0.0017 ms** × 28 层 = **0.046 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 39×1024×3072 (fp8)  → 单次 **0.0008 ms** × 28 层 = **0.023 ms** |
| **总计** | **35.167** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:35.17 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20_96gb` (SOL), BS=26, TPOT=23.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.351 | 99.4% | `generation_attention` (query_generation_attention, memory): attn b=26 s=64176 n=16/n_kv=8 h=128  → 单次 **0.8324 ms** × 28 层 = **23.307 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 26×4096×1024 (fp8)  → 单次 **0.0011 ms** × 28 层 = **0.030 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 26×1024×2048 (fp8)  → 单次 **0.0005 ms** × 28 层 = **0.015 ms** |
| Logits + Other | 0.078 | 0.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 26×151936×1024 (float16)  → 单次 **0.0778 ms** × 1 层 = **0.078 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 53,248B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.006 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 479,232B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 212,992B  → 单次 **0.0001 ms** × 28 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 212,992B  → 单次 **0.0001 ms** × 28 层 = **0.001 ms** |
| * GEMM | 0.066 | 0.3% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 26×6144×1024 (fp8)  → 单次 **0.0016 ms** × 28 层 = **0.044 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 26×1024×3072 (fp8)  → 单次 **0.0008 ms** × 28 层 = **0.022 ms** |
| **总计** | **23.501** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.50 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b200_sxm` (SOL), BS=51, TPOT=23.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.443 | 99.7% | `generation_attention` (query_generation_attention, memory): attn b=51 s=64176 n=16/n_kv=8 h=128  → 单次 **0.8368 ms** × 28 层 = **23.430 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 51×4096×1024 (nvfp4)  → 单次 **0.0003 ms** × 28 层 = **0.009 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 51×1024×2048 (nvfp4)  → 单次 **0.0002 ms** × 28 层 = **0.004 ms** |
| Logits + Other | 0.041 | 0.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 51×151936×1024 (float16)  → 单次 **0.0408 ms** × 1 层 = **0.041 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 104,448B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.006 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 940,032B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 417,792B  → 单次 **0.0001 ms** × 28 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 417,792B  → 单次 **0.0001 ms** × 28 层 = **0.001 ms** |
| * GEMM | 0.020 | 0.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 51×6144×1024 (nvfp4)  → 单次 **0.0005 ms** × 28 层 = **0.013 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 51×1024×3072 (nvfp4)  → 单次 **0.0002 ms** × 28 层 = **0.007 ms** |
| **总计** | **23.510** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.51 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b300_sxm` (SOL), BS=82, TPOT=37.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.685 | 99.8% | `generation_attention` (query_generation_attention, memory): attn b=82 s=64176 n=16/n_kv=8 h=128  → 单次 **1.3454 ms** × 28 层 = **37.671 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 82×4096×1024 (nvfp4)  → 单次 **0.0003 ms** × 28 层 = **0.009 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 82×1024×2048 (nvfp4)  → 单次 **0.0002 ms** × 28 层 = **0.005 ms** |
| Logits + Other | 0.042 | 0.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 82×151936×1024 (float16)  → 单次 **0.0420 ms** × 1 层 = **0.042 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 167,936B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.010 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 1,511,424B  → 单次 **0.0002 ms** × 28 层 = **0.005 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 671,744B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 671,744B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms** |
| * GEMM | 0.020 | 0.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 82×6144×1024 (nvfp4)  → 单次 **0.0005 ms** × 28 层 = **0.014 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 82×1024×3072 (nvfp4)  → 单次 **0.0002 ms** × 28 层 = **0.007 ms** |
| **总计** | **37.758** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:37.76 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb200` (SOL), BS=52, TPOT=24.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.902 | 99.7% | `generation_attention` (query_generation_attention, memory): attn b=52 s=64176 n=16/n_kv=8 h=128  → 单次 **0.8532 ms** × 28 层 = **23.889 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 52×4096×1024 (nvfp4)  → 单次 **0.0003 ms** × 28 层 = **0.009 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 52×1024×2048 (nvfp4)  → 单次 **0.0002 ms** × 28 层 = **0.004 ms** |
| Logits + Other | 0.041 | 0.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 52×151936×1024 (float16)  → 单次 **0.0409 ms** × 1 层 = **0.041 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 106,496B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.006 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 958,464B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 425,984B  → 单次 **0.0001 ms** × 28 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 425,984B  → 单次 **0.0001 ms** × 28 层 = **0.001 ms** |
| * GEMM | 0.020 | 0.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 52×6144×1024 (nvfp4)  → 单次 **0.0005 ms** × 28 层 = **0.013 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 52×1024×3072 (nvfp4)  → 单次 **0.0002 ms** × 28 层 = **0.007 ms** |
| **总计** | **23.969** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.97 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb300` (SOL), BS=79, TPOT=36.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 36.307 | 99.8% | `generation_attention` (query_generation_attention, memory): attn b=79 s=64176 n=16/n_kv=8 h=128  → 单次 **1.2962 ms** × 28 层 = **36.293 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 79×4096×1024 (nvfp4)  → 单次 **0.0003 ms** × 28 层 = **0.009 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 79×1024×2048 (nvfp4)  → 单次 **0.0002 ms** × 28 层 = **0.005 ms** |
| Logits + Other | 0.042 | 0.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 79×151936×1024 (float16)  → 单次 **0.0419 ms** × 1 层 = **0.042 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 161,792B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.010 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 1,456,128B  → 单次 **0.0002 ms** × 28 层 = **0.005 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 647,168B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 647,168B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms** |
| * GEMM | 0.020 | 0.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 79×6144×1024 (nvfp4)  → 单次 **0.0005 ms** × 28 层 = **0.014 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 79×1024×3072 (nvfp4)  → 单次 **0.0002 ms** × 28 层 = **0.007 ms** |
| **总计** | **36.379** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:36.38 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h100_sxm` (SOL), BS=21, TPOT=23.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.093 | 99.2% | `generation_attention` (query_generation_attention, memory): attn b=21 s=64176 n=16/n_kv=8 h=128  → 单次 **0.8228 ms** × 28 层 = **23.039 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 21×4096×1024 (fp8)  → 单次 **0.0013 ms** × 28 层 = **0.036 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 21×1024×2048 (fp8)  → 单次 **0.0006 ms** × 28 层 = **0.018 ms** |
| Logits + Other | 0.095 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 21×151936×1024 (float16)  → 单次 **0.0948 ms** × 1 层 = **0.095 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 43,008B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.006 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 387,072B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0001 ms** × 28 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0001 ms** × 28 层 = **0.001 ms** |
| * GEMM | 0.081 | 0.3% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 21×6144×1024 (fp8)  → 单次 **0.0019 ms** × 28 层 = **0.054 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 21×1024×3072 (fp8)  → 单次 **0.0010 ms** × 28 层 = **0.027 ms** |
| **总计** | **23.275** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.27 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h800_sxm` (SOL), BS=21, TPOT=23.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.093 | 99.2% | `generation_attention` (query_generation_attention, memory): attn b=21 s=64176 n=16/n_kv=8 h=128  → 单次 **0.8228 ms** × 28 层 = **23.039 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 21×4096×1024 (fp8)  → 单次 **0.0013 ms** × 28 层 = **0.036 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 21×1024×2048 (fp8)  → 单次 **0.0006 ms** × 28 层 = **0.018 ms** |
| Logits + Other | 0.095 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 21×151936×1024 (float16)  → 单次 **0.0948 ms** × 1 层 = **0.095 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 43,008B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.006 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 387,072B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0001 ms** × 28 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0001 ms** × 28 层 = **0.001 ms** |
| * GEMM | 0.081 | 0.3% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 21×6144×1024 (fp8)  → 单次 **0.0019 ms** × 28 层 = **0.054 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 21×1024×3072 (fp8)  → 单次 **0.0010 ms** × 28 层 = **0.027 ms** |
| **总计** | **23.275** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.27 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ascend_950pr` (SOL), BS=21, TPOT=48.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 48.301 | 99.4% | `generation_attention` (query_generation_attention, memory): attn b=21 s=64176 n=16/n_kv=8 h=128  → 单次 **1.7228 ms** × 28 层 = **48.238 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 21×4096×1024 (nvfp4)  → 单次 **0.0015 ms** × 28 层 = **0.042 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 21×1024×2048 (nvfp4)  → 单次 **0.0008 ms** × 28 层 = **0.021 ms** |
| Logits + Other | 0.199 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 21×151936×1024 (float16)  → 单次 **0.1985 ms** × 1 层 = **0.198 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 43,008B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.013 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 387,072B  → 单次 **0.0002 ms** × 28 层 = **0.007 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms** |
| * GEMM | 0.095 | 0.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 21×6144×1024 (nvfp4)  → 单次 **0.0023 ms** × 28 层 = **0.063 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 21×1024×3072 (nvfp4)  → 单次 **0.0011 ms** × 28 层 = **0.032 ms** |
| **总计** | **48.608** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.61 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h200_sxm` (SOL), BS=39, TPOT=30.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.900 | 99.6% | `generation_attention` (query_generation_attention, memory): attn b=39 s=64176 n=16/n_kv=8 h=128  → 单次 **1.0665 ms** × 28 层 = **29.862 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 39×4096×1024 (fp8)  → 单次 **0.0009 ms** × 28 层 = **0.026 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 39×1024×2048 (fp8)  → 单次 **0.0005 ms** × 28 层 = **0.013 ms** |
| Logits + Other | 0.067 | 0.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 39×151936×1024 (float16)  → 单次 **0.0673 ms** × 1 层 = **0.067 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 79,872B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.008 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 718,848B  → 单次 **0.0001 ms** × 28 层 = **0.004 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 319,488B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 319,488B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms** |
| * GEMM | 0.058 | 0.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 39×6144×1024 (fp8)  → 单次 **0.0014 ms** × 28 层 = **0.038 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 39×1024×3072 (fp8)  → 单次 **0.0007 ms** × 28 层 = **0.019 ms** |
| **总计** | **30.033** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.03 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `l20` (SOL), BS=11, TPOT=47.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 46.998 | 98.6% | `generation_attention` (query_generation_attention, memory): attn b=11 s=64176 n=16/n_kv=8 h=128  → 单次 **1.6711 ms** × 28 层 = **46.792 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 11×4096×1024 (fp8)  → 单次 **0.0049 ms** × 28 层 = **0.138 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 11×1024×2048 (fp8)  → 单次 **0.0025 ms** × 28 层 = **0.069 ms** |
| Logits + Other | 0.364 | 0.8% | `generation_logits_gemm` (query_gemm, memory): GEMM 11×151936×1024 (float16)  → 单次 **0.3640 ms** × 1 层 = **0.364 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 22,528B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.012 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 202,752B  → 单次 **0.0002 ms** × 28 层 = **0.007 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 90,112B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 90,112B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms** |
| * GEMM | 0.310 | 0.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 11×6144×1024 (fp8)  → 单次 **0.0074 ms** × 28 层 = **0.206 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 11×1024×3072 (fp8)  → 单次 **0.0037 ms** × 28 层 = **0.103 ms** |
| **总计** | **47.685** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:47.68 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi308x` (SOL), BS=54, TPOT=37.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.493 | 99.6% | `generation_attention` (query_generation_attention, memory): attn b=54 s=64176 n=16/n_kv=8 h=128  → 单次 **1.3374 ms** × 28 层 = **37.446 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 54×4096×1024 (fp8)  → 单次 **0.0011 ms** × 28 层 = **0.031 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 54×1024×2048 (fp8)  → 单次 **0.0006 ms** × 28 层 = **0.016 ms** |
| Logits + Other | 0.083 | 0.2% | `generation_logits_gemm` (query_gemm, compute): GEMM 54×151936×1024 (float16)  → 单次 **0.0828 ms** × 1 层 = **0.083 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 110,592B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.010 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 995,328B  → 单次 **0.0002 ms** × 28 层 = **0.005 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 442,368B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 442,368B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms** |
| * GEMM | 0.070 | 0.2% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 54×6144×1024 (fp8)  → 单次 **0.0017 ms** × 28 层 = **0.047 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 54×1024×3072 (fp8)  → 单次 **0.0008 ms** × 28 层 = **0.023 ms** |
| **总计** | **37.656** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:37.66 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi355x` (SOL), BS=82, TPOT=37.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.685 | 99.8% | `generation_attention` (query_generation_attention, memory): attn b=82 s=64176 n=16/n_kv=8 h=128  → 单次 **1.3454 ms** × 28 层 = **37.671 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 82×4096×1024 (nvfp4)  → 单次 **0.0003 ms** × 28 层 = **0.009 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 82×1024×2048 (nvfp4)  → 单次 **0.0002 ms** × 28 层 = **0.005 ms** |
| Logits + Other | 0.042 | 0.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 82×151936×1024 (float16)  → 单次 **0.0420 ms** × 1 层 = **0.042 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 167,936B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.010 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 1,511,424B  → 单次 **0.0002 ms** × 28 层 = **0.005 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 671,744B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 671,744B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms** |
| * GEMM | 0.020 | 0.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 82×6144×1024 (nvfp4)  → 单次 **0.0005 ms** × 28 层 = **0.014 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 82×1024×3072 (nvfp4)  → 单次 **0.0002 ms** × 28 层 = **0.007 ms** |
| **总计** | **37.758** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:37.76 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090` (SOL), BS=5, TPOT=19.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18.406 | 97.0% | `generation_attention` (query_generation_attention, memory): attn b=5 s=64176 n=16/n_kv=8 h=128  → 单次 **0.6511 ms** × 28 层 = **18.230 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 5×4096×1024 (fp8)  → 单次 **0.0042 ms** × 28 层 = **0.117 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 5×1024×2048 (fp8)  → 单次 **0.0021 ms** × 28 层 = **0.059 ms** |
| Logits + Other | 0.310 | 1.6% | `generation_logits_gemm` (query_gemm, memory): GEMM 5×151936×1024 (float16)  → 单次 **0.3102 ms** × 1 层 = **0.310 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 10,240B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 92,160B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 40,960B  → 单次 **0.0000 ms** × 28 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 40,960B  → 单次 **0.0000 ms** × 28 层 = **0.001 ms** |
| * GEMM | 0.264 | 1.4% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 5×6144×1024 (fp8)  → 单次 **0.0063 ms** × 28 层 = **0.176 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 5×1024×3072 (fp8)  → 单次 **0.0031 ms** × 28 层 = **0.088 ms** |
| **总计** | **18.985** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:18.99 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090_48gb` (SOL), BS=12, TPOT=44.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 43.931 | 98.7% | `generation_attention` (query_generation_attention, memory): attn b=12 s=64176 n=16/n_kv=8 h=128  → 单次 **1.5626 ms** × 28 层 = **43.753 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 12×4096×1024 (fp8)  → 单次 **0.0042 ms** × 28 层 = **0.118 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 12×1024×2048 (fp8)  → 单次 **0.0021 ms** × 28 层 = **0.059 ms** |
| Logits + Other | 0.312 | 0.7% | `generation_logits_gemm` (query_gemm, memory): GEMM 12×151936×1024 (float16)  → 单次 **0.3123 ms** × 1 层 = **0.312 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 24,576B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.012 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 221,184B  → 单次 **0.0002 ms** × 28 层 = **0.006 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 98,304B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 98,304B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms** |
| * GEMM | 0.266 | 0.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 12×6144×1024 (fp8)  → 单次 **0.0063 ms** × 28 层 = **0.177 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 12×1024×3072 (fp8)  → 单次 **0.0032 ms** × 28 层 = **0.089 ms** |
| **总计** | **44.520** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:44.52 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx5090` (SOL), BS=7, TPOT=14.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.348 | 98.2% | `generation_attention` (query_generation_attention, memory): attn b=7 s=64176 n=16/n_kv=8 h=128  → 单次 **0.5105 ms** × 28 层 = **14.293 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 7×4096×1024 (nvfp4)  → 单次 **0.0013 ms** × 28 层 = **0.037 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 7×1024×2048 (nvfp4)  → 单次 **0.0007 ms** × 28 层 = **0.019 ms** |
| Logits + Other | 0.174 | 1.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 7×151936×1024 (float16)  → 单次 **0.1741 ms** × 1 层 = **0.174 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.004 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 129,024B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 28 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 28 层 = **0.001 ms** |
| * GEMM | 0.083 | 0.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 7×6144×1024 (nvfp4)  → 单次 **0.0020 ms** × 28 层 = **0.055 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 7×1024×3072 (nvfp4)  → 单次 **0.0010 ms** × 28 层 = **0.028 ms** |
| **总计** | **14.609** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:14.61 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_5000` (SOL), BS=18, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 49.298 | 99.3% | `generation_attention` (query_generation_attention, memory): attn b=18 s=64176 n=16/n_kv=8 h=128  → 单次 **1.7579 ms** × 28 层 = **49.222 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 18×4096×1024 (nvfp4)  → 单次 **0.0018 ms** × 28 层 = **0.050 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 18×1024×2048 (nvfp4)  → 单次 **0.0009 ms** × 28 层 = **0.025 ms** |
| Logits + Other | 0.236 | 0.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 18×151936×1024 (float16)  → 单次 **0.2356 ms** × 1 层 = **0.236 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 36,864B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.013 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 331,776B  → 单次 **0.0002 ms** × 28 层 = **0.007 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 147,456B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 147,456B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms** |
| * GEMM | 0.113 | 0.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 18×6144×1024 (nvfp4)  → 单次 **0.0027 ms** × 28 层 = **0.075 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 18×1024×3072 (nvfp4)  → 单次 **0.0013 ms** × 28 层 = **0.038 ms** |
| **总计** | **49.659** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.66 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_6000` (SOL), BS=21, TPOT=48.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 48.392 | 99.4% | `generation_attention` (query_generation_attention, memory): attn b=21 s=64176 n=16/n_kv=8 h=128  → 单次 **1.7260 ms** × 28 层 = **48.328 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 21×4096×1024 (nvfp4)  → 单次 **0.0015 ms** × 28 层 = **0.042 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 21×1024×2048 (nvfp4)  → 单次 **0.0008 ms** × 28 层 = **0.021 ms** |
| Logits + Other | 0.199 | 0.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 21×151936×1024 (float16)  → 单次 **0.1989 ms** × 1 层 = **0.199 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 43,008B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.013 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 387,072B  → 单次 **0.0002 ms** × 28 层 = **0.007 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 172,032B  → 单次 **0.0001 ms** × 28 层 = **0.003 ms** |
| * GEMM | 0.095 | 0.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 21×6144×1024 (nvfp4)  → 单次 **0.0023 ms** × 28 层 = **0.064 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 21×1024×3072 (nvfp4)  → 单次 **0.0011 ms** × 28 层 = **0.032 ms** |
| **总计** | **48.699** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.70 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `vera_rubin` (SOL), BS=82, TPOT=13.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.704 | 99.8% | `generation_attention` (query_generation_attention, memory): attn b=82 s=64176 n=16/n_kv=8 h=128  → 单次 **0.4892 ms** × 28 层 = **13.699 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 82×4096×1024 (nvfp4)  → 单次 **0.0001 ms** × 28 层 = **0.003 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 82×1024×2048 (nvfp4)  → 单次 **0.0001 ms** × 28 层 = **0.002 ms** |
| Logits + Other | 0.015 | 0.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 82×151936×1024 (float16)  → 单次 **0.0153 ms** × 1 层 = **0.015 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 167,936B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.004 | 0.0% | `generation_act_gate` (query_mem_op, memory): mem-op 1,511,424B  → 单次 **0.0001 ms** × 28 层 = **0.002 ms**<br>`generation_add_norm_1` (query_mem_op, memory): mem-op 671,744B  → 单次 **0.0000 ms** × 28 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 671,744B  → 单次 **0.0000 ms** × 28 层 = **0.001 ms** |
| * GEMM | 0.007 | 0.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 82×6144×1024 (nvfp4)  → 单次 **0.0002 ms** × 28 层 = **0.005 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 82×1024×3072 (nvfp4)  → 单次 **0.0001 ms** × 28 层 = **0.002 ms** |
| **总计** | **13.730** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:13.73 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h20` (EMPIRICAL), BS=605, TPOT=48.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 44.457 | 92.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=605 s=4176 n=16/n_kv=8 h=128  → 单次 **1.5456 ms** × 28 层 = **43.276 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 605×4096×1024 (fp8)  → 单次 **0.0264 ms** × 28 层 = **0.740 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 605×1024×2048 (fp8)  → 单次 **0.0157 ms** × 28 层 = **0.440 ms** |
| Logits + Other | 1.593 | 3.3% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 605×151936×1024 (float16)  → 单次 **1.5900 ms** × 1 层 = **1.590 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.089): mem-op 1,239,040B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.432 | 0.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.42): mem-op 11,151,360B  → 单次 **0.0064 ms** × 28 层 = **0.179 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.27): mem-op 4,956,160B  → 单次 **0.0045 ms** × 28 层 = **0.126 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.27): mem-op 4,956,160B  → 单次 **0.0045 ms** × 28 层 = **0.126 ms** |
| * GEMM | 1.630 | 3.4% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 605×6144×1024 (fp8)  → 单次 **0.0371 ms** × 28 层 = **1.040 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 605×1024×3072 (fp8)  → 单次 **0.0211 ms** × 28 层 = **0.590 ms** |
| **总计** | **48.112** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.11 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h20_96gb` (EMPIRICAL), BS=404, TPOT=32.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.780 | 91.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=404 s=4176 n=16/n_kv=8 h=128  → 单次 **1.0321 ms** × 28 层 = **28.899 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 404×4096×1024 (fp8)  → 单次 **0.0193 ms** × 28 层 = **0.541 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 404×1024×2048 (fp8)  → 单次 **0.0122 ms** × 28 层 = **0.340 ms** |
| Logits + Other | 1.065 | 3.3% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 404×151936×1024 (float16)  → 单次 **1.0617 ms** × 1 层 = **1.062 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.062): mem-op 827,392B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.372 | 1.1% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.34): mem-op 7,446,528B  → 单次 **0.0053 ms** × 28 层 = **0.148 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.2): mem-op 3,309,568B  → 单次 **0.0040 ms** × 28 层 = **0.112 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.2): mem-op 3,309,568B  → 单次 **0.0040 ms** × 28 层 = **0.112 ms** |
| * GEMM | 1.182 | 3.6% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 404×6144×1024 (fp8)  → 单次 **0.0265 ms** × 28 层 = **0.741 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 404×1024×3072 (fp8)  → 单次 **0.0157 ms** × 28 层 = **0.441 ms** |
| **总计** | **32.398** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:32.40 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=779, TPOT=29.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 28.876 | 97.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=779 s=4176 n=16/n_kv=8 h=128  → 单次 **1.0199 ms** × 28 层 = **28.558 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 779×4096×1024 (nvfp4)  → 单次 **0.0059 ms** × 28 层 = **0.165 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 779×1024×2048 (nvfp4)  → 单次 **0.0055 ms** × 28 层 = **0.153 ms** |
| Logits + Other | 0.138 | 0.5% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 779×151936×1024 (float16)  → 单次 **0.1347 ms** × 1 层 = **0.135 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.061): mem-op 1,595,392B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.371 | 1.2% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.34): mem-op 14,358,528B  → 单次 **0.0052 ms** × 28 层 = **0.147 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.2): mem-op 6,381,568B  → 单次 **0.0040 ms** × 28 层 = **0.112 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.2): mem-op 6,381,568B  → 单次 **0.0040 ms** × 28 层 = **0.112 ms** |
| * GEMM | 0.337 | 1.1% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 779×6144×1024 (nvfp4)  → 单次 **0.0064 ms** × 28 层 = **0.178 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 779×1024×3072 (nvfp4)  → 单次 **0.0057 ms** × 28 层 = **0.159 ms** |
| **总计** | **29.722** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:29.72 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=1261, TPOT=47.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 46.551 | 97.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1261 s=4176 n=16/n_kv=8 h=128  → 单次 **1.6510 ms** × 28 层 = **46.228 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1261×4096×1024 (nvfp4)  → 单次 **0.0060 ms** × 28 层 = **0.168 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1261×1024×2048 (nvfp4)  → 单次 **0.0055 ms** × 28 层 = **0.155 ms** |
| Logits + Other | 0.221 | 0.5% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1261×151936×1024 (float16)  → 单次 **0.2180 ms** × 1 层 = **0.218 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.095): mem-op 2,582,528B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.444 | 0.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.44): mem-op 23,242,752B  → 单次 **0.0066 ms** × 28 层 = **0.186 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.28): mem-op 10,330,112B  → 单次 **0.0046 ms** × 28 层 = **0.129 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.28): mem-op 10,330,112B  → 单次 **0.0046 ms** × 28 层 = **0.129 ms** |
| * GEMM | 0.343 | 0.7% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1261×6144×1024 (nvfp4)  → 单次 **0.0065 ms** × 28 层 = **0.182 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1261×1024×3072 (nvfp4)  → 单次 **0.0058 ms** × 28 层 = **0.161 ms** |
| **总计** | **47.560** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:47.56 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb200` (EMPIRICAL), BS=802, TPOT=30.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.717 | 97.3% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=802 s=4176 n=16/n_kv=8 h=128  → 单次 **1.0500 ms** × 28 层 = **29.401 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 802×4096×1024 (nvfp4)  → 单次 **0.0058 ms** × 28 层 = **0.164 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 802×1024×2048 (nvfp4)  → 单次 **0.0054 ms** × 28 层 = **0.152 ms** |
| Logits + Other | 0.128 | 0.4% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 802×151936×1024 (float16)  → 单次 **0.1248 ms** × 1 层 = **0.125 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.063): mem-op 1,642,496B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.374 | 1.2% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.35): mem-op 14,782,464B  → 单次 **0.0053 ms** × 28 层 = **0.149 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.2): mem-op 6,569,984B  → 单次 **0.0040 ms** × 28 层 = **0.113 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.2): mem-op 6,569,984B  → 单次 **0.0040 ms** × 28 层 = **0.113 ms** |
| * GEMM | 0.333 | 1.1% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 802×6144×1024 (nvfp4)  → 单次 **0.0063 ms** × 28 层 = **0.175 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 802×1024×3072 (nvfp4)  → 单次 **0.0056 ms** × 28 层 = **0.158 ms** |
| **总计** | **30.552** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.55 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `gb300` (EMPIRICAL), BS=1214, TPOT=45.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 44.825 | 97.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1214 s=4176 n=16/n_kv=8 h=128  → 单次 **1.5895 ms** × 28 层 = **44.505 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1214×4096×1024 (nvfp4)  → 单次 **0.0059 ms** × 28 层 = **0.166 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1214×1024×2048 (nvfp4)  → 单次 **0.0055 ms** × 28 层 = **0.154 ms** |
| Logits + Other | 0.192 | 0.4% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1214×151936×1024 (float16)  → 单次 **0.1889 ms** × 1 层 = **0.189 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.092): mem-op 2,486,272B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.437 | 1.0% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.43): mem-op 22,376,448B  → 单次 **0.0065 ms** × 28 层 = **0.182 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.27): mem-op 9,945,088B  → 单次 **0.0046 ms** × 28 层 = **0.128 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.27): mem-op 9,945,088B  → 单次 **0.0046 ms** × 28 层 = **0.128 ms** |
| * GEMM | 0.337 | 0.7% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1214×6144×1024 (nvfp4)  → 单次 **0.0063 ms** × 28 层 = **0.177 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1214×1024×3072 (nvfp4)  → 单次 **0.0057 ms** × 28 层 = **0.160 ms** |
| **总计** | **45.791** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:45.79 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h100_sxm` (EMPIRICAL), BS=333, TPOT=30.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.527 | 96.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=333 s=4176 n=16/n_kv=8 h=128  → 单次 **1.0412 ms** × 28 层 = **29.153 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 333×4096×1024 (fp8)  → 单次 **0.0072 ms** × 28 层 = **0.202 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 333×1024×2048 (fp8)  → 单次 **0.0062 ms** × 28 层 = **0.173 ms** |
| Logits + Other | 0.157 | 0.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 333×151936×1024 (float16)  → 单次 **0.1541 ms** × 1 层 = **0.154 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.063): mem-op 681,984B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.373 | 1.2% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.35): mem-op 6,137,856B  → 单次 **0.0053 ms** × 28 层 = **0.148 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.2): mem-op 2,727,936B  → 单次 **0.0040 ms** × 28 层 = **0.113 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.2): mem-op 2,727,936B  → 单次 **0.0040 ms** × 28 层 = **0.113 ms** |
| * GEMM | 0.418 | 1.4% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 333×6144×1024 (fp8)  → 单次 **0.0082 ms** × 28 层 = **0.231 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 333×1024×3072 (fp8)  → 单次 **0.0067 ms** × 28 层 = **0.187 ms** |
| **总计** | **30.475** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.48 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h800_sxm` (EMPIRICAL), BS=333, TPOT=30.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.527 | 96.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=333 s=4176 n=16/n_kv=8 h=128  → 单次 **1.0412 ms** × 28 层 = **29.153 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 333×4096×1024 (fp8)  → 单次 **0.0072 ms** × 28 层 = **0.202 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 333×1024×2048 (fp8)  → 单次 **0.0062 ms** × 28 层 = **0.173 ms** |
| Logits + Other | 0.157 | 0.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 333×151936×1024 (float16)  → 单次 **0.1541 ms** × 1 层 = **0.154 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.063): mem-op 681,984B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.373 | 1.2% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.35): mem-op 6,137,856B  → 单次 **0.0053 ms** × 28 层 = **0.148 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.2): mem-op 2,727,936B  → 单次 **0.0040 ms** × 28 层 = **0.113 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.2): mem-op 2,727,936B  → 单次 **0.0040 ms** × 28 层 = **0.113 ms** |
| * GEMM | 0.418 | 1.4% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 333×6144×1024 (fp8)  → 单次 **0.0082 ms** × 28 层 = **0.231 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 333×1024×3072 (fp8)  → 单次 **0.0067 ms** × 28 层 = **0.187 ms** |
| **总计** | **30.475** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.48 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `ascend_950pr` (EMPIRICAL), BS=264, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 48.775 | 97.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=264 s=4176 n=16/n_kv=8 h=128  → 单次 **1.7282 ms** × 28 层 = **48.391 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 264×4096×1024 (nvfp4)  → 单次 **0.0074 ms** × 28 层 = **0.208 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 264×1024×2048 (nvfp4)  → 单次 **0.0063 ms** × 28 层 = **0.176 ms** |
| Logits + Other | 0.310 | 0.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 264×151936×1024 (float16)  → 单次 **0.3062 ms** × 1 层 = **0.306 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.099): mem-op 540,672B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.453 | 0.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.45): mem-op 4,866,048B  → 单次 **0.0068 ms** × 28 层 = **0.190 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.29): mem-op 2,162,688B  → 单次 **0.0047 ms** × 28 层 = **0.131 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.29): mem-op 2,162,688B  → 单次 **0.0047 ms** × 28 层 = **0.131 ms** |
| * GEMM | 0.433 | 0.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 264×6144×1024 (nvfp4)  → 单次 **0.0086 ms** × 28 层 = **0.241 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 264×1024×3072 (nvfp4)  → 单次 **0.0069 ms** × 28 层 = **0.192 ms** |
| **总计** | **49.970** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.97 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `h200_sxm` (EMPIRICAL), BS=605, TPOT=38.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.380 | 97.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=605 s=4176 n=16/n_kv=8 h=128  → 单次 **1.3202 ms** × 28 层 = **36.965 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 605×4096×1024 (fp8)  → 单次 **0.0082 ms** × 28 层 = **0.230 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 605×1024×2048 (fp8)  → 单次 **0.0066 ms** × 28 层 = **0.185 ms** |
| Logits + Other | 0.241 | 0.6% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 605×151936×1024 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.078): mem-op 1,239,040B  → 单次 **0.0033 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.406 | 1.1% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.39): mem-op 11,151,360B  → 单次 **0.0059 ms** × 28 层 = **0.165 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.24): mem-op 4,956,160B  → 单次 **0.0043 ms** × 28 层 = **0.120 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.24): mem-op 4,956,160B  → 单次 **0.0043 ms** × 28 层 = **0.120 ms** |
| * GEMM | 0.482 | 1.3% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 605×6144×1024 (fp8)  → 单次 **0.0098 ms** × 28 层 = **0.275 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 605×1024×3072 (fp8)  → 单次 **0.0074 ms** × 28 层 = **0.207 ms** |
| **总计** | **38.509** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:38.51 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `l20` (EMPIRICAL), BS=140, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 48.103 | 96.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=140 s=4176 n=16/n_kv=8 h=128  → 单次 **1.6972 ms** × 28 层 = **47.522 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 140×4096×1024 (fp8)  → 单次 **0.0121 ms** × 28 层 = **0.339 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 140×1024×2048 (fp8)  → 单次 **0.0087 ms** × 28 层 = **0.242 ms** |
| Logits + Other | 0.516 | 1.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 140×151936×1024 (float16)  → 单次 **0.5121 ms** × 1 层 = **0.512 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.097): mem-op 286,720B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.449 | 0.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.44): mem-op 2,580,480B  → 单次 **0.0067 ms** × 28 层 = **0.189 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.28): mem-op 1,146,880B  → 单次 **0.0047 ms** × 28 层 = **0.130 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.28): mem-op 1,146,880B  → 单次 **0.0047 ms** × 28 层 = **0.130 ms** |
| * GEMM | 0.726 | 1.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 140×6144×1024 (fp8)  → 单次 **0.0156 ms** × 28 层 = **0.436 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 140×1024×3072 (fp8)  → 单次 **0.0104 ms** × 28 层 = **0.291 ms** |
| **总计** | **49.795** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.79 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi308x` (EMPIRICAL), BS=817, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 46.375 | 92.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=817 s=4176 n=16/n_kv=8 h=128  → 单次 **1.6146 ms** × 28 层 = **45.209 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 817×4096×1024 (fp8)  → 单次 **0.0261 ms** × 28 层 = **0.731 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 817×1024×2048 (fp8)  → 单次 **0.0156 ms** × 28 层 = **0.435 ms** |
| Logits + Other | 1.569 | 3.1% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 817×151936×1024 (float16)  → 单次 **1.5654 ms** × 1 层 = **1.565 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.093): mem-op 1,673,216B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.440 | 0.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.43): mem-op 15,058,944B  → 单次 **0.0066 ms** × 28 层 = **0.183 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.28): mem-op 6,692,864B  → 单次 **0.0046 ms** × 28 层 = **0.128 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.28): mem-op 6,692,864B  → 单次 **0.0046 ms** × 28 层 = **0.128 ms** |
| * GEMM | 1.609 | 3.2% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 817×6144×1024 (fp8)  → 单次 **0.0367 ms** × 28 层 = **1.026 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 817×1024×3072 (fp8)  → 单次 **0.0208 ms** × 28 层 = **0.583 ms** |
| **总计** | **49.993** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.99 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `mi355x` (EMPIRICAL), BS=1261, TPOT=47.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 46.563 | 97.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1261 s=4176 n=16/n_kv=8 h=128  → 单次 **1.6510 ms** × 28 层 = **46.228 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1261×4096×1024 (nvfp4)  → 单次 **0.0063 ms** × 28 层 = **0.177 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1261×1024×2048 (nvfp4)  → 单次 **0.0057 ms** × 28 层 = **0.158 ms** |
| Logits + Other | 0.198 | 0.4% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1261×151936×1024 (float16)  → 单次 **0.1949 ms** × 1 层 = **0.195 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.095): mem-op 2,582,528B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.444 | 0.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.44): mem-op 23,242,752B  → 单次 **0.0066 ms** × 28 层 = **0.186 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.28): mem-op 10,330,112B  → 单次 **0.0046 ms** × 28 层 = **0.129 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.28): mem-op 10,330,112B  → 单次 **0.0046 ms** × 28 层 = **0.129 ms** |
| * GEMM | 0.363 | 0.8% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1261×6144×1024 (nvfp4)  → 单次 **0.0070 ms** × 28 层 = **0.195 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1261×1024×3072 (nvfp4)  → 单次 **0.0060 ms** × 28 层 = **0.168 ms** |
| **总计** | **47.568** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:47.57 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090` (EMPIRICAL), BS=83, TPOT=26.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.671 | 94.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=83 s=4176 n=16/n_kv=8 h=128  → 单次 **0.8625 ms** × 28 层 = **24.149 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 83×4096×1024 (fp8)  → 单次 **0.0107 ms** × 28 层 = **0.300 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 83×1024×2048 (fp8)  → 单次 **0.0079 ms** × 28 层 = **0.222 ms** |
| Logits + Other | 0.421 | 1.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 83×151936×1024 (float16)  → 单次 **0.4174 ms** × 1 层 = **0.417 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.053): mem-op 169,984B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.352 | 1.4% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.31): mem-op 1,529,856B  → 单次 **0.0049 ms** × 28 层 = **0.137 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.18): mem-op 679,936B  → 单次 **0.0038 ms** × 28 层 = **0.108 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.18): mem-op 679,936B  → 单次 **0.0038 ms** × 28 层 = **0.108 ms** |
| * GEMM | 0.640 | 2.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 83×6144×1024 (fp8)  → 单次 **0.0135 ms** × 28 层 = **0.379 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 83×1024×3072 (fp8)  → 单次 **0.0093 ms** × 28 层 = **0.261 ms** |
| **总计** | **26.084** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:26.08 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx4090_48gb` (EMPIRICAL), BS=164, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 48.261 | 96.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=164 s=4176 n=16/n_kv=8 h=128  → 单次 **1.7041 ms** × 28 层 = **47.716 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×4096×1024 (fp8)  → 单次 **0.0112 ms** × 28 层 = **0.315 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×1024×2048 (fp8)  → 单次 **0.0082 ms** × 28 层 = **0.230 ms** |
| Logits + Other | 0.452 | 0.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×151936×1024 (float16)  → 单次 **0.4481 ms** × 1 层 = **0.448 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.098): mem-op 335,872B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.450 | 0.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.44): mem-op 3,022,848B  → 单次 **0.0067 ms** × 28 层 = **0.189 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.29): mem-op 1,343,488B  → 单次 **0.0047 ms** × 28 层 = **0.131 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.29): mem-op 1,343,488B  → 单次 **0.0047 ms** × 28 层 = **0.131 ms** |
| * GEMM | 0.672 | 1.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×6144×1024 (fp8)  → 单次 **0.0143 ms** × 28 层 = **0.399 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×1024×3072 (fp8)  → 单次 **0.0097 ms** × 28 层 = **0.273 ms** |
| **总计** | **49.835** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.83 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx5090` (EMPIRICAL), BS=119, TPOT=20.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.748 | 95.3% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=119 s=4176 n=16/n_kv=8 h=128  → 单次 **0.6925 ms** × 28 层 = **19.389 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 119×4096×1024 (nvfp4)  → 单次 **0.0069 ms** × 28 层 = **0.193 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 119×1024×2048 (nvfp4)  → 单次 **0.0060 ms** × 28 层 = **0.167 ms** |
| Logits + Other | 0.245 | 1.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 119×151936×1024 (float16)  → 单次 **0.2414 ms** × 1 层 = **0.241 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.043): mem-op 243,712B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.333 | 1.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.27): mem-op 2,193,408B  → 单次 **0.0045 ms** × 28 层 = **0.127 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.15): mem-op 974,848B  → 单次 **0.0037 ms** × 28 层 = **0.103 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.15): mem-op 974,848B  → 单次 **0.0037 ms** × 28 层 = **0.103 ms** |
| * GEMM | 0.398 | 1.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 119×6144×1024 (nvfp4)  → 单次 **0.0078 ms** × 28 层 = **0.218 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 119×1024×3072 (nvfp4)  → 单次 **0.0064 ms** × 28 层 = **0.180 ms** |
| **总计** | **20.723** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:20.72 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx_pro_5000` (EMPIRICAL), BS=221, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 48.624 | 97.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=221 s=4176 n=16/n_kv=8 h=128  → 单次 **1.7223 ms** × 28 层 = **48.225 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 221×4096×1024 (nvfp4)  → 单次 **0.0078 ms** × 28 层 = **0.218 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 221×1024×2048 (nvfp4)  → 单次 **0.0065 ms** × 28 层 = **0.181 ms** |
| Logits + Other | 0.356 | 0.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 221×151936×1024 (float16)  → 单次 **0.3523 ms** × 1 层 = **0.352 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.098): mem-op 452,608B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.452 | 0.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.45): mem-op 4,073,472B  → 单次 **0.0068 ms** × 28 层 = **0.190 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.29): mem-op 1,810,432B  → 单次 **0.0047 ms** × 28 层 = **0.131 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.29): mem-op 1,810,432B  → 单次 **0.0047 ms** × 28 层 = **0.131 ms** |
| * GEMM | 0.455 | 0.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 221×6144×1024 (nvfp4)  → 单次 **0.0091 ms** × 28 层 = **0.255 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 221×1024×3072 (nvfp4)  → 单次 **0.0071 ms** × 28 层 = **0.199 ms** |
| **总计** | **49.887** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.89 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `rtx_pro_6000` (EMPIRICAL), BS=263, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 48.682 | 97.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=263 s=4176 n=16/n_kv=8 h=128  → 单次 **1.7249 ms** × 28 层 = **48.298 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 263×4096×1024 (nvfp4)  → 单次 **0.0074 ms** × 28 层 = **0.208 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 263×1024×2048 (nvfp4)  → 单次 **0.0063 ms** × 28 层 = **0.176 ms** |
| Logits + Other | 0.310 | 0.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 263×151936×1024 (float16)  → 单次 **0.3065 ms** × 1 层 = **0.307 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.099): mem-op 538,624B  → 单次 **0.0034 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.453 | 0.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.45): mem-op 4,847,616B  → 单次 **0.0068 ms** × 28 层 = **0.190 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.29): mem-op 2,154,496B  → 单次 **0.0047 ms** × 28 层 = **0.131 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.29): mem-op 2,154,496B  → 单次 **0.0047 ms** × 28 层 = **0.131 ms** |
| * GEMM | 0.433 | 0.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 263×6144×1024 (nvfp4)  → 单次 **0.0086 ms** × 28 层 = **0.241 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 263×1024×3072 (nvfp4)  → 单次 **0.0069 ms** × 28 层 = **0.192 ms** |
| **总计** | **49.878** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.88 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `vera_rubin` (EMPIRICAL), BS=1261, TPOT=17.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.105 | 96.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1261 s=4176 n=16/n_kv=8 h=128  → 单次 **0.6004 ms** × 28 层 = **16.810 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1261×4096×1024 (nvfp4)  → 单次 **0.0053 ms** × 28 层 = **0.150 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1261×1024×2048 (nvfp4)  → 单次 **0.0052 ms** × 28 层 = **0.145 ms** |
| Logits + Other | 0.059 | 0.3% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1261×151936×1024 (float16)  → 单次 **0.0561 ms** × 1 层 = **0.056 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.037): mem-op 2,582,528B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.322 | 1.8% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.24): mem-op 23,242,752B  → 单次 **0.0043 ms** × 28 层 = **0.121 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.13): mem-op 10,330,112B  → 单次 **0.0036 ms** × 28 层 = **0.100 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.13): mem-op 10,330,112B  → 单次 **0.0036 ms** × 28 层 = **0.100 ms** |
| * GEMM | 0.301 | 1.7% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1261×6144×1024 (nvfp4)  → 单次 **0.0055 ms** × 28 层 = **0.154 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1261×1024×3072 (nvfp4)  → 单次 **0.0053 ms** × 28 层 = **0.147 ms** |
| **总计** | **17.787** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:17.79 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20` (EMPIRICAL), BS=78, TPOT=45.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 44.158 | 97.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=78 s=32176 n=16/n_kv=8 h=128  → 单次 **1.5629 ms** × 28 层 = **43.762 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 78×4096×1024 (fp8)  → 单次 **0.0078 ms** × 28 层 = **0.217 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 78×1024×2048 (fp8)  → 单次 **0.0064 ms** × 28 层 = **0.179 ms** |
| Logits + Other | 0.208 | 0.5% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 78×151936×1024 (float16)  → 单次 **0.2050 ms** × 1 层 = **0.205 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.013): mem-op 159,744B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.275 | 0.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.1): mem-op 1,437,696B  → 单次 **0.0034 ms** × 28 层 = **0.096 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.049): mem-op 638,976B  → 单次 **0.0032 ms** × 28 层 = **0.089 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.049): mem-op 638,976B  → 单次 **0.0032 ms** × 28 层 = **0.089 ms** |
| * GEMM | 0.454 | 1.0% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 78×6144×1024 (fp8)  → 单次 **0.0091 ms** × 28 层 = **0.256 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 78×1024×3072 (fp8)  → 单次 **0.0071 ms** × 28 层 = **0.198 ms** |
| **总计** | **45.096** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:45.10 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h20_96gb` (EMPIRICAL), BS=52, TPOT=30.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.532 | 97.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=52 s=32176 n=16/n_kv=8 h=128  → 单次 **1.0420 ms** × 28 层 = **29.175 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 52×4096×1024 (fp8)  → 单次 **0.0068 ms** × 28 层 = **0.192 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 52×1024×2048 (fp8)  → 单次 **0.0059 ms** × 28 层 = **0.166 ms** |
| Logits + Other | 0.140 | 0.5% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 52×151936×1024 (float16)  → 单次 **0.1367 ms** × 1 层 = **0.137 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0086): mem-op 106,496B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.267 | 0.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.071): mem-op 958,464B  → 单次 **0.0033 ms** × 28 层 = **0.092 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.033): mem-op 425,984B  → 单次 **0.0031 ms** × 28 层 = **0.088 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.033): mem-op 425,984B  → 单次 **0.0031 ms** × 28 层 = **0.088 ms** |
| * GEMM | 0.396 | 1.3% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 52×6144×1024 (fp8)  → 单次 **0.0078 ms** × 28 层 = **0.217 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 52×1024×3072 (fp8)  → 单次 **0.0064 ms** × 28 层 = **0.179 ms** |
| **总计** | **30.335** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.34 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=101, TPOT=30.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.339 | 97.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=101 s=32176 n=16/n_kv=8 h=128  → 单次 **1.0372 ms** × 28 层 = **29.042 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 101×4096×1024 (nvfp4)  → 单次 **0.0054 ms** × 28 层 = **0.152 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 101×1024×2048 (nvfp4)  → 单次 **0.0052 ms** × 28 层 = **0.146 ms** |
| Logits + Other | 0.056 | 0.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 101×151936×1024 (float16)  → 单次 **0.0534 ms** × 1 层 = **0.053 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0085): mem-op 206,848B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.267 | 0.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.071): mem-op 1,861,632B  → 单次 **0.0033 ms** × 28 层 = **0.092 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.033): mem-op 827,392B  → 单次 **0.0031 ms** × 28 层 = **0.088 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.033): mem-op 827,392B  → 单次 **0.0031 ms** × 28 层 = **0.088 ms** |
| * GEMM | 0.306 | 1.0% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 101×6144×1024 (nvfp4)  → 单次 **0.0056 ms** × 28 层 = **0.157 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 101×1024×3072 (nvfp4)  → 单次 **0.0053 ms** × 28 层 = **0.149 ms** |
| **总计** | **29.969** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:29.97 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=164, TPOT=48.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 47.455 | 98.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=164 s=32176 n=16/n_kv=8 h=128  → 单次 **1.6842 ms** × 28 层 = **47.157 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×4096×1024 (nvfp4)  → 单次 **0.0054 ms** × 28 层 = **0.152 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×1024×2048 (nvfp4)  → 单次 **0.0052 ms** × 28 层 = **0.146 ms** |
| Logits + Other | 0.060 | 0.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×151936×1024 (float16)  → 单次 **0.0565 ms** × 1 层 = **0.056 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.014): mem-op 335,872B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.277 | 0.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.11): mem-op 3,022,848B  → 单次 **0.0035 ms** × 28 层 = **0.097 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.052): mem-op 1,343,488B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.052): mem-op 1,343,488B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms** |
| * GEMM | 0.308 | 0.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×6144×1024 (nvfp4)  → 单次 **0.0057 ms** × 28 层 = **0.158 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×1024×3072 (nvfp4)  → 单次 **0.0053 ms** × 28 层 = **0.149 ms** |
| **总计** | **48.100** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.10 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb200` (EMPIRICAL), BS=104, TPOT=30.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.202 | 98.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=104 s=32176 n=16/n_kv=8 h=128  → 单次 **1.0680 ms** × 28 层 = **29.904 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 104×4096×1024 (nvfp4)  → 单次 **0.0054 ms** × 28 层 = **0.152 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 104×1024×2048 (nvfp4)  → 单次 **0.0052 ms** × 28 层 = **0.146 ms** |
| Logits + Other | 0.057 | 0.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 104×151936×1024 (float16)  → 单次 **0.0536 ms** × 1 层 = **0.054 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0088): mem-op 212,992B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.268 | 0.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.073): mem-op 1,916,928B  → 单次 **0.0033 ms** × 28 层 = **0.092 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.034): mem-op 851,968B  → 单次 **0.0031 ms** × 28 层 = **0.088 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.034): mem-op 851,968B  → 单次 **0.0031 ms** × 28 层 = **0.088 ms** |
| * GEMM | 0.306 | 1.0% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 104×6144×1024 (nvfp4)  → 单次 **0.0056 ms** × 28 层 = **0.157 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 104×1024×3072 (nvfp4)  → 单次 **0.0053 ms** × 28 层 = **0.149 ms** |
| **总计** | **30.832** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.83 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `gb300` (EMPIRICAL), BS=158, TPOT=46.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 45.730 | 98.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=158 s=32176 n=16/n_kv=8 h=128  → 单次 **1.6225 ms** × 28 层 = **45.431 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 158×4096×1024 (nvfp4)  → 单次 **0.0054 ms** × 28 层 = **0.152 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 158×1024×2048 (nvfp4)  → 单次 **0.0052 ms** × 28 层 = **0.146 ms** |
| Logits + Other | 0.059 | 0.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 158×151936×1024 (float16)  → 单次 **0.0562 ms** × 1 层 = **0.056 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.013): mem-op 323,584B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.276 | 0.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.11): mem-op 2,912,256B  → 单次 **0.0035 ms** × 28 层 = **0.097 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.051): mem-op 1,294,336B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.051): mem-op 1,294,336B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms** |
| * GEMM | 0.308 | 0.7% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 158×6144×1024 (nvfp4)  → 单次 **0.0057 ms** × 28 层 = **0.158 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 158×1024×3072 (nvfp4)  → 单次 **0.0053 ms** × 28 层 = **0.149 ms** |
| **总计** | **46.373** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:46.37 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h100_sxm` (EMPIRICAL), BS=43, TPOT=30.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.876 | 97.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=43 s=32176 n=16/n_kv=8 h=128  → 单次 **1.0545 ms** × 28 层 = **29.526 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 43×4096×1024 (fp8)  → 单次 **0.0066 ms** × 28 层 = **0.186 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 43×1024×2048 (fp8)  → 单次 **0.0058 ms** × 28 层 = **0.163 ms** |
| Logits + Other | 0.124 | 0.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 43×151936×1024 (float16)  → 单次 **0.1210 ms** × 1 层 = **0.121 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0087): mem-op 88,064B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.268 | 0.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.072): mem-op 792,576B  → 单次 **0.0033 ms** × 28 层 = **0.092 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.034): mem-op 352,256B  → 单次 **0.0031 ms** × 28 层 = **0.088 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.034): mem-op 352,256B  → 单次 **0.0031 ms** × 28 层 = **0.088 ms** |
| * GEMM | 0.384 | 1.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 43×6144×1024 (fp8)  → 单次 **0.0075 ms** × 28 层 = **0.209 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 43×1024×3072 (fp8)  → 单次 **0.0062 ms** × 28 层 = **0.175 ms** |
| **总计** | **30.651** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.65 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h800_sxm` (EMPIRICAL), BS=43, TPOT=30.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.876 | 97.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=43 s=32176 n=16/n_kv=8 h=128  → 单次 **1.0545 ms** × 28 层 = **29.526 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 43×4096×1024 (fp8)  → 单次 **0.0066 ms** × 28 层 = **0.186 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 43×1024×2048 (fp8)  → 单次 **0.0058 ms** × 28 层 = **0.163 ms** |
| Logits + Other | 0.124 | 0.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 43×151936×1024 (float16)  → 单次 **0.1210 ms** × 1 层 = **0.121 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0087): mem-op 88,064B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.268 | 0.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.072): mem-op 792,576B  → 单次 **0.0033 ms** × 28 层 = **0.092 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.034): mem-op 352,256B  → 单次 **0.0031 ms** × 28 层 = **0.088 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.034): mem-op 352,256B  → 单次 **0.0031 ms** × 28 层 = **0.088 ms** |
| * GEMM | 0.384 | 1.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 43×6144×1024 (fp8)  → 单次 **0.0075 ms** × 28 层 = **0.209 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 43×1024×3072 (fp8)  → 单次 **0.0062 ms** × 28 层 = **0.175 ms** |
| **总计** | **30.651** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.65 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `ascend_950pr` (EMPIRICAL), BS=33, TPOT=48.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 47.805 | 98.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=33 s=32176 n=16/n_kv=8 h=128  → 单次 **1.6944 ms** × 28 层 = **47.444 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×4096×1024 (nvfp4)  → 单次 **0.0069 ms** × 28 层 = **0.194 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×1024×2048 (nvfp4)  → 单次 **0.0060 ms** × 28 层 = **0.167 ms** |
| Logits + Other | 0.254 | 0.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×151936×1024 (float16)  → 单次 **0.2510 ms** × 1 层 = **0.251 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.014): mem-op 67,584B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.277 | 0.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.11): mem-op 608,256B  → 单次 **0.0035 ms** × 28 层 = **0.097 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.053): mem-op 270,336B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.053): mem-op 270,336B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms** |
| * GEMM | 0.401 | 0.8% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×6144×1024 (nvfp4)  → 单次 **0.0079 ms** × 28 层 = **0.220 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×1024×3072 (nvfp4)  → 单次 **0.0064 ms** × 28 层 = **0.180 ms** |
| **总计** | **48.737** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.74 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `h200_sxm` (EMPIRICAL), BS=78, TPOT=38.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.711 | 98.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=78 s=32176 n=16/n_kv=8 h=128  → 单次 **1.3350 ms** × 28 层 = **37.380 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 78×4096×1024 (fp8)  → 单次 **0.0062 ms** × 28 层 = **0.173 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 78×1024×2048 (fp8)  → 单次 **0.0056 ms** × 28 层 = **0.157 ms** |
| Logits + Other | 0.090 | 0.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 78×151936×1024 (float16)  → 单次 **0.0872 ms** × 1 层 = **0.087 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.011): mem-op 159,744B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.272 | 0.7% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.089): mem-op 1,437,696B  → 单次 **0.0034 ms** × 28 层 = **0.094 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.042): mem-op 638,976B  → 单次 **0.0032 ms** × 28 层 = **0.089 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.042): mem-op 638,976B  → 单次 **0.0032 ms** × 28 层 = **0.089 ms** |
| * GEMM | 0.355 | 0.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 78×6144×1024 (fp8)  → 单次 **0.0068 ms** × 28 层 = **0.190 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 78×1024×3072 (fp8)  → 单次 **0.0059 ms** × 28 层 = **0.165 ms** |
| **总计** | **38.428** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:38.43 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `l20` (EMPIRICAL), BS=18, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 48.464 | 97.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=18 s=32176 n=16/n_kv=8 h=128  → 单次 **1.7115 ms** × 28 层 = **47.923 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×4096×1024 (fp8)  → 单次 **0.0112 ms** × 28 层 = **0.314 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×1024×2048 (fp8)  → 单次 **0.0081 ms** × 28 层 = **0.227 ms** |
| Logits + Other | 0.461 | 0.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×151936×1024 (float16)  → 单次 **0.4581 ms** × 1 层 = **0.458 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.014): mem-op 36,864B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.277 | 0.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.11): mem-op 331,776B  → 单次 **0.0035 ms** × 28 层 = **0.097 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.053): mem-op 147,456B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.053): mem-op 147,456B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms** |
| * GEMM | 0.671 | 1.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×6144×1024 (fp8)  → 单次 **0.0143 ms** × 28 层 = **0.400 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 18×1024×3072 (fp8)  → 单次 **0.0097 ms** × 28 层 = **0.270 ms** |
| **总计** | **49.873** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.87 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi308x` (EMPIRICAL), BS=108, TPOT=48.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 47.272 | 98.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=108 s=32176 n=16/n_kv=8 h=128  → 单次 **1.6741 ms** × 28 层 = **46.874 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 108×4096×1024 (fp8)  → 单次 **0.0078 ms** × 28 层 = **0.218 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 108×1024×2048 (fp8)  → 单次 **0.0064 ms** × 28 层 = **0.179 ms** |
| Logits + Other | 0.210 | 0.4% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 108×151936×1024 (float16)  → 单次 **0.2069 ms** × 1 层 = **0.207 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.014): mem-op 221,184B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.277 | 0.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.11): mem-op 1,990,656B  → 单次 **0.0035 ms** × 28 层 = **0.097 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.052): mem-op 884,736B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.052): mem-op 884,736B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms** |
| * GEMM | 0.456 | 0.9% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 108×6144×1024 (fp8)  → 单次 **0.0092 ms** × 28 层 = **0.257 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 108×1024×3072 (fp8)  → 单次 **0.0071 ms** × 28 层 = **0.199 ms** |
| **总计** | **48.214** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.21 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `mi355x` (EMPIRICAL), BS=164, TPOT=48.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 47.455 | 98.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=164 s=32176 n=16/n_kv=8 h=128  → 单次 **1.6842 ms** × 28 层 = **47.157 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×4096×1024 (nvfp4)  → 单次 **0.0054 ms** × 28 层 = **0.152 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×1024×2048 (nvfp4)  → 单次 **0.0052 ms** × 28 层 = **0.146 ms** |
| Logits + Other | 0.060 | 0.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×151936×1024 (float16)  → 单次 **0.0565 ms** × 1 层 = **0.056 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.014): mem-op 335,872B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.277 | 0.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.11): mem-op 3,022,848B  → 单次 **0.0035 ms** × 28 层 = **0.097 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.052): mem-op 1,343,488B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.052): mem-op 1,343,488B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms** |
| * GEMM | 0.308 | 0.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×6144×1024 (nvfp4)  → 单次 **0.0057 ms** × 28 层 = **0.158 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×1024×3072 (nvfp4)  → 单次 **0.0053 ms** × 28 层 = **0.149 ms** |
| **总计** | **48.100** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.10 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090` (EMPIRICAL), BS=10, TPOT=24.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.322 | 94.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=10 s=32176 n=16/n_kv=8 h=128  → 单次 **0.8150 ms** × 28 层 = **22.821 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×4096×1024 (fp8)  → 单次 **0.0103 ms** × 28 层 = **0.287 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×1024×2048 (fp8)  → 单次 **0.0076 ms** × 28 层 = **0.214 ms** |
| Logits + Other | 0.393 | 1.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×151936×1024 (float16)  → 单次 **0.3897 ms** × 1 层 = **0.390 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0067): mem-op 20,480B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.264 | 1.1% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.057): mem-op 184,320B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.026): mem-op 81,920B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.026): mem-op 81,920B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms** |
| * GEMM | 0.612 | 2.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×6144×1024 (fp8)  → 单次 **0.0129 ms** × 28 层 = **0.361 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×1024×3072 (fp8)  → 单次 **0.0090 ms** × 28 层 = **0.251 ms** |
| **总计** | **24.590** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:24.59 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx4090_48gb` (EMPIRICAL), BS=21, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 48.428 | 97.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=21 s=32176 n=16/n_kv=8 h=128  → 单次 **1.7115 ms** × 28 层 = **47.923 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×4096×1024 (fp8)  → 单次 **0.0103 ms** × 28 层 = **0.289 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×1024×2048 (fp8)  → 单次 **0.0077 ms** × 28 层 = **0.215 ms** |
| Logits + Other | 0.397 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×151936×1024 (float16)  → 单次 **0.3938 ms** × 1 层 = **0.394 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.014): mem-op 43,008B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.277 | 0.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.11): mem-op 387,072B  → 单次 **0.0035 ms** × 28 层 = **0.097 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.053): mem-op 172,032B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.053): mem-op 172,032B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms** |
| * GEMM | 0.616 | 1.2% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×6144×1024 (fp8)  → 单次 **0.0130 ms** × 28 层 = **0.364 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×1024×3072 (fp8)  → 单次 **0.0090 ms** × 28 层 = **0.252 ms** |
| **总计** | **49.718** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.72 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx5090` (EMPIRICAL), BS=15, TPOT=20.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.519 | 95.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=15 s=32176 n=16/n_kv=8 h=128  → 单次 **0.6846 ms** × 28 层 = **19.169 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×4096×1024 (nvfp4)  → 单次 **0.0067 ms** × 28 层 = **0.187 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×1024×2048 (nvfp4)  → 单次 **0.0058 ms** × 28 层 = **0.163 ms** |
| Logits + Other | 0.222 | 1.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×151936×1024 (float16)  → 单次 **0.2193 ms** × 1 层 = **0.219 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0056): mem-op 30,720B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.262 | 1.3% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.048): mem-op 276,480B  → 单次 **0.0032 ms** × 28 层 = **0.089 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.022): mem-op 122,880B  → 单次 **0.0031 ms** × 28 层 = **0.086 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.022): mem-op 122,880B  → 单次 **0.0031 ms** × 28 层 = **0.086 ms** |
| * GEMM | 0.385 | 1.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×6144×1024 (nvfp4)  → 单次 **0.0075 ms** × 28 层 = **0.210 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 15×1024×3072 (nvfp4)  → 单次 **0.0063 ms** × 28 层 = **0.175 ms** |
| **总计** | **20.389** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:20.39 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_5000` (EMPIRICAL), BS=28, TPOT=49.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 48.299 | 98.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=28 s=32176 n=16/n_kv=8 h=128  → 单次 **1.7115 ms** × 28 层 = **47.923 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 28×4096×1024 (nvfp4)  → 单次 **0.0073 ms** × 28 层 = **0.204 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 28×1024×2048 (nvfp4)  → 单次 **0.0061 ms** × 28 层 = **0.172 ms** |
| Logits + Other | 0.300 | 0.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 28×151936×1024 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.014): mem-op 57,344B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.277 | 0.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.11): mem-op 516,096B  → 单次 **0.0035 ms** × 28 层 = **0.097 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.053): mem-op 229,376B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.053): mem-op 229,376B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms** |
| * GEMM | 0.423 | 0.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 28×6144×1024 (nvfp4)  → 单次 **0.0084 ms** × 28 层 = **0.235 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 28×1024×3072 (nvfp4)  → 单次 **0.0067 ms** × 28 层 = **0.188 ms** |
| **总计** | **49.299** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.30 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `rtx_pro_6000` (EMPIRICAL), BS=33, TPOT=48.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 47.894 | 98.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=33 s=32176 n=16/n_kv=8 h=128  → 单次 **1.6976 ms** × 28 层 = **47.533 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×4096×1024 (nvfp4)  → 单次 **0.0069 ms** × 28 层 = **0.194 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×1024×2048 (nvfp4)  → 单次 **0.0060 ms** × 28 层 = **0.167 ms** |
| Logits + Other | 0.255 | 0.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×151936×1024 (float16)  → 单次 **0.2515 ms** × 1 层 = **0.251 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.014): mem-op 67,584B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.277 | 0.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.11): mem-op 608,256B  → 单次 **0.0035 ms** × 28 层 = **0.097 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.053): mem-op 270,336B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.053): mem-op 270,336B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms** |
| * GEMM | 0.401 | 0.8% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×6144×1024 (nvfp4)  → 单次 **0.0079 ms** × 28 层 = **0.220 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 33×1024×3072 (nvfp4)  → 单次 **0.0064 ms** × 28 层 = **0.180 ms** |
| **总计** | **48.827** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.83 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=32000, `vera_rubin` (EMPIRICAL), BS=164, TPOT=18.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.435 | 96.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=164 s=32176 n=16/n_kv=8 h=128  → 单次 **0.6124 ms** × 28 层 = **17.148 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×4096×1024 (nvfp4)  → 单次 **0.0052 ms** × 28 层 = **0.145 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×1024×2048 (nvfp4)  → 单次 **0.0051 ms** × 28 层 = **0.142 ms** |
| Logits + Other | 0.029 | 0.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×151936×1024 (float16)  → 单次 **0.0255 ms** × 1 层 = **0.026 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0051): mem-op 335,872B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.261 | 1.4% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.043): mem-op 3,022,848B  → 单次 **0.0032 ms** × 28 层 = **0.089 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.02): mem-op 1,343,488B  → 单次 **0.0031 ms** × 28 层 = **0.086 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.02): mem-op 1,343,488B  → 单次 **0.0031 ms** × 28 层 = **0.086 ms** |
| * GEMM | 0.290 | 1.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×6144×1024 (nvfp4)  → 单次 **0.0052 ms** × 28 层 = **0.147 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 164×1024×3072 (nvfp4)  → 单次 **0.0051 ms** × 28 层 = **0.143 ms** |
| **总计** | **18.014** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:18.01 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20` (EMPIRICAL), BS=39, TPOT=44.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 44.038 | 98.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=39 s=64176 n=16/n_kv=8 h=128  → 单次 **1.5607 ms** × 28 层 = **43.700 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 39×4096×1024 (fp8)  → 单次 **0.0064 ms** × 28 层 = **0.179 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 39×1024×2048 (fp8)  → 单次 **0.0057 ms** × 28 层 = **0.159 ms** |
| Logits + Other | 0.106 | 0.2% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 39×151936×1024 (float16)  → 单次 **0.1025 ms** × 1 层 = **0.102 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0064): mem-op 79,872B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.264 | 0.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.054): mem-op 718,848B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.025): mem-op 319,488B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.025): mem-op 319,488B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms** |
| * GEMM | 0.367 | 0.8% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 39×6144×1024 (fp8)  → 单次 **0.0071 ms** × 28 层 = **0.198 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 39×1024×3072 (fp8)  → 单次 **0.0060 ms** × 28 层 = **0.169 ms** |
| **总计** | **44.774** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:44.77 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h20_96gb` (EMPIRICAL), BS=26, TPOT=30.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.469 | 97.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=26 s=64176 n=16/n_kv=8 h=128  → 单次 **1.0405 ms** × 28 层 = **29.133 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×4096×1024 (fp8)  → 单次 **0.0063 ms** × 28 层 = **0.177 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×1024×2048 (fp8)  → 单次 **0.0057 ms** × 28 层 = **0.159 ms** |
| Logits + Other | 0.100 | 0.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×151936×1024 (float16)  → 单次 **0.0973 ms** × 1 层 = **0.097 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0043): mem-op 53,248B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.260 | 0.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.037): mem-op 479,232B  → 单次 **0.0031 ms** × 28 层 = **0.088 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.017): mem-op 212,992B  → 单次 **0.0031 ms** × 28 层 = **0.086 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.017): mem-op 212,992B  → 单次 **0.0031 ms** × 28 层 = **0.086 ms** |
| * GEMM | 0.363 | 1.2% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×6144×1024 (fp8)  → 单次 **0.0070 ms** × 28 层 = **0.195 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 26×1024×3072 (fp8)  → 单次 **0.0060 ms** × 28 层 = **0.168 ms** |
| **总计** | **30.192** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.19 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=51, TPOT=30.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.584 | 98.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=51 s=64176 n=16/n_kv=8 h=128  → 单次 **1.0460 ms** × 28 层 = **29.287 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 51×4096×1024 (nvfp4)  → 单次 **0.0054 ms** × 28 层 = **0.151 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 51×1024×2048 (nvfp4)  → 单次 **0.0052 ms** × 28 层 = **0.146 ms** |
| Logits + Other | 0.054 | 0.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 51×151936×1024 (float16)  → 单次 **0.0511 ms** × 1 层 = **0.051 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0043): mem-op 104,448B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.260 | 0.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.037): mem-op 940,032B  → 单次 **0.0031 ms** × 28 层 = **0.088 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.017): mem-op 417,792B  → 单次 **0.0031 ms** × 28 层 = **0.086 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.017): mem-op 417,792B  → 单次 **0.0031 ms** × 28 层 = **0.086 ms** |
| * GEMM | 0.305 | 1.0% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 51×6144×1024 (nvfp4)  → 单次 **0.0056 ms** × 28 层 = **0.156 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 51×1024×3072 (nvfp4)  → 单次 **0.0053 ms** × 28 层 = **0.148 ms** |
| **总计** | **30.202** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.20 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=82, TPOT=48.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 47.386 | 98.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=82 s=64176 n=16/n_kv=8 h=128  → 单次 **1.6818 ms** × 28 层 = **47.089 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×4096×1024 (nvfp4)  → 单次 **0.0054 ms** × 28 层 = **0.151 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×1024×2048 (nvfp4)  → 单次 **0.0052 ms** × 28 层 = **0.146 ms** |
| Logits + Other | 0.056 | 0.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×151936×1024 (float16)  → 单次 **0.0525 ms** × 1 层 = **0.053 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0069): mem-op 167,936B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.264 | 0.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.058): mem-op 1,511,424B  → 单次 **0.0032 ms** × 28 层 = **0.091 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.027): mem-op 671,744B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.027): mem-op 671,744B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms** |
| * GEMM | 0.305 | 0.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×6144×1024 (nvfp4)  → 单次 **0.0056 ms** × 28 层 = **0.157 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×1024×3072 (nvfp4)  → 单次 **0.0053 ms** × 28 层 = **0.149 ms** |
| **总计** | **48.012** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.01 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb200` (EMPIRICAL), BS=52, TPOT=30.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.158 | 98.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=52 s=64176 n=16/n_kv=8 h=128  → 单次 **1.0665 ms** × 28 层 = **29.862 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 52×4096×1024 (nvfp4)  → 单次 **0.0054 ms** × 28 层 = **0.151 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 52×1024×2048 (nvfp4)  → 单次 **0.0052 ms** × 28 层 = **0.146 ms** |
| Logits + Other | 0.054 | 0.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 52×151936×1024 (float16)  → 单次 **0.0511 ms** × 1 层 = **0.051 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0044): mem-op 106,496B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.260 | 0.8% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.038): mem-op 958,464B  → 单次 **0.0031 ms** × 28 层 = **0.088 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.017): mem-op 425,984B  → 单次 **0.0031 ms** × 28 层 = **0.086 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.017): mem-op 425,984B  → 单次 **0.0031 ms** × 28 层 = **0.086 ms** |
| * GEMM | 0.305 | 1.0% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 52×6144×1024 (nvfp4)  → 单次 **0.0056 ms** × 28 层 = **0.156 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 52×1024×3072 (nvfp4)  → 单次 **0.0053 ms** × 28 层 = **0.148 ms** |
| **总计** | **30.777** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.78 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `gb300` (EMPIRICAL), BS=79, TPOT=46.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 45.664 | 98.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=79 s=64176 n=16/n_kv=8 h=128  → 单次 **1.6202 ms** × 28 层 = **45.367 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 79×4096×1024 (nvfp4)  → 单次 **0.0054 ms** × 28 层 = **0.151 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 79×1024×2048 (nvfp4)  → 单次 **0.0052 ms** × 28 层 = **0.146 ms** |
| Logits + Other | 0.055 | 0.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 79×151936×1024 (float16)  → 单次 **0.0524 ms** × 1 层 = **0.052 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0067): mem-op 161,792B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.264 | 0.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.056): mem-op 1,456,128B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.026): mem-op 647,168B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.026): mem-op 647,168B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms** |
| * GEMM | 0.305 | 0.7% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 79×6144×1024 (nvfp4)  → 单次 **0.0056 ms** × 28 层 = **0.157 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 79×1024×3072 (nvfp4)  → 单次 **0.0053 ms** × 28 层 = **0.149 ms** |
| **总计** | **46.288** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:46.29 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h100_sxm` (EMPIRICAL), BS=21, TPOT=29.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.146 | 97.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=21 s=64176 n=16/n_kv=8 h=128  → 单次 **1.0285 ms** × 28 层 = **28.799 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×4096×1024 (fp8)  → 单次 **0.0066 ms** × 28 层 = **0.185 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×1024×2048 (fp8)  → 单次 **0.0058 ms** × 28 层 = **0.163 ms** |
| Logits + Other | 0.122 | 0.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×151936×1024 (float16)  → 单次 **0.1185 ms** × 1 层 = **0.119 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0043): mem-op 43,008B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.260 | 0.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.037): mem-op 387,072B  → 单次 **0.0031 ms** × 28 层 = **0.088 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.017): mem-op 172,032B  → 单次 **0.0031 ms** × 28 层 = **0.086 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.017): mem-op 172,032B  → 单次 **0.0031 ms** × 28 层 = **0.086 ms** |
| * GEMM | 0.381 | 1.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×6144×1024 (fp8)  → 单次 **0.0074 ms** × 28 层 = **0.207 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×1024×3072 (fp8)  → 单次 **0.0062 ms** × 28 层 = **0.174 ms** |
| **总计** | **29.908** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:29.91 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h800_sxm` (EMPIRICAL), BS=21, TPOT=29.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.146 | 97.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=21 s=64176 n=16/n_kv=8 h=128  → 单次 **1.0285 ms** × 28 层 = **28.799 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×4096×1024 (fp8)  → 单次 **0.0066 ms** × 28 层 = **0.185 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×1024×2048 (fp8)  → 单次 **0.0058 ms** × 28 层 = **0.163 ms** |
| Logits + Other | 0.122 | 0.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×151936×1024 (float16)  → 单次 **0.1185 ms** × 1 层 = **0.119 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0043): mem-op 43,008B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.260 | 0.9% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.037): mem-op 387,072B  → 单次 **0.0031 ms** × 28 层 = **0.088 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.017): mem-op 172,032B  → 单次 **0.0031 ms** × 28 层 = **0.086 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.017): mem-op 172,032B  → 单次 **0.0031 ms** × 28 层 = **0.086 ms** |
| * GEMM | 0.381 | 1.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×6144×1024 (fp8)  → 单次 **0.0074 ms** × 28 层 = **0.207 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×1024×3072 (fp8)  → 单次 **0.0062 ms** × 28 层 = **0.174 ms** |
| **总计** | **29.908** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:29.91 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `ascend_950pr` (EMPIRICAL), BS=16, TPOT=47.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 46.300 | 98.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=16 s=64176 n=16/n_kv=8 h=128  → 单次 **1.6407 ms** × 28 层 = **45.941 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×4096×1024 (nvfp4)  → 单次 **0.0069 ms** × 28 层 = **0.193 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×1024×2048 (nvfp4)  → 单次 **0.0059 ms** × 28 层 = **0.166 ms** |
| Logits + Other | 0.250 | 0.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×151936×1024 (float16)  → 单次 **0.2469 ms** × 1 层 = **0.247 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0068): mem-op 32,768B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.264 | 0.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.057): mem-op 294,912B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.026): mem-op 131,072B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.026): mem-op 131,072B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms** |
| * GEMM | 0.398 | 0.8% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×6144×1024 (nvfp4)  → 单次 **0.0078 ms** × 28 层 = **0.219 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×1024×3072 (nvfp4)  → 单次 **0.0064 ms** × 28 层 = **0.180 ms** |
| **总计** | **47.212** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:47.21 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `h200_sxm` (EMPIRICAL), BS=39, TPOT=38.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 37.655 | 98.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=39 s=64176 n=16/n_kv=8 h=128  → 单次 **1.3331 ms** × 28 层 = **37.327 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 39×4096×1024 (fp8)  → 单次 **0.0061 ms** × 28 层 = **0.172 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 39×1024×2048 (fp8)  → 单次 **0.0056 ms** × 28 层 = **0.156 ms** |
| Logits + Other | 0.087 | 0.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 39×151936×1024 (float16)  → 单次 **0.0841 ms** × 1 层 = **0.084 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0055): mem-op 79,872B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.262 | 0.7% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.047): mem-op 718,848B  → 单次 **0.0032 ms** × 28 层 = **0.089 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.022): mem-op 319,488B  → 单次 **0.0031 ms** × 28 层 = **0.086 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.022): mem-op 319,488B  → 单次 **0.0031 ms** × 28 层 = **0.086 ms** |
| * GEMM | 0.352 | 0.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 39×6144×1024 (fp8)  → 单次 **0.0067 ms** × 28 层 = **0.188 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 39×1024×3072 (fp8)  → 单次 **0.0059 ms** × 28 层 = **0.164 ms** |
| **总计** | **38.356** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:38.36 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `l20` (EMPIRICAL), BS=9, TPOT=49.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 48.393 | 97.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=9 s=64176 n=16/n_kv=8 h=128  → 单次 **1.7091 ms** × 28 层 = **47.855 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×4096×1024 (fp8)  → 单次 **0.0111 ms** × 28 层 = **0.312 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×1024×2048 (fp8)  → 单次 **0.0081 ms** × 28 层 = **0.226 ms** |
| Logits + Other | 0.457 | 0.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×151936×1024 (float16)  → 单次 **0.4542 ms** × 1 层 = **0.454 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.007): mem-op 18,432B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.265 | 0.5% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.059): mem-op 165,888B  → 单次 **0.0032 ms** × 28 层 = **0.091 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.027): mem-op 73,728B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.027): mem-op 73,728B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms** |
| * GEMM | 0.666 | 1.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×6144×1024 (fp8)  → 单次 **0.0142 ms** × 28 层 = **0.397 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×1024×3072 (fp8)  → 单次 **0.0096 ms** × 28 层 = **0.269 ms** |
| **总计** | **49.781** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.78 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi308x` (EMPIRICAL), BS=54, TPOT=47.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 47.146 | 98.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=54 s=64176 n=16/n_kv=8 h=128  → 单次 **1.6717 ms** × 28 层 = **46.808 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 54×4096×1024 (fp8)  → 单次 **0.0064 ms** × 28 层 = **0.179 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 54×1024×2048 (fp8)  → 单次 **0.0057 ms** × 28 层 = **0.160 ms** |
| Logits + Other | 0.106 | 0.2% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 54×151936×1024 (float16)  → 单次 **0.1035 ms** × 1 层 = **0.103 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0069): mem-op 110,592B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.264 | 0.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.058): mem-op 995,328B  → 单次 **0.0032 ms** × 28 层 = **0.091 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.027): mem-op 442,368B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.027): mem-op 442,368B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms** |
| * GEMM | 0.368 | 0.8% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 54×6144×1024 (fp8)  → 单次 **0.0071 ms** × 28 层 = **0.199 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 54×1024×3072 (fp8)  → 单次 **0.0060 ms** × 28 层 = **0.169 ms** |
| **总计** | **47.885** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:47.88 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `mi355x` (EMPIRICAL), BS=82, TPOT=48.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 47.386 | 98.7% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=82 s=64176 n=16/n_kv=8 h=128  → 单次 **1.6818 ms** × 28 层 = **47.089 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×4096×1024 (nvfp4)  → 单次 **0.0054 ms** × 28 层 = **0.151 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×1024×2048 (nvfp4)  → 单次 **0.0052 ms** × 28 层 = **0.146 ms** |
| Logits + Other | 0.056 | 0.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×151936×1024 (float16)  → 单次 **0.0525 ms** × 1 层 = **0.053 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0069): mem-op 167,936B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.264 | 0.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.058): mem-op 1,511,424B  → 单次 **0.0032 ms** × 28 层 = **0.091 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.027): mem-op 671,744B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.027): mem-op 671,744B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms** |
| * GEMM | 0.305 | 0.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×6144×1024 (nvfp4)  → 单次 **0.0056 ms** × 28 层 = **0.157 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×1024×3072 (nvfp4)  → 单次 **0.0053 ms** × 28 层 = **0.149 ms** |
| **总计** | **48.012** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.01 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090` (EMPIRICAL), BS=5, TPOT=24.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.288 | 94.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=5 s=64176 n=16/n_kv=8 h=128  → 单次 **0.8139 ms** × 28 层 = **22.788 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×4096×1024 (fp8)  → 单次 **0.0102 ms** × 28 层 = **0.287 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×1024×2048 (fp8)  → 单次 **0.0076 ms** × 28 层 = **0.213 ms** |
| Logits + Other | 0.391 | 1.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×151936×1024 (float16)  → 单次 **0.3878 ms** × 1 层 = **0.388 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0034): mem-op 10,240B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.258 | 1.1% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.029): mem-op 92,160B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.013): mem-op 40,960B  → 单次 **0.0031 ms** × 28 层 = **0.085 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.013): mem-op 40,960B  → 单次 **0.0031 ms** × 28 层 = **0.085 ms** |
| * GEMM | 0.610 | 2.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×6144×1024 (fp8)  → 单次 **0.0128 ms** × 28 层 = **0.360 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×1024×3072 (fp8)  → 单次 **0.0089 ms** × 28 层 = **0.250 ms** |
| **总计** | **24.546** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:24.55 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx4090_48gb` (EMPIRICAL), BS=10, TPOT=47.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 46.077 | 97.3% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=10 s=64176 n=16/n_kv=8 h=128  → 单次 **1.6277 ms** × 28 层 = **45.576 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×4096×1024 (fp8)  → 单次 **0.0103 ms** × 28 层 = **0.287 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×1024×2048 (fp8)  → 单次 **0.0076 ms** × 28 层 = **0.214 ms** |
| Logits + Other | 0.393 | 0.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×151936×1024 (float16)  → 单次 **0.3897 ms** × 1 层 = **0.390 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0067): mem-op 20,480B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.264 | 0.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.057): mem-op 184,320B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.026): mem-op 81,920B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.026): mem-op 81,920B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms** |
| * GEMM | 0.612 | 1.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×6144×1024 (fp8)  → 单次 **0.0129 ms** × 28 层 = **0.361 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 10×1024×3072 (fp8)  → 单次 **0.0090 ms** × 28 层 = **0.251 ms** |
| **总计** | **47.346** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:47.35 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx5090` (EMPIRICAL), BS=7, TPOT=19.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18.215 | 95.5% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=7 s=64176 n=16/n_kv=8 h=128  → 单次 **0.6381 ms** × 28 层 = **17.866 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×4096×1024 (nvfp4)  → 单次 **0.0067 ms** × 28 层 = **0.186 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×1024×2048 (nvfp4)  → 单次 **0.0058 ms** × 28 层 = **0.163 ms** |
| Logits + Other | 0.221 | 1.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×151936×1024 (float16)  → 单次 **0.2176 ms** × 1 层 = **0.218 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0026): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.257 | 1.3% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.023): mem-op 129,024B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.01): mem-op 57,344B  → 单次 **0.0030 ms** × 28 层 = **0.085 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.01): mem-op 57,344B  → 单次 **0.0030 ms** × 28 层 = **0.085 ms** |
| * GEMM | 0.384 | 2.0% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×6144×1024 (nvfp4)  → 单次 **0.0075 ms** × 28 层 = **0.209 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 7×1024×3072 (nvfp4)  → 单次 **0.0062 ms** × 28 层 = **0.175 ms** |
| **总计** | **19.077** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:19.08 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_5000` (EMPIRICAL), BS=14, TPOT=49.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 48.229 | 98.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=14 s=64176 n=16/n_kv=8 h=128  → 单次 **1.7091 ms** × 28 层 = **47.855 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×4096×1024 (nvfp4)  → 单次 **0.0072 ms** × 28 层 = **0.202 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×1024×2048 (nvfp4)  → 单次 **0.0061 ms** × 28 层 = **0.171 ms** |
| Logits + Other | 0.296 | 0.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×151936×1024 (float16)  → 单次 **0.2934 ms** × 1 层 = **0.293 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.007): mem-op 28,672B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.265 | 0.5% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.059): mem-op 258,048B  → 单次 **0.0032 ms** × 28 层 = **0.091 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.027): mem-op 114,688B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.027): mem-op 114,688B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms** |
| * GEMM | 0.421 | 0.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×6144×1024 (nvfp4)  → 单次 **0.0083 ms** × 28 层 = **0.234 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 14×1024×3072 (nvfp4)  → 单次 **0.0067 ms** × 28 层 = **0.187 ms** |
| **总计** | **49.210** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.21 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `rtx_pro_6000` (EMPIRICAL), BS=16, TPOT=47.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 46.386 | 98.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=16 s=64176 n=16/n_kv=8 h=128  → 单次 **1.6438 ms** × 28 层 = **46.027 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×4096×1024 (nvfp4)  → 单次 **0.0069 ms** × 28 层 = **0.193 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×1024×2048 (nvfp4)  → 单次 **0.0059 ms** × 28 层 = **0.166 ms** |
| Logits + Other | 0.250 | 0.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×151936×1024 (float16)  → 单次 **0.2474 ms** × 1 层 = **0.247 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0068): mem-op 32,768B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.264 | 0.6% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.057): mem-op 294,912B  → 单次 **0.0032 ms** × 28 层 = **0.090 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.026): mem-op 131,072B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.026): mem-op 131,072B  → 单次 **0.0031 ms** × 28 层 = **0.087 ms** |
| * GEMM | 0.399 | 0.8% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×6144×1024 (nvfp4)  → 单次 **0.0078 ms** × 28 层 = **0.219 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 16×1024×3072 (nvfp4)  → 单次 **0.0064 ms** × 28 层 = **0.180 ms** |
| **总计** | **47.299** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:47.30 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=64000, `vera_rubin` (EMPIRICAL), BS=82, TPOT=18.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.410 | 96.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=82 s=64176 n=16/n_kv=8 h=128  → 单次 **0.6115 ms** × 28 层 = **17.123 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×4096×1024 (nvfp4)  → 单次 **0.0051 ms** × 28 层 = **0.144 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×1024×2048 (nvfp4)  → 单次 **0.0051 ms** × 28 层 = **0.142 ms** |
| Logits + Other | 0.027 | 0.2% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×151936×1024 (float16)  → 单次 **0.0241 ms** × 1 层 = **0.024 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0025): mem-op 167,936B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.257 | 1.4% | `generation_act_gate` (query_mem_op, memory, empirical ÷0.022): mem-op 1,511,424B  → 单次 **0.0031 ms** × 28 层 = **0.086 ms**<br>`generation_add_norm_1` (query_mem_op, memory, empirical ÷0.01): mem-op 671,744B  → 单次 **0.0030 ms** × 28 层 = **0.085 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.01): mem-op 671,744B  → 单次 **0.0030 ms** × 28 层 = **0.085 ms** |
| * GEMM | 0.289 | 1.6% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×6144×1024 (nvfp4)  → 单次 **0.0052 ms** × 28 层 = **0.146 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×1024×3072 (nvfp4)  → 单次 **0.0051 ms** × 28 层 = **0.143 ms** |
| **总计** | **17.983** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:17.98 ms(100.0%)  — 通信/计算 = 0.00×

## 通信 vs 计算汇总


**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 37.84 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 35.42 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 35.17 | 100.0% | 0.00× |

**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 25.27 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 23.62 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 23.50 | 100.0% | 0.00× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 23.13 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 23.32 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 23.51 | 100.0% | 0.00× |

**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 37.40 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 37.83 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 37.76 | 100.0% | 0.00× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 23.79 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 24.01 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 23.97 | 100.0% | 0.00× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 35.98 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 36.45 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 36.38 | 100.0% | 0.00× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 23.73 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 23.87 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 23.27 | 100.0% | 0.00× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 23.73 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 23.87 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 23.27 | 100.0% | 0.00× |

**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.95 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 49.85 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 48.61 | 100.0% | 0.00× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 30.16 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 30.09 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 30.03 | 100.0% | 0.00× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.86 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 49.91 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 47.68 | 100.0% | 0.00× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 40.07 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 37.92 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 37.66 | 100.0% | 0.00× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 37.40 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 37.83 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 37.76 | 100.0% | 0.00× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 20.22 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 19.02 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 18.99 | 100.0% | 0.00× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 45.31 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 44.60 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 44.52 | 100.0% | 0.00× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 15.93 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 15.66 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 14.61 | 100.0% | 0.00× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 50.00 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 49.75 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 49.66 | 100.0% | 0.00× |

**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.90 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 49.94 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 48.70 | 100.0% | 0.00× |

**`vera_rubin` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 13.58 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 13.76 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 13.73 | 100.0% | 0.00× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 48.11 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 45.10 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 44.77 | 100.0% | 0.00× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 32.40 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 30.34 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 30.19 | 100.0% | 0.00× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 29.72 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 29.97 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 30.20 | 100.0% | 0.00× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 47.56 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 48.10 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 48.01 | 100.0% | 0.00× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 30.55 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 30.83 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 30.78 | 100.0% | 0.00× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 45.79 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 46.37 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 46.29 | 100.0% | 0.00× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 30.48 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 30.65 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 29.91 | 100.0% | 0.00× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 30.48 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 30.65 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 29.91 | 100.0% | 0.00× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.97 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 48.74 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 47.21 | 100.0% | 0.00× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 38.51 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 38.43 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 38.36 | 100.0% | 0.00× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.79 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 49.87 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 49.78 | 100.0% | 0.00× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.99 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 48.21 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 47.88 | 100.0% | 0.00× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 47.57 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 48.10 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 48.01 | 100.0% | 0.00× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 26.08 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 24.59 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 24.55 | 100.0% | 0.00× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.83 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 49.72 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 47.35 | 100.0% | 0.00× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 20.72 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 20.39 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 19.08 | 100.0% | 0.00× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.89 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 49.30 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 49.21 | 100.0% | 0.00× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.88 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 48.83 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 47.30 | 100.0% | 0.00× |

**`vera_rubin` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 17.79 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 18.01 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 17.98 | 100.0% | 0.00× |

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
| **local batch(per-DP)** | **605** | **404** | **779** | **1261** | **802** | **1214** | **333** | **333** | **336** | **605** | **179** | **832** | **1261** | **83** | **190** | **119** | **282** | **335** | **1261** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 605 | 404 | 779 | 1261 | 802 | 1214 | 333 | 333 | 336 | 605 | 179 | 832 | 1261 | 83 | 190 | 119 | 282 | 335 | 1261 | — |
| 单 decode step 延时(= TPOT) | 37.834 ms | 25.264 ms | 23.123 ms | 37.392 ms | 23.787 ms | 35.977 ms | 23.726 ms | 23.726 ms | 49.949 ms | 30.152 ms | 49.852 ms | 40.061 ms | 37.399 ms | 20.213 ms | 45.310 ms | 15.925 ms | 49.997 ms | 49.895 ms | 13.576 ms | h20_96gb=0.67×, b200_sxm=0.61×, b300_sxm=0.99×, gb200=0.63×, gb300=0.95×, h100_sxm=0.63×, h800_sxm=0.63×, ascend_950pr=1.32×, h200_sxm=0.80×, l20=1.32×, mi308x=1.06×, mi355x=0.99×, rtx4090=0.53×, rtx4090_48gb=1.20×, rtx5090=0.42×, rtx_pro_5000=1.32×, rtx_pro_6000=1.32×, vera_rubin=0.36×  (越低越好) |
| tokens/s/gpu | 15990.946 | 15990.946 | 33689.323 | 33723.843 | 33716.148 | 33743.759 | 14035.393 | 14035.393 | 6726.918 | 20065.019 | 3590.664 | 20768.282 | 33717.738 | 4106.235 | 4193.344 | 7472.490 | 5640.285 | 6714.165 | 92881.911 | h20_96gb=1.00×, b200_sxm=2.11×, b300_sxm=2.11×, gb200=2.11×, gb300=2.11×, h100_sxm=0.88×, h800_sxm=0.88×, ascend_950pr=0.42×, h200_sxm=1.25×, l20=0.22×, mi308x=1.30×, mi355x=2.11×, rtx4090=0.26×, rtx4090_48gb=0.26×, rtx5090=0.47×, rtx_pro_5000=0.35×, rtx_pro_6000=0.42×, vera_rubin=5.81×  (越高越好) |
| Σ sol_math(SDK 口径) | 4.989 ms | 3.331 ms | 0.346 ms | 0.522 ms | 0.321 ms | 0.450 ms | 0.411 ms | 0.411 ms | 0.825 ms | 0.747 ms | 0.914 ms | 5.002 ms | 0.501 ms | 0.307 ms | 0.702 ms | 0.284 ms | 1.028 ms | 0.684 ms | 0.135 ms | h20_96gb=0.67×, b200_sxm=0.07×, b300_sxm=0.10×, gb200=0.06×, gb300=0.09×, h100_sxm=0.08×, h800_sxm=0.08×, ascend_950pr=0.17×, h200_sxm=0.15×, l20=0.18×, mi308x=1.00×, mi355x=0.10×, rtx4090=0.06×, rtx4090_48gb=0.14×, rtx5090=0.06×, rtx_pro_5000=0.21×, rtx_pro_6000=0.14×, vera_rubin=0.03×  (越低越好) |
| Σ sol_mem(SDK 口径) | 35.074 ms | 23.482 ms | 23.071 ms | 37.303 ms | 23.750 ms | 35.915 ms | 23.728 ms | 23.728 ms | 49.954 ms | 29.959 ms | 49.857 ms | 37.260 ms | 37.303 ms | 20.215 ms | 45.315 ms | 15.927 ms | 49.978 ms | 49.900 ms | 13.565 ms | h20_96gb=0.67×, b200_sxm=0.66×, b300_sxm=1.06×, gb200=0.68×, gb300=1.02×, h100_sxm=0.68×, h800_sxm=0.68×, ascend_950pr=1.42×, h200_sxm=0.85×, l20=1.42×, mi308x=1.06×, mi355x=1.06×, rtx4090=0.58×, rtx4090_48gb=1.29×, rtx5090=0.45×, rtx_pro_5000=1.42×, rtx_pro_6000=1.42×, vera_rubin=0.39×  (越低越好) |
| MFU | 13.18 % | 13.18 % | 1.50 % | 1.40 % | 1.35 % | 1.25 % | 1.73 % | 1.73 % | 1.65 % | 2.48 % | 1.83 % | 12.48 % | 1.34 % | 1.52 % | 1.55 % | 1.78 % | 2.06 % | 1.37 % | 0.99 % | h20_96gb=1.00×, b200_sxm=0.11×, b300_sxm=0.11×, gb200=0.10×, gb300=0.09×, h100_sxm=0.13×, h800_sxm=0.13×, ascend_950pr=0.13×, h200_sxm=0.19×, l20=0.14×, mi308x=0.95×, mi355x=0.10×, rtx4090=0.12×, rtx4090_48gb=0.12×, rtx5090=0.14×, rtx_pro_5000=0.16×, rtx_pro_6000=0.10×, vera_rubin=0.08×  (越高越好) |
| MBU | 92.70 % | 92.94 % | 99.76 % | 99.75 % | 99.84 % | 99.82 % | 100.00 % | 100.00 % | 100.00 % | 99.35 % | 100.00 % | 93.00 % | 99.73 % | 100.00 % | 100.00 % | 100.00 % | 99.95 % | 100.00 % | 99.90 % | h20_96gb=1.00×, b200_sxm=1.08×, b300_sxm=1.08×, gb200=1.08×, gb300=1.08×, h100_sxm=1.08×, h800_sxm=1.08×, ascend_950pr=1.08×, h200_sxm=1.07×, l20=1.08×, mi308x=1.00×, mi355x=1.08×, rtx4090=1.08×, rtx4090_48gb=1.08×, rtx5090=1.08×, rtx_pro_5000=1.08×, rtx_pro_6000=1.08×, vera_rubin=1.08×  (越高越好) |
| 显存合计 / 容量 | 141.0 / 141 GiB (✅) | 95.9 / 96 GiB (✅) | 179.8 / 180 GiB (✅) | 288.0 / 288 GiB (✅) | 185.0 / 185 GiB (✅) | 277.4 / 278 GiB (✅) | 80.0 / 80 GiB (✅) | 80.0 / 80 GiB (✅) | 80.5 / 128 GiB (✅) | 141.0 / 141 GiB (✅) | 45.4 / 48 GiB (✅) | 191.9 / 192 GiB (✅) | 288.0 / 288 GiB (✅) | 23.9 / 24 GiB (✅) | 47.9 / 48 GiB (✅) | 31.8 / 32 GiB (✅) | 68.4 / 72 GiB (✅) | 80.3 / 96 GiB (✅) | 288.0 / 288 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=605  TPOT=37.83ms  tok/s/gpu=15990.9 | max_bs=404  TPOT=25.26ms  tok/s/gpu=15990.9 | max_bs=779  TPOT=23.12ms  tok/s/gpu=33689.3 | max_bs=1261  TPOT=37.39ms  tok/s/gpu=33723.8 | max_bs=802  TPOT=23.79ms  tok/s/gpu=33716.1 | max_bs=1214  TPOT=35.98ms  tok/s/gpu=33743.8 | max_bs=333  TPOT=23.73ms  tok/s/gpu=14035.4 | max_bs=333  TPOT=23.73ms  tok/s/gpu=14035.4 | max_bs=336  TPOT=49.95ms  tok/s/gpu=6726.9 | — | max_bs=605  TPOT=30.15ms  tok/s/gpu=20065.0 | max_bs=179  TPOT=49.85ms  tok/s/gpu=3590.7 | max_bs=832  TPOT=40.06ms  tok/s/gpu=20768.3 | max_bs=1261  TPOT=37.40ms  tok/s/gpu=33717.7 | max_bs=83  TPOT=20.21ms  tok/s/gpu=4106.2 | max_bs=190  TPOT=45.31ms  tok/s/gpu=4193.3 | max_bs=119  TPOT=15.93ms  tok/s/gpu=7472.5 | max_bs=282  TPOT=50.00ms  tok/s/gpu=5640.3 | max_bs=335  TPOT=49.90ms  tok/s/gpu=6714.2 | — | — | — | — | — | — | max_bs=1261  TPOT=13.58ms  tok/s/gpu=92881.9 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 34.621 ms | 23.119 ms | 22.846 ms | 36.982 ms | 23.521 ms | 35.604 ms | 23.322 ms | 23.322 ms | 49.271 ms | 29.572 ms | 48.608 ms | 36.831 ms | 36.982 ms | 19.319 ms | 44.225 ms | 15.511 ms | 49.229 ms | 49.216 ms | 13.448 ms | -11.502 ms | 0.67× |
| GEMM | 3.072 ms | 2.052 ms | 0.184 ms | 0.259 ms | 0.170 ms | 0.229 ms | 0.309 ms | 0.309 ms | 0.478 ms | 0.460 ms | 1.046 ms | 3.080 ms | 0.266 ms | 0.816 ms | 0.906 ms | 0.351 ms | 0.569 ms | 0.478 ms | 0.074 ms | -1.021 ms | 0.67× |
| Elementwise / Norm | 0.144 ms | 0.096 ms | 0.095 ms | 0.154 ms | 0.098 ms | 0.148 ms | 0.097 ms | 0.097 ms | 0.205 ms | 0.123 ms | 0.202 ms | 0.153 ms | 0.154 ms | 0.080 ms | 0.184 ms | 0.065 ms | 0.205 ms | 0.205 ms | 0.056 ms | -0.048 ms | 0.67× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **15990.9**,`h20_96gb` = **15990.9**,后者高 **1.00×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- **显存限制**:`h20` 在 bs=605 时已经占用 **141.0 / 141 GiB**,再加 batch 会 OOM。
  - weights = 0.99 GiB,KV cache = 135.70 GiB,占合计 97%
  - HBM 容量差异:`h20` = 141 GiB,`h20_96gb` = 96 GiB

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| Attention | 34.621  (91.5%) | 23.119  (91.5%) |
| GEMM | 3.072  (8.1%) | 2.052  (8.1%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **34.62 ms**,占 91%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 34.62 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **3.07 ms**,占 8%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 3.07 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**605**
- **全局 batch**(DP=1 × per-DP):**605**

### 在 max_bs=605 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 37.834 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.43 |
| **tokens/s/gpu(单卡吞吐)** | **15990.9** |
| tokens/s(整集群 / 单 decode worker) | 15990.9 |
| seq/s(请求速率) | 80.357 |
| seq/s/gpu | 80.3570 |

### 在 max_bs=605 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 135.70 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.99** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=605 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=605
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
| 单 decode step 延时(= TPOT) | **37.834 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.838 ms |
| TPOT(decode 平均每 token) | 37.834 ms |
| tokens/s/gpu | 15990.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.989 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 35.074 ms |
| MFU(Σ sol_math / 每步实测) | 13.18% |
| MBU(Σ sol_mem / 每步实测)  | 92.70% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 135.70 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.99** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.621 | 91.5% | 8 |
| GEMM | 3.072 | 8.1% | 40 |
| Elementwise / Norm | 0.144 | 0.4% | 32 |
| **合计** | **37.838** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**404**
- **全局 batch**(DP=1 × per-DP):**404**

### 在 max_bs=404 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 25.264 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 39.58 |
| **tokens/s/gpu(单卡吞吐)** | **15990.9** |
| tokens/s(整集群 / 单 decode worker) | 15990.9 |
| seq/s(请求速率) | 80.357 |
| seq/s/gpu | 80.3570 |

### 在 max_bs=404 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 90.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.91** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=404 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=404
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
| 单 decode step 延时(= TPOT) | **25.264 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 25.267 ms |
| TPOT(decode 平均每 token) | 25.264 ms |
| tokens/s/gpu | 15990.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.331 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.482 ms |
| MFU(Σ sol_math / 每步实测) | 13.18% |
| MBU(Σ sol_mem / 每步实测)  | 92.94% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 90.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.91** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.119 | 91.5% | 8 |
| GEMM | 2.052 | 8.1% | 40 |
| Elementwise / Norm | 0.096 | 0.4% | 32 |
| **合计** | **25.267** | 100.0% | 80 |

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


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**779**
- **全局 batch**(DP=1 × per-DP):**779**

### 在 max_bs=779 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.123 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 43.25 |
| **tokens/s/gpu(单卡吞吐)** | **33689.3** |
| tokens/s(整集群 / 单 decode worker) | 33689.3 |
| seq/s(请求速率) | 169.293 |
| seq/s/gpu | 169.2930 |

### 在 max_bs=779 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 174.73 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.84** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=779 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=779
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
| 单 decode step 延时(= TPOT) | **23.123 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.126 ms |
| TPOT(decode 平均每 token) | 23.123 ms |
| tokens/s/gpu | 33689.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.346 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.071 ms |
| MFU(Σ sol_math / 每步实测) | 1.50% |
| MBU(Σ sol_mem / 每步实测)  | 99.76% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 174.73 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.84** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.846 | 98.8% | 8 |
| GEMM | 0.184 | 0.8% | 40 |
| Elementwise / Norm | 0.095 | 0.4% | 32 |
| **合计** | **23.126** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1261**
- **全局 batch**(DP=1 × per-DP):**1261**

### 在 max_bs=1261 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 37.392 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.74 |
| **tokens/s/gpu(单卡吞吐)** | **33723.8** |
| tokens/s(整集群 / 单 decode worker) | 33723.8 |
| seq/s(请求速率) | 169.467 |
| seq/s/gpu | 169.4670 |

### 在 max_bs=1261 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 282.85 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.96** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1261 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1261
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
| 单 decode step 延时(= TPOT) | **37.392 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.396 ms |
| TPOT(decode 平均每 token) | 37.392 ms |
| tokens/s/gpu | 33723.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.522 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.303 ms |
| MFU(Σ sol_math / 每步实测) | 1.40% |
| MBU(Σ sol_mem / 每步实测)  | 99.75% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 282.85 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.96** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.982 | 98.9% | 8 |
| GEMM | 0.259 | 0.7% | 40 |
| Elementwise / Norm | 0.154 | 0.4% | 32 |
| **合计** | **37.396** | 100.0% | 80 |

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


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**802**
- **全局 batch**(DP=1 × per-DP):**802**

### 在 max_bs=802 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.787 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 42.04 |
| **tokens/s/gpu(单卡吞吐)** | **33716.1** |
| tokens/s(整集群 / 单 decode worker) | 33716.1 |
| seq/s(请求速率) | 169.428 |
| seq/s/gpu | 169.4280 |

### 在 max_bs=802 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 179.89 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **185.00** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=802 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=802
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
| 单 decode step 延时(= TPOT) | **23.787 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.789 ms |
| TPOT(decode 平均每 token) | 23.787 ms |
| tokens/s/gpu | 33716.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.321 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.750 ms |
| MFU(Σ sol_math / 每步实测) | 1.35% |
| MBU(Σ sol_mem / 每步实测)  | 99.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 179.89 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **185.00** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.521 | 98.9% | 8 |
| GEMM | 0.170 | 0.7% | 40 |
| Elementwise / Norm | 0.098 | 0.4% | 32 |
| **合计** | **23.789** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**1214**
- **全局 batch**(DP=1 × per-DP):**1214**

### 在 max_bs=1214 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 35.977 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 27.80 |
| **tokens/s/gpu(单卡吞吐)** | **33743.8** |
| tokens/s(整集群 / 单 decode worker) | 33743.8 |
| seq/s(请求速率) | 169.567 |
| seq/s/gpu | 169.5670 |

### 在 max_bs=1214 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 272.31 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **277.42** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1214 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1214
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
| 单 decode step 延时(= TPOT) | **35.977 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 35.981 ms |
| TPOT(decode 平均每 token) | 35.977 ms |
| tokens/s/gpu | 33743.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.450 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 35.915 ms |
| MFU(Σ sol_math / 每步实测) | 1.25% |
| MBU(Σ sol_mem / 每步实测)  | 99.82% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 272.31 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **277.42** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.604 | 99.0% | 8 |
| GEMM | 0.229 | 0.6% | 40 |
| Elementwise / Norm | 0.148 | 0.4% | 32 |
| **合计** | **35.981** | 100.0% | 80 |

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


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**333**
- **全局 batch**(DP=1 × per-DP):**333**

### 在 max_bs=333 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.726 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 42.15 |
| **tokens/s/gpu(单卡吞吐)** | **14035.4** |
| tokens/s(整集群 / 单 decode worker) | 14035.4 |
| seq/s(请求速率) | 70.530 |
| seq/s/gpu | 70.5300 |

### 在 max_bs=333 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 74.69 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.98** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=333 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=333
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
| 单 decode step 延时(= TPOT) | **23.726 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.728 ms |
| TPOT(decode 平均每 token) | 23.726 ms |
| tokens/s/gpu | 14035.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.411 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.728 ms |
| MFU(Σ sol_math / 每步实测) | 1.73% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 74.69 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.98** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.322 | 98.3% | 8 |
| GEMM | 0.309 | 1.3% | 40 |
| Elementwise / Norm | 0.097 | 0.4% | 32 |
| **合计** | **23.728** | 100.0% | 80 |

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


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**333**
- **全局 batch**(DP=1 × per-DP):**333**

### 在 max_bs=333 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.726 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 42.15 |
| **tokens/s/gpu(单卡吞吐)** | **14035.4** |
| tokens/s(整集群 / 单 decode worker) | 14035.4 |
| seq/s(请求速率) | 70.530 |
| seq/s/gpu | 70.5300 |

### 在 max_bs=333 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 74.69 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.98** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=333 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=333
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
| 单 decode step 延时(= TPOT) | **23.726 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.728 ms |
| TPOT(decode 平均每 token) | 23.726 ms |
| tokens/s/gpu | 14035.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.411 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.728 ms |
| MFU(Σ sol_math / 每步实测) | 1.73% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 74.69 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.98** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.322 | 98.3% | 8 |
| GEMM | 0.309 | 1.3% | 40 |
| Elementwise / Norm | 0.097 | 0.4% | 32 |
| **合计** | **23.728** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**336**
- **全局 batch**(DP=1 × per-DP):**336**

### 在 max_bs=336 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.949 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.02 |
| **tokens/s/gpu(单卡吞吐)** | **6726.9** |
| tokens/s(整集群 / 单 decode worker) | 6726.9 |
| seq/s(请求速率) | 33.804 |
| seq/s/gpu | 33.8040 |

### 在 max_bs=336 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 75.37 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **80.48** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=336 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=336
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
| 单 decode step 延时(= TPOT) | **49.949 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.954 ms |
| TPOT(decode 平均每 token) | 49.949 ms |
| tokens/s/gpu | 6726.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.825 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 49.954 ms |
| MFU(Σ sol_math / 每步实测) | 1.65% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 75.37 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **80.48** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 49.271 | 98.6% | 8 |
| GEMM | 0.478 | 1.0% | 40 |
| Elementwise / Norm | 0.205 | 0.4% | 32 |
| **合计** | **49.954** | 100.0% | 80 |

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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**605**
- **全局 batch**(DP=1 × per-DP):**605**

### 在 max_bs=605 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.152 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 33.16 |
| **tokens/s/gpu(单卡吞吐)** | **20065.0** |
| tokens/s(整集群 / 单 decode worker) | 20065.0 |
| seq/s(请求速率) | 100.829 |
| seq/s/gpu | 100.8290 |

### 在 max_bs=605 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 135.70 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.99** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=605 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=605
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
| 单 decode step 延时(= TPOT) | **30.152 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.155 ms |
| TPOT(decode 平均每 token) | 30.152 ms |
| tokens/s/gpu | 20065.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.747 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.959 ms |
| MFU(Σ sol_math / 每步实测) | 2.48% |
| MBU(Σ sol_mem / 每步实测)  | 99.35% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 135.70 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.99** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.572 | 98.1% | 8 |
| GEMM | 0.460 | 1.5% | 40 |
| Elementwise / Norm | 0.123 | 0.4% | 32 |
| **合计** | **30.155** | 100.0% | 80 |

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


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**179**
- **全局 batch**(DP=1 × per-DP):**179**

### 在 max_bs=179 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.852 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.06 |
| **tokens/s/gpu(单卡吞吐)** | **3590.7** |
| tokens/s(整集群 / 单 decode worker) | 3590.7 |
| seq/s(请求速率) | 18.044 |
| seq/s/gpu | 18.0440 |

### 在 max_bs=179 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 40.15 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **45.44** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=179 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=179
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
| 单 decode step 延时(= TPOT) | **49.852 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.857 ms |
| TPOT(decode 平均每 token) | 49.852 ms |
| tokens/s/gpu | 3590.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.914 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 49.857 ms |
| MFU(Σ sol_math / 每步实测) | 1.83% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 40.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **45.44** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 48.608 | 97.5% | 8 |
| GEMM | 1.046 | 2.1% | 40 |
| Elementwise / Norm | 0.202 | 0.4% | 32 |
| **合计** | **49.857** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**832**
- **全局 batch**(DP=1 × per-DP):**832**

### 在 max_bs=832 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 40.061 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 24.96 |
| **tokens/s/gpu(单卡吞吐)** | **20768.3** |
| tokens/s(整集群 / 单 decode worker) | 20768.3 |
| seq/s(请求速率) | 104.363 |
| seq/s/gpu | 104.3630 |

### 在 max_bs=832 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 186.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **191.91** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=832 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=832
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
| 单 decode step 延时(= TPOT) | **40.061 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 40.065 ms |
| TPOT(decode 平均每 token) | 40.061 ms |
| tokens/s/gpu | 20768.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.002 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.260 ms |
| MFU(Σ sol_math / 每步实测) | 12.48% |
| MBU(Σ sol_mem / 每步实测)  | 93.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 186.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.91** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.831 | 91.9% | 8 |
| GEMM | 3.080 | 7.7% | 40 |
| Elementwise / Norm | 0.153 | 0.4% | 32 |
| **合计** | **40.065** | 100.0% | 80 |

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


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1261**
- **全局 batch**(DP=1 × per-DP):**1261**

### 在 max_bs=1261 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 37.399 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.74 |
| **tokens/s/gpu(单卡吞吐)** | **33717.7** |
| tokens/s(整集群 / 单 decode worker) | 33717.7 |
| seq/s(请求速率) | 169.436 |
| seq/s/gpu | 169.4360 |

### 在 max_bs=1261 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 282.85 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.96** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1261 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1261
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
| 单 decode step 延时(= TPOT) | **37.399 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.403 ms |
| TPOT(decode 平均每 token) | 37.399 ms |
| tokens/s/gpu | 33717.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.501 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.303 ms |
| MFU(Σ sol_math / 每步实测) | 1.34% |
| MBU(Σ sol_mem / 每步实测)  | 99.73% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 282.85 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.96** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.982 | 98.9% | 8 |
| GEMM | 0.266 | 0.7% | 40 |
| Elementwise / Norm | 0.154 | 0.4% | 32 |
| **合计** | **37.403** | 100.0% | 80 |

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


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**83**
- **全局 batch**(DP=1 × per-DP):**83**

### 在 max_bs=83 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 20.213 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 49.47 |
| **tokens/s/gpu(单卡吞吐)** | **4106.2** |
| tokens/s(整集群 / 单 decode worker) | 4106.2 |
| seq/s(请求速率) | 20.634 |
| seq/s/gpu | 20.6340 |

### 在 max_bs=83 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 18.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **23.91** / 24.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=83 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=83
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
| 单 decode step 延时(= TPOT) | **20.213 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 20.215 ms |
| TPOT(decode 平均每 token) | 20.213 ms |
| tokens/s/gpu | 4106.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.307 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 20.215 ms |
| MFU(Σ sol_math / 每步实测) | 1.52% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 18.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **23.91** / 24.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19.319 | 95.6% | 8 |
| GEMM | 0.816 | 4.0% | 40 |
| Elementwise / Norm | 0.080 | 0.4% | 32 |
| **合计** | **20.215** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**190**
- **全局 batch**(DP=1 × per-DP):**190**

### 在 max_bs=190 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 45.310 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.07 |
| **tokens/s/gpu(单卡吞吐)** | **4193.3** |
| tokens/s(整集群 / 单 decode worker) | 4193.3 |
| seq/s(请求速率) | 21.072 |
| seq/s/gpu | 21.0720 |

### 在 max_bs=190 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 42.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **47.91** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=190 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=190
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
| 单 decode step 延时(= TPOT) | **45.310 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 45.315 ms |
| TPOT(decode 平均每 token) | 45.310 ms |
| tokens/s/gpu | 4193.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.702 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 45.315 ms |
| MFU(Σ sol_math / 每步实测) | 1.55% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 42.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.91** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 44.225 | 97.6% | 8 |
| GEMM | 0.906 | 2.0% | 40 |
| Elementwise / Norm | 0.184 | 0.4% | 32 |
| **合计** | **45.315** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**119**
- **全局 batch**(DP=1 × per-DP):**119**

### 在 max_bs=119 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 15.925 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 62.79 |
| **tokens/s/gpu(单卡吞吐)** | **7472.5** |
| tokens/s(整集群 / 单 decode worker) | 7472.5 |
| seq/s(请求速率) | 37.550 |
| seq/s/gpu | 37.5500 |

### 在 max_bs=119 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 26.69 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **31.80** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=119 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=119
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
| 单 decode step 延时(= TPOT) | **15.925 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.927 ms |
| TPOT(decode 平均每 token) | 15.925 ms |
| tokens/s/gpu | 7472.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.284 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.927 ms |
| MFU(Σ sol_math / 每步实测) | 1.78% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 26.69 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **31.80** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 15.511 | 97.4% | 8 |
| GEMM | 0.351 | 2.2% | 40 |
| Elementwise / Norm | 0.065 | 0.4% | 32 |
| **合计** | **15.927** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**282**
- **全局 batch**(DP=1 × per-DP):**282**

### 在 max_bs=282 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.997 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **5640.3** |
| tokens/s(整集群 / 单 decode worker) | 5640.3 |
| seq/s(请求速率) | 28.343 |
| seq/s/gpu | 28.3430 |

### 在 max_bs=282 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 63.25 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **68.37** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=282 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=282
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
| 单 decode step 延时(= TPOT) | **49.997 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 50.003 ms |
| TPOT(decode 平均每 token) | 49.997 ms |
| tokens/s/gpu | 5640.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.028 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 49.978 ms |
| MFU(Σ sol_math / 每步实测) | 2.06% |
| MBU(Σ sol_mem / 每步实测)  | 99.95% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 63.25 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **68.37** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 49.229 | 98.5% | 8 |
| GEMM | 0.569 | 1.1% | 40 |
| Elementwise / Norm | 0.205 | 0.4% | 32 |
| **合计** | **50.003** | 100.0% | 80 |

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


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**335**
- **全局 batch**(DP=1 × per-DP):**335**

### 在 max_bs=335 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.895 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.04 |
| **tokens/s/gpu(单卡吞吐)** | **6714.2** |
| tokens/s(整集群 / 单 decode worker) | 6714.2 |
| seq/s(请求速率) | 33.740 |
| seq/s/gpu | 33.7400 |

### 在 max_bs=335 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 75.14 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **80.25** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=335 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=335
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
| 单 decode step 延时(= TPOT) | **49.895 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.900 ms |
| TPOT(decode 平均每 token) | 49.895 ms |
| tokens/s/gpu | 6714.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.684 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 49.900 ms |
| MFU(Σ sol_math / 每步实测) | 1.37% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 75.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **80.25** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 49.216 | 98.6% | 8 |
| GEMM | 0.478 | 1.0% | 40 |
| Elementwise / Norm | 0.205 | 0.4% | 32 |
| **合计** | **49.900** | 100.0% | 80 |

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


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1261**
- **全局 batch**(DP=1 × per-DP):**1261**

### 在 max_bs=1261 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 13.576 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 73.66 |
| **tokens/s/gpu(单卡吞吐)** | **92881.9** |
| tokens/s(整集群 / 单 decode worker) | 92881.9 |
| seq/s(请求速率) | 466.743 |
| seq/s/gpu | 466.7430 |

### 在 max_bs=1261 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 282.85 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.96** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1261 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1261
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
| 单 decode step 延时(= TPOT) | **13.576 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 13.578 ms |
| TPOT(decode 平均每 token) | 13.576 ms |
| tokens/s/gpu | 92881.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.135 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.565 ms |
| MFU(Σ sol_math / 每步实测) | 0.99% |
| MBU(Σ sol_mem / 每步实测)  | 99.90% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 282.85 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.96** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13.448 | 99.0% | 8 |
| GEMM | 0.074 | 0.5% | 40 |
| Elementwise / Norm | 0.056 | 0.4% | 32 |
| **合计** | **13.578** | 100.0% | 80 |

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
| **local batch(per-DP)** | **78** | **52** | **101** | **164** | **104** | **158** | **43** | **43** | **43** | **78** | **23** | **108** | **164** | **10** | **24** | **15** | **36** | **43** | **164** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 78 | 52 | 101 | 164 | 104 | 158 | 43 | 43 | 43 | 78 | 23 | 108 | 164 | 10 | 24 | 15 | 36 | 43 | 164 | — |
| 单 decode step 延时(= TPOT) | 35.424 ms | 23.616 ms | 23.323 ms | 37.827 ms | 24.014 ms | 36.446 ms | 23.869 ms | 23.869 ms | 49.848 ms | 30.090 ms | 49.906 ms | 37.919 ms | 37.827 ms | 19.020 ms | 44.604 ms | 15.659 ms | 49.750 ms | 49.942 ms | 13.755 ms | h20_96gb=0.67×, b200_sxm=0.66×, b300_sxm=1.07×, gb200=0.68×, gb300=1.03×, h100_sxm=0.67×, h800_sxm=0.67×, ascend_950pr=1.41×, h200_sxm=0.85×, l20=1.41×, mi308x=1.07×, mi355x=1.07×, rtx4090=0.54×, rtx4090_48gb=1.26×, rtx5090=0.44×, rtx_pro_5000=1.40×, rtx_pro_6000=1.41×, vera_rubin=0.39×  (越低越好) |
| tokens/s/gpu | 2201.901 | 2201.901 | 4330.521 | 4335.510 | 4330.896 | 4335.206 | 1801.525 | 1801.525 | 862.619 | 2592.223 | 460.865 | 2848.193 | 4335.510 | 525.763 | 538.067 | 957.916 | 723.614 | 861.002 | 11922.653 | h20_96gb=1.00×, b200_sxm=1.97×, b300_sxm=1.97×, gb200=1.97×, gb300=1.97×, h100_sxm=0.82×, h800_sxm=0.82×, ascend_950pr=0.39×, h200_sxm=1.18×, l20=0.21×, mi308x=1.29×, mi355x=1.97×, rtx4090=0.24×, rtx4090_48gb=0.24×, rtx5090=0.44×, rtx_pro_5000=0.33×, rtx_pro_6000=0.39×, vera_rubin=5.41×  (越高越好) |
| Σ sol_math(SDK 口径) | 2.336 ms | 1.557 ms | 0.189 ms | 0.302 ms | 0.175 ms | 0.262 ms | 0.193 ms | 0.193 ms | 0.451 ms | 0.350 ms | 0.426 ms | 2.358 ms | 0.274 ms | 0.134 ms | 0.322 ms | 0.151 ms | 0.552 ms | 0.364 ms | 0.078 ms | h20_96gb=0.67×, b200_sxm=0.08×, b300_sxm=0.13×, gb200=0.08×, gb300=0.11×, h100_sxm=0.08×, h800_sxm=0.08×, ascend_950pr=0.19×, h200_sxm=0.15×, l20=0.18×, mi308x=1.01×, mi355x=0.12×, rtx4090=0.06×, rtx4090_48gb=0.14×, rtx5090=0.06×, rtx_pro_5000=0.24×, rtx_pro_6000=0.16×, vera_rubin=0.03×  (越低越好) |
| Σ sol_mem(SDK 口径) | 35.228 ms | 23.546 ms | 23.323 ms | 37.828 ms | 24.014 ms | 36.446 ms | 23.869 ms | 23.869 ms | 49.849 ms | 30.090 ms | 49.907 ms | 37.679 ms | 37.828 ms | 19.020 ms | 44.605 ms | 15.659 ms | 49.751 ms | 49.943 ms | 13.756 ms | h20_96gb=0.67×, b200_sxm=0.66×, b300_sxm=1.07×, gb200=0.68×, gb300=1.03×, h100_sxm=0.68×, h800_sxm=0.68×, ascend_950pr=1.42×, h200_sxm=0.85×, l20=1.42×, mi308x=1.07×, mi355x=1.07×, rtx4090=0.54×, rtx4090_48gb=1.27×, rtx5090=0.44×, rtx_pro_5000=1.41×, rtx_pro_6000=1.42×, vera_rubin=0.39×  (越低越好) |
| MFU | 6.59 % | 6.59 % | 0.81 % | 0.80 % | 0.73 % | 0.72 % | 0.81 % | 0.81 % | 0.90 % | 1.16 % | 0.85 % | 6.22 % | 0.73 % | 0.71 % | 0.72 % | 0.96 % | 1.11 % | 0.73 % | 0.56 % | h20_96gb=1.00×, b200_sxm=0.12×, b300_sxm=0.12×, gb200=0.11×, gb300=0.11×, h100_sxm=0.12×, h800_sxm=0.12×, ascend_950pr=0.14×, h200_sxm=0.18×, l20=0.13×, mi308x=0.94×, mi355x=0.11×, rtx4090=0.11×, rtx4090_48gb=0.11×, rtx5090=0.15×, rtx_pro_5000=0.17×, rtx_pro_6000=0.11×, vera_rubin=0.09×  (越高越好) |
| MBU | 99.45 % | 99.70 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 99.37 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | h20_96gb=1.00×, b200_sxm=1.01×, b300_sxm=1.01×, gb200=1.01×, gb300=1.01×, h100_sxm=1.01×, h800_sxm=1.01×, ascend_950pr=1.01×, h200_sxm=1.01×, l20=1.01×, mi308x=1.00×, mi355x=1.01×, rtx4090=1.01×, rtx4090_48gb=1.01×, rtx5090=1.01×, rtx_pro_5000=1.01×, rtx_pro_6000=1.01×, vera_rubin=1.01×  (越高越好) |
| 显存合计 / 容量 | 139.4 / 141 GiB (✅) | 94.7 / 96 GiB (✅) | 178.8 / 180 GiB (✅) | 287.1 / 288 GiB (✅) | 184.0 / 185 GiB (✅) | 276.8 / 278 GiB (✅) | 79.2 / 80 GiB (✅) | 79.2 / 80 GiB (✅) | 79.1 / 128 GiB (✅) | 139.4 / 141 GiB (✅) | 44.8 / 48 GiB (✅) | 191.0 / 192 GiB (✅) | 287.1 / 288 GiB (✅) | 22.5 / 24 GiB (✅) | 46.6 / 48 GiB (✅) | 30.9 / 32 GiB (✅) | 67.0 / 72 GiB (✅) | 79.1 / 96 GiB (✅) | 287.1 / 288 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=78  TPOT=35.42ms  tok/s/gpu=2201.9 | max_bs=52  TPOT=23.62ms  tok/s/gpu=2201.9 | max_bs=101  TPOT=23.32ms  tok/s/gpu=4330.5 | max_bs=164  TPOT=37.83ms  tok/s/gpu=4335.5 | max_bs=104  TPOT=24.01ms  tok/s/gpu=4330.9 | max_bs=158  TPOT=36.45ms  tok/s/gpu=4335.2 | max_bs=43  TPOT=23.87ms  tok/s/gpu=1801.5 | max_bs=43  TPOT=23.87ms  tok/s/gpu=1801.5 | max_bs=43  TPOT=49.85ms  tok/s/gpu=862.6 | — | max_bs=78  TPOT=30.09ms  tok/s/gpu=2592.2 | max_bs=23  TPOT=49.91ms  tok/s/gpu=460.9 | max_bs=108  TPOT=37.92ms  tok/s/gpu=2848.2 | max_bs=164  TPOT=37.83ms  tok/s/gpu=4335.5 | max_bs=10  TPOT=19.02ms  tok/s/gpu=525.8 | max_bs=24  TPOT=44.60ms  tok/s/gpu=538.1 | max_bs=15  TPOT=15.66ms  tok/s/gpu=957.9 | max_bs=36  TPOT=49.75ms  tok/s/gpu=723.6 | max_bs=43  TPOT=49.94ms  tok/s/gpu=861.0 | — | — | — | — | — | — | max_bs=164  TPOT=13.76ms  tok/s/gpu=11922.7 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 35.010 ms | 23.340 ms | 23.233 ms | 37.725 ms | 23.923 ms | 36.345 ms | 23.621 ms | 23.621 ms | 49.457 ms | 29.904 ms | 48.988 ms | 37.500 ms | 37.725 ms | 18.256 ms | 43.816 ms | 15.335 ms | 49.293 ms | 49.550 ms | 13.718 ms | -11.670 ms | 0.67× |
| GEMM | 0.396 ms | 0.264 ms | 0.078 ms | 0.082 ms | 0.078 ms | 0.082 ms | 0.235 ms | 0.235 ms | 0.366 ms | 0.170 ms | 0.893 ms | 0.400 ms | 0.082 ms | 0.754 ms | 0.766 ms | 0.316 ms | 0.432 ms | 0.366 ms | 0.030 ms | -0.132 ms | 0.67× |
| Elementwise / Norm | 0.019 ms | 0.012 ms | 0.012 ms | 0.020 ms | 0.013 ms | 0.019 ms | 0.013 ms | 0.013 ms | 0.026 ms | 0.016 ms | 0.026 ms | 0.020 ms | 0.020 ms | 0.010 ms | 0.023 ms | 0.008 ms | 0.026 ms | 0.026 ms | 0.007 ms | -0.006 ms | 0.67× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **2201.9**,`h20_96gb` = **2201.9**,后者高 **1.00×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- **显存限制**:`h20` 在 bs=78 时已经占用 **139.4 / 141 GiB**,再加 batch 会 OOM。
  - weights = 0.99 GiB,KV cache = 134.13 GiB,占合计 97%
  - HBM 容量差异:`h20` = 141 GiB,`h20_96gb` = 96 GiB

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| Attention | 35.010  (98.8%) | 23.340  (98.8%) |
| GEMM | 0.396  (1.1%) | 0.264  (1.1%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **35.01 ms**,占 99%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 35.01 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**78**
- **全局 batch**(DP=1 × per-DP):**78**

### 在 max_bs=78 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 35.424 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 28.23 |
| **tokens/s/gpu(单卡吞吐)** | **2201.9** |
| tokens/s(整集群 / 单 decode worker) | 2201.9 |
| seq/s(请求速率) | 11.065 |
| seq/s/gpu | 11.0650 |

### 在 max_bs=78 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 134.13 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **139.42** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=78 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=78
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
| 单 decode step 延时(= TPOT) | **35.424 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 35.424 ms |
| TPOT(decode 平均每 token) | 35.424 ms |
| tokens/s/gpu | 2201.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.336 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 35.228 ms |
| MFU(Σ sol_math / 每步实测) | 6.59% |
| MBU(Σ sol_mem / 每步实测)  | 99.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 134.13 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **139.42** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 35.010 | 98.8% | 8 |
| GEMM | 0.396 | 1.1% | 40 |
| Elementwise / Norm | 0.019 | 0.1% | 32 |
| **合计** | **35.424** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**52**
- **全局 batch**(DP=1 × per-DP):**52**

### 在 max_bs=52 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.616 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 42.34 |
| **tokens/s/gpu(单卡吞吐)** | **2201.9** |
| tokens/s(整集群 / 单 decode worker) | 2201.9 |
| seq/s(请求速率) | 11.065 |
| seq/s/gpu | 11.0650 |

### 在 max_bs=52 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 89.42 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.71** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=52 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=52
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
| 单 decode step 延时(= TPOT) | **23.616 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.616 ms |
| TPOT(decode 平均每 token) | 23.616 ms |
| tokens/s/gpu | 2201.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.557 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.546 ms |
| MFU(Σ sol_math / 每步实测) | 6.59% |
| MBU(Σ sol_mem / 每步实测)  | 99.70% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 89.42 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.71** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.340 | 98.8% | 8 |
| GEMM | 0.264 | 1.1% | 40 |
| Elementwise / Norm | 0.012 | 0.1% | 32 |
| **合计** | **23.616** | 100.0% | 80 |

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


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**101**
- **全局 batch**(DP=1 × per-DP):**101**

### 在 max_bs=101 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.323 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 42.88 |
| **tokens/s/gpu(单卡吞吐)** | **4330.5** |
| tokens/s(整集群 / 单 decode worker) | 4330.5 |
| seq/s(请求速率) | 21.761 |
| seq/s/gpu | 21.7610 |

### 在 max_bs=101 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 173.69 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **178.80** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=101 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=101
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
| 单 decode step 延时(= TPOT) | **23.323 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.323 ms |
| TPOT(decode 平均每 token) | 23.323 ms |
| tokens/s/gpu | 4330.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.189 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.323 ms |
| MFU(Σ sol_math / 每步实测) | 0.81% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 173.69 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **178.80** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.233 | 99.6% | 8 |
| GEMM | 0.078 | 0.3% | 40 |
| Elementwise / Norm | 0.012 | 0.1% | 32 |
| **合计** | **23.323** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**164**
- **全局 batch**(DP=1 × per-DP):**164**

### 在 max_bs=164 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 37.827 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.44 |
| **tokens/s/gpu(单卡吞吐)** | **4335.5** |
| tokens/s(整集群 / 单 decode worker) | 4335.5 |
| seq/s(请求速率) | 21.786 |
| seq/s/gpu | 21.7860 |

### 在 max_bs=164 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 282.03 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.14** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=164 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=164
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
| 单 decode step 延时(= TPOT) | **37.827 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.828 ms |
| TPOT(decode 平均每 token) | 37.827 ms |
| tokens/s/gpu | 4335.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.302 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.828 ms |
| MFU(Σ sol_math / 每步实测) | 0.80% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 282.03 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.14** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.725 | 99.7% | 8 |
| GEMM | 0.082 | 0.2% | 40 |
| Elementwise / Norm | 0.020 | 0.1% | 32 |
| **合计** | **37.828** | 100.0% | 80 |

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


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**104**
- **全局 batch**(DP=1 × per-DP):**104**

### 在 max_bs=104 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 24.014 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 41.64 |
| **tokens/s/gpu(单卡吞吐)** | **4330.9** |
| tokens/s(整集群 / 单 decode worker) | 4330.9 |
| seq/s(请求速率) | 21.763 |
| seq/s/gpu | 21.7630 |

### 在 max_bs=104 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 178.85 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **183.96** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=104 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=104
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
| 单 decode step 延时(= TPOT) | **24.014 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 24.014 ms |
| TPOT(decode 平均每 token) | 24.014 ms |
| tokens/s/gpu | 4330.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.175 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.014 ms |
| MFU(Σ sol_math / 每步实测) | 0.73% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 178.85 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **183.96** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.923 | 99.6% | 8 |
| GEMM | 0.078 | 0.3% | 40 |
| Elementwise / Norm | 0.013 | 0.1% | 32 |
| **合计** | **24.014** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**158**
- **全局 batch**(DP=1 × per-DP):**158**

### 在 max_bs=158 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 36.446 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 27.44 |
| **tokens/s/gpu(单卡吞吐)** | **4335.2** |
| tokens/s(整集群 / 单 decode worker) | 4335.2 |
| seq/s(请求速率) | 21.785 |
| seq/s/gpu | 21.7850 |

### 在 max_bs=158 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 271.71 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **276.82** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=158 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=158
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
| 单 decode step 延时(= TPOT) | **36.446 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 36.446 ms |
| TPOT(decode 平均每 token) | 36.446 ms |
| tokens/s/gpu | 4335.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.262 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.446 ms |
| MFU(Σ sol_math / 每步实测) | 0.72% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 271.71 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **276.82** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.345 | 99.7% | 8 |
| GEMM | 0.082 | 0.2% | 40 |
| Elementwise / Norm | 0.019 | 0.1% | 32 |
| **合计** | **36.446** | 100.0% | 80 |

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


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**43**
- **全局 batch**(DP=1 × per-DP):**43**

### 在 max_bs=43 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.869 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 41.90 |
| **tokens/s/gpu(单卡吞吐)** | **1801.5** |
| tokens/s(整集群 / 单 decode worker) | 1801.5 |
| seq/s(请求速率) | 9.053 |
| seq/s/gpu | 9.0530 |

### 在 max_bs=43 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 73.95 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.24** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=43 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=43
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
| 单 decode step 延时(= TPOT) | **23.869 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.869 ms |
| TPOT(decode 平均每 token) | 23.869 ms |
| tokens/s/gpu | 1801.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.193 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.869 ms |
| MFU(Σ sol_math / 每步实测) | 0.81% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 73.95 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.24** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.621 | 99.0% | 8 |
| GEMM | 0.235 | 1.0% | 40 |
| Elementwise / Norm | 0.013 | 0.1% | 32 |
| **合计** | **23.869** | 100.0% | 80 |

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


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**43**
- **全局 batch**(DP=1 × per-DP):**43**

### 在 max_bs=43 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.869 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 41.90 |
| **tokens/s/gpu(单卡吞吐)** | **1801.5** |
| tokens/s(整集群 / 单 decode worker) | 1801.5 |
| seq/s(请求速率) | 9.053 |
| seq/s/gpu | 9.0530 |

### 在 max_bs=43 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 73.95 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.24** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=43 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=43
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
| 单 decode step 延时(= TPOT) | **23.869 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.869 ms |
| TPOT(decode 平均每 token) | 23.869 ms |
| tokens/s/gpu | 1801.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.193 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.869 ms |
| MFU(Σ sol_math / 每步实测) | 0.81% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 73.95 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.24** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.621 | 99.0% | 8 |
| GEMM | 0.235 | 1.0% | 40 |
| Elementwise / Norm | 0.013 | 0.1% | 32 |
| **合计** | **23.869** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**43**
- **全局 batch**(DP=1 × per-DP):**43**

### 在 max_bs=43 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.848 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.06 |
| **tokens/s/gpu(单卡吞吐)** | **862.6** |
| tokens/s(整集群 / 单 decode worker) | 862.6 |
| seq/s(请求速率) | 4.335 |
| seq/s/gpu | 4.3350 |

### 在 max_bs=43 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 73.95 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.06** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=43 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=43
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
| 单 decode step 延时(= TPOT) | **49.848 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.849 ms |
| TPOT(decode 平均每 token) | 49.848 ms |
| tokens/s/gpu | 862.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.451 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 49.849 ms |
| MFU(Σ sol_math / 每步实测) | 0.90% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 73.95 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.06** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 49.457 | 99.2% | 8 |
| GEMM | 0.366 | 0.7% | 40 |
| Elementwise / Norm | 0.026 | 0.1% | 32 |
| **合计** | **49.849** | 100.0% | 80 |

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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**78**
- **全局 batch**(DP=1 × per-DP):**78**

### 在 max_bs=78 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.090 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 33.23 |
| **tokens/s/gpu(单卡吞吐)** | **2592.2** |
| tokens/s(整集群 / 单 decode worker) | 2592.2 |
| seq/s(请求速率) | 13.026 |
| seq/s/gpu | 13.0260 |

### 在 max_bs=78 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 134.13 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **139.42** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=78 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=78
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
| 单 decode step 延时(= TPOT) | **30.090 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.090 ms |
| TPOT(decode 平均每 token) | 30.090 ms |
| tokens/s/gpu | 2592.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.350 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.090 ms |
| MFU(Σ sol_math / 每步实测) | 1.16% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 134.13 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **139.42** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.904 | 99.4% | 8 |
| GEMM | 0.170 | 0.6% | 40 |
| Elementwise / Norm | 0.016 | 0.1% | 32 |
| **合计** | **30.090** | 100.0% | 80 |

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


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**23**
- **全局 batch**(DP=1 × per-DP):**23**

### 在 max_bs=23 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.906 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.04 |
| **tokens/s/gpu(单卡吞吐)** | **460.9** |
| tokens/s(整集群 / 单 decode worker) | 460.9 |
| seq/s(请求速率) | 2.316 |
| seq/s/gpu | 2.3160 |

### 在 max_bs=23 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 39.55 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **44.84** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=23 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=23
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
| 单 decode step 延时(= TPOT) | **49.906 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.907 ms |
| TPOT(decode 平均每 token) | 49.906 ms |
| tokens/s/gpu | 460.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.426 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 49.907 ms |
| MFU(Σ sol_math / 每步实测) | 0.85% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 39.55 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **44.84** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 48.988 | 98.2% | 8 |
| GEMM | 0.893 | 1.8% | 40 |
| Elementwise / Norm | 0.026 | 0.1% | 32 |
| **合计** | **49.907** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**108**
- **全局 batch**(DP=1 × per-DP):**108**

### 在 max_bs=108 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 37.919 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.37 |
| **tokens/s/gpu(单卡吞吐)** | **2848.2** |
| tokens/s(整集群 / 单 decode worker) | 2848.2 |
| seq/s(请求速率) | 14.313 |
| seq/s/gpu | 14.3130 |

### 在 max_bs=108 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 185.72 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **191.01** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=108 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=108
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
| 单 decode step 延时(= TPOT) | **37.919 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.919 ms |
| TPOT(decode 平均每 token) | 37.919 ms |
| tokens/s/gpu | 2848.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.358 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.679 ms |
| MFU(Σ sol_math / 每步实测) | 6.22% |
| MBU(Σ sol_mem / 每步实测)  | 99.37% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 185.72 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.01** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.500 | 98.9% | 8 |
| GEMM | 0.400 | 1.1% | 40 |
| Elementwise / Norm | 0.020 | 0.1% | 32 |
| **合计** | **37.919** | 100.0% | 80 |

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


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**164**
- **全局 batch**(DP=1 × per-DP):**164**

### 在 max_bs=164 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 37.827 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.44 |
| **tokens/s/gpu(单卡吞吐)** | **4335.5** |
| tokens/s(整集群 / 单 decode worker) | 4335.5 |
| seq/s(请求速率) | 21.786 |
| seq/s/gpu | 21.7860 |

### 在 max_bs=164 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 282.03 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.14** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=164 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=164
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
| 单 decode step 延时(= TPOT) | **37.827 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.828 ms |
| TPOT(decode 平均每 token) | 37.827 ms |
| tokens/s/gpu | 4335.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.274 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.828 ms |
| MFU(Σ sol_math / 每步实测) | 0.73% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 282.03 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.14** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.725 | 99.7% | 8 |
| GEMM | 0.082 | 0.2% | 40 |
| Elementwise / Norm | 0.020 | 0.1% | 32 |
| **合计** | **37.828** | 100.0% | 80 |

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


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**10**
- **全局 batch**(DP=1 × per-DP):**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 19.020 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 52.58 |
| **tokens/s/gpu(单卡吞吐)** | **525.8** |
| tokens/s(整集群 / 单 decode worker) | 525.8 |
| seq/s(请求速率) | 2.642 |
| seq/s/gpu | 2.6420 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 17.20 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **22.49** / 24.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=10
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
| 单 decode step 延时(= TPOT) | **19.020 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 19.020 ms |
| TPOT(decode 平均每 token) | 19.020 ms |
| tokens/s/gpu | 525.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.134 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 19.020 ms |
| MFU(Σ sol_math / 每步实测) | 0.71% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 17.20 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **22.49** / 24.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 18.256 | 96.0% | 8 |
| GEMM | 0.754 | 4.0% | 40 |
| Elementwise / Norm | 0.010 | 0.1% | 32 |
| **合计** | **19.020** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**24**
- **全局 batch**(DP=1 × per-DP):**24**

### 在 max_bs=24 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 44.604 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.42 |
| **tokens/s/gpu(单卡吞吐)** | **538.1** |
| tokens/s(整集群 / 单 decode worker) | 538.1 |
| seq/s(请求速率) | 2.704 |
| seq/s/gpu | 2.7040 |

### 在 max_bs=24 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 41.27 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **46.56** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=24 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=24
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
| 单 decode step 延时(= TPOT) | **44.604 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 44.605 ms |
| TPOT(decode 平均每 token) | 44.604 ms |
| tokens/s/gpu | 538.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.322 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 44.605 ms |
| MFU(Σ sol_math / 每步实测) | 0.72% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 41.27 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.56** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 43.816 | 98.2% | 8 |
| GEMM | 0.766 | 1.7% | 40 |
| Elementwise / Norm | 0.023 | 0.1% | 32 |
| **合计** | **44.605** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**15**
- **全局 batch**(DP=1 × per-DP):**15**

### 在 max_bs=15 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 15.659 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 63.86 |
| **tokens/s/gpu(单卡吞吐)** | **957.9** |
| tokens/s(整集群 / 单 decode worker) | 957.9 |
| seq/s(请求速率) | 4.814 |
| seq/s/gpu | 4.8140 |

### 在 max_bs=15 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 25.79 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **30.91** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=15 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=15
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
| 单 decode step 延时(= TPOT) | **15.659 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.659 ms |
| TPOT(decode 平均每 token) | 15.659 ms |
| tokens/s/gpu | 957.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.151 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.659 ms |
| MFU(Σ sol_math / 每步实测) | 0.96% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 25.79 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **30.91** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 15.335 | 97.9% | 8 |
| GEMM | 0.316 | 2.0% | 40 |
| Elementwise / Norm | 0.008 | 0.1% | 32 |
| **合计** | **15.659** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**36**
- **全局 batch**(DP=1 × per-DP):**36**

### 在 max_bs=36 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.750 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.10 |
| **tokens/s/gpu(单卡吞吐)** | **723.6** |
| tokens/s(整集群 / 单 decode worker) | 723.6 |
| seq/s(请求速率) | 3.636 |
| seq/s/gpu | 3.6360 |

### 在 max_bs=36 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 61.91 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **67.02** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=36 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=36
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
| 单 decode step 延时(= TPOT) | **49.750 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.751 ms |
| TPOT(decode 平均每 token) | 49.750 ms |
| tokens/s/gpu | 723.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.552 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 49.751 ms |
| MFU(Σ sol_math / 每步实测) | 1.11% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 61.91 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **67.02** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 49.293 | 99.1% | 8 |
| GEMM | 0.432 | 0.9% | 40 |
| Elementwise / Norm | 0.026 | 0.1% | 32 |
| **合计** | **49.751** | 100.0% | 80 |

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


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**43**
- **全局 batch**(DP=1 × per-DP):**43**

### 在 max_bs=43 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.942 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.02 |
| **tokens/s/gpu(单卡吞吐)** | **861.0** |
| tokens/s(整集群 / 单 decode worker) | 861.0 |
| seq/s(请求速率) | 4.327 |
| seq/s/gpu | 4.3270 |

### 在 max_bs=43 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 73.95 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.06** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=43 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=43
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
| 单 decode step 延时(= TPOT) | **49.942 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.943 ms |
| TPOT(decode 平均每 token) | 49.942 ms |
| tokens/s/gpu | 861.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.364 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 49.943 ms |
| MFU(Σ sol_math / 每步实测) | 0.73% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 73.95 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.06** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 49.550 | 99.2% | 8 |
| GEMM | 0.366 | 0.7% | 40 |
| Elementwise / Norm | 0.026 | 0.1% | 32 |
| **合计** | **49.943** | 100.0% | 80 |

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


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**164**
- **全局 batch**(DP=1 × per-DP):**164**

### 在 max_bs=164 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 13.755 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 72.70 |
| **tokens/s/gpu(单卡吞吐)** | **11922.7** |
| tokens/s(整集群 / 单 decode worker) | 11922.7 |
| seq/s(请求速率) | 59.913 |
| seq/s/gpu | 59.9130 |

### 在 max_bs=164 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 282.03 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.14** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=164 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=164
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
| 单 decode step 延时(= TPOT) | **13.755 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 13.756 ms |
| TPOT(decode 平均每 token) | 13.755 ms |
| tokens/s/gpu | 11922.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.078 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.756 ms |
| MFU(Σ sol_math / 每步实测) | 0.56% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 282.03 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.14** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13.718 | 99.7% | 8 |
| GEMM | 0.030 | 0.2% | 40 |
| Elementwise / Norm | 0.007 | 0.1% | 32 |
| **合计** | **13.756** | 100.0% | 80 |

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
| **local batch(per-DP)** | **39** | **26** | **51** | **82** | **52** | **79** | **21** | **21** | **21** | **39** | **11** | **54** | **82** | **5** | **12** | **7** | **18** | **21** | **82** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 39 | 26 | 51 | 82 | 52 | 79 | 21 | 21 | 21 | 39 | 11 | 54 | 82 | 5 | 12 | 7 | 18 | 21 | 82 | — |
| 单 decode step 延时(= TPOT) | 35.167 ms | 23.501 ms | 23.510 ms | 37.757 ms | 23.969 ms | 36.379 ms | 23.275 ms | 23.275 ms | 48.608 ms | 30.033 ms | 47.684 ms | 37.656 ms | 37.757 ms | 18.985 ms | 44.520 ms | 14.609 ms | 49.659 ms | 48.699 ms | 13.730 ms | h20_96gb=0.67×, b200_sxm=0.67×, b300_sxm=1.07×, gb200=0.68×, gb300=1.03×, h100_sxm=0.66×, h800_sxm=0.66×, ascend_950pr=1.38×, h200_sxm=0.85×, l20=1.36×, mi308x=1.07×, mi355x=1.07×, rtx4090=0.54×, rtx4090_48gb=1.27×, rtx5090=0.42×, rtx_pro_5000=1.41×, rtx_pro_6000=1.38×, vera_rubin=0.39×  (越低越好) |
| tokens/s/gpu | 1108.997 | 1106.323 | 2169.323 | 2171.763 | 2169.447 | 2171.611 | 902.271 | 902.271 | 432.031 | 1298.583 | 230.684 | 1434.046 | 2171.763 | 263.366 | 269.541 | 479.148 | 362.472 | 431.221 | 5972.349 | h20_96gb=1.00×, b200_sxm=1.96×, b300_sxm=1.96×, gb200=1.96×, gb300=1.96×, h100_sxm=0.81×, h800_sxm=0.81×, ascend_950pr=0.39×, h200_sxm=1.17×, l20=0.21×, mi308x=1.29×, mi355x=1.96×, rtx4090=0.24×, rtx4090_48gb=0.24×, rtx5090=0.43×, rtx_pro_5000=0.33×, rtx_pro_6000=0.39×, vera_rubin=5.39×  (越高越好) |
| Σ sol_math(SDK 口径) | 2.135 ms | 1.423 ms | 0.179 ms | 0.285 ms | 0.164 ms | 0.247 ms | 0.172 ms | 0.172 ms | 0.413 ms | 0.319 ms | 0.373 ms | 2.155 ms | 0.257 ms | 0.123 ms | 0.294 ms | 0.132 ms | 0.517 ms | 0.332 ms | 0.073 ms | h20_96gb=0.67×, b200_sxm=0.08×, b300_sxm=0.13×, gb200=0.08×, gb300=0.12×, h100_sxm=0.08×, h800_sxm=0.08×, ascend_950pr=0.19×, h200_sxm=0.15×, l20=0.17×, mi308x=1.01×, mi355x=0.12×, rtx4090=0.06×, rtx4090_48gb=0.14×, rtx5090=0.06×, rtx_pro_5000=0.24×, rtx_pro_6000=0.16×, vera_rubin=0.03×  (越低越好) |
| Σ sol_mem(SDK 口径) | 35.161 ms | 23.501 ms | 23.510 ms | 37.758 ms | 23.969 ms | 36.379 ms | 23.275 ms | 23.275 ms | 48.608 ms | 30.033 ms | 47.685 ms | 37.607 ms | 37.758 ms | 18.985 ms | 44.520 ms | 14.609 ms | 49.659 ms | 48.699 ms | 13.730 ms | h20_96gb=0.67×, b200_sxm=0.67×, b300_sxm=1.07×, gb200=0.68×, gb300=1.03×, h100_sxm=0.66×, h800_sxm=0.66×, ascend_950pr=1.38×, h200_sxm=0.85×, l20=1.36×, mi308x=1.07×, mi355x=1.07×, rtx4090=0.54×, rtx4090_48gb=1.27×, rtx5090=0.42×, rtx_pro_5000=1.41×, rtx_pro_6000=1.39×, vera_rubin=0.39×  (越低越好) |
| MFU | 6.07 % | 6.06 % | 0.76 % | 0.75 % | 0.68 % | 0.68 % | 0.74 % | 0.74 % | 0.85 % | 1.06 % | 0.78 % | 5.72 % | 0.68 % | 0.65 % | 0.66 % | 0.90 % | 1.04 % | 0.68 % | 0.53 % | h20_96gb=1.00×, b200_sxm=0.13×, b300_sxm=0.12×, gb200=0.11×, gb300=0.11×, h100_sxm=0.12×, h800_sxm=0.12×, ascend_950pr=0.14×, h200_sxm=0.18×, l20=0.13×, mi308x=0.94×, mi355x=0.11×, rtx4090=0.11×, rtx4090_48gb=0.11×, rtx5090=0.15×, rtx_pro_5000=0.17×, rtx_pro_6000=0.11×, vera_rubin=0.09×  (越高越好) |
| MBU | 99.98 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 99.87 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | h20_96gb=1.00×, b200_sxm=1.00×, b300_sxm=1.00×, gb200=1.00×, gb300=1.00×, h100_sxm=1.00×, h800_sxm=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, l20=1.00×, mi308x=1.00×, mi355x=1.00×, rtx4090=1.00×, rtx4090_48gb=1.00×, rtx5090=1.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, vera_rubin=1.00×  (越高越好) |
| 显存合计 / 容量 | 139.0 / 141 GiB (✅) | 94.4 / 96 GiB (✅) | 180.0 / 180 GiB (✅) | 286.3 / 288 GiB (✅) | 183.4 / 185 GiB (✅) | 276.0 / 278 GiB (✅) | 77.3 / 80 GiB (✅) | 77.3 / 80 GiB (✅) | 77.1 / 128 GiB (✅) | 139.0 / 141 GiB (✅) | 43.0 / 48 GiB (✅) | 190.4 / 192 GiB (✅) | 286.3 / 288 GiB (✅) | 22.4 / 24 GiB (✅) | 46.4 / 48 GiB (✅) | 29.1 / 32 GiB (✅) | 66.8 / 72 GiB (✅) | 77.1 / 96 GiB (✅) | 286.3 / 288 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=39  TPOT=35.17ms  tok/s/gpu=1109.0 | max_bs=26  TPOT=23.50ms  tok/s/gpu=1106.3 | max_bs=51  TPOT=23.51ms  tok/s/gpu=2169.3 | max_bs=82  TPOT=37.76ms  tok/s/gpu=2171.8 | max_bs=52  TPOT=23.97ms  tok/s/gpu=2169.4 | max_bs=79  TPOT=36.38ms  tok/s/gpu=2171.6 | max_bs=21  TPOT=23.27ms  tok/s/gpu=902.3 | max_bs=21  TPOT=23.27ms  tok/s/gpu=902.3 | max_bs=21  TPOT=48.61ms  tok/s/gpu=432.0 | — | max_bs=39  TPOT=30.03ms  tok/s/gpu=1298.6 | max_bs=11  TPOT=47.68ms  tok/s/gpu=230.7 | max_bs=54  TPOT=37.66ms  tok/s/gpu=1434.0 | max_bs=82  TPOT=37.76ms  tok/s/gpu=2171.8 | max_bs=5  TPOT=18.98ms  tok/s/gpu=263.4 | max_bs=12  TPOT=44.52ms  tok/s/gpu=269.5 | max_bs=7  TPOT=14.61ms  tok/s/gpu=479.1 | max_bs=18  TPOT=49.66ms  tok/s/gpu=362.5 | max_bs=21  TPOT=48.70ms  tok/s/gpu=431.2 | — | — | — | — | — | — | max_bs=82  TPOT=13.73ms  tok/s/gpu=5972.3 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 34.960 ms | 23.307 ms | 23.430 ms | 37.671 ms | 23.889 ms | 36.293 ms | 23.039 ms | 23.039 ms | 48.238 ms | 29.862 ms | 46.792 ms | 37.446 ms | 37.671 ms | 18.230 ms | 43.753 ms | 14.293 ms | 49.222 ms | 48.328 ms | 13.699 ms | -11.653 ms | 0.67× |
| GEMM | 0.198 ms | 0.189 ms | 0.074 ms | 0.076 ms | 0.074 ms | 0.076 ms | 0.230 ms | 0.230 ms | 0.357 ms | 0.163 ms | 0.881 ms | 0.200 ms | 0.076 ms | 0.750 ms | 0.756 ms | 0.313 ms | 0.424 ms | 0.358 ms | 0.028 ms | -0.009 ms | 0.95× |
| Elementwise / Norm | 0.009 ms | 0.006 ms | 0.006 ms | 0.010 ms | 0.006 ms | 0.010 ms | 0.006 ms | 0.006 ms | 0.013 ms | 0.008 ms | 0.012 ms | 0.010 ms | 0.010 ms | 0.005 ms | 0.012 ms | 0.004 ms | 0.013 ms | 0.013 ms | 0.004 ms | -0.003 ms | 0.67× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **1106.3**,`h20` = **1109.0**,后者高 **1.00×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- **显存限制**:`h20_96gb` 在 bs=26 时已经占用 **94.4 / 96 GiB**,再加 batch 会 OOM。
  - weights = 0.99 GiB,KV cache = 89.14 GiB,占合计 95%
  - HBM 容量差异:`h20_96gb` = 96 GiB,`h20` = 141 GiB

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TPOT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 23.307  (99.2%) | 34.960  (99.4%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **23.31 ms**,占 99%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 23.31 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**39**
- **全局 batch**(DP=1 × per-DP):**39**

### 在 max_bs=39 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 35.167 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 28.44 |
| **tokens/s/gpu(单卡吞吐)** | **1109.0** |
| tokens/s(整集群 / 单 decode worker) | 1109.0 |
| seq/s(请求速率) | 5.573 |
| seq/s/gpu | 5.5730 |

### 在 max_bs=39 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 133.72 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **139.01** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=39 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=39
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
| 单 decode step 延时(= TPOT) | **35.167 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 35.167 ms |
| TPOT(decode 平均每 token) | 35.167 ms |
| tokens/s/gpu | 1109.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.135 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 35.161 ms |
| MFU(Σ sol_math / 每步实测) | 6.07% |
| MBU(Σ sol_mem / 每步实测)  | 99.98% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 133.72 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **139.01** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34.960 | 99.4% | 8 |
| GEMM | 0.198 | 0.6% | 40 |
| Elementwise / Norm | 0.009 | 0.0% | 32 |
| **合计** | **35.167** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**26**
- **全局 batch**(DP=1 × per-DP):**26**

### 在 max_bs=26 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.501 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 42.55 |
| **tokens/s/gpu(单卡吞吐)** | **1106.3** |
| tokens/s(整集群 / 单 decode worker) | 1106.3 |
| seq/s(请求速率) | 5.559 |
| seq/s/gpu | 5.5590 |

### 在 max_bs=26 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 89.14 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.44** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=26 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=26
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
| 单 decode step 延时(= TPOT) | **23.501 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.501 ms |
| TPOT(decode 平均每 token) | 23.501 ms |
| tokens/s/gpu | 1106.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.423 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.501 ms |
| MFU(Σ sol_math / 每步实测) | 6.06% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 89.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.44** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.307 | 99.2% | 8 |
| GEMM | 0.189 | 0.8% | 40 |
| Elementwise / Norm | 0.006 | 0.0% | 32 |
| **合计** | **23.501** | 100.0% | 80 |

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


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**51**
- **全局 batch**(DP=1 × per-DP):**51**

### 在 max_bs=51 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.510 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 42.54 |
| **tokens/s/gpu(单卡吞吐)** | **2169.3** |
| tokens/s(整集群 / 单 decode worker) | 2169.3 |
| seq/s(请求速率) | 10.901 |
| seq/s/gpu | 10.9010 |

### 在 max_bs=51 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 174.86 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.97** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=51 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=51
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
| 单 decode step 延时(= TPOT) | **23.510 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.510 ms |
| TPOT(decode 平均每 token) | 23.510 ms |
| tokens/s/gpu | 2169.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.179 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.510 ms |
| MFU(Σ sol_math / 每步实测) | 0.76% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 174.86 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.97** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.430 | 99.7% | 8 |
| GEMM | 0.074 | 0.3% | 40 |
| Elementwise / Norm | 0.006 | 0.0% | 32 |
| **合计** | **23.510** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**82**
- **全局 batch**(DP=1 × per-DP):**82**

### 在 max_bs=82 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 37.757 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.48 |
| **tokens/s/gpu(单卡吞吐)** | **2171.8** |
| tokens/s(整集群 / 单 decode worker) | 2171.8 |
| seq/s(请求速率) | 10.913 |
| seq/s/gpu | 10.9130 |

### 在 max_bs=82 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 281.15 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **286.26** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=82 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=82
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
| 单 decode step 延时(= TPOT) | **37.757 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.758 ms |
| TPOT(decode 平均每 token) | 37.757 ms |
| tokens/s/gpu | 2171.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.285 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.758 ms |
| MFU(Σ sol_math / 每步实测) | 0.75% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 281.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **286.26** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.671 | 99.8% | 8 |
| GEMM | 0.076 | 0.2% | 40 |
| Elementwise / Norm | 0.010 | 0.0% | 32 |
| **合计** | **37.758** | 100.0% | 80 |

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


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**52**
- **全局 batch**(DP=1 × per-DP):**52**

### 在 max_bs=52 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.969 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 41.72 |
| **tokens/s/gpu(单卡吞吐)** | **2169.4** |
| tokens/s(整集群 / 单 decode worker) | 2169.4 |
| seq/s(请求速率) | 10.902 |
| seq/s/gpu | 10.9020 |

### 在 max_bs=52 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 178.29 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **183.40** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=52 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=52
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
| 单 decode step 延时(= TPOT) | **23.969 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.969 ms |
| TPOT(decode 平均每 token) | 23.969 ms |
| tokens/s/gpu | 2169.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.164 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.969 ms |
| MFU(Σ sol_math / 每步实测) | 0.68% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 178.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **183.40** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.889 | 99.7% | 8 |
| GEMM | 0.074 | 0.3% | 40 |
| Elementwise / Norm | 0.006 | 0.0% | 32 |
| **合计** | **23.969** | 100.0% | 80 |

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

- **每个 DP rank 最大 batch**:**79**
- **全局 batch**(DP=1 × per-DP):**79**

### 在 max_bs=79 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 36.379 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 27.49 |
| **tokens/s/gpu(单卡吞吐)** | **2171.6** |
| tokens/s(整集群 / 单 decode worker) | 2171.6 |
| seq/s(请求速率) | 10.913 |
| seq/s/gpu | 10.9130 |

### 在 max_bs=79 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 270.86 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **275.97** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=79 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=79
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
| 单 decode step 延时(= TPOT) | **36.379 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 36.379 ms |
| TPOT(decode 平均每 token) | 36.379 ms |
| tokens/s/gpu | 2171.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.247 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.379 ms |
| MFU(Σ sol_math / 每步实测) | 0.68% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 270.86 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **275.97** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.293 | 99.8% | 8 |
| GEMM | 0.076 | 0.2% | 40 |
| Elementwise / Norm | 0.010 | 0.0% | 32 |
| **合计** | **36.379** | 100.0% | 80 |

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


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**21**
- **全局 batch**(DP=1 × per-DP):**21**

### 在 max_bs=21 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.275 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 42.97 |
| **tokens/s/gpu(单卡吞吐)** | **902.3** |
| tokens/s(整集群 / 单 decode worker) | 902.3 |
| seq/s(请求速率) | 4.534 |
| seq/s/gpu | 4.5340 |

### 在 max_bs=21 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 72.00 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **77.29** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=21 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=21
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
| 单 decode step 延时(= TPOT) | **23.275 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.275 ms |
| TPOT(decode 平均每 token) | 23.275 ms |
| tokens/s/gpu | 902.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.172 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.275 ms |
| MFU(Σ sol_math / 每步实测) | 0.74% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 72.00 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **77.29** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.039 | 99.0% | 8 |
| GEMM | 0.230 | 1.0% | 40 |
| Elementwise / Norm | 0.006 | 0.0% | 32 |
| **合计** | **23.275** | 100.0% | 80 |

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


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**21**
- **全局 batch**(DP=1 × per-DP):**21**

### 在 max_bs=21 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.275 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 42.97 |
| **tokens/s/gpu(单卡吞吐)** | **902.3** |
| tokens/s(整集群 / 单 decode worker) | 902.3 |
| seq/s(请求速率) | 4.534 |
| seq/s/gpu | 4.5340 |

### 在 max_bs=21 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 72.00 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **77.29** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=21 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=21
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
| 单 decode step 延时(= TPOT) | **23.275 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.275 ms |
| TPOT(decode 平均每 token) | 23.275 ms |
| tokens/s/gpu | 902.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.172 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.275 ms |
| MFU(Σ sol_math / 每步实测) | 0.74% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 72.00 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **77.29** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.039 | 99.0% | 8 |
| GEMM | 0.230 | 1.0% | 40 |
| Elementwise / Norm | 0.006 | 0.0% | 32 |
| **合计** | **23.275** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**21**
- **全局 batch**(DP=1 × per-DP):**21**

### 在 max_bs=21 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.608 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.57 |
| **tokens/s/gpu(单卡吞吐)** | **432.0** |
| tokens/s(整集群 / 单 decode worker) | 432.0 |
| seq/s(请求速率) | 2.171 |
| seq/s/gpu | 2.1710 |

### 在 max_bs=21 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 72.00 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **77.11** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=21 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=21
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
| 单 decode step 延时(= TPOT) | **48.608 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.608 ms |
| TPOT(decode 平均每 token) | 48.608 ms |
| tokens/s/gpu | 432.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.413 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 48.608 ms |
| MFU(Σ sol_math / 每步实测) | 0.85% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 72.00 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **77.11** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 48.238 | 99.2% | 8 |
| GEMM | 0.357 | 0.7% | 40 |
| Elementwise / Norm | 0.013 | 0.0% | 32 |
| **合计** | **48.608** | 100.0% | 80 |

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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**39**
- **全局 batch**(DP=1 × per-DP):**39**

### 在 max_bs=39 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.033 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 33.30 |
| **tokens/s/gpu(单卡吞吐)** | **1298.6** |
| tokens/s(整集群 / 单 decode worker) | 1298.6 |
| seq/s(请求速率) | 6.526 |
| seq/s/gpu | 6.5260 |

### 在 max_bs=39 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 133.72 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **139.01** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=39 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=39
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
| 单 decode step 延时(= TPOT) | **30.033 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.033 ms |
| TPOT(decode 平均每 token) | 30.033 ms |
| tokens/s/gpu | 1298.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.319 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.033 ms |
| MFU(Σ sol_math / 每步实测) | 1.06% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 133.72 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **139.01** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.862 | 99.4% | 8 |
| GEMM | 0.163 | 0.5% | 40 |
| Elementwise / Norm | 0.008 | 0.0% | 32 |
| **合计** | **30.033** | 100.0% | 80 |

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


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**11**
- **全局 batch**(DP=1 × per-DP):**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.684 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.97 |
| **tokens/s/gpu(单卡吞吐)** | **230.7** |
| tokens/s(整集群 / 单 decode worker) | 230.7 |
| seq/s(请求速率) | 1.159 |
| seq/s/gpu | 1.1590 |

### 在 max_bs=11 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 37.72 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **43.01** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=11 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=11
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
| 单 decode step 延时(= TPOT) | **47.684 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.685 ms |
| TPOT(decode 平均每 token) | 47.684 ms |
| tokens/s/gpu | 230.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.373 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 47.685 ms |
| MFU(Σ sol_math / 每步实测) | 0.78% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 37.72 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **43.01** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 46.792 | 98.1% | 8 |
| GEMM | 0.881 | 1.8% | 40 |
| Elementwise / Norm | 0.012 | 0.0% | 32 |
| **合计** | **47.685** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**54**
- **全局 batch**(DP=1 × per-DP):**54**

### 在 max_bs=54 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 37.656 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.56 |
| **tokens/s/gpu(单卡吞吐)** | **1434.0** |
| tokens/s(整集群 / 单 decode worker) | 1434.0 |
| seq/s(请求速率) | 7.206 |
| seq/s/gpu | 7.2060 |

### 在 max_bs=54 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 185.15 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **190.44** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=54 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=54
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
| 单 decode step 延时(= TPOT) | **37.656 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.656 ms |
| TPOT(decode 平均每 token) | 37.656 ms |
| tokens/s/gpu | 1434.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.155 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.607 ms |
| MFU(Σ sol_math / 每步实测) | 5.72% |
| MBU(Σ sol_mem / 每步实测)  | 99.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 185.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **190.44** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.446 | 99.4% | 8 |
| GEMM | 0.200 | 0.5% | 40 |
| Elementwise / Norm | 0.010 | 0.0% | 32 |
| **合计** | **37.656** | 100.0% | 80 |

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


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**82**
- **全局 batch**(DP=1 × per-DP):**82**

### 在 max_bs=82 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 37.757 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.48 |
| **tokens/s/gpu(单卡吞吐)** | **2171.8** |
| tokens/s(整集群 / 单 decode worker) | 2171.8 |
| seq/s(请求速率) | 10.913 |
| seq/s/gpu | 10.9130 |

### 在 max_bs=82 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 281.15 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **286.26** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=82 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=82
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
| 单 decode step 延时(= TPOT) | **37.757 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 37.758 ms |
| TPOT(decode 平均每 token) | 37.757 ms |
| tokens/s/gpu | 2171.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.257 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.758 ms |
| MFU(Σ sol_math / 每步实测) | 0.68% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 281.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **286.26** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.671 | 99.8% | 8 |
| GEMM | 0.076 | 0.2% | 40 |
| Elementwise / Norm | 0.010 | 0.0% | 32 |
| **合计** | **37.758** | 100.0% | 80 |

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


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**5**
- **全局 batch**(DP=1 × per-DP):**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 18.985 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 52.67 |
| **tokens/s/gpu(单卡吞吐)** | **263.4** |
| tokens/s(整集群 / 单 decode worker) | 263.4 |
| seq/s(请求速率) | 1.323 |
| seq/s/gpu | 1.3230 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 17.14 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **22.43** / 24.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=5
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
| 单 decode step 延时(= TPOT) | **18.985 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 18.985 ms |
| TPOT(decode 平均每 token) | 18.985 ms |
| tokens/s/gpu | 263.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.123 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 18.985 ms |
| MFU(Σ sol_math / 每步实测) | 0.65% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 17.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **22.43** / 24.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 18.230 | 96.0% | 8 |
| GEMM | 0.750 | 3.9% | 40 |
| Elementwise / Norm | 0.005 | 0.0% | 32 |
| **合计** | **18.985** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**12**
- **全局 batch**(DP=1 × per-DP):**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 44.520 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.46 |
| **tokens/s/gpu(单卡吞吐)** | **269.5** |
| tokens/s(整集群 / 单 decode worker) | 269.5 |
| seq/s(请求速率) | 1.354 |
| seq/s/gpu | 1.3540 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 41.14 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **46.43** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=12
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
| 单 decode step 延时(= TPOT) | **44.520 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 44.520 ms |
| TPOT(decode 平均每 token) | 44.520 ms |
| tokens/s/gpu | 269.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.294 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 44.520 ms |
| MFU(Σ sol_math / 每步实测) | 0.66% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 41.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.43** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 43.753 | 98.3% | 8 |
| GEMM | 0.756 | 1.7% | 40 |
| Elementwise / Norm | 0.012 | 0.0% | 32 |
| **合计** | **44.520** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**7**
- **全局 batch**(DP=1 × per-DP):**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 14.609 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 68.45 |
| **tokens/s/gpu(单卡吞吐)** | **479.1** |
| tokens/s(整集群 / 单 decode worker) | 479.1 |
| seq/s(请求速率) | 2.408 |
| seq/s/gpu | 2.4080 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 24.00 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **29.11** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=7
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
| 单 decode step 延时(= TPOT) | **14.609 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.609 ms |
| TPOT(decode 平均每 token) | 14.609 ms |
| tokens/s/gpu | 479.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.132 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.609 ms |
| MFU(Σ sol_math / 每步实测) | 0.90% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 24.00 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **29.11** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 14.293 | 97.8% | 8 |
| GEMM | 0.313 | 2.1% | 40 |
| Elementwise / Norm | 0.004 | 0.0% | 32 |
| **合计** | **14.609** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**18**
- **全局 batch**(DP=1 × per-DP):**18**

### 在 max_bs=18 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.659 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.14 |
| **tokens/s/gpu(单卡吞吐)** | **362.5** |
| tokens/s(整集群 / 单 decode worker) | 362.5 |
| seq/s(请求速率) | 1.821 |
| seq/s/gpu | 1.8210 |

### 在 max_bs=18 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 61.72 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **66.83** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=18 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=18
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
| 单 decode step 延时(= TPOT) | **49.659 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.659 ms |
| TPOT(decode 平均每 token) | 49.659 ms |
| tokens/s/gpu | 362.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.517 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 49.659 ms |
| MFU(Σ sol_math / 每步实测) | 1.04% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 61.72 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **66.83** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 49.222 | 99.1% | 8 |
| GEMM | 0.424 | 0.9% | 40 |
| Elementwise / Norm | 0.013 | 0.0% | 32 |
| **合计** | **49.659** | 100.0% | 80 |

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


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**21**
- **全局 batch**(DP=1 × per-DP):**21**

### 在 max_bs=21 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.699 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.53 |
| **tokens/s/gpu(单卡吞吐)** | **431.2** |
| tokens/s(整集群 / 单 decode worker) | 431.2 |
| seq/s(请求速率) | 2.167 |
| seq/s/gpu | 2.1670 |

### 在 max_bs=21 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 72.00 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **77.11** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=21 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=21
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
| 单 decode step 延时(= TPOT) | **48.699 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.699 ms |
| TPOT(decode 平均每 token) | 48.699 ms |
| tokens/s/gpu | 431.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.332 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 48.699 ms |
| MFU(Σ sol_math / 每步实测) | 0.68% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 72.00 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **77.11** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 48.328 | 99.2% | 8 |
| GEMM | 0.358 | 0.7% | 40 |
| Elementwise / Norm | 0.013 | 0.0% | 32 |
| **合计** | **48.699** | 100.0% | 80 |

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


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**82**
- **全局 batch**(DP=1 × per-DP):**82**

### 在 max_bs=82 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 13.730 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 72.83 |
| **tokens/s/gpu(单卡吞吐)** | **5972.3** |
| tokens/s(整集群 / 单 decode worker) | 5972.3 |
| seq/s(请求速率) | 30.012 |
| seq/s/gpu | 30.0120 |

### 在 max_bs=82 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 281.15 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **286.26** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=82 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=82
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
| 单 decode step 延时(= TPOT) | **13.730 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 13.730 ms |
| TPOT(decode 平均每 token) | 13.730 ms |
| tokens/s/gpu | 5972.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.073 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.730 ms |
| MFU(Σ sol_math / 每步实测) | 0.53% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 281.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **286.26** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13.699 | 99.8% | 8 |
| GEMM | 0.028 | 0.2% | 40 |
| Elementwise / Norm | 0.004 | 0.0% | 32 |
| **合计** | **13.730** | 100.0% | 80 |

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
| **local batch(per-DP)** | **605** | **404** | **779** | **1261** | **802** | **1214** | **333** | **333** | **264** | **605** | **140** | **817** | **1261** | **83** | **164** | **119** | **221** | **263** | **1261** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 605 | 404 | 779 | 1261 | 802 | 1214 | 333 | 333 | 264 | 605 | 140 | 817 | 1261 | 83 | 164 | 119 | 221 | 263 | 1261 | — |
| 单 decode step 延时(= TPOT) | 48.107 ms | 32.395 ms | 29.719 ms | 47.555 ms | 30.549 ms | 45.786 ms | 30.472 ms | 30.472 ms | 49.965 ms | 38.505 ms | 49.789 ms | 49.989 ms | 47.563 ms | 26.081 ms | 49.830 ms | 20.721 ms | 49.881 ms | 49.873 ms | 17.785 ms | h20_96gb=0.67×, b200_sxm=0.62×, b300_sxm=0.99×, gb200=0.64×, gb300=0.95×, h100_sxm=0.63×, h800_sxm=0.63×, ascend_950pr=1.04×, h200_sxm=0.80×, l20=1.03×, mi308x=1.04×, mi355x=0.99×, rtx4090=0.54×, rtx4090_48gb=1.04×, rtx5090=0.43×, rtx_pro_5000=1.04×, rtx_pro_6000=1.04×, vera_rubin=0.37×  (越低越好) |
| tokens/s/gpu | 12576.031 | 12470.918 | 26212.350 | 26516.705 | 26253.312 | 26514.494 | 10928.005 | 10928.005 | 5283.677 | 15712.257 | 2811.843 | 16343.745 | 26511.987 | 3182.338 | 3291.221 | 5742.869 | 4430.507 | 5273.430 | 70900.558 | h20_96gb=0.99×, b200_sxm=2.08×, b300_sxm=2.11×, gb200=2.09×, gb300=2.11×, h100_sxm=0.87×, h800_sxm=0.87×, ascend_950pr=0.42×, h200_sxm=1.25×, l20=0.22×, mi308x=1.30×, mi355x=2.11×, rtx4090=0.25×, rtx4090_48gb=0.26×, rtx5090=0.46×, rtx_pro_5000=0.35×, rtx_pro_6000=0.42×, vera_rubin=5.64×  (越高越好) |
| Σ sol_math(SDK 口径) | 4.989 ms | 3.331 ms | 0.346 ms | 0.522 ms | 0.321 ms | 0.450 ms | 0.411 ms | 0.411 ms | 0.648 ms | 0.747 ms | 0.715 ms | 4.911 ms | 0.501 ms | 0.307 ms | 0.606 ms | 0.284 ms | 0.806 ms | 0.537 ms | 0.135 ms | h20_96gb=0.67×, b200_sxm=0.07×, b300_sxm=0.10×, gb200=0.06×, gb300=0.09×, h100_sxm=0.08×, h800_sxm=0.08×, ascend_950pr=0.13×, h200_sxm=0.15×, l20=0.14×, mi308x=0.98×, mi355x=0.10×, rtx4090=0.06×, rtx4090_48gb=0.12×, rtx5090=0.06×, rtx_pro_5000=0.16×, rtx_pro_6000=0.11×, vera_rubin=0.03×  (越低越好) |
| Σ sol_mem(SDK 口径) | 35.074 ms | 23.482 ms | 23.071 ms | 37.303 ms | 23.750 ms | 35.915 ms | 23.728 ms | 23.728 ms | 39.324 ms | 29.959 ms | 39.184 ms | 36.591 ms | 37.303 ms | 20.215 ms | 39.216 ms | 15.927 ms | 39.257 ms | 39.250 ms | 13.565 ms | h20_96gb=0.67×, b200_sxm=0.66×, b300_sxm=1.06×, gb200=0.68×, gb300=1.02×, h100_sxm=0.68×, h800_sxm=0.68×, ascend_950pr=1.12×, h200_sxm=0.85×, l20=1.12×, mi308x=1.04×, mi355x=1.06×, rtx4090=0.58×, rtx4090_48gb=1.12×, rtx5090=0.45×, rtx_pro_5000=1.12×, rtx_pro_6000=1.12×, vera_rubin=0.39×  (越低越好) |
| MFU | 10.37 % | 10.28 % | 1.17 % | 1.10 % | 1.05 % | 0.98 % | 1.35 % | 1.35 % | 1.30 % | 1.94 % | 1.44 % | 9.82 % | 1.05 % | 1.18 % | 1.22 % | 1.37 % | 1.62 % | 1.08 % | 0.76 % | h20_96gb=0.99×, b200_sxm=0.11×, b300_sxm=0.11×, gb200=0.10×, gb300=0.09×, h100_sxm=0.13×, h800_sxm=0.13×, ascend_950pr=0.13×, h200_sxm=0.19×, l20=0.14×, mi308x=0.95×, mi355x=0.10×, rtx4090=0.11×, rtx4090_48gb=0.12×, rtx5090=0.13×, rtx_pro_5000=0.16×, rtx_pro_6000=0.10×, vera_rubin=0.07×  (越高越好) |
| MBU | 72.90 % | 72.48 % | 77.62 % | 78.43 % | 77.74 % | 78.43 % | 77.86 % | 77.86 % | 78.70 % | 77.80 % | 78.69 % | 73.19 % | 78.42 % | 77.50 % | 78.69 % | 76.85 % | 78.69 % | 78.69 % | 76.26 % | h20_96gb=0.99×, b200_sxm=1.06×, b300_sxm=1.08×, gb200=1.07×, gb300=1.08×, h100_sxm=1.07×, h800_sxm=1.07×, ascend_950pr=1.08×, h200_sxm=1.07×, l20=1.08×, mi308x=1.00×, mi355x=1.08×, rtx4090=1.06×, rtx4090_48gb=1.08×, rtx5090=1.05×, rtx_pro_5000=1.08×, rtx_pro_6000=1.08×, vera_rubin=1.05×  (越高越好) |
| 显存合计 / 容量 | 141.0 / 141 GiB (✅) | 95.9 / 96 GiB (✅) | 179.8 / 180 GiB (✅) | 288.0 / 288 GiB (✅) | 185.0 / 185 GiB (✅) | 277.4 / 278 GiB (✅) | 80.0 / 80 GiB (✅) | 80.0 / 80 GiB (✅) | 64.3 / 128 GiB (✅) | 141.0 / 141 GiB (✅) | 36.7 / 48 GiB (✅) | 188.5 / 192 GiB (✅) | 288.0 / 288 GiB (✅) | 23.9 / 24 GiB (✅) | 42.1 / 48 GiB (✅) | 31.8 / 32 GiB (✅) | 54.7 / 72 GiB (✅) | 64.1 / 96 GiB (✅) | 288.0 / 288 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=605  TPOT=48.11ms  tok/s/gpu=12576.0 | max_bs=404  TPOT=32.40ms  tok/s/gpu=12470.9 | max_bs=779  TPOT=29.72ms  tok/s/gpu=26212.3 | max_bs=1261  TPOT=47.55ms  tok/s/gpu=26516.7 | max_bs=802  TPOT=30.55ms  tok/s/gpu=26253.3 | max_bs=1214  TPOT=45.79ms  tok/s/gpu=26514.5 | max_bs=333  TPOT=30.47ms  tok/s/gpu=10928.0 | max_bs=333  TPOT=30.47ms  tok/s/gpu=10928.0 | max_bs=264  TPOT=49.97ms  tok/s/gpu=5283.7 | — | max_bs=605  TPOT=38.51ms  tok/s/gpu=15712.3 | max_bs=140  TPOT=49.79ms  tok/s/gpu=2811.8 | max_bs=817  TPOT=49.99ms  tok/s/gpu=16343.7 | max_bs=1261  TPOT=47.56ms  tok/s/gpu=26512.0 | max_bs=83  TPOT=26.08ms  tok/s/gpu=3182.3 | max_bs=164  TPOT=49.83ms  tok/s/gpu=3291.2 | max_bs=119  TPOT=20.72ms  tok/s/gpu=5742.9 | max_bs=221  TPOT=49.88ms  tok/s/gpu=4430.5 | max_bs=263  TPOT=49.87ms  tok/s/gpu=5273.4 | — | — | — | — | — | — | max_bs=1261  TPOT=17.79ms  tok/s/gpu=70900.6 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 43.276 ms | 28.899 ms | 28.558 ms | 46.228 ms | 29.401 ms | 44.505 ms | 29.153 ms | 29.153 ms | 48.391 ms | 36.965 ms | 47.522 ms | 45.209 ms | 46.228 ms | 24.149 ms | 47.716 ms | 19.389 ms | 48.225 ms | 48.298 ms | 16.810 ms | -14.378 ms | 0.67× |
| GEMM | 4.400 ms | 3.124 ms | 0.790 ms | 0.884 ms | 0.773 ms | 0.846 ms | 0.946 ms | 0.946 ms | 1.123 ms | 1.135 ms | 1.820 ms | 4.341 ms | 0.893 ms | 1.580 ms | 1.665 ms | 0.999 ms | 1.206 ms | 1.124 ms | 0.652 ms | -1.276 ms | 0.71× |
| Elementwise / Norm | 0.435 ms | 0.375 ms | 0.374 ms | 0.447 ms | 0.377 ms | 0.440 ms | 0.376 ms | 0.376 ms | 0.456 ms | 0.409 ms | 0.453 ms | 0.443 ms | 0.447 ms | 0.356 ms | 0.454 ms | 0.336 ms | 0.456 ms | 0.456 ms | 0.325 ms | -0.060 ms | 0.86× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **12470.9**,`h20` = **12576.0**,后者高 **1.01×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- **显存限制**:`h20_96gb` 在 bs=404 时已经占用 **95.9 / 96 GiB**,再加 batch 会 OOM。
  - weights = 0.99 GiB,KV cache = 90.62 GiB,占合计 96%
  - HBM 容量差异:`h20_96gb` = 96 GiB,`h20` = 141 GiB

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TPOT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 28.899  (89.2%) | 43.276  (89.9%) |
| GEMM | 3.124  (9.6%) | 4.400  (9.1%) |
| Elementwise / Norm | 0.375  (1.2%) | 0.435  (0.9%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **28.90 ms**,占 89%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 28.90 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20_96gb` 耗 **3.12 ms**,占 10%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 3.12 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**605**
- **全局 batch**(DP=1 × per-DP):**605**

### 在 max_bs=605 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.107 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.79 |
| **tokens/s/gpu(单卡吞吐)** | **12576.0** |
| tokens/s(整集群 / 单 decode worker) | 12576.0 |
| seq/s(请求速率) | 63.196 |
| seq/s/gpu | 63.1960 |

### 在 max_bs=605 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 135.70 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.99** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=605 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=605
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
| 单 decode step 延时(= TPOT) | **48.107 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.112 ms |
| TPOT(decode 平均每 token) | 48.107 ms |
| tokens/s/gpu | 12576.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.989 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 35.074 ms |
| MFU(Σ sol_math / 每步实测) | 10.37% |
| MBU(Σ sol_mem / 每步实测)  | 72.90% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 135.70 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.99** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 43.276 | 89.9% | 8 |
| GEMM | 4.400 | 9.1% | 40 |
| Elementwise / Norm | 0.435 | 0.9% | 32 |
| **合计** | **48.112** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0894691` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.26797` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.26797` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.424989` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**404**
- **全局 batch**(DP=1 × per-DP):**404**

### 在 max_bs=404 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 32.395 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 30.87 |
| **tokens/s/gpu(单卡吞吐)** | **12470.9** |
| tokens/s(整集群 / 单 decode worker) | 12470.9 |
| seq/s(请求速率) | 62.668 |
| seq/s/gpu | 62.6680 |

### 在 max_bs=404 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 90.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.91** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=404 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=404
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
| 单 decode step 延时(= TPOT) | **32.395 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 32.398 ms |
| TPOT(decode 平均每 token) | 32.395 ms |
| tokens/s/gpu | 12470.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.331 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.482 ms |
| MFU(Σ sol_math / 每步实测) | 10.28% |
| MBU(Σ sol_mem / 每步实测)  | 72.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 90.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.91** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 28.899 | 89.2% | 8 |
| GEMM | 3.124 | 9.6% | 40 |
| Elementwise / Norm | 0.375 | 1.2% | 32 |
| **合计** | **32.398** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0620502` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.201349` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.201349` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.344616` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**779**
- **全局 batch**(DP=1 × per-DP):**779**

### 在 max_bs=779 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 29.719 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 33.65 |
| **tokens/s/gpu(单卡吞吐)** | **26212.3** |
| tokens/s(整集群 / 单 decode worker) | 26212.3 |
| seq/s(请求速率) | 131.720 |
| seq/s/gpu | 131.7200 |

### 在 max_bs=779 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 174.73 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.84** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=779 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=779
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
| 单 decode step 延时(= TPOT) | **29.719 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 29.722 ms |
| TPOT(decode 平均每 token) | 29.719 ms |
| tokens/s/gpu | 26212.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.346 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.071 ms |
| MFU(Σ sol_math / 每步实测) | 1.17% |
| MBU(Σ sol_mem / 每步实测)  | 77.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 174.73 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.84** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 28.558 | 96.1% | 8 |
| GEMM | 0.790 | 2.7% | 40 |
| Elementwise / Norm | 0.374 | 1.3% | 32 |
| **合计** | **29.722** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0613748` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.199568` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.199568` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.342292` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1261**
- **全局 batch**(DP=1 × per-DP):**1261**

### 在 max_bs=1261 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.555 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.03 |
| **tokens/s/gpu(单卡吞吐)** | **26516.7** |
| tokens/s(整集群 / 单 decode worker) | 26516.7 |
| seq/s(请求速率) | 133.250 |
| seq/s/gpu | 133.2500 |

### 在 max_bs=1261 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 282.85 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.96** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1261 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1261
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
| 单 decode step 延时(= TPOT) | **47.555 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.560 ms |
| TPOT(decode 平均每 token) | 47.555 ms |
| tokens/s/gpu | 26516.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.522 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.303 ms |
| MFU(Σ sol_math / 每步实测) | 1.10% |
| MBU(Σ sol_mem / 每步实测)  | 78.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 282.85 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.96** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 46.228 | 97.2% | 8 |
| GEMM | 0.884 | 1.9% | 40 |
| Elementwise / Norm | 0.447 | 0.9% | 32 |
| **合计** | **47.560** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0948477` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.279853` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.279853` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.438101` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**802**
- **全局 batch**(DP=1 × per-DP):**802**

### 在 max_bs=802 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.549 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.73 |
| **tokens/s/gpu(单卡吞吐)** | **26253.3** |
| tokens/s(整集群 / 单 decode worker) | 26253.3 |
| seq/s(请求速率) | 131.926 |
| seq/s/gpu | 131.9260 |

### 在 max_bs=802 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 179.89 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **185.00** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=802 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=802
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
| 单 decode step 延时(= TPOT) | **30.549 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.552 ms |
| TPOT(decode 平均每 token) | 30.549 ms |
| tokens/s/gpu | 26253.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.321 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.750 ms |
| MFU(Σ sol_math / 每步实测) | 1.05% |
| MBU(Σ sol_mem / 每步实测)  | 77.74% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 179.89 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **185.00** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.401 | 96.2% | 8 |
| GEMM | 0.773 | 2.5% | 40 |
| Elementwise / Norm | 0.377 | 1.2% | 32 |
| **合计** | **30.552** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0630441` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.203958` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.203958` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.348002` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1214**
- **全局 batch**(DP=1 × per-DP):**1214**

### 在 max_bs=1214 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 45.786 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.84 |
| **tokens/s/gpu(单卡吞吐)** | **26514.5** |
| tokens/s(整集群 / 单 decode worker) | 26514.5 |
| seq/s(请求速率) | 133.239 |
| seq/s/gpu | 133.2390 |

### 在 max_bs=1214 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 272.31 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **277.42** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1214 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1214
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
| 单 decode step 延时(= TPOT) | **45.786 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 45.791 ms |
| TPOT(decode 平均每 token) | 45.786 ms |
| tokens/s/gpu | 26514.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.450 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 35.915 ms |
| MFU(Σ sol_math / 每步实测) | 0.98% |
| MBU(Σ sol_mem / 每步实测)  | 78.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 272.31 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **277.42** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 44.505 | 97.2% | 8 |
| GEMM | 0.846 | 1.8% | 40 |
| Elementwise / Norm | 0.440 | 1.0% | 32 |
| **合计** | **45.791** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0917178` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.272982` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.272982` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.43056` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**333**
- **全局 batch**(DP=1 × per-DP):**333**

### 在 max_bs=333 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.472 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.82 |
| **tokens/s/gpu(单卡吞吐)** | **10928.0** |
| tokens/s(整集群 / 单 decode worker) | 10928.0 |
| seq/s(请求速率) | 54.915 |
| seq/s/gpu | 54.9150 |

### 在 max_bs=333 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 74.69 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.98** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=333 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=333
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
| 单 decode step 延时(= TPOT) | **30.472 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.475 ms |
| TPOT(decode 平均每 token) | 30.472 ms |
| tokens/s/gpu | 10928.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.411 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.728 ms |
| MFU(Σ sol_math / 每步实测) | 1.35% |
| MBU(Σ sol_mem / 每步实测)  | 77.86% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 74.69 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.98** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.153 | 95.7% | 8 |
| GEMM | 0.946 | 3.1% | 40 |
| Elementwise / Norm | 0.376 | 1.2% | 32 |
| **合计** | **30.475** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0625531` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.202671` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.202671` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.346335` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**333**
- **全局 batch**(DP=1 × per-DP):**333**

### 在 max_bs=333 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.472 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.82 |
| **tokens/s/gpu(单卡吞吐)** | **10928.0** |
| tokens/s(整集群 / 单 decode worker) | 10928.0 |
| seq/s(请求速率) | 54.915 |
| seq/s/gpu | 54.9150 |

### 在 max_bs=333 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 74.69 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.98** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=333 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=333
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
| 单 decode step 延时(= TPOT) | **30.472 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.475 ms |
| TPOT(decode 平均每 token) | 30.472 ms |
| tokens/s/gpu | 10928.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.411 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.728 ms |
| MFU(Σ sol_math / 每步实测) | 1.35% |
| MBU(Σ sol_mem / 每步实测)  | 77.86% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 74.69 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.98** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.153 | 95.7% | 8 |
| GEMM | 0.946 | 3.1% | 40 |
| Elementwise / Norm | 0.376 | 1.2% | 32 |
| **合计** | **30.475** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0625531` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.202671` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.202671` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.346335` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**264**
- **全局 batch**(DP=1 × per-DP):**264**

### 在 max_bs=264 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.965 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.01 |
| **tokens/s/gpu(单卡吞吐)** | **5283.7** |
| tokens/s(整集群 / 单 decode worker) | 5283.7 |
| seq/s(请求速率) | 26.551 |
| seq/s/gpu | 26.5510 |

### 在 max_bs=264 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 59.22 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **64.33** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=264 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=264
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
| 单 decode step 延时(= TPOT) | **49.965 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.970 ms |
| TPOT(decode 平均每 token) | 49.965 ms |
| tokens/s/gpu | 5283.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.648 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 39.324 ms |
| MFU(Σ sol_math / 每步实测) | 1.30% |
| MBU(Σ sol_mem / 每步实测)  | 78.70% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 59.22 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **64.33** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 48.391 | 96.8% | 8 |
| GEMM | 1.123 | 2.2% | 40 |
| Elementwise / Norm | 0.456 | 0.9% | 32 |
| **合计** | **49.970** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0987377` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.288229` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.288229` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.447142` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**605**
- **全局 batch**(DP=1 × per-DP):**605**

### 在 max_bs=605 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 38.505 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 25.97 |
| **tokens/s/gpu(单卡吞吐)** | **15712.3** |
| tokens/s(整集群 / 单 decode worker) | 15712.3 |
| seq/s(请求速率) | 78.956 |
| seq/s/gpu | 78.9560 |

### 在 max_bs=605 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 135.70 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.99** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=605 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=605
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
| 单 decode step 延时(= TPOT) | **38.505 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.509 ms |
| TPOT(decode 平均每 token) | 38.505 ms |
| tokens/s/gpu | 15712.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.747 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29.959 ms |
| MFU(Σ sol_math / 每步实测) | 1.94% |
| MBU(Σ sol_mem / 每步实测)  | 77.80% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 135.70 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.99** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 36.965 | 96.0% | 8 |
| GEMM | 1.135 | 2.9% | 40 |
| Elementwise / Norm | 0.409 | 1.1% | 32 |
| **合计** | **38.509** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0776886` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.240646` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.240646` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.393496` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**140**
- **全局 batch**(DP=1 × per-DP):**140**

### 在 max_bs=140 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.789 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.09 |
| **tokens/s/gpu(单卡吞吐)** | **2811.8** |
| tokens/s(整集群 / 单 decode worker) | 2811.8 |
| seq/s(请求速率) | 14.130 |
| seq/s/gpu | 14.1300 |

### 在 max_bs=140 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 31.40 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **36.69** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=140 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=140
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
| 单 decode step 延时(= TPOT) | **49.789 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.795 ms |
| TPOT(decode 平均每 token) | 49.789 ms |
| tokens/s/gpu | 2811.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.715 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 39.184 ms |
| MFU(Σ sol_math / 每步实测) | 1.44% |
| MBU(Σ sol_mem / 每步实测)  | 78.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 31.40 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **36.69** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 47.522 | 95.4% | 8 |
| GEMM | 1.820 | 3.7% | 40 |
| Elementwise / Norm | 0.453 | 0.9% | 32 |
| **合计** | **49.795** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.09718` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.284897` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.284897` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.443564` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**817**
- **全局 batch**(DP=1 × per-DP):**817**

### 在 max_bs=817 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.989 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **16343.7** |
| tokens/s(整集群 / 单 decode worker) | 16343.7 |
| seq/s(请求速率) | 82.129 |
| seq/s/gpu | 82.1290 |

### 在 max_bs=817 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 183.26 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **188.55** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=817 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=817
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
| 单 decode step 延时(= TPOT) | **49.989 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.993 ms |
| TPOT(decode 平均每 token) | 49.989 ms |
| tokens/s/gpu | 16343.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.911 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.591 ms |
| MFU(Σ sol_math / 每步实测) | 9.82% |
| MBU(Σ sol_mem / 每步实测)  | 73.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 183.26 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **188.55** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 45.209 | 90.4% | 8 |
| GEMM | 4.341 | 8.7% | 40 |
| Elementwise / Norm | 0.443 | 0.9% | 32 |
| **合计** | **49.993** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0930003` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.275812` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.275812` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.433679` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1261**
- **全局 batch**(DP=1 × per-DP):**1261**

### 在 max_bs=1261 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.563 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.02 |
| **tokens/s/gpu(单卡吞吐)** | **26512.0** |
| tokens/s(整集群 / 单 decode worker) | 26512.0 |
| seq/s(请求速率) | 133.226 |
| seq/s/gpu | 133.2260 |

### 在 max_bs=1261 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 282.85 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.96** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1261 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1261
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
| 单 decode step 延时(= TPOT) | **47.563 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.568 ms |
| TPOT(decode 平均每 token) | 47.563 ms |
| tokens/s/gpu | 26512.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.501 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.303 ms |
| MFU(Σ sol_math / 每步实测) | 1.05% |
| MBU(Σ sol_mem / 每步实测)  | 78.42% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 282.85 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.96** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 46.228 | 97.2% | 8 |
| GEMM | 0.893 | 1.9% | 40 |
| Elementwise / Norm | 0.447 | 0.9% | 32 |
| **合计** | **47.568** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0948477` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.279853` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.279853` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.438101` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**83**
- **全局 batch**(DP=1 × per-DP):**83**

### 在 max_bs=83 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 26.081 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 38.34 |
| **tokens/s/gpu(单卡吞吐)** | **3182.3** |
| tokens/s(整集群 / 单 decode worker) | 3182.3 |
| seq/s(请求速率) | 15.992 |
| seq/s/gpu | 15.9920 |

### 在 max_bs=83 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 18.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **23.91** / 24.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=83 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=83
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
| 单 decode step 延时(= TPOT) | **26.081 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.084 ms |
| TPOT(decode 平均每 token) | 26.081 ms |
| tokens/s/gpu | 3182.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.307 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 20.215 ms |
| MFU(Σ sol_math / 每步实测) | 1.18% |
| MBU(Σ sol_mem / 每步实测)  | 77.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 18.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **23.91** / 24.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 24.149 | 92.6% | 8 |
| GEMM | 1.580 | 6.1% | 40 |
| Elementwise / Norm | 0.356 | 1.4% | 32 |
| **合计** | **26.084** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0525213` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.175516` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.175516` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.309918` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**164**
- **全局 batch**(DP=1 × per-DP):**164**

### 在 max_bs=164 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.830 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.07 |
| **tokens/s/gpu(单卡吞吐)** | **3291.2** |
| tokens/s(整集群 / 单 decode worker) | 3291.2 |
| seq/s(请求速率) | 16.539 |
| seq/s/gpu | 16.5390 |

### 在 max_bs=164 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 36.79 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **42.08** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=164 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=164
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
| 单 decode step 延时(= TPOT) | **49.830 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.835 ms |
| TPOT(decode 平均每 token) | 49.830 ms |
| tokens/s/gpu | 3291.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.606 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 39.216 ms |
| MFU(Σ sol_math / 每步实测) | 1.22% |
| MBU(Σ sol_mem / 每步实测)  | 78.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 36.79 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **42.08** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 47.716 | 95.7% | 8 |
| GEMM | 1.665 | 3.3% | 40 |
| Elementwise / Norm | 0.454 | 0.9% | 32 |
| **合计** | **49.835** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0975283` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.285644` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.285644` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.444369` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**119**
- **全局 batch**(DP=1 × per-DP):**119**

### 在 max_bs=119 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 20.721 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 48.26 |
| **tokens/s/gpu(单卡吞吐)** | **5742.9** |
| tokens/s(整集群 / 单 decode worker) | 5742.9 |
| seq/s(请求速率) | 28.859 |
| seq/s/gpu | 28.8590 |

### 在 max_bs=119 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 26.69 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **31.80** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=119 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=119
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
| 单 decode step 延时(= TPOT) | **20.721 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 20.723 ms |
| TPOT(decode 平均每 token) | 20.721 ms |
| tokens/s/gpu | 5742.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.284 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.927 ms |
| MFU(Σ sol_math / 每步实测) | 1.37% |
| MBU(Σ sol_mem / 每步实测)  | 76.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 26.69 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **31.80** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19.389 | 93.6% | 8 |
| GEMM | 0.999 | 4.8% | 40 |
| Elementwise / Norm | 0.336 | 1.6% | 32 |
| **合计** | **20.723** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0427217` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.14729` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.14729` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.269402` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**221**
- **全局 batch**(DP=1 × per-DP):**221**

### 在 max_bs=221 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.881 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.05 |
| **tokens/s/gpu(单卡吞吐)** | **4430.5** |
| tokens/s(整集群 / 单 decode worker) | 4430.5 |
| seq/s(请求速率) | 22.264 |
| seq/s/gpu | 22.2640 |

### 在 max_bs=221 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 49.57 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **54.68** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=221 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=221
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
| 单 decode step 延时(= TPOT) | **49.881 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.887 ms |
| TPOT(decode 平均每 token) | 49.881 ms |
| tokens/s/gpu | 4430.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.806 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 39.257 ms |
| MFU(Σ sol_math / 每步实测) | 1.62% |
| MBU(Σ sol_mem / 每步实测)  | 78.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 49.57 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **54.68** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 48.225 | 96.7% | 8 |
| GEMM | 1.206 | 2.4% | 40 |
| Elementwise / Norm | 0.456 | 0.9% | 32 |
| **合计** | **49.887** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.098441` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.287597` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.287597` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.446465` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**263**
- **全局 batch**(DP=1 × per-DP):**263**

### 在 max_bs=263 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.873 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.05 |
| **tokens/s/gpu(单卡吞吐)** | **5273.4** |
| tokens/s(整集群 / 单 decode worker) | 5273.4 |
| seq/s(请求速率) | 26.500 |
| seq/s/gpu | 26.5000 |

### 在 max_bs=263 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 58.99 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **64.10** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=263 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=263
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
| 单 decode step 延时(= TPOT) | **49.873 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.878 ms |
| TPOT(decode 平均每 token) | 49.873 ms |
| tokens/s/gpu | 5273.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.537 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 39.250 ms |
| MFU(Σ sol_math / 每步实测) | 1.08% |
| MBU(Σ sol_mem / 每步实测)  | 78.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 58.99 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **64.10** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 48.298 | 96.8% | 8 |
| GEMM | 1.124 | 2.3% | 40 |
| Elementwise / Norm | 0.456 | 0.9% | 32 |
| **合计** | **49.878** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0985718` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.287876` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.287876` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.446763` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1261**
- **全局 batch**(DP=1 × per-DP):**1261**

### 在 max_bs=1261 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 17.785 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 56.23 |
| **tokens/s/gpu(单卡吞吐)** | **70900.6** |
| tokens/s(整集群 / 单 decode worker) | 70900.6 |
| seq/s(请求速率) | 356.284 |
| seq/s/gpu | 356.2840 |

### 在 max_bs=1261 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 282.85 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.96** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1261 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1261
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
| 单 decode step 延时(= TPOT) | **17.785 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 17.787 ms |
| TPOT(decode 平均每 token) | 17.785 ms |
| tokens/s/gpu | 70900.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.135 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.565 ms |
| MFU(Σ sol_math / 每步实测) | 0.76% |
| MBU(Σ sol_mem / 每步实测)  | 76.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 282.85 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.96** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 16.810 | 94.5% | 8 |
| GEMM | 0.652 | 3.7% | 40 |
| Elementwise / Norm | 0.325 | 1.8% | 32 |
| **合计** | **17.787** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0373046` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.130906` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.130906` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.244523` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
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
| **local batch(per-DP)** | **78** | **52** | **101** | **164** | **104** | **158** | **43** | **43** | **33** | **78** | **18** | **108** | **164** | **10** | **21** | **15** | **28** | **33** | **164** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 78 | 52 | 101 | 164 | 104 | 158 | 43 | 43 | 33 | 78 | 18 | 108 | 164 | 10 | 21 | 15 | 28 | 33 | 164 | — |
| 单 decode step 延时(= TPOT) | 45.095 ms | 30.335 ms | 29.969 ms | 48.099 ms | 30.832 ms | 46.372 ms | 30.651 ms | 30.651 ms | 48.736 ms | 38.428 ms | 49.873 ms | 48.213 ms | 48.099 ms | 24.590 ms | 49.717 ms | 20.389 ms | 49.299 ms | 48.826 ms | 18.014 ms | h20_96gb=0.67×, b200_sxm=0.66×, b300_sxm=1.07×, gb200=0.68×, gb300=1.03×, h100_sxm=0.68×, h800_sxm=0.68×, ascend_950pr=1.08×, h200_sxm=0.85×, l20=1.11×, mi308x=1.07×, mi355x=1.07×, rtx4090=0.55×, rtx4090_48gb=1.10×, rtx5090=0.45×, rtx_pro_5000=1.09×, rtx_pro_6000=1.08×, vera_rubin=0.40×  (越低越好) |
| tokens/s/gpu | 1729.685 | 1714.195 | 3370.202 | 3409.639 | 3373.131 | 3407.211 | 1402.898 | 1402.898 | 677.117 | 2029.796 | 360.920 | 2240.038 | 3409.639 | 406.670 | 422.389 | 735.700 | 567.965 | 675.869 | 9103.950 | h20_96gb=0.99×, b200_sxm=1.95×, b300_sxm=1.97×, gb200=1.95×, gb300=1.97×, h100_sxm=0.81×, h800_sxm=0.81×, ascend_950pr=0.39×, h200_sxm=1.17×, l20=0.21×, mi308x=1.30×, mi355x=1.97×, rtx4090=0.24×, rtx4090_48gb=0.24×, rtx5090=0.43×, rtx_pro_5000=0.33×, rtx_pro_6000=0.39×, vera_rubin=5.26×  (越高越好) |
| Σ sol_math(SDK 口径) | 2.336 ms | 1.557 ms | 0.189 ms | 0.302 ms | 0.175 ms | 0.262 ms | 0.193 ms | 0.193 ms | 0.346 ms | 0.350 ms | 0.334 ms | 2.358 ms | 0.274 ms | 0.134 ms | 0.282 ms | 0.151 ms | 0.430 ms | 0.279 ms | 0.078 ms | h20_96gb=0.67×, b200_sxm=0.08×, b300_sxm=0.13×, gb200=0.08×, gb300=0.11×, h100_sxm=0.08×, h800_sxm=0.08×, ascend_950pr=0.15×, h200_sxm=0.15×, l20=0.14×, mi308x=1.01×, mi355x=0.12×, rtx4090=0.06×, rtx4090_48gb=0.12×, rtx5090=0.06×, rtx_pro_5000=0.18×, rtx_pro_6000=0.12×, vera_rubin=0.03×  (越低越好) |
| Σ sol_mem(SDK 口径) | 35.228 ms | 23.546 ms | 23.323 ms | 37.828 ms | 24.014 ms | 36.446 ms | 23.869 ms | 23.869 ms | 38.337 ms | 30.090 ms | 39.247 ms | 37.679 ms | 37.828 ms | 19.020 ms | 39.122 ms | 15.659 ms | 38.788 ms | 38.409 ms | 13.756 ms | h20_96gb=0.67×, b200_sxm=0.66×, b300_sxm=1.07×, gb200=0.68×, gb300=1.03×, h100_sxm=0.68×, h800_sxm=0.68×, ascend_950pr=1.09×, h200_sxm=0.85×, l20=1.11×, mi308x=1.07×, mi355x=1.07×, rtx4090=0.54×, rtx4090_48gb=1.11×, rtx5090=0.44×, rtx_pro_5000=1.10×, rtx_pro_6000=1.09×, vera_rubin=0.39×  (越低越好) |
| MFU | 5.18 % | 5.13 % | 0.63 % | 0.63 % | 0.57 % | 0.56 % | 0.63 % | 0.63 % | 0.71 % | 0.91 % | 0.67 % | 4.89 % | 0.57 % | 0.55 % | 0.57 % | 0.74 % | 0.87 % | 0.57 % | 0.43 % | h20_96gb=0.99×, b200_sxm=0.12×, b300_sxm=0.12×, gb200=0.11×, gb300=0.11×, h100_sxm=0.12×, h800_sxm=0.12×, ascend_950pr=0.14×, h200_sxm=0.18×, l20=0.13×, mi308x=0.94×, mi355x=0.11×, rtx4090=0.11×, rtx4090_48gb=0.11×, rtx5090=0.14×, rtx_pro_5000=0.17×, rtx_pro_6000=0.11×, vera_rubin=0.08×  (越高越好) |
| MBU | 78.12 % | 77.62 % | 77.82 % | 78.64 % | 77.89 % | 78.59 % | 77.87 % | 77.87 % | 78.66 % | 78.30 % | 78.69 % | 78.15 % | 78.64 % | 77.35 % | 78.69 % | 76.80 % | 78.68 % | 78.66 % | 76.36 % | h20_96gb=0.99×, b200_sxm=1.00×, b300_sxm=1.01×, gb200=1.00×, gb300=1.01×, h100_sxm=1.00×, h800_sxm=1.00×, ascend_950pr=1.01×, h200_sxm=1.00×, l20=1.01×, mi308x=1.00×, mi355x=1.01×, rtx4090=0.99×, rtx4090_48gb=1.01×, rtx5090=0.98×, rtx_pro_5000=1.01×, rtx_pro_6000=1.01×, vera_rubin=0.98×  (越高越好) |
| 显存合计 / 容量 | 139.4 / 141 GiB (✅) | 94.7 / 96 GiB (✅) | 178.8 / 180 GiB (✅) | 287.1 / 288 GiB (✅) | 184.0 / 185 GiB (✅) | 276.8 / 278 GiB (✅) | 79.2 / 80 GiB (✅) | 79.2 / 80 GiB (✅) | 61.9 / 128 GiB (✅) | 139.4 / 141 GiB (✅) | 36.2 / 48 GiB (✅) | 191.0 / 192 GiB (✅) | 287.1 / 288 GiB (✅) | 22.5 / 24 GiB (✅) | 41.4 / 48 GiB (✅) | 30.9 / 32 GiB (✅) | 53.3 / 72 GiB (✅) | 61.9 / 96 GiB (✅) | 287.1 / 288 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=78  TPOT=45.09ms  tok/s/gpu=1729.7 | max_bs=52  TPOT=30.34ms  tok/s/gpu=1714.2 | max_bs=101  TPOT=29.97ms  tok/s/gpu=3370.2 | max_bs=164  TPOT=48.10ms  tok/s/gpu=3409.6 | max_bs=104  TPOT=30.83ms  tok/s/gpu=3373.1 | max_bs=158  TPOT=46.37ms  tok/s/gpu=3407.2 | max_bs=43  TPOT=30.65ms  tok/s/gpu=1402.9 | max_bs=43  TPOT=30.65ms  tok/s/gpu=1402.9 | max_bs=33  TPOT=48.74ms  tok/s/gpu=677.1 | — | max_bs=78  TPOT=38.43ms  tok/s/gpu=2029.8 | max_bs=18  TPOT=49.87ms  tok/s/gpu=360.9 | max_bs=108  TPOT=48.21ms  tok/s/gpu=2240.0 | max_bs=164  TPOT=48.10ms  tok/s/gpu=3409.6 | max_bs=10  TPOT=24.59ms  tok/s/gpu=406.7 | max_bs=21  TPOT=49.72ms  tok/s/gpu=422.4 | max_bs=15  TPOT=20.39ms  tok/s/gpu=735.7 | max_bs=28  TPOT=49.30ms  tok/s/gpu=568.0 | max_bs=33  TPOT=48.83ms  tok/s/gpu=675.9 | — | — | — | — | — | — | max_bs=164  TPOT=18.01ms  tok/s/gpu=9104.0 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 43.762 ms | 29.175 ms | 29.042 ms | 47.157 ms | 29.904 ms | 45.431 ms | 29.526 ms | 29.526 ms | 47.444 ms | 37.380 ms | 47.923 ms | 46.874 ms | 47.157 ms | 22.821 ms | 47.923 ms | 19.169 ms | 47.923 ms | 47.533 ms | 17.148 ms | -14.587 ms | 0.67× |
| GEMM | 1.055 ms | 0.890 ms | 0.657 ms | 0.663 ms | 0.657 ms | 0.662 ms | 0.854 ms | 0.854 ms | 1.012 ms | 0.773 ms | 1.669 ms | 1.060 ms | 0.663 ms | 1.503 ms | 1.514 ms | 0.954 ms | 1.096 ms | 1.013 ms | 0.602 ms | -0.165 ms | 0.84× |
| Elementwise / Norm | 0.278 ms | 0.270 ms | 0.270 ms | 0.280 ms | 0.271 ms | 0.279 ms | 0.271 ms | 0.271 ms | 0.280 ms | 0.275 ms | 0.280 ms | 0.280 ms | 0.280 ms | 0.267 ms | 0.280 ms | 0.265 ms | 0.280 ms | 0.280 ms | 0.264 ms | -0.008 ms | 0.97× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **1714.2**,`h20` = **1729.7**,后者高 **1.01×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- **显存限制**:`h20_96gb` 在 bs=52 时已经占用 **94.7 / 96 GiB**,再加 batch 会 OOM。
  - weights = 0.99 GiB,KV cache = 89.42 GiB,占合计 95%
  - HBM 容量差异:`h20_96gb` = 96 GiB,`h20` = 141 GiB

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TPOT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 29.175  (96.2%) | 43.762  (97.0%) |
| GEMM | 0.890  (2.9%) | 1.055  (2.3%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **29.17 ms**,占 96%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 29.17 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**78**
- **全局 batch**(DP=1 × per-DP):**78**

### 在 max_bs=78 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 45.095 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.18 |
| **tokens/s/gpu(单卡吞吐)** | **1729.7** |
| tokens/s(整集群 / 单 decode worker) | 1729.7 |
| seq/s(请求速率) | 8.692 |
| seq/s/gpu | 8.6920 |

### 在 max_bs=78 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 134.13 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **139.42** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=78 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=78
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
| 单 decode step 延时(= TPOT) | **45.095 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 45.096 ms |
| TPOT(decode 平均每 token) | 45.095 ms |
| tokens/s/gpu | 1729.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.336 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 35.228 ms |
| MFU(Σ sol_math / 每步实测) | 5.18% |
| MBU(Σ sol_mem / 每步实测)  | 78.12% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 134.13 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **139.42** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 43.762 | 97.0% | 8 |
| GEMM | 1.055 | 2.3% | 40 |
| Elementwise / Norm | 0.278 | 0.6% | 32 |
| **合计** | **45.096** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0127798` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0487816` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0487816` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.101985` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**52**
- **全局 batch**(DP=1 × per-DP):**52**

### 在 max_bs=52 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.335 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.97 |
| **tokens/s/gpu(单卡吞吐)** | **1714.2** |
| tokens/s(整集群 / 单 decode worker) | 1714.2 |
| seq/s(请求速率) | 8.614 |
| seq/s/gpu | 8.6140 |

### 在 max_bs=52 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 89.42 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.71** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=52 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=52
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
| 单 decode step 延时(= TPOT) | **30.335 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.335 ms |
| TPOT(decode 平均每 token) | 30.335 ms |
| tokens/s/gpu | 1714.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.557 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.546 ms |
| MFU(Σ sol_math / 每步实测) | 5.13% |
| MBU(Σ sol_mem / 每步实测)  | 77.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 89.42 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.71** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.175 | 96.2% | 8 |
| GEMM | 0.890 | 2.9% | 40 |
| Elementwise / Norm | 0.270 | 0.9% | 32 |
| **合计** | **30.335** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00856551` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0331958` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0331958` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0710074` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**101**
- **全局 batch**(DP=1 × per-DP):**101**

### 在 max_bs=101 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 29.969 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 33.37 |
| **tokens/s/gpu(单卡吞吐)** | **3370.2** |
| tokens/s(整集群 / 单 decode worker) | 3370.2 |
| seq/s(请求速率) | 16.936 |
| seq/s/gpu | 16.9360 |

### 在 max_bs=101 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 173.69 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **178.80** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=101 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=101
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
| 单 decode step 延时(= TPOT) | **29.969 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 29.969 ms |
| TPOT(decode 平均每 token) | 29.969 ms |
| tokens/s/gpu | 3370.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.189 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.323 ms |
| MFU(Σ sol_math / 每步实测) | 0.63% |
| MBU(Σ sol_mem / 每步实测)  | 77.82% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 173.69 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **178.80** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.042 | 96.9% | 8 |
| GEMM | 0.657 | 2.2% | 40 |
| Elementwise / Norm | 0.270 | 0.9% | 32 |
| **合计** | **29.969** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0085268` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0330504` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0330504` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0707118` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**164**
- **全局 batch**(DP=1 × per-DP):**164**

### 在 max_bs=164 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.099 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.79 |
| **tokens/s/gpu(单卡吞吐)** | **3409.6** |
| tokens/s(整集群 / 单 decode worker) | 3409.6 |
| seq/s(请求速率) | 17.134 |
| seq/s/gpu | 17.1340 |

### 在 max_bs=164 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 282.03 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.14** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=164 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=164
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
| 单 decode step 延时(= TPOT) | **48.099 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.100 ms |
| TPOT(decode 平均每 token) | 48.099 ms |
| tokens/s/gpu | 3409.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.302 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.828 ms |
| MFU(Σ sol_math / 每步实测) | 0.63% |
| MBU(Σ sol_mem / 每步实测)  | 78.64% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 282.03 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.14** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 47.157 | 98.0% | 8 |
| GEMM | 0.663 | 1.4% | 40 |
| Elementwise / Norm | 0.280 | 0.6% | 32 |
| **合计** | **48.100** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0137541` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0523178` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0523178` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.108819` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**104**
- **全局 batch**(DP=1 × per-DP):**104**

### 在 max_bs=104 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.832 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.43 |
| **tokens/s/gpu(单卡吞吐)** | **3373.1** |
| tokens/s(整集群 / 单 decode worker) | 3373.1 |
| seq/s(请求速率) | 16.950 |
| seq/s/gpu | 16.9500 |

### 在 max_bs=104 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 178.85 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **183.96** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=104 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=104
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
| 单 decode step 延时(= TPOT) | **30.832 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.832 ms |
| TPOT(decode 平均每 token) | 30.832 ms |
| tokens/s/gpu | 3373.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.175 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.014 ms |
| MFU(Σ sol_math / 每步实测) | 0.57% |
| MBU(Σ sol_mem / 每步实测)  | 77.89% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 178.85 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **183.96** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.904 | 97.0% | 8 |
| GEMM | 0.657 | 2.1% | 40 |
| Elementwise / Norm | 0.271 | 0.9% | 32 |
| **合计** | **30.832** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0087773` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0339904` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0339904` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0726215` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**158**
- **全局 batch**(DP=1 × per-DP):**158**

### 在 max_bs=158 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 46.372 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.57 |
| **tokens/s/gpu(单卡吞吐)** | **3407.2** |
| tokens/s(整集群 / 单 decode worker) | 3407.2 |
| seq/s(请求速率) | 17.122 |
| seq/s/gpu | 17.1220 |

### 在 max_bs=158 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 271.71 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **276.82** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=158 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=158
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
| 单 decode step 延时(= TPOT) | **46.372 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 46.373 ms |
| TPOT(decode 平均每 token) | 46.372 ms |
| tokens/s/gpu | 3407.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.262 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.446 ms |
| MFU(Σ sol_math / 每步实测) | 0.56% |
| MBU(Σ sol_mem / 每步实测)  | 78.59% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 271.71 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **276.82** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 45.431 | 98.0% | 8 |
| GEMM | 0.662 | 1.4% | 40 |
| Elementwise / Norm | 0.279 | 0.6% | 32 |
| **合计** | **46.373** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0132592` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0505246` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0505246` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.105363` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**43**
- **全局 batch**(DP=1 × per-DP):**43**

### 在 max_bs=43 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.651 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.63 |
| **tokens/s/gpu(单卡吞吐)** | **1402.9** |
| tokens/s(整集群 / 单 decode worker) | 1402.9 |
| seq/s(请求速率) | 7.050 |
| seq/s/gpu | 7.0500 |

### 在 max_bs=43 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 73.95 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.24** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=43 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=43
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
| 单 decode step 延时(= TPOT) | **30.651 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.651 ms |
| TPOT(decode 平均每 token) | 30.651 ms |
| tokens/s/gpu | 1402.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.193 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.869 ms |
| MFU(Σ sol_math / 每步实测) | 0.63% |
| MBU(Σ sol_mem / 每步实测)  | 77.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 73.95 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.24** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.526 | 96.3% | 8 |
| GEMM | 0.854 | 2.8% | 40 |
| Elementwise / Norm | 0.271 | 0.9% | 32 |
| **合计** | **30.651** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00866765` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0335791` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0335791` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0717866` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**43**
- **全局 batch**(DP=1 × per-DP):**43**

### 在 max_bs=43 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.651 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.63 |
| **tokens/s/gpu(单卡吞吐)** | **1402.9** |
| tokens/s(整集群 / 单 decode worker) | 1402.9 |
| seq/s(请求速率) | 7.050 |
| seq/s/gpu | 7.0500 |

### 在 max_bs=43 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 73.95 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **79.24** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=43 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=43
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
| 单 decode step 延时(= TPOT) | **30.651 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.651 ms |
| TPOT(decode 平均每 token) | 30.651 ms |
| tokens/s/gpu | 1402.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.193 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.869 ms |
| MFU(Σ sol_math / 每步实测) | 0.63% |
| MBU(Σ sol_mem / 每步实测)  | 77.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 73.95 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **79.24** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.526 | 96.3% | 8 |
| GEMM | 0.854 | 2.8% | 40 |
| Elementwise / Norm | 0.271 | 0.9% | 32 |
| **合计** | **30.651** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00866765` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0335791` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0335791` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0717866` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**33**
- **全局 batch**(DP=1 × per-DP):**33**

### 在 max_bs=33 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.736 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.52 |
| **tokens/s/gpu(单卡吞吐)** | **677.1** |
| tokens/s(整集群 / 单 decode worker) | 677.1 |
| seq/s(请求速率) | 3.403 |
| seq/s/gpu | 3.4030 |

### 在 max_bs=33 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 56.75 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **61.86** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=33 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=33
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
| 单 decode step 延时(= TPOT) | **48.736 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.737 ms |
| TPOT(decode 平均每 token) | 48.736 ms |
| tokens/s/gpu | 677.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.346 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.337 ms |
| MFU(Σ sol_math / 每步实测) | 0.71% |
| MBU(Σ sol_mem / 每步实测)  | 78.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 56.75 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **61.86** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 47.444 | 97.3% | 8 |
| GEMM | 1.012 | 2.1% | 40 |
| Elementwise / Norm | 0.280 | 0.6% | 32 |
| **合计** | **48.737** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0138365` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0526158` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0526158` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.109392` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**78**
- **全局 batch**(DP=1 × per-DP):**78**

### 在 max_bs=78 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 38.428 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.02 |
| **tokens/s/gpu(单卡吞吐)** | **2029.8** |
| tokens/s(整集群 / 单 decode worker) | 2029.8 |
| seq/s(请求速率) | 10.200 |
| seq/s/gpu | 10.2000 |

### 在 max_bs=78 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 134.13 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **139.42** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=78 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=78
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
| 单 decode step 延时(= TPOT) | **38.428 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.428 ms |
| TPOT(decode 平均每 token) | 38.428 ms |
| tokens/s/gpu | 2029.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.350 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.090 ms |
| MFU(Σ sol_math / 每步实测) | 0.91% |
| MBU(Σ sol_mem / 每步实测)  | 78.30% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 134.13 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **139.42** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.380 | 97.3% | 8 |
| GEMM | 0.773 | 2.0% | 40 |
| Elementwise / Norm | 0.275 | 0.7% | 32 |
| **合计** | **38.428** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0109416` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0420414` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0420414` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0887624` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**18**
- **全局 batch**(DP=1 × per-DP):**18**

### 在 max_bs=18 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.873 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.05 |
| **tokens/s/gpu(单卡吞吐)** | **360.9** |
| tokens/s(整集群 / 单 decode worker) | 360.9 |
| seq/s(请求速率) | 1.814 |
| seq/s/gpu | 1.8140 |

### 在 max_bs=18 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 30.95 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **36.24** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=18 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=18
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
| 单 decode step 延时(= TPOT) | **49.873 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.873 ms |
| TPOT(decode 平均每 token) | 49.873 ms |
| tokens/s/gpu | 360.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.334 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 39.247 ms |
| MFU(Σ sol_math / 每步实测) | 0.67% |
| MBU(Σ sol_mem / 每步实测)  | 78.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 30.95 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **36.24** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 47.923 | 96.1% | 8 |
| GEMM | 1.669 | 3.3% | 40 |
| Elementwise / Norm | 0.280 | 0.6% | 32 |
| **合计** | **49.873** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0139738` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.053112` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.053112` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.110345` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**108**
- **全局 batch**(DP=1 × per-DP):**108**

### 在 max_bs=108 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.213 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.74 |
| **tokens/s/gpu(单卡吞吐)** | **2240.0** |
| tokens/s(整集群 / 单 decode worker) | 2240.0 |
| seq/s(请求速率) | 11.256 |
| seq/s/gpu | 11.2560 |

### 在 max_bs=108 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 185.72 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **191.01** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=108 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=108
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
| 单 decode step 延时(= TPOT) | **48.213 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.214 ms |
| TPOT(decode 平均每 token) | 48.213 ms |
| tokens/s/gpu | 2240.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.358 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.679 ms |
| MFU(Σ sol_math / 每步实测) | 4.89% |
| MBU(Σ sol_mem / 每步实测)  | 78.15% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 185.72 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.01** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 46.874 | 97.2% | 8 |
| GEMM | 1.060 | 2.2% | 40 |
| Elementwise / Norm | 0.280 | 0.6% | 32 |
| **合计** | **48.214** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0136732` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0520252` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0520252` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.108257` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**164**
- **全局 batch**(DP=1 × per-DP):**164**

### 在 max_bs=164 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.099 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.79 |
| **tokens/s/gpu(单卡吞吐)** | **3409.6** |
| tokens/s(整集群 / 单 decode worker) | 3409.6 |
| seq/s(请求速率) | 17.134 |
| seq/s/gpu | 17.1340 |

### 在 max_bs=164 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 282.03 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.14** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=164 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=164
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
| 单 decode step 延时(= TPOT) | **48.099 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.100 ms |
| TPOT(decode 平均每 token) | 48.099 ms |
| tokens/s/gpu | 3409.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.274 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.828 ms |
| MFU(Σ sol_math / 每步实测) | 0.57% |
| MBU(Σ sol_mem / 每步实测)  | 78.64% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 282.03 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.14** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 47.157 | 98.0% | 8 |
| GEMM | 0.663 | 1.4% | 40 |
| Elementwise / Norm | 0.280 | 0.6% | 32 |
| **合计** | **48.100** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0137541` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0523178` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0523178` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.108819` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**10**
- **全局 batch**(DP=1 × per-DP):**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 24.590 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 40.67 |
| **tokens/s/gpu(单卡吞吐)** | **406.7** |
| tokens/s(整集群 / 单 decode worker) | 406.7 |
| seq/s(请求速率) | 2.044 |
| seq/s/gpu | 2.0440 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 17.20 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **22.49** / 24.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=10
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
| 单 decode step 延时(= TPOT) | **24.590 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 24.590 ms |
| TPOT(decode 平均每 token) | 24.590 ms |
| tokens/s/gpu | 406.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.134 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 19.020 ms |
| MFU(Σ sol_math / 每步实测) | 0.55% |
| MBU(Σ sol_mem / 每步实测)  | 77.35% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 17.20 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **22.49** / 24.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.821 | 92.8% | 8 |
| GEMM | 1.503 | 6.1% | 40 |
| Elementwise / Norm | 0.267 | 1.1% | 32 |
| **合计** | **24.590** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00671563` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0262027` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0262027` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0566372` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**21**
- **全局 batch**(DP=1 × per-DP):**21**

### 在 max_bs=21 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.717 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.11 |
| **tokens/s/gpu(单卡吞吐)** | **422.4** |
| tokens/s(整集群 / 单 decode worker) | 422.4 |
| seq/s(请求速率) | 2.123 |
| seq/s/gpu | 2.1230 |

### 在 max_bs=21 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 36.11 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **41.40** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=21 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=21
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
| 单 decode step 延时(= TPOT) | **49.717 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.718 ms |
| TPOT(decode 平均每 token) | 49.717 ms |
| tokens/s/gpu | 422.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.282 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 39.122 ms |
| MFU(Σ sol_math / 每步实测) | 0.57% |
| MBU(Σ sol_mem / 每步实测)  | 78.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 36.11 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **41.40** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 47.923 | 96.4% | 8 |
| GEMM | 1.514 | 3.0% | 40 |
| Elementwise / Norm | 0.280 | 0.6% | 32 |
| **合计** | **49.718** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0139738` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.053112` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.053112` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.110345` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**15**
- **全局 batch**(DP=1 × per-DP):**15**

### 在 max_bs=15 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 20.389 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 49.05 |
| **tokens/s/gpu(单卡吞吐)** | **735.7** |
| tokens/s(整集群 / 单 decode worker) | 735.7 |
| seq/s(请求速率) | 3.697 |
| seq/s/gpu | 3.6970 |

### 在 max_bs=15 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 25.79 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **30.91** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=15 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=15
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
| 单 decode step 延时(= TPOT) | **20.389 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 20.389 ms |
| TPOT(decode 平均每 token) | 20.389 ms |
| tokens/s/gpu | 735.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.151 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.659 ms |
| MFU(Σ sol_math / 每步实测) | 0.74% |
| MBU(Σ sol_mem / 每步实测)  | 76.80% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 25.79 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **30.91** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19.169 | 94.0% | 8 |
| GEMM | 0.954 | 4.7% | 40 |
| Elementwise / Norm | 0.265 | 1.3% | 32 |
| **合计** | **20.389** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00564872` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0221262` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0221262` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0481203` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**28**
- **全局 batch**(DP=1 × per-DP):**28**

### 在 max_bs=28 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.299 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.28 |
| **tokens/s/gpu(单卡吞吐)** | **568.0** |
| tokens/s(整集群 / 单 decode worker) | 568.0 |
| seq/s(请求速率) | 2.854 |
| seq/s/gpu | 2.8540 |

### 在 max_bs=28 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 48.15 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **53.26** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=28 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=28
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
| 单 decode step 延时(= TPOT) | **49.299 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.299 ms |
| TPOT(decode 平均每 token) | 49.299 ms |
| tokens/s/gpu | 568.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.430 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.788 ms |
| MFU(Σ sol_math / 每步实测) | 0.87% |
| MBU(Σ sol_mem / 每步实测)  | 78.68% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 48.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **53.26** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 47.923 | 97.2% | 8 |
| GEMM | 1.096 | 2.2% | 40 |
| Elementwise / Norm | 0.280 | 0.6% | 32 |
| **合计** | **49.299** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0139738` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.053112` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.053112` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.110345` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**33**
- **全局 batch**(DP=1 × per-DP):**33**

### 在 max_bs=33 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.826 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.48 |
| **tokens/s/gpu(单卡吞吐)** | **675.9** |
| tokens/s(整集群 / 单 decode worker) | 675.9 |
| seq/s(请求速率) | 3.396 |
| seq/s/gpu | 3.3960 |

### 在 max_bs=33 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 56.75 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **61.86** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=33 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=33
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
| 单 decode step 延时(= TPOT) | **48.826 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.827 ms |
| TPOT(decode 平均每 token) | 48.826 ms |
| tokens/s/gpu | 675.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.279 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.409 ms |
| MFU(Σ sol_math / 每步实测) | 0.57% |
| MBU(Σ sol_mem / 每步实测)  | 78.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 56.75 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **61.86** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 47.533 | 97.4% | 8 |
| GEMM | 1.013 | 2.1% | 40 |
| Elementwise / Norm | 0.280 | 0.6% | 32 |
| **合计** | **48.827** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.013862` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0527082` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0527082` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.10957` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**164**
- **全局 batch**(DP=1 × per-DP):**164**

### 在 max_bs=164 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 18.014 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 55.51 |
| **tokens/s/gpu(单卡吞吐)** | **9104.0** |
| tokens/s(整集群 / 单 decode worker) | 9104.0 |
| seq/s(请求速率) | 45.748 |
| seq/s/gpu | 45.7480 |

### 在 max_bs=164 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 282.03 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.14** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=164 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=164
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
| 单 decode step 延时(= TPOT) | **18.014 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 18.014 ms |
| TPOT(decode 平均每 token) | 18.014 ms |
| tokens/s/gpu | 9104.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.078 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.756 ms |
| MFU(Σ sol_math / 每步实测) | 0.43% |
| MBU(Σ sol_mem / 每步实测)  | 76.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 282.03 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.14** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17.148 | 95.2% | 8 |
| GEMM | 0.602 | 3.3% | 40 |
| Elementwise / Norm | 0.264 | 1.5% | 32 |
| **合计** | **18.014** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0050568` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0198508` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0198508` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0433206` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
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
| **local batch(per-DP)** | **39** | **26** | **51** | **82** | **52** | **79** | **21** | **21** | **16** | **39** | **9** | **54** | **82** | **5** | **10** | **7** | **14** | **16** | **82** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 39 | 26 | 51 | 82 | 52 | 79 | 21 | 21 | 16 | 39 | 9 | 54 | 82 | 5 | 10 | 7 | 14 | 16 | 82 | — |
| 单 decode step 延时(= TPOT) | 44.774 ms | 30.192 ms | 30.202 ms | 48.012 ms | 30.777 ms | 46.288 ms | 29.908 ms | 29.908 ms | 47.212 ms | 38.356 ms | 49.781 ms | 47.885 ms | 48.012 ms | 24.546 ms | 47.346 ms | 19.077 ms | 49.210 ms | 47.299 ms | 17.982 ms | h20_96gb=0.67×, b200_sxm=0.67×, b300_sxm=1.07×, gb200=0.69×, gb300=1.03×, h100_sxm=0.67×, h800_sxm=0.67×, ascend_950pr=1.05×, h200_sxm=0.86×, l20=1.11×, mi308x=1.07×, mi355x=1.07×, rtx4090=0.55×, rtx4090_48gb=1.06×, rtx5090=0.43×, rtx_pro_5000=1.10×, rtx_pro_6000=1.06×, vera_rubin=0.40×  (越低越好) |
| tokens/s/gpu | 871.048 | 861.167 | 1688.628 | 1707.918 | 1689.598 | 1706.700 | 702.147 | 702.147 | 338.897 | 1016.792 | 180.793 | 1127.711 | 1707.918 | 203.697 | 211.213 | 366.942 | 284.494 | 338.273 | 4560.008 | h20_96gb=0.99×, b200_sxm=1.94×, b300_sxm=1.96×, gb200=1.94×, gb300=1.96×, h100_sxm=0.81×, h800_sxm=0.81×, ascend_950pr=0.39×, h200_sxm=1.17×, l20=0.21×, mi308x=1.29×, mi355x=1.96×, rtx4090=0.23×, rtx4090_48gb=0.24×, rtx5090=0.42×, rtx_pro_5000=0.33×, rtx_pro_6000=0.39×, vera_rubin=5.24×  (越高越好) |
| Σ sol_math(SDK 口径) | 2.135 ms | 1.423 ms | 0.179 ms | 0.285 ms | 0.164 ms | 0.247 ms | 0.172 ms | 0.172 ms | 0.315 ms | 0.319 ms | 0.305 ms | 2.155 ms | 0.257 ms | 0.123 ms | 0.245 ms | 0.132 ms | 0.402 ms | 0.253 ms | 0.073 ms | h20_96gb=0.67×, b200_sxm=0.08×, b300_sxm=0.13×, gb200=0.08×, gb300=0.12×, h100_sxm=0.08×, h800_sxm=0.08×, ascend_950pr=0.15×, h200_sxm=0.15×, l20=0.14×, mi308x=1.01×, mi355x=0.12×, rtx4090=0.06×, rtx4090_48gb=0.11×, rtx5090=0.06×, rtx_pro_5000=0.19×, rtx_pro_6000=0.12×, vera_rubin=0.03×  (越低越好) |
| Σ sol_mem(SDK 口径) | 35.161 ms | 23.501 ms | 23.510 ms | 37.758 ms | 23.969 ms | 36.379 ms | 23.275 ms | 23.275 ms | 37.118 ms | 30.033 ms | 39.173 ms | 37.607 ms | 37.758 ms | 18.985 ms | 37.225 ms | 14.609 ms | 38.716 ms | 37.188 ms | 13.730 ms | h20_96gb=0.67×, b200_sxm=0.67×, b300_sxm=1.07×, gb200=0.68×, gb300=1.03×, h100_sxm=0.66×, h800_sxm=0.66×, ascend_950pr=1.06×, h200_sxm=0.85×, l20=1.11×, mi308x=1.07×, mi355x=1.07×, rtx4090=0.54×, rtx4090_48gb=1.06×, rtx5090=0.42×, rtx_pro_5000=1.10×, rtx_pro_6000=1.06×, vera_rubin=0.39×  (越低越好) |
| MFU | 4.77 % | 4.71 % | 0.59 % | 0.59 % | 0.53 % | 0.53 % | 0.58 % | 0.57 % | 0.67 % | 0.83 % | 0.61 % | 4.50 % | 0.53 % | 0.50 % | 0.52 % | 0.69 % | 0.82 % | 0.53 % | 0.41 % | h20_96gb=0.99×, b200_sxm=0.12×, b300_sxm=0.12×, gb200=0.11×, gb300=0.11×, h100_sxm=0.12×, h800_sxm=0.12×, ascend_950pr=0.14×, h200_sxm=0.17×, l20=0.13×, mi308x=0.94×, mi355x=0.11×, rtx4090=0.10×, rtx4090_48gb=0.11×, rtx5090=0.14×, rtx_pro_5000=0.17×, rtx_pro_6000=0.11×, vera_rubin=0.09×  (越高越好) |
| MBU | 78.53 % | 77.84 % | 77.84 % | 78.64 % | 77.88 % | 78.59 % | 77.82 % | 77.82 % | 78.62 % | 78.30 % | 78.69 % | 78.54 % | 78.64 % | 77.34 % | 78.62 % | 76.58 % | 78.68 % | 78.62 % | 76.35 % | h20_96gb=0.99×, b200_sxm=0.99×, b300_sxm=1.00×, gb200=0.99×, gb300=1.00×, h100_sxm=0.99×, h800_sxm=0.99×, ascend_950pr=1.00×, h200_sxm=1.00×, l20=1.00×, mi308x=1.00×, mi355x=1.00×, rtx4090=0.98×, rtx4090_48gb=1.00×, rtx5090=0.98×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, vera_rubin=0.97×  (越高越好) |
| 显存合计 / 容量 | 139.0 / 141 GiB (✅) | 94.4 / 96 GiB (✅) | 180.0 / 180 GiB (✅) | 286.3 / 288 GiB (✅) | 183.4 / 185 GiB (✅) | 276.0 / 278 GiB (✅) | 77.3 / 80 GiB (✅) | 77.3 / 80 GiB (✅) | 60.0 / 128 GiB (✅) | 139.0 / 141 GiB (✅) | 36.1 / 48 GiB (✅) | 190.4 / 192 GiB (✅) | 286.3 / 288 GiB (✅) | 22.4 / 24 GiB (✅) | 39.6 / 48 GiB (✅) | 29.1 / 32 GiB (✅) | 53.1 / 72 GiB (✅) | 60.0 / 96 GiB (✅) | 286.3 / 288 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=39  TPOT=44.77ms  tok/s/gpu=871.0 | max_bs=26  TPOT=30.19ms  tok/s/gpu=861.2 | max_bs=51  TPOT=30.20ms  tok/s/gpu=1688.6 | max_bs=82  TPOT=48.01ms  tok/s/gpu=1707.9 | max_bs=52  TPOT=30.78ms  tok/s/gpu=1689.6 | max_bs=79  TPOT=46.29ms  tok/s/gpu=1706.7 | max_bs=21  TPOT=29.91ms  tok/s/gpu=702.1 | max_bs=21  TPOT=29.91ms  tok/s/gpu=702.1 | max_bs=16  TPOT=47.21ms  tok/s/gpu=338.9 | — | max_bs=39  TPOT=38.36ms  tok/s/gpu=1016.8 | max_bs=9  TPOT=49.78ms  tok/s/gpu=180.8 | max_bs=54  TPOT=47.88ms  tok/s/gpu=1127.7 | max_bs=82  TPOT=48.01ms  tok/s/gpu=1707.9 | max_bs=5  TPOT=24.55ms  tok/s/gpu=203.7 | max_bs=10  TPOT=47.35ms  tok/s/gpu=211.2 | max_bs=7  TPOT=19.08ms  tok/s/gpu=366.9 | max_bs=14  TPOT=49.21ms  tok/s/gpu=284.5 | max_bs=16  TPOT=47.30ms  tok/s/gpu=338.3 | — | — | — | — | — | — | max_bs=82  TPOT=17.98ms  tok/s/gpu=4560.0 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 43.700 ms | 29.133 ms | 29.287 ms | 47.089 ms | 29.862 ms | 45.367 ms | 28.799 ms | 28.799 ms | 45.941 ms | 37.327 ms | 47.855 ms | 46.808 ms | 47.089 ms | 22.788 ms | 45.576 ms | 17.866 ms | 47.855 ms | 46.027 ms | 17.123 ms | -14.567 ms | 0.67× |
| GEMM | 0.808 ms | 0.796 ms | 0.652 ms | 0.655 ms | 0.652 ms | 0.655 ms | 0.847 ms | 0.847 ms | 1.004 ms | 0.764 ms | 1.658 ms | 0.810 ms | 0.655 ms | 1.497 ms | 1.503 ms | 0.951 ms | 1.088 ms | 1.005 ms | 0.600 ms | -0.012 ms | 0.99× |
| Elementwise / Norm | 0.267 ms | 0.263 ms | 0.263 ms | 0.268 ms | 0.263 ms | 0.267 ms | 0.263 ms | 0.263 ms | 0.267 ms | 0.265 ms | 0.268 ms | 0.267 ms | 0.268 ms | 0.261 ms | 0.267 ms | 0.260 ms | 0.268 ms | 0.267 ms | 0.260 ms | -0.004 ms | 0.99× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **861.2**,`h20` = **871.0**,后者高 **1.01×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- **显存限制**:`h20_96gb` 在 bs=26 时已经占用 **94.4 / 96 GiB**,再加 batch 会 OOM。
  - weights = 0.99 GiB,KV cache = 89.14 GiB,占合计 95%
  - HBM 容量差异:`h20_96gb` = 96 GiB,`h20` = 141 GiB

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TPOT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 29.133  (96.5%) | 43.700  (97.6%) |
| GEMM | 0.796  (2.6%) | 0.808  (1.8%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **29.13 ms**,占 96%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 29.13 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**39**
- **全局 batch**(DP=1 × per-DP):**39**

### 在 max_bs=39 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 44.774 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.34 |
| **tokens/s/gpu(单卡吞吐)** | **871.0** |
| tokens/s(整集群 / 单 decode worker) | 871.0 |
| seq/s(请求速率) | 4.377 |
| seq/s/gpu | 4.3770 |

### 在 max_bs=39 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 133.72 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **139.01** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=39 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=39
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
| 单 decode step 延时(= TPOT) | **44.774 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 44.774 ms |
| TPOT(decode 平均每 token) | 44.774 ms |
| tokens/s/gpu | 871.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.135 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 35.161 ms |
| MFU(Σ sol_math / 每步实测) | 4.77% |
| MBU(Σ sol_mem / 每步实测)  | 78.53% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 133.72 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **139.01** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 43.700 | 97.6% | 8 |
| GEMM | 0.808 | 1.8% | 40 |
| Elementwise / Norm | 0.267 | 0.6% | 32 |
| **合计** | **44.774** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00644137` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0251578` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0251578` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0544641` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**26**
- **全局 batch**(DP=1 × per-DP):**26**

### 在 max_bs=26 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.192 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 33.12 |
| **tokens/s/gpu(单卡吞吐)** | **861.2** |
| tokens/s(整集群 / 单 decode worker) | 861.2 |
| seq/s(请求速率) | 4.327 |
| seq/s/gpu | 4.3270 |

### 在 max_bs=26 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 89.14 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.44** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=26 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=26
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
| 单 decode step 延时(= TPOT) | **30.192 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.192 ms |
| TPOT(decode 平均每 token) | 30.192 ms |
| tokens/s/gpu | 861.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1.423 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.501 ms |
| MFU(Σ sol_math / 每步实测) | 4.71% |
| MBU(Σ sol_mem / 每步实测)  | 77.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 89.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.44** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.133 | 96.5% | 8 |
| GEMM | 0.796 | 2.6% | 40 |
| Elementwise / Norm | 0.263 | 0.9% | 32 |
| **合计** | **30.192** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00430581` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0169495` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0169495` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0371525` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**51**
- **全局 batch**(DP=1 × per-DP):**51**

### 在 max_bs=51 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.202 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 33.11 |
| **tokens/s/gpu(单卡吞吐)** | **1688.6** |
| tokens/s(整集群 / 单 decode worker) | 1688.6 |
| seq/s(请求速率) | 8.486 |
| seq/s/gpu | 8.4860 |

### 在 max_bs=51 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 174.86 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.97** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=51 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=51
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
| 单 decode step 延时(= TPOT) | **30.202 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.202 ms |
| TPOT(decode 平均每 token) | 30.202 ms |
| tokens/s/gpu | 1688.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.179 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.510 ms |
| MFU(Σ sol_math / 每步实测) | 0.59% |
| MBU(Σ sol_mem / 每步实测)  | 77.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 174.86 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.97** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.287 | 97.0% | 8 |
| GEMM | 0.652 | 2.2% | 40 |
| Elementwise / Norm | 0.263 | 0.9% | 32 |
| **合计** | **30.202** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00432845` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0170373` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0170373` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0373398` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**82**
- **全局 batch**(DP=1 × per-DP):**82**

### 在 max_bs=82 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.012 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.83 |
| **tokens/s/gpu(单卡吞吐)** | **1707.9** |
| tokens/s(整集群 / 单 decode worker) | 1707.9 |
| seq/s(请求速率) | 8.583 |
| seq/s/gpu | 8.5830 |

### 在 max_bs=82 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 281.15 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **286.26** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=82 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=82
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
| 单 decode step 延时(= TPOT) | **48.012 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.012 ms |
| TPOT(decode 平均每 token) | 48.012 ms |
| tokens/s/gpu | 1707.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.285 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.758 ms |
| MFU(Σ sol_math / 每步实测) | 0.59% |
| MBU(Σ sol_mem / 每步实测)  | 78.64% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 281.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **286.26** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 47.089 | 98.1% | 8 |
| GEMM | 0.655 | 1.4% | 40 |
| Elementwise / Norm | 0.268 | 0.6% | 32 |
| **合计** | **48.012** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00693666` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0270432` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0270432` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0583803` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**52**
- **全局 batch**(DP=1 × per-DP):**52**

### 在 max_bs=52 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.777 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.49 |
| **tokens/s/gpu(单卡吞吐)** | **1689.6** |
| tokens/s(整集群 / 单 decode worker) | 1689.6 |
| seq/s(请求速率) | 8.490 |
| seq/s/gpu | 8.4900 |

### 在 max_bs=52 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 178.29 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **183.40** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=52 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=52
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
| 单 decode step 延时(= TPOT) | **30.777 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.777 ms |
| TPOT(decode 平均每 token) | 30.777 ms |
| tokens/s/gpu | 1689.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.164 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.969 ms |
| MFU(Σ sol_math / 每步实测) | 0.53% |
| MBU(Σ sol_mem / 每步实测)  | 77.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 178.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **183.40** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.862 | 97.0% | 8 |
| GEMM | 0.652 | 2.1% | 40 |
| Elementwise / Norm | 0.263 | 0.9% | 32 |
| **合计** | **30.777** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00441286` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0173641` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0173641` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0380372` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**79**
- **全局 batch**(DP=1 × per-DP):**79**

### 在 max_bs=79 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 46.288 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.60 |
| **tokens/s/gpu(单卡吞吐)** | **1706.7** |
| tokens/s(整集群 / 单 decode worker) | 1706.7 |
| seq/s(请求速率) | 8.576 |
| seq/s/gpu | 8.5760 |

### 在 max_bs=79 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 270.86 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **275.97** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=79 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=79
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
| 单 decode step 延时(= TPOT) | **46.288 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 46.288 ms |
| TPOT(decode 平均每 token) | 46.288 ms |
| tokens/s/gpu | 1706.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.247 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.379 ms |
| MFU(Σ sol_math / 每步实测) | 0.53% |
| MBU(Σ sol_mem / 每步实测)  | 78.59% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 270.86 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **275.97** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 45.367 | 98.0% | 8 |
| GEMM | 0.655 | 1.4% | 40 |
| Elementwise / Norm | 0.267 | 0.6% | 32 |
| **合计** | **46.288** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.006685` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0260861` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0260861` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.056395` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**21**
- **全局 batch**(DP=1 × per-DP):**21**

### 在 max_bs=21 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 29.908 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 33.44 |
| **tokens/s/gpu(单卡吞吐)** | **702.1** |
| tokens/s(整集群 / 单 decode worker) | 702.1 |
| seq/s(请求速率) | 3.528 |
| seq/s/gpu | 3.5280 |

### 在 max_bs=21 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 72.00 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **77.29** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=21 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h100_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=21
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
| 单 decode step 延时(= TPOT) | **29.908 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 29.908 ms |
| TPOT(decode 平均每 token) | 29.908 ms |
| tokens/s/gpu | 702.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.172 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.275 ms |
| MFU(Σ sol_math / 每步实测) | 0.58% |
| MBU(Σ sol_mem / 每步实测)  | 77.82% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 72.00 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **77.29** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 28.799 | 96.3% | 8 |
| GEMM | 0.847 | 2.8% | 40 |
| Elementwise / Norm | 0.263 | 0.9% | 32 |
| **合计** | **29.908** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00425663` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.016759` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.016759` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0367456` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**21**
- **全局 batch**(DP=1 × per-DP):**21**

### 在 max_bs=21 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 29.908 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 33.44 |
| **tokens/s/gpu(单卡吞吐)** | **702.1** |
| tokens/s(整集群 / 单 decode worker) | 702.1 |
| seq/s(请求速率) | 3.528 |
| seq/s/gpu | 3.5280 |

### 在 max_bs=21 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 72.00 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **77.29** / 80.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=21 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h800_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=21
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
| 单 decode step 延时(= TPOT) | **29.908 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 29.908 ms |
| TPOT(decode 平均每 token) | 29.908 ms |
| tokens/s/gpu | 702.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.172 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.275 ms |
| MFU(Σ sol_math / 每步实测) | 0.57% |
| MBU(Σ sol_mem / 每步实测)  | 77.82% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 72.00 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **77.29** / 80.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 28.799 | 96.3% | 8 |
| GEMM | 0.847 | 2.8% | 40 |
| Elementwise / Norm | 0.263 | 0.9% | 32 |
| **合计** | **29.908** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00425663` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.016759` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.016759` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0367456` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**16**
- **全局 batch**(DP=1 × per-DP):**16**

### 在 max_bs=16 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.212 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.18 |
| **tokens/s/gpu(单卡吞吐)** | **338.9** |
| tokens/s(整集群 / 单 decode worker) | 338.9 |
| seq/s(请求速率) | 1.703 |
| seq/s/gpu | 1.7030 |

### 在 max_bs=16 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 54.86 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **59.97** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=16 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=16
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
| 单 decode step 延时(= TPOT) | **47.212 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.212 ms |
| TPOT(decode 平均每 token) | 47.212 ms |
| tokens/s/gpu | 338.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.315 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.118 ms |
| MFU(Σ sol_math / 每步实测) | 0.67% |
| MBU(Σ sol_mem / 每步实测)  | 78.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 54.86 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.97** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 45.941 | 97.3% | 8 |
| GEMM | 1.004 | 2.1% | 40 |
| Elementwise / Norm | 0.267 | 0.6% | 32 |
| **合计** | **47.212** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00676891` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0264054` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0264054` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0570579` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**39**
- **全局 batch**(DP=1 × per-DP):**39**

### 在 max_bs=39 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 38.356 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 26.07 |
| **tokens/s/gpu(单卡吞吐)** | **1016.8** |
| tokens/s(整集群 / 单 decode worker) | 1016.8 |
| seq/s(请求速率) | 5.110 |
| seq/s/gpu | 5.1100 |

### 在 max_bs=39 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 133.72 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **139.01** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=39 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=39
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
| 单 decode step 延时(= TPOT) | **38.356 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.356 ms |
| TPOT(decode 平均每 token) | 38.356 ms |
| tokens/s/gpu | 1016.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.319 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 30.033 ms |
| MFU(Σ sol_math / 每步实测) | 0.83% |
| MBU(Σ sol_mem / 每步实测)  | 78.30% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 133.72 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **139.01** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 37.327 | 97.3% | 8 |
| GEMM | 0.764 | 2.0% | 40 |
| Elementwise / Norm | 0.265 | 0.7% | 32 |
| **合计** | **38.356** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00550847` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.021588` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.021588` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.046988` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**9**
- **全局 batch**(DP=1 × per-DP):**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.781 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.09 |
| **tokens/s/gpu(单卡吞吐)** | **180.8** |
| tokens/s(整集群 / 单 decode worker) | 180.8 |
| seq/s(请求速率) | 0.909 |
| seq/s/gpu | 0.9090 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 30.86 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **36.15** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`l20`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=9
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
| 单 decode step 延时(= TPOT) | **49.781 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.781 ms |
| TPOT(decode 平均每 token) | 49.781 ms |
| tokens/s/gpu | 180.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.305 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 39.173 ms |
| MFU(Σ sol_math / 每步实测) | 0.61% |
| MBU(Σ sol_mem / 每步实测)  | 78.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 30.86 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **36.15** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 47.855 | 96.1% | 8 |
| GEMM | 1.658 | 3.3% | 40 |
| Elementwise / Norm | 0.268 | 0.5% | 32 |
| **合计** | **49.781** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00704846` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0274678` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0274678` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0592593` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**54**
- **全局 batch**(DP=1 × per-DP):**54**

### 在 max_bs=54 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.885 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.88 |
| **tokens/s/gpu(单卡吞吐)** | **1127.7** |
| tokens/s(整集群 / 单 decode worker) | 1127.7 |
| seq/s(请求速率) | 5.667 |
| seq/s/gpu | 5.6670 |

### 在 max_bs=54 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 185.15 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **190.44** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=54 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=54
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
| 单 decode step 延时(= TPOT) | **47.885 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.885 ms |
| TPOT(decode 平均每 token) | 47.885 ms |
| tokens/s/gpu | 1127.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.155 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.607 ms |
| MFU(Σ sol_math / 每步实测) | 4.50% |
| MBU(Σ sol_mem / 每步实测)  | 78.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 185.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **190.44** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 46.808 | 97.8% | 8 |
| GEMM | 0.810 | 1.7% | 40 |
| Elementwise / Norm | 0.267 | 0.6% | 32 |
| **合计** | **47.885** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00689552` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0268868` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0268868` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0580564` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**82**
- **全局 batch**(DP=1 × per-DP):**82**

### 在 max_bs=82 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.012 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.83 |
| **tokens/s/gpu(单卡吞吐)** | **1707.9** |
| tokens/s(整集群 / 单 decode worker) | 1707.9 |
| seq/s(请求速率) | 8.583 |
| seq/s/gpu | 8.5830 |

### 在 max_bs=82 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 281.15 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **286.26** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=82 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=82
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
| 单 decode step 延时(= TPOT) | **48.012 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.012 ms |
| TPOT(decode 平均每 token) | 48.012 ms |
| tokens/s/gpu | 1707.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.257 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.758 ms |
| MFU(Σ sol_math / 每步实测) | 0.53% |
| MBU(Σ sol_mem / 每步实测)  | 78.64% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 281.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **286.26** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 47.089 | 98.1% | 8 |
| GEMM | 0.655 | 1.4% | 40 |
| Elementwise / Norm | 0.268 | 0.6% | 32 |
| **合计** | **48.012** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00693666` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0270432` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0270432` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0583803` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**5**
- **全局 batch**(DP=1 × per-DP):**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 24.546 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 40.74 |
| **tokens/s/gpu(单卡吞吐)** | **203.7** |
| tokens/s(整集群 / 单 decode worker) | 203.7 |
| seq/s(请求速率) | 1.024 |
| seq/s/gpu | 1.0240 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 17.14 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **22.43** / 24.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=5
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
| 单 decode step 延时(= TPOT) | **24.546 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 24.546 ms |
| TPOT(decode 平均每 token) | 24.546 ms |
| tokens/s/gpu | 203.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.123 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 18.985 ms |
| MFU(Σ sol_math / 每步实测) | 0.50% |
| MBU(Σ sol_mem / 每步实测)  | 77.34% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 17.14 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **22.43** / 24.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 22.788 | 92.8% | 8 |
| GEMM | 1.497 | 6.1% | 40 |
| Elementwise / Norm | 0.261 | 1.1% | 32 |
| **合计** | **24.546** | 100.0% | 80 |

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
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0293578` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**10**
- **全局 batch**(DP=1 × per-DP):**10**

### 在 max_bs=10 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.346 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.12 |
| **tokens/s/gpu(单卡吞吐)** | **211.2** |
| tokens/s(整集群 / 单 decode worker) | 211.2 |
| seq/s(请求速率) | 1.061 |
| seq/s/gpu | 1.0610 |

### 在 max_bs=10 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.99 |
| KV cache         | 34.29 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **39.58** / 48.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=10 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=10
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
| 单 decode step 延时(= TPOT) | **47.346 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.346 ms |
| TPOT(decode 平均每 token) | 47.346 ms |
| tokens/s/gpu | 211.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.245 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.225 ms |
| MFU(Σ sol_math / 每步实测) | 0.52% |
| MBU(Σ sol_mem / 每步实测)  | 78.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.99 |
| KV cache          | 34.29 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **39.58** / 48.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 45.576 | 96.3% | 8 |
| GEMM | 1.503 | 3.2% | 40 |
| Elementwise / Norm | 0.267 | 0.6% | 32 |
| **合计** | **47.346** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00671563` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0262027` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0262027` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0566372` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**7**
- **全局 batch**(DP=1 × per-DP):**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 19.077 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 52.42 |
| **tokens/s/gpu(单卡吞吐)** | **366.9** |
| tokens/s(整集群 / 单 decode worker) | 366.9 |
| seq/s(请求速率) | 1.844 |
| seq/s/gpu | 1.8440 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 24.00 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **29.11** / 32.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx5090`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=7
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
| 单 decode step 延时(= TPOT) | **19.077 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 19.077 ms |
| TPOT(decode 平均每 token) | 19.077 ms |
| tokens/s/gpu | 366.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.132 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.609 ms |
| MFU(Σ sol_math / 每步实测) | 0.69% |
| MBU(Σ sol_mem / 每步实测)  | 76.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 24.00 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **29.11** / 32.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17.866 | 93.7% | 8 |
| GEMM | 0.951 | 5.0% | 40 |
| Elementwise / Norm | 0.260 | 1.4% | 32 |
| **合计** | **19.077** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00264603` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0104801` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0104801` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0232004` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**14**
- **全局 batch**(DP=1 × per-DP):**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.210 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.32 |
| **tokens/s/gpu(单卡吞吐)** | **284.5** |
| tokens/s(整集群 / 单 decode worker) | 284.5 |
| seq/s(请求速率) | 1.430 |
| seq/s/gpu | 1.4300 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 48.00 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **53.11** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=14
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
| 单 decode step 延时(= TPOT) | **49.210 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.210 ms |
| TPOT(decode 平均每 token) | 49.210 ms |
| tokens/s/gpu | 284.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.402 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.716 ms |
| MFU(Σ sol_math / 每步实测) | 0.82% |
| MBU(Σ sol_mem / 每步实测)  | 78.68% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 48.00 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **53.11** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 47.855 | 97.2% | 8 |
| GEMM | 1.088 | 2.2% | 40 |
| Elementwise / Norm | 0.268 | 0.5% | 32 |
| **合计** | **49.210** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00704846` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0274678` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0274678` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0592593` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**16**
- **全局 batch**(DP=1 × per-DP):**16**

### 在 max_bs=16 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 47.299 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.14 |
| **tokens/s/gpu(单卡吞吐)** | **338.3** |
| tokens/s(整集群 / 单 decode worker) | 338.3 |
| seq/s(请求速率) | 1.700 |
| seq/s/gpu | 1.7000 |

### 在 max_bs=16 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 54.86 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **59.97** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=16 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=16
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
| 单 decode step 延时(= TPOT) | **47.299 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 47.299 ms |
| TPOT(decode 平均每 token) | 47.299 ms |
| tokens/s/gpu | 338.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.253 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 37.188 ms |
| MFU(Σ sol_math / 每步实测) | 0.53% |
| MBU(Σ sol_mem / 每步实测)  | 78.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 54.86 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **59.97** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 46.027 | 97.3% | 8 |
| GEMM | 1.005 | 2.1% | 40 |
| Elementwise / Norm | 0.267 | 0.6% | 32 |
| **合计** | **47.299** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00678151` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0264533` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0264533` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0571575` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**82**
- **全局 batch**(DP=1 × per-DP):**82**

### 在 max_bs=82 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 17.982 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 55.61 |
| **tokens/s/gpu(单卡吞吐)** | **4560.0** |
| tokens/s(整集群 / 单 decode worker) | 4560.0 |
| seq/s(请求速率) | 22.915 |
| seq/s/gpu | 22.9150 |

### 在 max_bs=82 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 0.81 |
| KV cache         | 281.15 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **286.26** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=82 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`Qwen/Qwen3-0.6B`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=82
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
| 单 decode step 延时(= TPOT) | **17.982 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 17.983 ms |
| TPOT(decode 平均每 token) | 17.982 ms |
| tokens/s/gpu | 4560.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.073 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.730 ms |
| MFU(Σ sol_math / 每步实测) | 0.41% |
| MBU(Σ sol_mem / 每步实测)  | 76.35% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 0.81 |
| KV cache          | 281.15 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **286.26** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17.123 | 95.2% | 8 |
| GEMM | 0.600 | 3.3% | 40 |
| Elementwise / Norm | 0.260 | 1.4% | 32 |
| **合计** | **17.983** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00253642` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0100501` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0100501` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0222631` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

