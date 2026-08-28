# Prefill 拆解分析

```bash
python -m tools.prefill_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e ppu_m890p ppu_m890l ppu_m530 --model deepseek-ai/DeepSeek-V4 --best-parallel --wordy --quant best --db-mode sol empirical --ttft-slo 5 --isl 4000 32000 64000 --report results/llm-prefill-DeepSeek-V4.md
```
# 紧凑汇总

> **模型**:deepseek-ai/DeepSeek-V4  **量化**:`fp8`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k TTFT | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k TTFT | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k TTFT | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `mi308x` | `SOL` | 1/8/8 | 1 | 1.70s | **2346** | 83.3% | 1.31x | 1 | 16.11s | **1988** | 83.3% | 1.30x | 1 | 35.48s | **1800** | 83.3% | 1.29x |
| `ascend_950pr` | `SOL` | 1/4/4 | 1 | 3.62s | **1104** | 44.5% | 0.62x | 1 | 37.78s | **848** | 48.7% | 0.55x | 1 | 86.37s | **736** | 48.8% | 0.53x |
| `rtx4090` | `SOL` | 1/8/8 | 1 | 7.37s | **543** | 16.3% | 0.30x | 1 | 73.20s | **436** | 16.3% | 0.29x | 1 | 163.56s | **392** | 16.3% | 0.28x |
| `ppu_m890l` | `SOL` | 1/64/64 | 1 | 2.26s | **1770** | 21.3% | 0.99x | 1 | 22.32s | **1434** | 21.3% | 0.94x | 1 | 49.73s | **1287** | 21.3% | 0.92x |
| `b300_sxm` | `SOL` | 1/8/8 | 4 | 2.93s | **5460** | 23.9% | 3.05x | 1 | 7.68s | **4168** | 23.9% | 2.73x | 1 | 17.52s | **3656** | 23.9% | 2.63x |
| `rtx4090_48gb` | `SOL` | 1/8/8 | 1 | 7.37s | **543** | 16.3% | 0.30x | 1 | 73.20s | **436** | 16.3% | 0.29x | 1 | 163.56s | **392** | 16.3% | 0.28x |
| `h20_96gb` | `SOL` | 1/8/8 | 1 | 2.24s | **1790** | 87.1% | 1.00x | 1 | 20.92s | **1528** | 87.2% | 1.00x | 1 | 46.06s | **1392** | 87.2% | 1.00x |
| `rtx_pro_6000` | `SOL` | 1/8/8 | 1 | 4.45s | **898** | 10.1% | 0.50x | 1 | 44.66s | **716** | 10.1% | 0.47x | 1 | 100.16s | **640** | 10.1% | 0.46x |
| `ppu_m890p` | `SOL` | 1/64/64 | 2 | 4.49s | **1781** | 20.0% | 1.00x | 1 | 22.23s | **1440** | 20.0% | 0.94x | 1 | 49.55s | **1292** | 20.0% | 0.93x |
| `mi355x` | `SOL` | 1/8/8 | 4 | 3.10s | **5164** | 19.7% | 2.89x | 1 | 8.01s | **3992** | 19.7% | 2.61x | 1 | 18.19s | **3520** | 19.7% | 2.53x |
| `h800_sxm` | `SOL` | 1/8/8 | 1 | 1.95s | **2055** | 31.5% | 1.15x | 1 | 19.87s | **1612** | 31.5% | 1.05x | 1 | 44.89s | **1424** | 31.5% | 1.02x |
| `rtx5090` | `SOL` | 1/8/8 | 1 | 4.10s | **976** | 11.8% | 0.55x | 1 | 40.83s | **784** | 11.8% | 0.51x | 1 | 91.26s | **704** | 11.8% | 0.51x |
| `l20` | `SOL` | 1/8/8 | 1 | 8.59s | **466** | 19.4% | 0.26x | 1 | 85.35s | **376** | 19.4% | 0.25x | 1 | 190.70s | **336** | 19.4% | 0.24x |
| `h20` | `SOL` | 1/8/8 | 1 | 2.24s | **1790** | 87.1% | 1.00x | 1 | 20.92s | **1528** | 87.2% | 1.00x | 1 | 46.06s | **1392** | 87.2% | 1.00x |
| `ppu_m530` | `SOL` | 1/64/64 | 1 | 3.54s | **1128** | 17.5% | 0.63x | 1 | 34.37s | **931** | 17.5% | 0.61x | 1 | 75.95s | **843** | 17.5% | 0.61x |
| `rtx_pro_5000` | `SOL` | 1/8/8 | 1 | 5.17s | **774** | 16.9% | 0.43x | 1 | 52.12s | **616** | 16.9% | 0.40x | 1 | 117.10s | **544** | 16.9% | 0.39x |
| `h100_sxm` | `SOL` | 1/8/8 | 1 | 1.81s | **2209** | 50.1% | 1.23x | 1 | 18.78s | **1704** | 50.2% | 1.12x | 1 | 42.72s | **1496** | 50.2% | 1.07x |
| `gb200` | `SOL` | 1/64/64 | 4 | 4.69s | **3409** | 4.5% | 1.91x | 1 | 11.20s | **2856** | 4.5% | 1.87x | 1 | 24.57s | **2605** | 4.5% | 1.87x |
| `h200_sxm` | `SOL` | 1/8/8 | 1 | 1.33s | **3004** | 50.5% | 1.68x | 1 | 13.65s | **2344** | 50.6% | 1.53x | 1 | 30.90s | **2072** | 50.6% | 1.49x |
| `b200_sxm` | `SOL` | 1/8/8 | 1 | 742ms | **5388** | 31.1% | 3.01x | 1 | 7.74s | **4132** | 31.1% | 2.70x | 1 | 17.65s | **3624** | 31.1% | 2.60x |
| `gb300` | `SOL` | 1/64/64 | 4 | 4.66s | **3431** | 3.1% | 1.92x | 1 | 11.14s | **2872** | 3.1% | 1.88x | 1 | 24.45s | **2618** | 3.1% | 1.88x |
| `h20_96gb` | `EMPIRICAL` | 1/8/8 | 1 | 3.57s | **1120** | 69.1% | 1.00x | 1 | 34.09s | **940** | 69.2% | 1.00x | 1 | 75.84s | **840** | 69.2% | 1.00x |
| `h20` | `EMPIRICAL` | 1/8/8 | 1 | 3.57s | **1120** | 69.1% | 1.00x | 1 | 34.09s | **940** | 69.2% | 1.00x | 1 | 75.84s | **840** | 69.2% | 1.00x |
| `gb300` | `EMPIRICAL` | 1/64/64 | 2 | 3.75s | **2135** | 2.3% | 1.91x | 1 | 18.28s | **1750** | 2.3% | 1.86x | 1 | 40.49s | **1581** | 2.3% | 1.88x |
| `gb200` | `EMPIRICAL` | 1/64/64 | 2 | 3.77s | **2124** | 3.4% | 1.90x | 1 | 18.36s | **1744** | 3.4% | 1.85x | 1 | 40.64s | **1575** | 3.4% | 1.88x |
| `h800_sxm` | `EMPIRICAL` | 1/8/8 | 1 | 3.35s | **1193** | 24.1% | 1.07x | 1 | 34.62s | **924** | 24.2% | 0.98x | 1 | 78.63s | **816** | 24.2% | 0.97x |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 1 | 1.31s | **3056** | 23.5% | 2.73x | 1 | 13.74s | **2328** | 23.8% | 2.48x | 1 | 31.41s | **2040** | 23.9% | 2.43x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/8/8 | 1 | 9.41s | **426** | 9.3% | 0.38x | 1 | 94.77s | **336** | 9.3% | 0.36x | 1 | 212.94s | **304** | 9.3% | 0.36x |
| `b300_sxm` | `EMPIRICAL` | 1/8/8 | 3 | 3.88s | **3089** | 18.1% | 2.76x | 1 | 13.66s | **2344** | 18.2% | 2.49x | 1 | 31.25s | **2048** | 18.2% | 2.44x |
| `h100_sxm` | `EMPIRICAL` | 1/8/8 | 1 | 3.17s | **1262** | 38.8% | 1.13x | 1 | 33.17s | **964** | 38.9% | 1.03x | 1 | 75.73s | **848** | 38.9% | 1.01x |
| `mi355x` | `EMPIRICAL` | 1/8/8 | 3 | 4.02s | **2986** | 16.1% | 2.67x | 1 | 14.02s | **2284** | 16.1% | 2.43x | 1 | 31.96s | **2000** | 16.1% | 2.38x |
| `mi308x` | `EMPIRICAL` | 1/8/8 | 1 | 2.71s | **1475** | 66.9% | 1.32x | 1 | 26.19s | **1220** | 66.9% | 1.30x | 1 | 58.31s | **1096** | 66.9% | 1.30x |
| `ascend_950pr` | `EMPIRICAL` | 1/4/4 | 1 | 6.40s | **625** | 36.0% | 0.56x | 1 | 67.31s | **472** | 39.5% | 0.50x | 1 | 154.27s | **416** | 39.5% | 0.50x |
| `h200_sxm` | `EMPIRICAL` | 1/8/8 | 1 | 2.30s | **1738** | 39.1% | 1.55x | 1 | 23.85s | **1340** | 39.2% | 1.43x | 1 | 54.25s | **1176** | 39.2% | 1.40x |
| `l20` | `EMPIRICAL` | 1/8/8 | 1 | 15.58s | **257** | 10.8% | 0.23x | 1 | 154.88s | **208** | 10.8% | 0.22x | 1 | 346.15s | **184** | 10.8% | 0.22x |
| `rtx4090` | `EMPIRICAL` | 1/8/8 | 1 | 13.41s | **298** | 9.0% | 0.27x | 1 | 133.20s | **240** | 9.0% | 0.26x | 1 | 297.60s | **216** | 9.0% | 0.26x |
| `ppu_m890l` | `EMPIRICAL` | 1/64/64 | 1 | 3.75s | **1066** | 16.2% | 0.95x | 1 | 37.74s | **848** | 16.2% | 0.90x | 1 | 84.73s | **755** | 16.2% | 0.90x |
| `ppu_m890p` | `EMPIRICAL` | 1/64/64 | 1 | 3.74s | **1070** | 15.2% | 0.96x | 1 | 37.62s | **850** | 15.2% | 0.90x | 1 | 84.50s | **757** | 15.2% | 0.90x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/8/8 | 1 | 13.41s | **298** | 9.0% | 0.27x | 1 | 133.20s | **240** | 9.0% | 0.26x | 1 | 297.60s | **216** | 9.0% | 0.26x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/8/8 | 1 | 8.15s | **490** | 5.4% | 0.44x | 1 | 81.66s | **392** | 5.4% | 0.42x | 1 | 183.00s | **352** | 5.4% | 0.42x |
| `rtx5090` | `EMPIRICAL` | 1/8/8 | 1 | 7.50s | **533** | 6.3% | 0.48x | 1 | 74.59s | **428** | 6.3% | 0.46x | 1 | 166.65s | **384** | 6.3% | 0.46x |
| `ppu_m530` | `EMPIRICAL` | 1/64/64 | 1 | 5.77s | **693** | 13.3% | 0.62x | 1 | 57.11s | **560** | 13.3% | 0.60x | 1 | 127.33s | **503** | 13.3% | 0.60x |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (prefill)

> **模型**:deepseek-ai/DeepSeek-V4  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`fp8` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TTFT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TTFT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TTFT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `mi308x` | `SOL` | 1 | 1704.7 ms | **2346** | 1 | 16109.2 ms | **1988** | 1 | 35481.0 ms | **1800** |
| `ascend_950pr` | `SOL` | 1 | 3622.7 ms | **1104** | 1 | 37780.6 ms | **848** | 1 | 86372.6 ms | **736** |
| `rtx4090` | `SOL` | 1 | 7366.8 ms | **543** | 1 | 73200.9 ms | **436** | 1 | 163556.1 ms | **392** |
| `ppu_m890l` | `SOL` | 1 | 2260.0 ms | **1770** | 1 | 22323.4 ms | **1434** | 1 | 49734.5 ms | **1287** |
| `b300_sxm` | `SOL` | 4 | 2930.7 ms | **5460** | 1 | 7679.2 ms | **4168** | 1 | 17520.6 ms | **3656** |
| `rtx4090_48gb` | `SOL` | 1 | 7366.8 ms | **543** | 1 | 73200.9 ms | **436** | 1 | 163556.1 ms | **392** |
| `h20_96gb` | `SOL` | 1 | 2235.4 ms | **1790** | 1 | 20919.4 ms | **1528** | 1 | 46056.4 ms | **1392** |
| `rtx_pro_6000` | `SOL` | 1 | 4453.5 ms | **898** | 1 | 44661.9 ms | **716** | 1 | 100155.6 ms | **640** |
| `ppu_m890p` | `SOL` | 2 | 4491.2 ms | **1781** | 1 | 22230.4 ms | **1440** | 1 | 49548.5 ms | **1292** |
| `mi355x` | `SOL` | 4 | 3098.2 ms | **5164** | 1 | 8014.0 ms | **3992** | 1 | 18190.3 ms | **3520** |
| `h800_sxm` | `SOL` | 1 | 1946.7 ms | **2055** | 1 | 19866.1 ms | **1612** | 1 | 44893.8 ms | **1424** |
| `rtx5090` | `SOL` | 1 | 4101.3 ms | **976** | 1 | 40825.8 ms | **784** | 1 | 91261.8 ms | **704** |
| `l20` | `SOL` | 1 | 8587.6 ms | **466** | 1 | 85345.4 ms | **376** | 1 | 190704.3 ms | **336** |
| `h20` | `SOL` | 1 | 2235.4 ms | **1790** | 1 | 20919.4 ms | **1528** | 1 | 46056.4 ms | **1392** |
| `ppu_m530` | `SOL` | 1 | 3544.7 ms | **1128** | 1 | 34368.8 ms | **931** | 1 | 75945.1 ms | **843** |
| `rtx_pro_5000` | `SOL` | 1 | 5172.7 ms | **774** | 1 | 52116.4 ms | **616** | 1 | 117103.5 ms | **544** |
| `h100_sxm` | `SOL` | 1 | 1810.7 ms | **2209** | 1 | 18778.3 ms | **1704** | 1 | 42718.2 ms | **1496** |
| `gb200` | `SOL` | 4 | 4693.2 ms | **3409** | 1 | 11204.1 ms | **2856** | 1 | 24570.5 ms | **2605** |
| `h200_sxm` | `SOL` | 1 | 1331.5 ms | **3004** | 1 | 13647.7 ms | **2344** | 1 | 30897.7 ms | **2072** |
| `b200_sxm` | `SOL` | 1 | 742.3 ms | **5388** | 1 | 7742.2 ms | **4132** | 1 | 17646.7 ms | **3624** |
| `gb300` | `SOL` | 4 | 4663.1 ms | **3431** | 1 | 11143.9 ms | **2872** | 1 | 24450.1 ms | **2618** |
| `h20_96gb` | `EMPIRICAL` | 1 | 3570.9 ms | **1120** | 1 | 34086.4 ms | **940** | 1 | 75840.6 ms | **840** |
| `h20` | `EMPIRICAL` | 1 | 3570.9 ms | **1120** | 1 | 34086.4 ms | **940** | 1 | 75840.6 ms | **840** |
| `gb300` | `EMPIRICAL` | 2 | 3747.2 ms | **2135** | 1 | 18281.2 ms | **1750** | 1 | 40493.5 ms | **1581** |
| `gb200` | `EMPIRICAL` | 2 | 3766.0 ms | **2124** | 1 | 18356.5 ms | **1744** | 1 | 40643.9 ms | **1575** |
| `h800_sxm` | `EMPIRICAL` | 1 | 3352.5 ms | **1193** | 1 | 34621.0 ms | **924** | 1 | 78626.5 ms | **816** |
| `b200_sxm` | `EMPIRICAL` | 1 | 1308.8 ms | **3056** | 1 | 13738.9 ms | **2328** | 1 | 31408.7 ms | **2040** |
| `rtx_pro_5000` | `EMPIRICAL` | 1 | 9406.1 ms | **426** | 1 | 94768.2 ms | **336** | 1 | 212937.9 ms | **304** |
| `b300_sxm` | `EMPIRICAL` | 3 | 3884.8 ms | **3089** | 1 | 13660.1 ms | **2344** | 1 | 31251.1 ms | **2048** |
| `h100_sxm` | `EMPIRICAL` | 1 | 3171.2 ms | **1262** | 1 | 33170.5 ms | **964** | 1 | 75725.7 ms | **848** |
| `mi355x` | `EMPIRICAL` | 3 | 4018.2 ms | **2986** | 1 | 14015.6 ms | **2284** | 1 | 31962.2 ms | **2000** |
| `mi308x` | `EMPIRICAL` | 1 | 2712.1 ms | **1475** | 1 | 26188.4 ms | **1220** | 1 | 58308.3 ms | **1096** |
| `ascend_950pr` | `EMPIRICAL` | 1 | 6397.9 ms | **625** | 1 | 67306.6 ms | **472** | 1 | 154270.5 ms | **416** |
| `h200_sxm` | `EMPIRICAL` | 1 | 2300.9 ms | **1738** | 1 | 23849.8 ms | **1340** | 1 | 54249.2 ms | **1176** |
| `l20` | `EMPIRICAL` | 1 | 15576.9 ms | **257** | 1 | 154882.5 ms | **208** | 1 | 346153.7 ms | **184** |
| `rtx4090` | `EMPIRICAL` | 1 | 13407.7 ms | **298** | 1 | 133204.7 ms | **240** | 1 | 297599.6 ms | **216** |
| `ppu_m890l` | `EMPIRICAL` | 1 | 3753.4 ms | **1066** | 1 | 37741.0 ms | **848** | 1 | 84732.2 ms | **755** |
| `ppu_m890p` | `EMPIRICAL` | 1 | 3738.9 ms | **1070** | 1 | 37624.7 ms | **850** | 1 | 84499.6 ms | **757** |
| `rtx4090_48gb` | `EMPIRICAL` | 1 | 13407.7 ms | **298** | 1 | 133204.7 ms | **240** | 1 | 297599.6 ms | **216** |
| `rtx_pro_6000` | `EMPIRICAL` | 1 | 8153.6 ms | **490** | 1 | 81655.3 ms | **392** | 1 | 183004.7 ms | **352** |
| `rtx5090` | `EMPIRICAL` | 1 | 7501.6 ms | **533** | 1 | 74586.6 ms | **428** | 1 | 166646.3 ms | **384** |
| `ppu_m530` | `EMPIRICAL` | 1 | 5772.6 ms | **693** | 1 | 57110.4 ms | **560** | 1 | 127325.4 ms | **503** |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `mi308x` | `SOL` | 83.3% | 23.5% | 0% | 83.3% | 18.6% | 0% | 83.3% | 18.3% | 0% |
| `ascend_950pr` | `SOL` | 44.5% | 94.6% | 0% | 48.7% | 62.6% | 0% | 48.8% | 59.7% | 0% |
| `rtx4090` | `SOL` | 16.3% | 95.0% | 0% | 16.3% | 86.9% | 0% | 16.3% | 86.3% | 0% |
| `ppu_m890l` | `SOL` | 21.3% | 80.5% | 0% | 21.3% | 79.9% | 0% | 21.3% | 79.8% | 0% |
| `b300_sxm` | `SOL` | 23.9% | 85.2% | 0% | 23.9% | 82.9% | 0% | 23.9% | 81.7% | 0% |
| `rtx4090_48gb` | `SOL` | 16.3% | 95.0% | 0% | 16.3% | 86.9% | 0% | 16.3% | 86.3% | 0% |
| `h20_96gb` | `SOL` | 87.1% | 19.5% | 0% | 87.2% | 14.7% | 0% | 87.2% | 14.4% | 0% |
| `rtx_pro_6000` | `SOL` | 10.1% | 97.4% | 0% | 10.1% | 92.1% | 0% | 10.1% | 91.7% | 0% |
| `ppu_m890p` | `SOL` | 20.0% | 81.5% | 0% | 20.0% | 81.2% | 0% | 20.0% | 81.1% | 0% |
| `mi355x` | `SOL` | 19.7% | 86.1% | 0% | 19.7% | 84.6% | 0% | 19.7% | 83.9% | 0% |
| `h800_sxm` | `SOL` | 31.5% | 88.2% | 0% | 31.5% | 74.1% | 0% | 31.5% | 73.0% | 0% |
| `rtx5090` | `SOL` | 11.8% | 94.8% | 0% | 11.8% | 90.1% | 0% | 11.8% | 89.8% | 0% |
| `l20` | `SOL` | 19.4% | 92.0% | 0% | 19.4% | 83.8% | 0% | 19.4% | 83.2% | 0% |
| `h20` | `SOL` | 87.1% | 19.5% | 0% | 87.2% | 14.7% | 0% | 87.2% | 14.4% | 0% |
| `ppu_m530` | `SOL` | 17.5% | 83.8% | 0% | 17.5% | 83.4% | 0% | 17.5% | 83.4% | 0% |
| `rtx_pro_5000` | `SOL` | 16.9% | 91.3% | 0% | 16.9% | 85.5% | 0% | 16.9% | 85.1% | 0% |
| `h100_sxm` | `SOL` | 50.1% | 81.2% | 0% | 50.2% | 58.7% | 0% | 50.2% | 57.1% | 0% |
| `gb200` | `SOL` | 4.5% | 96.3% | 0% | 4.5% | 96.2% | 0% | 4.5% | 96.2% | 0% |
| `h200_sxm` | `SOL` | 50.5% | 71.5% | 0% | 50.6% | 55.7% | 0% | 50.6% | 54.5% | 0% |
| `b200_sxm` | `SOL` | 31.1% | 89.8% | 0% | 31.1% | 75.0% | 0% | 31.1% | 73.9% | 0% |
| `gb300` | `SOL` | 3.1% | 97.7% | 0% | 3.1% | 97.6% | 0% | 3.1% | 97.6% | 0% |
| `h20_96gb` | `EMPIRICAL` | 69.1% | 15.5% | 0% | 69.2% | 11.7% | 0% | 69.2% | 11.4% | 0% |
| `h20` | `EMPIRICAL` | 69.1% | 15.5% | 0% | 69.2% | 11.7% | 0% | 69.2% | 11.4% | 0% |
| `gb300` | `EMPIRICAL` | 2.3% | 73.4% | 0% | 2.3% | 73.4% | 0% | 2.3% | 73.4% | 0% |
| `gb200` | `EMPIRICAL` | 3.4% | 72.4% | 0% | 3.4% | 72.4% | 0% | 3.4% | 72.4% | 0% |
| `h800_sxm` | `EMPIRICAL` | 24.1% | 67.4% | 0% | 24.2% | 56.7% | 0% | 24.2% | 55.9% | 0% |
| `b200_sxm` | `EMPIRICAL` | 23.5% | 67.9% | 0% | 23.8% | 57.4% | 0% | 23.9% | 56.6% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 9.3% | 50.2% | 0% | 9.3% | 47.0% | 0% | 9.3% | 46.8% | 0% |
| `b300_sxm` | `EMPIRICAL` | 18.1% | 66.0% | 0% | 18.2% | 63.2% | 0% | 18.2% | 62.3% | 0% |
| `h100_sxm` | `EMPIRICAL` | 38.8% | 62.8% | 0% | 38.9% | 45.5% | 0% | 38.9% | 44.3% | 0% |
| `mi355x` | `EMPIRICAL` | 16.1% | 71.2% | 0% | 16.1% | 69.2% | 0% | 16.1% | 68.6% | 0% |
| `mi308x` | `EMPIRICAL` | 66.9% | 18.9% | 0% | 66.9% | 15.0% | 0% | 66.9% | 14.7% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 36.0% | 76.6% | 0% | 39.5% | 50.8% | 0% | 39.5% | 48.4% | 0% |
| `h200_sxm` | `EMPIRICAL` | 39.1% | 55.3% | 0% | 39.2% | 43.2% | 0% | 39.2% | 42.3% | 0% |
| `l20` | `EMPIRICAL` | 10.8% | 51.0% | 0% | 10.8% | 46.5% | 0% | 10.8% | 46.1% | 0% |
| `rtx4090` | `EMPIRICAL` | 9.0% | 52.1% | 0% | 9.0% | 47.6% | 0% | 9.0% | 47.3% | 0% |
| `ppu_m890l` | `EMPIRICAL` | 16.2% | 61.2% | 0% | 16.2% | 60.7% | 0% | 16.2% | 60.7% | 0% |
| `ppu_m890p` | `EMPIRICAL` | 15.2% | 62.1% | 0% | 15.2% | 61.7% | 0% | 15.2% | 61.7% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 9.0% | 52.1% | 0% | 9.0% | 47.6% | 0% | 9.0% | 47.3% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 5.4% | 52.2% | 0% | 5.4% | 49.3% | 0% | 5.4% | 49.1% | 0% |
| `rtx5090` | `EMPIRICAL` | 6.3% | 51.0% | 0% | 6.3% | 48.5% | 0% | 6.3% | 48.4% | 0% |
| `ppu_m530` | `EMPIRICAL` | 13.3% | 63.6% | 0% | 13.3% | 63.3% | 0% | 13.3% | 63.2% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `mi308x` (SOL) BS | `mi308x` (SOL) TTFT ms | `mi308x` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TTFT ms | `ascend_950pr` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TTFT ms | `rtx4090` (SOL) tok/s/gpu | `ppu_m890l` (SOL) BS | `ppu_m890l` (SOL) TTFT ms | `ppu_m890l` (SOL) tok/s/gpu | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TTFT ms | `b300_sxm` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TTFT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TTFT ms | `h20_96gb` (SOL) tok/s/gpu | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TTFT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `ppu_m890p` (SOL) BS | `ppu_m890p` (SOL) TTFT ms | `ppu_m890p` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TTFT ms | `mi355x` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TTFT ms | `h800_sxm` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TTFT ms | `rtx5090` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TTFT ms | `l20` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TTFT ms | `h20` (SOL) tok/s/gpu | `ppu_m530` (SOL) BS | `ppu_m530` (SOL) TTFT ms | `ppu_m530` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TTFT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TTFT ms | `h100_sxm` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TTFT ms | `gb200` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TTFT ms | `h200_sxm` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TTFT ms | `b200_sxm` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TTFT ms | `gb300` (SOL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TTFT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TTFT ms | `h20` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TTFT ms | `gb300` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TTFT ms | `gb200` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TTFT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TTFT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TTFT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TTFT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TTFT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TTFT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TTFT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TTFT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TTFT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TTFT ms | `l20` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TTFT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `ppu_m890l` (EMPIRICAL) BS | `ppu_m890l` (EMPIRICAL) TTFT ms | `ppu_m890l` (EMPIRICAL) tok/s/gpu | `ppu_m890p` (EMPIRICAL) BS | `ppu_m890p` (EMPIRICAL) TTFT ms | `ppu_m890p` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TTFT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TTFT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TTFT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `ppu_m530` (EMPIRICAL) BS | `ppu_m530` (EMPIRICAL) TTFT ms | `ppu_m530` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 1 | 1704.7 | **2346** | 1 | 3622.7 | **1104** | 1 | 7366.8 | **543** | 1 | 2260.0 | **1770** | 4 | 2930.7 | **5460** | 1 | 7366.8 | **543** | 1 | 2235.4 | **1790** | 1 | 4453.5 | **898** | 2 | 4491.2 | **1781** | 4 | 3098.2 | **5164** | 1 | 1946.7 | **2055** | 1 | 4101.3 | **976** | 1 | 8587.6 | **466** | 1 | 2235.4 | **1790** | 1 | 3544.7 | **1128** | 1 | 5172.7 | **774** | 1 | 1810.7 | **2209** | 4 | 4693.2 | **3409** | 1 | 1331.5 | **3004** | 1 | 742.3 | **5388** | 4 | 4663.1 | **3431** | 1 | 3570.9 | **1120** | 1 | 3570.9 | **1120** | 2 | 3747.2 | **2135** | 2 | 3766.0 | **2124** | 1 | 3352.5 | **1193** | 1 | 1308.8 | **3056** | 1 | 9406.1 | **426** | 3 | 3884.8 | **3089** | 1 | 3171.2 | **1262** | 3 | 4018.2 | **2986** | 1 | 2712.1 | **1475** | 1 | 6397.9 | **625** | 1 | 2300.9 | **1738** | 1 | 15576.9 | **257** | 1 | 13407.7 | **298** | 1 | 3753.4 | **1066** | 1 | 3738.9 | **1070** | 1 | 13407.7 | **298** | 1 | 8153.6 | **490** | 1 | 7501.6 | **533** | 1 | 5772.6 | **693** |
| 32000 | 1 | 16109.2 | **1988** | 1 | 37780.6 | **848** | 1 | 73200.9 | **436** | 1 | 22323.4 | **1434** | 1 | 7679.2 | **4168** | 1 | 73200.9 | **436** | 1 | 20919.4 | **1528** | 1 | 44661.9 | **716** | 1 | 22230.4 | **1440** | 1 | 8014.0 | **3992** | 1 | 19866.1 | **1612** | 1 | 40825.8 | **784** | 1 | 85345.4 | **376** | 1 | 20919.4 | **1528** | 1 | 34368.8 | **931** | 1 | 52116.4 | **616** | 1 | 18778.3 | **1704** | 1 | 11204.1 | **2856** | 1 | 13647.7 | **2344** | 1 | 7742.2 | **4132** | 1 | 11143.9 | **2872** | 1 | 34086.4 | **940** | 1 | 34086.4 | **940** | 1 | 18281.2 | **1750** | 1 | 18356.5 | **1744** | 1 | 34621.0 | **924** | 1 | 13738.9 | **2328** | 1 | 94768.2 | **336** | 1 | 13660.1 | **2344** | 1 | 33170.5 | **964** | 1 | 14015.6 | **2284** | 1 | 26188.4 | **1220** | 1 | 67306.6 | **472** | 1 | 23849.8 | **1340** | 1 | 154882.5 | **208** | 1 | 133204.7 | **240** | 1 | 37741.0 | **848** | 1 | 37624.7 | **850** | 1 | 133204.7 | **240** | 1 | 81655.3 | **392** | 1 | 74586.6 | **428** | 1 | 57110.4 | **560** |
| 64000 | 1 | 35481.0 | **1800** | 1 | 86372.6 | **736** | 1 | 163556.1 | **392** | 1 | 49734.5 | **1287** | 1 | 17520.6 | **3656** | 1 | 163556.1 | **392** | 1 | 46056.4 | **1392** | 1 | 100155.6 | **640** | 1 | 49548.5 | **1292** | 1 | 18190.3 | **3520** | 1 | 44893.8 | **1424** | 1 | 91261.8 | **704** | 1 | 190704.3 | **336** | 1 | 46056.4 | **1392** | 1 | 75945.1 | **843** | 1 | 117103.5 | **544** | 1 | 42718.2 | **1496** | 1 | 24570.5 | **2605** | 1 | 30897.7 | **2072** | 1 | 17646.7 | **3624** | 1 | 24450.1 | **2618** | 1 | 75840.6 | **840** | 1 | 75840.6 | **840** | 1 | 40493.5 | **1581** | 1 | 40643.9 | **1575** | 1 | 78626.5 | **816** | 1 | 31408.7 | **2040** | 1 | 212937.9 | **304** | 1 | 31251.1 | **2048** | 1 | 75725.7 | **848** | 1 | 31962.2 | **2000** | 1 | 58308.3 | **1096** | 1 | 154270.5 | **416** | 1 | 54249.2 | **1176** | 1 | 346153.7 | **184** | 1 | 297599.6 | **216** | 1 | 84732.2 | **755** | 1 | 84499.6 | **757** | 1 | 297599.6 | **216** | 1 | 183004.7 | **352** | 1 | 166646.3 | **384** | 1 | 127325.4 | **503** |
# 各 ISL 详细拆解

## ISL=4000, `mi308x` (SOL), BS=1, TTFT=1704.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1.320 | 0.2% | `context_attn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0216 ms** × 61 层 = **1.320 ms** |
| Logits + Other | 0.361 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.3497 ms** × 1 层 = **0.350 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0108 ms** × 1 层 = **0.011 ms** |
| * Elementwise / Norm | 2.169 | 0.3% | `context_ffn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0216 ms** × 61 层 = **1.320 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 73,728,000B  → 单次 **0.0139 ms** × 61 层 = **0.849 ms** |
| * GEMM | 86.019 | 12.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×6144×7168 (fp8)  → 单次 **0.8678 ms** × 61 层 = **52.935 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×3072 (fp8)  → 单次 **0.4339 ms** × 61 层 = **26.468 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.1085 ms** × 61 层 = **6.617 ms** |
| * MoE Communication | 109.312 | 16.2% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=4.480e+11B/s  → 单次 **0.8960 ms** × 61 层 = **54.656 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=4.480e+11B/s  → 单次 **0.8960 ms** × 61 层 = **54.656 ms** |
| * MoE Compute | 476.415 | 70.5% | `context_moe` (query_moe, compute): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **7.8101 ms** × 61 层 = **476.415 ms** |
| **总计** | **675.596** | **100%** | |

> 通信合计:109.31 ms(16.2%)  — 计算合计:566.28 ms(83.8%)  — 通信/计算 = 0.19×

## ISL=4000, `ascend_950pr` (SOL), BS=1, TTFT=3622.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.372 | 1.3% | `context_attn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0717 ms** × 61 层 = **4.372 ms** |
| Logits + Other | 1.194 | 0.4% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.1585 ms** × 1 层 = **1.159 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0358 ms** × 1 层 = **0.036 ms** |
| * Elementwise / Norm | 7.183 | 2.2% | `context_ffn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0717 ms** × 61 层 = **4.372 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 73,728,000B  → 单次 **0.0461 ms** × 61 层 = **2.811 ms** |
| * GEMM | 23.309 | 7.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×6144×7168 (nvfp4)  → 单次 **0.2202 ms** × 61 层 = **13.432 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×3072 (nvfp4)  → 单次 **0.1101 ms** × 61 层 = **6.716 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0518 ms** × 61 层 = **3.161 ms** |
| * MoE Communication | 139.919 | 43.2% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 4-way, 229,376,000B on bw=1.500e+11B/s  → 单次 **1.1469 ms** × 61 层 = **69.960 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 4-way, 229,376,000B on bw=1.500e+11B/s  → 单次 **1.1469 ms** × 61 层 = **69.960 ms** |
| * MoE Compute | 148.124 | 45.7% | `context_moe` (query_moe, memory): MoE tok=16000·topk=6, H=7168, I=3072, E=384/EP=4  → 单次 **2.4283 ms** × 61 层 = **148.124 ms** |
| **总计** | **324.102** | **100%** | |

> 通信合计:139.92 ms(43.2%)  — 计算合计:184.18 ms(56.8%)  — 通信/计算 = 0.76×

## ISL=4000, `rtx4090` (SOL), BS=1, TTFT=7366.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.940 | 0.3% | `context_attn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.1138 ms** × 61 层 = **6.940 ms** |
| Logits + Other | 1.896 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.8389 ms** × 1 层 = **1.839 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0569 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 11.402 | 0.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.1138 ms** × 61 层 = **6.940 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 73,728,000B  → 单次 **0.0731 ms** × 61 层 = **4.462 ms** |
| * GEMM | 52.841 | 2.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×6144×7168 (fp8)  → 单次 **0.5330 ms** × 61 层 = **32.514 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×3072 (fp8)  → 单次 **0.2665 ms** × 61 层 = **16.257 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0667 ms** × 61 层 = **4.070 ms** |
| * MoE Communication | 1748.992 | 82.7% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=28,000,000,000B/s  → 单次 **14.3360 ms** × 61 层 = **874.496 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=28,000,000,000B/s  → 单次 **14.3360 ms** × 61 层 = **874.496 ms** |
| * MoE Compute | 292.624 | 13.8% | `context_moe` (query_moe, compute): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **4.7971 ms** × 61 层 = **292.624 ms** |
| **总计** | **2114.696** | **100%** | |

> 通信合计:1748.99 ms(82.7%)  — 计算合计:365.70 ms(17.3%)  — 通信/计算 = 4.78×

## ISL=4000, `ppu_m890l` (SOL), BS=1, TTFT=2260.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.058 | 0.3% | `context_attn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0337 ms** × 61 层 = **2.058 ms** |
| Logits + Other | 0.562 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.5452 ms** × 1 层 = **0.545 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0169 ms** × 1 层 = **0.017 ms** |
| * Elementwise / Norm | 3.380 | 0.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0337 ms** × 61 层 = **2.058 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 73,728,000B  → 单次 **0.0217 ms** × 61 层 = **1.323 ms** |
| * GEMM | 24.550 | 3.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×6144×7168 (nvfp4)  → 单次 **0.2300 ms** × 61 层 = **14.028 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×3072 (nvfp4)  → 单次 **0.1150 ms** × 61 层 = **7.014 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0575 ms** × 61 层 = **3.507 ms** |
| * MoE Communication | 550.932 | 77.8% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 3,670,016,000B on bw=800,000,000,000B/s  → 单次 **4.5158 ms** × 61 层 = **275.466 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 3,670,016,000B on bw=800,000,000,000B/s  → 单次 **4.5158 ms** × 61 层 = **275.466 ms** |
| * MoE Compute | 126.256 | 17.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **2.0698 ms** × 61 层 = **126.256 ms** |
| **总计** | **707.739** | **100%** | |

> 通信合计:550.93 ms(77.8%)  — 计算合计:156.81 ms(22.2%)  — 通信/计算 = 3.51×

## ISL=4000, `b300_sxm` (SOL), BS=4, TTFT=2930.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.498 | 1.2% | `context_attn_norm` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 61 层 = **3.498 ms** |
| Logits + Other | 0.260 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 4×129280×7168 (float16)  → 单次 **0.2318 ms** × 1 层 = **0.232 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0287 ms** × 1 层 = **0.029 ms** |
| * Elementwise / Norm | 5.747 | 1.9% | `context_ffn_norm` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 61 层 = **3.498 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 294,912,000B  → 单次 **0.0369 ms** × 61 层 = **2.249 ms** |
| * GEMM | 12.213 | 4.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×6144×7168 (nvfp4)  → 单次 **0.1074 ms** × 61 层 = **6.550 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×7168×3072 (nvfp4)  → 单次 **0.0537 ms** × 61 层 = **3.275 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 16000×384×7168 (float16)  → 单次 **0.0391 ms** × 61 层 = **2.388 ms** |
| * MoE Communication | 217.652 | 73.0% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 1,835,008,000B on bw=900,000,000,000B/s  → 单次 **1.7840 ms** × 61 层 = **108.826 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 1,835,008,000B on bw=900,000,000,000B/s  → 单次 **1.7840 ms** × 61 层 = **108.826 ms** |
| * MoE Compute | 58.948 | 19.8% | `context_moe` (query_moe, compute): MoE tok=128000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.9664 ms** × 61 层 = **58.948 ms** |
| **总计** | **298.319** | **100%** | |

> 通信合计:217.65 ms(73.0%)  — 计算合计:80.67 ms(27.0%)  — 通信/计算 = 2.70×

## ISL=4000, `rtx4090_48gb` (SOL), BS=1, TTFT=7366.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.940 | 0.3% | `context_attn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.1138 ms** × 61 层 = **6.940 ms** |
| Logits + Other | 1.896 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.8389 ms** × 1 层 = **1.839 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0569 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 11.402 | 0.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.1138 ms** × 61 层 = **6.940 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 73,728,000B  → 单次 **0.0731 ms** × 61 层 = **4.462 ms** |
| * GEMM | 52.841 | 2.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×6144×7168 (fp8)  → 单次 **0.5330 ms** × 61 层 = **32.514 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×3072 (fp8)  → 单次 **0.2665 ms** × 61 层 = **16.257 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0667 ms** × 61 层 = **4.070 ms** |
| * MoE Communication | 1748.992 | 82.7% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=28,000,000,000B/s  → 单次 **14.3360 ms** × 61 层 = **874.496 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=28,000,000,000B/s  → 单次 **14.3360 ms** × 61 层 = **874.496 ms** |
| * MoE Compute | 292.624 | 13.8% | `context_moe` (query_moe, compute): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **4.7971 ms** × 61 层 = **292.624 ms** |
| **总计** | **2114.696** | **100%** | |

> 通信合计:1748.99 ms(82.7%)  — 计算合计:365.70 ms(17.3%)  — 通信/计算 = 4.78×

## ISL=4000, `h20_96gb` (SOL), BS=1, TTFT=2235.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1.706 | 0.2% | `context_attn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0280 ms** × 61 层 = **1.706 ms** |
| Logits + Other | 0.466 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.4521 ms** × 1 层 = **0.452 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0140 ms** × 1 层 = **0.014 ms** |
| * Elementwise / Norm | 2.803 | 0.3% | `context_ffn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0280 ms** × 61 层 = **1.706 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 73,728,000B  → 单次 **0.0180 ms** × 61 层 = **1.097 ms** |
| * GEMM | 117.986 | 13.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×6144×7168 (fp8)  → 单次 **1.1903 ms** × 61 层 = **72.607 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×3072 (fp8)  → 单次 **0.5951 ms** × 61 层 = **36.303 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.1488 ms** × 61 层 = **9.076 ms** |
| * MoE Communication | 108.826 | 12.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **0.8920 ms** × 61 层 = **54.413 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **0.8920 ms** × 61 层 = **54.413 ms** |
| * MoE Compute | 653.461 | 73.8% | `context_moe` (query_moe, compute): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **10.7125 ms** × 61 层 = **653.461 ms** |
| **总计** | **885.249** | **100%** | |

> 通信合计:108.83 ms(12.3%)  — 计算合计:776.42 ms(87.7%)  — 通信/计算 = 0.14×

## ISL=4000, `rtx_pro_6000` (SOL), BS=1, TTFT=4453.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.381 | 0.4% | `context_attn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0718 ms** × 61 层 = **4.381 ms** |
| Logits + Other | 1.197 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.1607 ms** × 1 层 = **1.161 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0359 ms** × 1 层 = **0.036 ms** |
| * Elementwise / Norm | 7.197 | 0.6% | `context_ffn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0718 ms** × 61 层 = **4.381 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 73,728,000B  → 单次 **0.0462 ms** × 61 层 = **2.816 ms** |
| * GEMM | 18.989 | 1.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×6144×7168 (nvfp4)  → 单次 **0.1762 ms** × 61 层 = **10.746 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×3072 (nvfp4)  → 单次 **0.0881 ms** × 61 层 = **5.373 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0471 ms** × 61 层 = **2.870 ms** |
| * MoE Communication | 1020.245 | 88.8% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **8.3627 ms** × 61 层 = **510.123 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **8.3627 ms** × 61 层 = **510.123 ms** |
| * MoE Compute | 96.712 | 8.4% | `context_moe` (query_moe, compute): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **1.5854 ms** × 61 层 = **96.712 ms** |
| **总计** | **1148.721** | **100%** | |

> 通信合计:1020.25 ms(88.8%)  — 计算合计:128.48 ms(11.2%)  — 通信/计算 = 7.94×

## ISL=4000, `ppu_m890p` (SOL), BS=2, TTFT=4491.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.115 | 0.3% | `context_attn_norm` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0675 ms** × 61 层 = **4.115 ms** |
| Logits + Other | 0.579 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 2×129280×7168 (float16)  → 单次 **0.5453 ms** × 1 层 = **0.545 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0337 ms** × 1 层 = **0.034 ms** |
| * Elementwise / Norm | 6.761 | 0.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0675 ms** × 61 层 = **4.115 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 147,456,000B  → 单次 **0.0434 ms** × 61 层 = **2.646 ms** |
| * GEMM | 45.314 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 8000×6144×7168 (nvfp4)  → 单次 **0.4245 ms** × 61 层 = **25.894 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 8000×7168×3072 (nvfp4)  → 单次 **0.2122 ms** × 61 层 = **12.947 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 8000×384×7168 (float16)  → 单次 **0.1061 ms** × 61 层 = **6.473 ms** |
| * MoE Communication | 1101.865 | 79.2% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 7,340,032,000B on bw=800,000,000,000B/s  → 单次 **9.0317 ms** × 61 层 = **550.932 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 7,340,032,000B on bw=800,000,000,000B/s  → 单次 **9.0317 ms** × 61 层 = **550.932 ms** |
| * MoE Compute | 233.042 | 16.7% | `context_moe` (query_moe, compute): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **3.8204 ms** × 61 层 = **233.042 ms** |
| **总计** | **1391.675** | **100%** | |

> 通信合计:1101.86 ms(79.2%)  — 计算合计:289.81 ms(20.8%)  — 通信/计算 = 3.80×

## ISL=4000, `mi355x` (SOL), BS=4, TTFT=3098.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.498 | 0.8% | `context_attn_norm` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 61 层 = **3.498 ms** |
| Logits + Other | 0.260 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 4×129280×7168 (float16)  → 单次 **0.2318 ms** × 1 层 = **0.232 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0287 ms** × 1 层 = **0.029 ms** |
| * Elementwise / Norm | 5.747 | 1.2% | `context_ffn_norm` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 61 层 = **3.498 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 294,912,000B  → 单次 **0.0369 ms** × 61 层 = **2.249 ms** |
| * GEMM | 14.945 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×6144×7168 (nvfp4)  → 单次 **0.1400 ms** × 61 层 = **8.540 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×7168×3072 (nvfp4)  → 单次 **0.0700 ms** × 61 层 = **4.270 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 16000×384×7168 (float16)  → 单次 **0.0350 ms** × 61 层 = **2.135 ms** |
| * MoE Communication | 364.441 | 78.2% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 1,835,008,000B on bw=5.375e+11B/s  → 单次 **2.9872 ms** × 61 层 = **182.221 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 1,835,008,000B on bw=5.375e+11B/s  → 单次 **2.9872 ms** × 61 层 = **182.221 ms** |
| * MoE Compute | 76.863 | 16.5% | `context_moe` (query_moe, compute): MoE tok=128000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **1.2600 ms** × 61 层 = **76.863 ms** |
| **总计** | **465.754** | **100%** | |

> 通信合计:364.44 ms(78.2%)  — 计算合计:101.31 ms(21.8%)  — 通信/计算 = 3.60×

## ISL=4000, `h800_sxm` (SOL), BS=1, TTFT=1946.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.088 | 0.6% | `context_attn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0342 ms** × 61 层 = **2.088 ms** |
| Logits + Other | 0.570 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.5533 ms** × 1 层 = **0.553 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0171 ms** × 1 层 = **0.017 ms** |
| * Elementwise / Norm | 3.431 | 0.9% | `context_ffn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0342 ms** × 61 层 = **2.088 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 73,728,000B  → 单次 **0.0220 ms** × 61 层 = **1.343 ms** |
| * GEMM | 17.648 | 4.8% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×6144×7168 (fp8)  → 单次 **0.1780 ms** × 61 层 = **10.860 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×3072 (fp8)  → 单次 **0.0890 ms** × 61 层 = **5.430 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0223 ms** × 61 层 = **1.358 ms** |
| * MoE Communication | 244.859 | 66.8% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=200,000,000,000B/s  → 单次 **2.0070 ms** × 61 层 = **122.429 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=200,000,000,000B/s  → 单次 **2.0070 ms** × 61 层 = **122.429 ms** |
| * MoE Compute | 97.739 | 26.7% | `context_moe` (query_moe, compute): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **1.6023 ms** × 61 层 = **97.739 ms** |
| **总计** | **366.335** | **100%** | |

> 通信合计:244.86 ms(66.8%)  — 计算合计:121.48 ms(33.2%)  — 通信/计算 = 2.02×

## ISL=4000, `rtx5090` (SOL), BS=1, TTFT=4101.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.887 | 0.3% | `context_attn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0637 ms** × 61 层 = **3.887 ms** |
| Logits + Other | 1.062 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.0298 ms** × 1 层 = **1.030 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0319 ms** × 1 层 = **0.032 ms** |
| * Elementwise / Norm | 6.385 | 0.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0637 ms** × 61 层 = **3.887 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 73,728,000B  → 单次 **0.0410 ms** × 61 层 = **2.499 ms** |
| * GEMM | 22.418 | 1.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×6144×7168 (nvfp4)  → 单次 **0.2100 ms** × 61 层 = **12.808 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×3072 (nvfp4)  → 单次 **0.1050 ms** × 61 层 = **6.404 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0526 ms** × 61 层 = **3.206 ms** |
| * MoE Communication | 1020.245 | 87.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **8.3627 ms** × 61 层 = **510.123 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **8.3627 ms** × 61 层 = **510.123 ms** |
| * MoE Compute | 115.271 | 9.9% | `context_moe` (query_moe, compute): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **1.8897 ms** × 61 层 = **115.271 ms** |
| **总计** | **1169.267** | **100%** | |

> 通信合计:1020.25 ms(87.3%)  — 计算合计:149.02 ms(12.7%)  — 通信/计算 = 6.85×

## ISL=4000, `l20` (SOL), BS=1, TTFT=8587.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.097 | 0.3% | `context_attn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.1327 ms** × 61 层 = **8.097 ms** |
| Logits + Other | 2.212 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **2.1454 ms** × 1 层 = **2.145 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0664 ms** × 1 层 = **0.066 ms** |
| * Elementwise / Norm | 13.303 | 0.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.1327 ms** × 61 层 = **8.097 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 73,728,000B  → 单次 **0.0853 ms** × 61 层 = **5.205 ms** |
| * GEMM | 73.062 | 3.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×6144×7168 (fp8)  → 单次 **0.7371 ms** × 61 层 = **44.962 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×3072 (fp8)  → 单次 **0.3685 ms** × 61 层 = **22.481 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0921 ms** × 61 层 = **5.620 ms** |
| * MoE Communication | 1958.871 | 79.6% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=25,000,000,000B/s  → 单次 **16.0563 ms** × 61 层 = **979.436 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=25,000,000,000B/s  → 单次 **16.0563 ms** × 61 层 = **979.436 ms** |
| * MoE Compute | 404.654 | 16.4% | `context_moe` (query_moe, compute): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **6.6337 ms** × 61 层 = **404.654 ms** |
| **总计** | **2460.199** | **100%** | |

> 通信合计:1958.87 ms(79.6%)  — 计算合计:501.33 ms(20.4%)  — 通信/计算 = 3.91×

## ISL=4000, `h20` (SOL), BS=1, TTFT=2235.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1.706 | 0.2% | `context_attn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0280 ms** × 61 层 = **1.706 ms** |
| Logits + Other | 0.466 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.4521 ms** × 1 层 = **0.452 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0140 ms** × 1 层 = **0.014 ms** |
| * Elementwise / Norm | 2.803 | 0.3% | `context_ffn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0280 ms** × 61 层 = **1.706 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 73,728,000B  → 单次 **0.0180 ms** × 61 层 = **1.097 ms** |
| * GEMM | 117.986 | 13.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×6144×7168 (fp8)  → 单次 **1.1903 ms** × 61 层 = **72.607 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×3072 (fp8)  → 单次 **0.5951 ms** × 61 层 = **36.303 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.1488 ms** × 61 层 = **9.076 ms** |
| * MoE Communication | 108.826 | 12.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **0.8920 ms** × 61 层 = **54.413 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **0.8920 ms** × 61 层 = **54.413 ms** |
| * MoE Compute | 653.461 | 73.8% | `context_moe` (query_moe, compute): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **10.7125 ms** × 61 层 = **653.461 ms** |
| **总计** | **885.249** | **100%** | |

> 通信合计:108.83 ms(12.3%)  — 计算合计:776.42 ms(87.7%)  — 通信/计算 = 0.14×

## ISL=4000, `ppu_m530` (SOL), BS=1, TTFT=3544.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.915 | 0.2% | `context_attn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0478 ms** × 61 层 = **2.915 ms** |
| Logits + Other | 0.796 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.7723 ms** × 1 层 = **0.772 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0239 ms** × 1 层 = **0.024 ms** |
| * Elementwise / Norm | 4.789 | 0.4% | `context_ffn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0478 ms** × 61 层 = **2.915 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 73,728,000B  → 单次 **0.0307 ms** × 61 层 = **1.874 ms** |
| * GEMM | 38.289 | 2.8% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×6144×7168 (nvfp4)  → 单次 **0.3588 ms** × 61 层 = **21.886 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×3072 (nvfp4)  → 单次 **0.1794 ms** × 61 层 = **10.943 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0895 ms** × 61 层 = **5.460 ms** |
| * MoE Communication | 1101.865 | 81.9% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 3,670,016,000B on bw=400,000,000,000B/s  → 单次 **9.0317 ms** × 61 层 = **550.932 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 3,670,016,000B on bw=400,000,000,000B/s  → 单次 **9.0317 ms** × 61 层 = **550.932 ms** |
| * MoE Compute | 196.970 | 14.6% | `context_moe` (query_moe, compute): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **3.2290 ms** × 61 层 = **196.970 ms** |
| **总计** | **1345.624** | **100%** | |

> 通信合计:1101.86 ms(81.9%)  — 计算合计:243.76 ms(18.1%)  — 通信/计算 = 4.52×

## ISL=4000, `rtx_pro_5000` (SOL), BS=1, TTFT=5172.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.205 | 0.4% | `context_attn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0853 ms** × 61 层 = **5.205 ms** |
| Logits + Other | 1.422 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.3792 ms** × 1 层 = **1.379 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0427 ms** × 1 层 = **0.043 ms** |
| * Elementwise / Norm | 8.552 | 0.7% | `context_ffn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0853 ms** × 61 层 = **5.205 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 73,728,000B  → 单次 **0.0549 ms** × 61 层 = **3.346 ms** |
| * GEMM | 34.262 | 2.8% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×6144×7168 (nvfp4)  → 单次 **0.3209 ms** × 61 层 = **19.573 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×3072 (nvfp4)  → 单次 **0.1604 ms** × 61 层 = **9.787 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0804 ms** × 61 层 = **4.902 ms** |
| * MoE Communication | 1020.245 | 81.9% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **8.3627 ms** × 61 层 = **510.123 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **8.3627 ms** × 61 层 = **510.123 ms** |
| * MoE Compute | 176.161 | 14.1% | `context_moe` (query_moe, compute): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **2.8879 ms** × 61 层 = **176.161 ms** |
| **总计** | **1245.847** | **100%** | |

> 通信合计:1020.25 ms(81.9%)  — 计算合计:225.60 ms(18.1%)  — 通信/计算 = 4.52×

## ISL=4000, `h100_sxm` (SOL), BS=1, TTFT=1810.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.088 | 0.9% | `context_attn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0342 ms** × 61 层 = **2.088 ms** |
| Logits + Other | 0.570 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.5533 ms** × 1 层 = **0.553 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0171 ms** × 1 层 = **0.017 ms** |
| * Elementwise / Norm | 3.431 | 1.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0342 ms** × 61 层 = **2.088 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 73,728,000B  → 单次 **0.0220 ms** × 61 层 = **1.343 ms** |
| * GEMM | 17.656 | 7.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×6144×7168 (fp8)  → 单次 **0.1781 ms** × 61 层 = **10.865 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×3072 (fp8)  → 单次 **0.0891 ms** × 61 层 = **5.433 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0223 ms** × 61 层 = **1.358 ms** |
| * MoE Communication | 108.826 | 47.2% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **0.8920 ms** × 61 层 = **54.413 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **0.8920 ms** × 61 层 = **54.413 ms** |
| * MoE Compute | 97.788 | 42.5% | `context_moe` (query_moe, compute): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **1.6031 ms** × 61 层 = **97.788 ms** |
| **总计** | **230.360** | **100%** | |

> 通信合计:108.83 ms(47.2%)  — 计算合计:121.53 ms(52.8%)  — 通信/计算 = 0.90×

## ISL=4000, `gb200` (SOL), BS=4, TTFT=4693.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.498 | 0.2% | `context_attn_norm` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 61 层 = **3.498 ms** |
| Logits + Other | 0.260 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 4×129280×7168 (float16)  → 单次 **0.2318 ms** × 1 层 = **0.232 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0287 ms** × 1 层 = **0.029 ms** |
| * Elementwise / Norm | 5.747 | 0.3% | `context_ffn_norm` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 61 层 = **3.498 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 294,912,000B  → 单次 **0.0369 ms** × 61 层 = **2.249 ms** |
| * GEMM | 15.044 | 0.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×6144×7168 (nvfp4)  → 单次 **0.1409 ms** × 61 层 = **8.597 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×7168×3072 (nvfp4)  → 单次 **0.0705 ms** × 61 层 = **4.298 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 16000×384×7168 (float16)  → 单次 **0.0352 ms** × 61 层 = **2.149 ms** |
| * MoE Communication | 1958.871 | 95.1% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 14,680,064,000B on bw=900,000,000,000B/s  → 单次 **16.0563 ms** × 61 层 = **979.436 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 14,680,064,000B on bw=900,000,000,000B/s  → 单次 **16.0563 ms** × 61 层 = **979.436 ms** |
| * MoE Compute | 77.370 | 3.8% | `context_moe` (query_moe, compute): MoE tok=1024000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **1.2684 ms** × 61 层 = **77.370 ms** |
| **总计** | **2060.790** | **100%** | |

> 通信合计:1958.87 ms(95.1%)  — 计算合计:101.92 ms(4.9%)  — 通信/计算 = 19.22×

## ISL=4000, `h200_sxm` (SOL), BS=1, TTFT=1331.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1.457 | 0.6% | `context_attn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0239 ms** × 61 层 = **1.457 ms** |
| Logits + Other | 0.398 | 0.2% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.3862 ms** × 1 层 = **0.386 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0119 ms** × 1 层 = **0.012 ms** |
| * Elementwise / Norm | 2.394 | 1.0% | `context_ffn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0239 ms** × 61 层 = **1.457 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 73,728,000B  → 单次 **0.0154 ms** × 61 层 = **0.937 ms** |
| * GEMM | 17.656 | 7.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×6144×7168 (fp8)  → 单次 **0.1781 ms** × 61 层 = **10.865 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×3072 (fp8)  → 单次 **0.0891 ms** × 61 层 = **5.433 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0223 ms** × 61 层 = **1.358 ms** |
| * MoE Communication | 108.826 | 47.6% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **0.8920 ms** × 61 层 = **54.413 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **0.8920 ms** × 61 层 = **54.413 ms** |
| * MoE Compute | 97.788 | 42.8% | `context_moe` (query_moe, compute): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **1.6031 ms** × 61 层 = **97.788 ms** |
| **总计** | **228.520** | **100%** | |

> 通信合计:108.83 ms(47.6%)  — 计算合计:119.69 ms(52.4%)  — 通信/计算 = 0.91×

## ISL=4000, `b200_sxm` (SOL), BS=1, TTFT=742.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.874 | 1.1% | `context_attn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0143 ms** × 61 层 = **0.874 ms** |
| Logits + Other | 0.239 | 0.3% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.2317 ms** × 1 层 = **0.232 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0072 ms** × 1 层 = **0.007 ms** |
| * Elementwise / Norm | 1.437 | 1.7% | `context_ffn_norm` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0143 ms** × 61 层 = **0.874 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 73,728,000B  → 单次 **0.0092 ms** × 61 层 = **0.562 ms** |
| * GEMM | 4.179 | 5.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×6144×7168 (nvfp4)  → 单次 **0.0391 ms** × 61 层 = **2.388 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×3072 (nvfp4)  → 单次 **0.0196 ms** × 61 层 = **1.194 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.0098 ms** × 61 层 = **0.597 ms** |
| * MoE Communication | 54.413 | 65.8% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=900,000,000,000B/s  → 单次 **0.4460 ms** × 61 层 = **27.207 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=900,000,000,000B/s  → 单次 **0.4460 ms** × 61 层 = **27.207 ms** |
| * MoE Compute | 21.492 | 26.0% | `context_moe` (query_moe, compute): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.3523 ms** × 61 层 = **21.492 ms** |
| **总计** | **82.634** | **100%** | |

> 通信合计:54.41 ms(65.8%)  — 计算合计:28.22 ms(34.2%)  — 通信/计算 = 1.93×

## ISL=4000, `gb300` (SOL), BS=4, TTFT=4663.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.498 | 0.2% | `context_attn_norm` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 61 层 = **3.498 ms** |
| Logits + Other | 0.260 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 4×129280×7168 (float16)  → 单次 **0.2318 ms** × 1 层 = **0.232 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0287 ms** × 1 层 = **0.029 ms** |
| * Elementwise / Norm | 5.747 | 0.3% | `context_ffn_norm` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 61 层 = **3.498 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 294,912,000B  → 单次 **0.0369 ms** × 61 层 = **2.249 ms** |
| * GEMM | 10.746 | 0.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 16000×6144×7168 (nvfp4)  → 单次 **0.0940 ms** × 61 层 = **5.731 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 16000×7168×3072 (nvfp4)  → 单次 **0.0470 ms** × 61 层 = **2.866 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 16000×384×7168 (float16)  → 单次 **0.0352 ms** × 61 层 = **2.149 ms** |
| * MoE Communication | 1958.871 | 96.5% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 14,680,064,000B on bw=900,000,000,000B/s  → 单次 **16.0563 ms** × 61 层 = **979.436 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 14,680,064,000B on bw=900,000,000,000B/s  → 单次 **16.0563 ms** × 61 层 = **979.436 ms** |
| * MoE Compute | 51.580 | 2.5% | `context_moe` (query_moe, compute): MoE tok=1024000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.8456 ms** × 61 层 = **51.580 ms** |
| **总计** | **2030.702** | **100%** | |

> 通信合计:1958.87 ms(96.5%)  — 计算合计:71.83 ms(3.5%)  — 通信/计算 = 27.27×

## ISL=32000, `h20` (SOL), BS=1, TTFT=20919.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.651 | 0.2% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2238 ms** × 61 层 = **13.651 ms** |
| Logits + Other | 0.564 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.4521 ms** × 1 层 = **0.452 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1119 ms** × 1 层 = **0.112 ms** |
| * Elementwise / Norm | 22.426 | 0.3% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2238 ms** × 61 层 = **13.651 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.1439 ms** × 61 层 = **8.775 ms** |
| * GEMM | 943.888 | 13.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (fp8)  → 单次 **9.5222 ms** × 61 层 = **580.854 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (fp8)  → 单次 **4.7611 ms** × 61 层 = **290.427 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **1.1903 ms** × 61 层 = **72.607 ms** |
| * MoE Communication | 870.609 | 12.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms** |
| * MoE Compute | 5227.690 | 73.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **85.6998 ms** × 61 层 = **5227.690 ms** |
| **总计** | **7078.828** | **100%** | |

> 通信合计:870.61 ms(12.3%)  — 计算合计:6208.22 ms(87.7%)  — 通信/计算 = 0.14×

## ISL=32000, `gb200` (SOL), BS=1, TTFT=11204.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.996 | 0.2% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 61 层 = **6.996 ms** |
| Logits + Other | 0.289 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.2317 ms** × 1 层 = **0.232 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 11.493 | 0.3% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 61 层 = **6.996 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.0737 ms** × 61 层 = **4.497 ms** |
| * GEMM | 30.088 | 0.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (nvfp4)  → 单次 **0.2819 ms** × 61 层 = **17.193 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (nvfp4)  → 单次 **0.1409 ms** × 61 层 = **8.597 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.0705 ms** × 61 层 = **4.298 ms** |
| * MoE Communication | 3917.742 | 95.1% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **32.1126 ms** × 61 层 = **1958.871 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **32.1126 ms** × 61 层 = **1958.871 ms** |
| * MoE Compute | 154.740 | 3.8% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **2.5367 ms** × 61 层 = **154.740 ms** |
| **总计** | **4121.348** | **100%** | |

> 通信合计:3917.74 ms(95.1%)  — 计算合计:203.61 ms(4.9%)  — 通信/计算 = 19.24×

## ISL=32000, `gb300` (SOL), BS=1, TTFT=11143.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.996 | 0.2% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 61 层 = **6.996 ms** |
| Logits + Other | 0.289 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.2317 ms** × 1 层 = **0.232 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 11.493 | 0.3% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 61 层 = **6.996 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.0737 ms** × 61 层 = **4.497 ms** |
| * GEMM | 21.492 | 0.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (nvfp4)  → 单次 **0.1879 ms** × 61 层 = **11.462 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (nvfp4)  → 单次 **0.0940 ms** × 61 层 = **5.731 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.0705 ms** × 61 层 = **4.298 ms** |
| * MoE Communication | 3917.742 | 96.5% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **32.1126 ms** × 61 层 = **1958.871 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **32.1126 ms** × 61 层 = **1958.871 ms** |
| * MoE Compute | 103.160 | 2.5% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **1.6911 ms** × 61 层 = **103.160 ms** |
| **总计** | **4061.172** | **100%** | |

> 通信合计:3917.74 ms(96.5%)  — 计算合计:143.43 ms(3.5%)  — 通信/计算 = 27.31×

## ISL=32000, `l20` (SOL), BS=1, TTFT=85345.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 64.777 | 0.3% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **1.0619 ms** × 61 层 = **64.777 ms** |
| Logits + Other | 2.676 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **2.1454 ms** × 1 层 = **2.145 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.5310 ms** × 1 层 = **0.531 ms** |
| * Elementwise / Norm | 106.420 | 0.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **1.0619 ms** × 61 层 = **64.777 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.6827 ms** × 61 层 = **41.643 ms** |
| * GEMM | 584.500 | 3.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (fp8)  → 单次 **5.8966 ms** × 61 层 = **359.692 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (fp8)  → 单次 **2.9483 ms** × 61 层 = **179.846 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.7371 ms** × 61 层 = **44.962 ms** |
| * MoE Communication | 15670.968 | 79.7% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=25,000,000,000B/s  → 单次 **128.4506 ms** × 61 层 = **7835.484 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=25,000,000,000B/s  → 单次 **128.4506 ms** × 61 层 = **7835.484 ms** |
| * MoE Compute | 3237.231 | 16.5% | `context_moe` (query_moe, compute): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **53.0694 ms** × 61 层 = **3237.231 ms** |
| **总计** | **19666.573** | **100%** | |

> 通信合计:15670.97 ms(79.7%)  — 计算合计:3995.60 ms(20.3%)  — 通信/计算 = 3.92×

## ISL=32000, `b200_sxm` (SOL), BS=1, TTFT=7742.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.996 | 1.1% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 61 层 = **6.996 ms** |
| Logits + Other | 0.289 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.2317 ms** × 1 层 = **0.232 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 11.493 | 1.7% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 61 层 = **6.996 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.0737 ms** × 61 层 = **4.497 ms** |
| * GEMM | 33.431 | 5.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (nvfp4)  → 单次 **0.3132 ms** × 61 层 = **19.104 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (nvfp4)  → 单次 **0.1566 ms** × 61 层 = **9.552 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.0783 ms** × 61 层 = **4.776 ms** |
| * MoE Communication | 435.305 | 66.0% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=900,000,000,000B/s  → 单次 **3.5681 ms** × 61 层 = **217.652 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=900,000,000,000B/s  → 单次 **3.5681 ms** × 61 层 = **217.652 ms** |
| * MoE Compute | 171.933 | 26.1% | `context_moe` (query_moe, compute): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **2.8186 ms** × 61 层 = **171.933 ms** |
| **总计** | **659.447** | **100%** | |

> 通信合计:435.30 ms(66.0%)  — 计算合计:224.14 ms(34.0%)  — 通信/计算 = 1.94×

## ISL=32000, `b300_sxm` (SOL), BS=1, TTFT=7679.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.996 | 1.2% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 61 层 = **6.996 ms** |
| Logits + Other | 0.289 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.2317 ms** × 1 层 = **0.232 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 11.493 | 1.9% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 61 层 = **6.996 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.0737 ms** × 61 层 = **4.497 ms** |
| * GEMM | 24.425 | 4.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (nvfp4)  → 单次 **0.2147 ms** × 61 层 = **13.100 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (nvfp4)  → 单次 **0.1074 ms** × 61 层 = **6.550 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.0783 ms** × 61 层 = **4.776 ms** |
| * MoE Communication | 435.305 | 73.0% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=900,000,000,000B/s  → 单次 **3.5681 ms** × 61 层 = **217.652 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=900,000,000,000B/s  → 单次 **3.5681 ms** × 61 层 = **217.652 ms** |
| * MoE Compute | 117.897 | 19.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **1.9327 ms** × 61 层 = **117.897 ms** |
| **总计** | **596.405** | **100%** | |

> 通信合计:435.30 ms(73.0%)  — 计算合计:161.10 ms(27.0%)  — 通信/计算 = 2.70×

## ISL=32000, `h20_96gb` (SOL), BS=1, TTFT=20919.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.651 | 0.2% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2238 ms** × 61 层 = **13.651 ms** |
| Logits + Other | 0.564 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.4521 ms** × 1 层 = **0.452 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1119 ms** × 1 层 = **0.112 ms** |
| * Elementwise / Norm | 22.426 | 0.3% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2238 ms** × 61 层 = **13.651 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.1439 ms** × 61 层 = **8.775 ms** |
| * GEMM | 943.888 | 13.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (fp8)  → 单次 **9.5222 ms** × 61 层 = **580.854 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (fp8)  → 单次 **4.7611 ms** × 61 层 = **290.427 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **1.1903 ms** × 61 层 = **72.607 ms** |
| * MoE Communication | 870.609 | 12.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms** |
| * MoE Compute | 5227.690 | 73.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **85.6998 ms** × 61 层 = **5227.690 ms** |
| **总计** | **7078.828** | **100%** | |

> 通信合计:870.61 ms(12.3%)  — 计算合计:6208.22 ms(87.7%)  — 通信/计算 = 0.14×

## ISL=32000, `h800_sxm` (SOL), BS=1, TTFT=19866.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.707 | 0.6% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2739 ms** × 61 层 = **16.707 ms** |
| Logits + Other | 0.690 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.5533 ms** × 1 层 = **0.553 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1369 ms** × 1 层 = **0.137 ms** |
| * Elementwise / Norm | 27.447 | 0.9% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2739 ms** × 61 层 = **16.707 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.1761 ms** × 61 层 = **10.740 ms** |
| * GEMM | 141.183 | 4.8% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (fp8)  → 单次 **1.4242 ms** × 61 层 = **86.879 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (fp8)  → 单次 **0.7121 ms** × 61 层 = **43.439 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.1781 ms** × 61 层 = **10.865 ms** |
| * MoE Communication | 1958.871 | 66.9% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=200,000,000,000B/s  → 单次 **16.0563 ms** × 61 层 = **979.436 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=200,000,000,000B/s  → 单次 **16.0563 ms** × 61 层 = **979.436 ms** |
| * MoE Compute | 781.908 | 26.7% | `context_moe` (query_moe, compute): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **12.8182 ms** × 61 层 = **781.908 ms** |
| **总计** | **2926.806** | **100%** | |

> 通信合计:1958.87 ms(66.9%)  — 计算合计:967.94 ms(33.1%)  — 通信/计算 = 2.02×

## ISL=32000, `rtx5090` (SOL), BS=1, TTFT=40825.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.093 | 0.3% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.5097 ms** × 61 层 = **31.093 ms** |
| Logits + Other | 1.285 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.0298 ms** × 1 层 = **1.030 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.2549 ms** × 1 层 = **0.255 ms** |
| * Elementwise / Norm | 51.082 | 0.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.5097 ms** × 61 层 = **31.093 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.3277 ms** × 61 层 = **19.988 ms** |
| * GEMM | 179.341 | 1.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (nvfp4)  → 单次 **1.6797 ms** × 61 层 = **102.463 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (nvfp4)  → 单次 **0.8399 ms** × 61 层 = **51.231 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.4204 ms** × 61 层 = **25.646 ms** |
| * MoE Communication | 8161.963 | 87.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **66.9013 ms** × 61 层 = **4080.981 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **66.9013 ms** × 61 层 = **4080.981 ms** |
| * MoE Compute | 922.167 | 9.9% | `context_moe` (query_moe, compute): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **15.1175 ms** × 61 层 = **922.167 ms** |
| **总计** | **9346.930** | **100%** | |

> 通信合计:8161.96 ms(87.3%)  — 计算合计:1184.97 ms(12.7%)  — 通信/计算 = 6.89×

## ISL=32000, `h200_sxm` (SOL), BS=1, TTFT=13647.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11.660 | 0.6% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1911 ms** × 61 层 = **11.660 ms** |
| Logits + Other | 0.482 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.3862 ms** × 1 层 = **0.386 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0956 ms** × 1 层 = **0.096 ms** |
| * Elementwise / Norm | 19.156 | 1.0% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1911 ms** × 61 层 = **11.660 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.1229 ms** × 61 层 = **7.496 ms** |
| * GEMM | 141.249 | 7.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (fp8)  → 单次 **1.4250 ms** × 61 层 = **86.923 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (fp8)  → 单次 **0.7125 ms** × 61 层 = **43.461 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.1781 ms** × 61 层 = **10.865 ms** |
| * MoE Communication | 870.609 | 47.7% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms** |
| * MoE Compute | 782.303 | 42.9% | `context_moe` (query_moe, compute): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **12.8246 ms** × 61 层 = **782.303 ms** |
| **总计** | **1825.459** | **100%** | |

> 通信合计:870.61 ms(47.7%)  — 计算合计:954.85 ms(52.3%)  — 通信/计算 = 0.91×

## ISL=32000, `rtx4090_48gb` (SOL), BS=1, TTFT=73200.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 55.524 | 0.3% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.9102 ms** × 61 层 = **55.524 ms** |
| Logits + Other | 2.294 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.8389 ms** × 1 层 = **1.839 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.4551 ms** × 1 层 = **0.455 ms** |
| * Elementwise / Norm | 91.217 | 0.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.9102 ms** × 61 层 = **55.524 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.5851 ms** × 61 层 = **35.694 ms** |
| * GEMM | 422.729 | 2.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (fp8)  → 单次 **4.2641 ms** × 61 层 = **260.110 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (fp8)  → 单次 **2.1321 ms** × 61 层 = **130.055 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.5338 ms** × 61 层 = **32.563 ms** |
| * MoE Communication | 13991.936 | 82.8% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=28,000,000,000B/s  → 单次 **114.6880 ms** × 61 层 = **6995.968 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=28,000,000,000B/s  → 单次 **114.6880 ms** × 61 层 = **6995.968 ms** |
| * MoE Compute | 2340.993 | 13.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **38.3769 ms** × 61 层 = **2340.993 ms** |
| **总计** | **16904.692** | **100%** | |

> 通信合计:13991.94 ms(82.8%)  — 计算合计:2912.76 ms(17.2%)  — 通信/计算 = 4.80×

## ISL=32000, `ascend_950pr` (SOL), BS=1, TTFT=37780.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.980 | 1.5% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.5734 ms** × 61 层 = **34.980 ms** |
| Logits + Other | 1.445 | 0.1% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.1585 ms** × 1 层 = **1.159 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.2867 ms** × 1 层 = **0.287 ms** |
| * Elementwise / Norm | 57.467 | 2.4% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.5734 ms** × 61 层 = **34.980 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.3686 ms** × 61 层 = **22.487 ms** |
| * GEMM | 186.471 | 7.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (nvfp4)  → 单次 **1.7616 ms** × 61 层 = **107.458 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (nvfp4)  → 单次 **0.8808 ms** × 61 层 = **53.729 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.4145 ms** × 61 层 = **25.284 ms** |
| * MoE Communication | 1119.355 | 47.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 4-way, 1,835,008,000B on bw=1.500e+11B/s  → 单次 **9.1750 ms** × 61 层 = **559.677 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 4-way, 1,835,008,000B on bw=1.500e+11B/s  → 单次 **9.1750 ms** × 61 层 = **559.677 ms** |
| * MoE Compute | 967.123 | 40.9% | `context_moe` (query_moe, compute): MoE tok=128000·topk=6, H=7168, I=3072, E=384/EP=4  → 单次 **15.8545 ms** × 61 层 = **967.123 ms** |
| **总计** | **2366.841** | **100%** | |

> 通信合计:1119.35 ms(47.3%)  — 计算合计:1247.49 ms(52.7%)  — 通信/计算 = 0.90×

## ISL=32000, `h100_sxm` (SOL), BS=1, TTFT=18778.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.707 | 0.9% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2739 ms** × 61 层 = **16.707 ms** |
| Logits + Other | 0.690 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.5533 ms** × 1 层 = **0.553 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1369 ms** × 1 层 = **0.137 ms** |
| * Elementwise / Norm | 27.447 | 1.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2739 ms** × 61 层 = **16.707 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.1761 ms** × 61 层 = **10.740 ms** |
| * GEMM | 141.249 | 7.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (fp8)  → 单次 **1.4250 ms** × 61 层 = **86.923 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (fp8)  → 单次 **0.7125 ms** × 61 层 = **43.461 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.1781 ms** × 61 层 = **10.865 ms** |
| * MoE Communication | 870.609 | 47.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms** |
| * MoE Compute | 782.303 | 42.5% | `context_moe` (query_moe, compute): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **12.8246 ms** × 61 层 = **782.303 ms** |
| **总计** | **1839.006** | **100%** | |

> 通信合计:870.61 ms(47.3%)  — 计算合计:968.40 ms(52.7%)  — 通信/计算 = 0.90×

## ISL=32000, `mi308x` (SOL), BS=1, TTFT=16109.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 10.560 | 0.2% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1731 ms** × 61 层 = **10.560 ms** |
| Logits + Other | 0.436 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.3497 ms** × 1 层 = **0.350 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0866 ms** × 1 层 = **0.087 ms** |
| * Elementwise / Norm | 17.348 | 0.3% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1731 ms** × 61 层 = **10.560 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.1113 ms** × 61 层 = **6.789 ms** |
| * GEMM | 688.155 | 12.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (fp8)  → 单次 **6.9423 ms** × 61 层 = **423.480 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (fp8)  → 单次 **3.4711 ms** × 61 层 = **211.740 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.8678 ms** × 61 层 = **52.935 ms** |
| * MoE Communication | 874.496 | 16.2% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=4.480e+11B/s  → 单次 **7.1680 ms** × 61 层 = **437.248 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=4.480e+11B/s  → 单次 **7.1680 ms** × 61 层 = **437.248 ms** |
| * MoE Compute | 3811.321 | 70.5% | `context_moe` (query_moe, compute): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **62.4807 ms** × 61 层 = **3811.321 ms** |
| **总计** | **5402.317** | **100%** | |

> 通信合计:874.50 ms(16.2%)  — 计算合计:4527.82 ms(83.8%)  — 通信/计算 = 0.19×

## ISL=32000, `rtx_pro_5000` (SOL), BS=1, TTFT=52116.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 41.643 | 0.4% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.6827 ms** × 61 层 = **41.643 ms** |
| Logits + Other | 1.721 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.3792 ms** × 1 层 = **1.379 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.3413 ms** × 1 层 = **0.341 ms** |
| * Elementwise / Norm | 68.413 | 0.7% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.6827 ms** × 61 层 = **41.643 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.4389 ms** × 61 层 = **26.770 ms** |
| * GEMM | 274.099 | 2.8% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (nvfp4)  → 单次 **2.5670 ms** × 61 层 = **156.587 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (nvfp4)  → 单次 **1.2835 ms** × 61 层 = **78.294 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.6429 ms** × 61 层 = **39.218 ms** |
| * MoE Communication | 8161.963 | 82.0% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **66.9013 ms** × 61 层 = **4080.981 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **66.9013 ms** × 61 层 = **4080.981 ms** |
| * MoE Compute | 1409.286 | 14.2% | `context_moe` (query_moe, compute): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **23.1031 ms** × 61 层 = **1409.286 ms** |
| **总计** | **9957.124** | **100%** | |

> 通信合计:8161.96 ms(82.0%)  — 计算合计:1795.16 ms(18.0%)  — 通信/计算 = 4.55×

## ISL=32000, `rtx_pro_6000` (SOL), BS=1, TTFT=44661.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35.046 | 0.4% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.5745 ms** × 61 层 = **35.046 ms** |
| Logits + Other | 1.448 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.1607 ms** × 1 层 = **1.161 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.2873 ms** × 1 层 = **0.287 ms** |
| * Elementwise / Norm | 57.575 | 0.6% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.5745 ms** × 61 层 = **35.046 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.3693 ms** × 61 层 = **22.529 ms** |
| * GEMM | 151.911 | 1.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (nvfp4)  → 单次 **1.4093 ms** × 61 层 = **85.966 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (nvfp4)  → 单次 **0.7046 ms** × 61 层 = **42.983 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.3764 ms** × 61 层 = **22.961 ms** |
| * MoE Communication | 8161.963 | 88.9% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **66.9013 ms** × 61 层 = **4080.981 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **66.9013 ms** × 61 层 = **4080.981 ms** |
| * MoE Compute | 773.698 | 8.4% | `context_moe` (query_moe, compute): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **12.6836 ms** × 61 层 = **773.698 ms** |
| **总计** | **9181.640** | **100%** | |

> 通信合计:8161.96 ms(88.9%)  — 计算合计:1019.68 ms(11.1%)  — 通信/计算 = 8.00×

## ISL=32000, `ppu_m530` (SOL), BS=1, TTFT=34368.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.320 | 0.2% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.3823 ms** × 61 层 = **23.320 ms** |
| Logits + Other | 0.963 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.7723 ms** × 1 层 = **0.772 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1911 ms** × 1 层 = **0.191 ms** |
| * Elementwise / Norm | 38.311 | 0.4% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.3823 ms** × 61 层 = **23.320 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.2458 ms** × 61 层 = **14.991 ms** |
| * GEMM | 306.309 | 2.8% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (nvfp4)  → 单次 **2.8702 ms** × 61 层 = **175.084 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (nvfp4)  → 单次 **1.4351 ms** × 61 层 = **87.542 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.7161 ms** × 61 层 = **43.682 ms** |
| * MoE Communication | 8814.920 | 81.9% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 29,360,128,000B on bw=400,000,000,000B/s  → 单次 **72.2534 ms** × 61 层 = **4407.460 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 29,360,128,000B on bw=400,000,000,000B/s  → 单次 **72.2534 ms** × 61 层 = **4407.460 ms** |
| * MoE Compute | 1575.760 | 14.6% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **25.8321 ms** × 61 层 = **1575.760 ms** |
| **总计** | **10759.583** | **100%** | |

> 通信合计:8814.92 ms(81.9%)  — 计算合计:1944.66 ms(18.1%)  — 通信/计算 = 4.53×

## ISL=32000, `rtx4090` (SOL), BS=1, TTFT=73200.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 55.524 | 0.3% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.9102 ms** × 61 层 = **55.524 ms** |
| Logits + Other | 2.294 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.8389 ms** × 1 层 = **1.839 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.4551 ms** × 1 层 = **0.455 ms** |
| * Elementwise / Norm | 91.217 | 0.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.9102 ms** × 61 层 = **55.524 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.5851 ms** × 61 层 = **35.694 ms** |
| * GEMM | 422.729 | 2.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (fp8)  → 单次 **4.2641 ms** × 61 层 = **260.110 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (fp8)  → 单次 **2.1321 ms** × 61 层 = **130.055 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.5338 ms** × 61 层 = **32.563 ms** |
| * MoE Communication | 13991.936 | 82.8% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=28,000,000,000B/s  → 单次 **114.6880 ms** × 61 层 = **6995.968 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=28,000,000,000B/s  → 单次 **114.6880 ms** × 61 层 = **6995.968 ms** |
| * MoE Compute | 2340.993 | 13.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **38.3769 ms** × 61 层 = **2340.993 ms** |
| **总计** | **16904.692** | **100%** | |

> 通信合计:13991.94 ms(82.8%)  — 计算合计:2912.76 ms(17.2%)  — 通信/计算 = 4.80×

## ISL=32000, `mi355x` (SOL), BS=1, TTFT=8014.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.996 | 0.8% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 61 层 = **6.996 ms** |
| Logits + Other | 0.289 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.2317 ms** × 1 层 = **0.232 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 11.493 | 1.2% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 61 层 = **6.996 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.0737 ms** × 61 层 = **4.497 ms** |
| * GEMM | 29.891 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (nvfp4)  → 单次 **0.2800 ms** × 61 层 = **17.081 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (nvfp4)  → 单次 **0.1400 ms** × 61 层 = **8.540 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.0700 ms** × 61 层 = **4.270 ms** |
| * MoE Communication | 728.882 | 78.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=5.375e+11B/s  → 单次 **5.9744 ms** × 61 层 = **364.441 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=5.375e+11B/s  → 单次 **5.9744 ms** × 61 层 = **364.441 ms** |
| * MoE Compute | 153.725 | 16.5% | `context_moe` (query_moe, compute): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **2.5201 ms** × 61 层 = **153.725 ms** |
| **总计** | **931.276** | **100%** | |

> 通信合计:728.88 ms(78.3%)  — 计算合计:202.39 ms(21.7%)  — 通信/计算 = 3.60×

## ISL=32000, `ppu_m890p` (SOL), BS=1, TTFT=22230.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.461 | 0.3% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2699 ms** × 61 层 = **16.461 ms** |
| Logits + Other | 0.680 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.5452 ms** × 1 层 = **0.545 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1349 ms** × 1 层 = **0.135 ms** |
| * Elementwise / Norm | 27.043 | 0.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2699 ms** × 61 层 = **16.461 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.1735 ms** × 61 层 = **10.582 ms** |
| * GEMM | 181.255 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (nvfp4)  → 单次 **1.6979 ms** × 61 层 = **103.574 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (nvfp4)  → 单次 **0.8490 ms** × 61 层 = **51.787 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.4245 ms** × 61 层 = **25.894 ms** |
| * MoE Communication | 4407.460 | 79.2% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 29,360,128,000B on bw=800,000,000,000B/s  → 单次 **36.1267 ms** × 61 层 = **2203.730 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 29,360,128,000B on bw=800,000,000,000B/s  → 单次 **36.1267 ms** × 61 层 = **2203.730 ms** |
| * MoE Compute | 932.166 | 16.8% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **15.2814 ms** × 61 层 = **932.166 ms** |
| **总计** | **5565.065** | **100%** | |

> 通信合计:4407.46 ms(79.2%)  — 计算合计:1157.61 ms(20.8%)  — 通信/计算 = 3.81×

## ISL=32000, `ppu_m890l` (SOL), BS=1, TTFT=22323.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.461 | 0.3% | `context_attn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2699 ms** × 61 层 = **16.461 ms** |
| Logits + Other | 0.680 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.5452 ms** × 1 层 = **0.545 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1349 ms** × 1 层 = **0.135 ms** |
| * Elementwise / Norm | 27.043 | 0.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2699 ms** × 61 层 = **16.461 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.1735 ms** × 61 层 = **10.582 ms** |
| * GEMM | 196.399 | 3.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×6144×7168 (nvfp4)  → 单次 **1.8398 ms** × 61 层 = **112.228 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×3072 (nvfp4)  → 单次 **0.9199 ms** × 61 层 = **56.114 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.4599 ms** × 61 层 = **28.057 ms** |
| * MoE Communication | 4407.460 | 77.9% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 29,360,128,000B on bw=800,000,000,000B/s  → 单次 **36.1267 ms** × 61 层 = **2203.730 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 29,360,128,000B on bw=800,000,000,000B/s  → 单次 **36.1267 ms** × 61 层 = **2203.730 ms** |
| * MoE Compute | 1010.050 | 17.9% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **16.5582 ms** × 61 层 = **1010.050 ms** |
| **总计** | **5658.093** | **100%** | |

> 通信合计:4407.46 ms(77.9%)  — 计算合计:1250.63 ms(22.1%)  — 通信/计算 = 3.52×

## ISL=64000, `h20` (SOL), BS=1, TTFT=46056.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.301 | 0.2% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.4476 ms** × 61 层 = **27.301 ms** |
| Logits + Other | 0.676 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.4521 ms** × 1 层 = **0.452 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2238 ms** × 1 层 = **0.224 ms** |
| * Elementwise / Norm | 44.852 | 0.3% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.4476 ms** × 61 层 = **27.301 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.2877 ms** × 61 层 = **17.551 ms** |
| * GEMM | 1887.777 | 13.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (fp8)  → 单次 **19.0444 ms** × 61 层 = **1161.709 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (fp8)  → 单次 **9.5222 ms** × 61 层 = **580.854 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **2.3806 ms** × 61 层 = **145.214 ms** |
| * MoE Communication | 1741.219 | 12.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **14.2723 ms** × 61 层 = **870.609 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **14.2723 ms** × 61 层 = **870.609 ms** |
| * MoE Compute | 10455.380 | 73.9% | `context_moe` (query_moe, compute): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **171.3997 ms** × 61 层 = **10455.380 ms** |
| **总计** | **14157.205** | **100%** | |

> 通信合计:1741.22 ms(12.3%)  — 计算合计:12415.99 ms(87.7%)  — 通信/计算 = 0.14×

## ISL=64000, `h20_96gb` (SOL), BS=1, TTFT=46056.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 27.301 | 0.2% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.4476 ms** × 61 层 = **27.301 ms** |
| Logits + Other | 0.676 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.4521 ms** × 1 层 = **0.452 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2238 ms** × 1 层 = **0.224 ms** |
| * Elementwise / Norm | 44.852 | 0.3% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.4476 ms** × 61 层 = **27.301 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.2877 ms** × 61 层 = **17.551 ms** |
| * GEMM | 1887.777 | 13.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (fp8)  → 单次 **19.0444 ms** × 61 层 = **1161.709 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (fp8)  → 单次 **9.5222 ms** × 61 层 = **580.854 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **2.3806 ms** × 61 层 = **145.214 ms** |
| * MoE Communication | 1741.219 | 12.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **14.2723 ms** × 61 层 = **870.609 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **14.2723 ms** × 61 层 = **870.609 ms** |
| * MoE Compute | 10455.380 | 73.9% | `context_moe` (query_moe, compute): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **171.3997 ms** × 61 层 = **10455.380 ms** |
| **总计** | **14157.205** | **100%** | |

> 通信合计:1741.22 ms(12.3%)  — 计算合计:12415.99 ms(87.7%)  — 通信/计算 = 0.14×

## ISL=64000, `b300_sxm` (SOL), BS=1, TTFT=17520.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.992 | 1.2% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms** |
| Logits + Other | 0.346 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.2317 ms** × 1 层 = **0.232 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 22.987 | 1.9% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.1475 ms** × 61 层 = **8.995 ms** |
| * GEMM | 48.851 | 4.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (nvfp4)  → 单次 **0.4295 ms** × 61 层 = **26.199 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (nvfp4)  → 单次 **0.2147 ms** × 61 层 = **13.100 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.1566 ms** × 61 层 = **9.552 ms** |
| * MoE Communication | 870.609 | 73.0% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms** |
| * MoE Compute | 235.794 | 19.8% | `context_moe` (query_moe, compute): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **3.8655 ms** × 61 层 = **235.794 ms** |
| **总计** | **1192.579** | **100%** | |

> 通信合计:870.61 ms(73.0%)  — 计算合计:321.97 ms(27.0%)  — 通信/计算 = 2.70×

## ISL=64000, `gb300` (SOL), BS=1, TTFT=24450.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.992 | 0.2% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms** |
| Logits + Other | 0.346 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.2317 ms** × 1 层 = **0.232 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 22.987 | 0.3% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.1475 ms** × 61 层 = **8.995 ms** |
| * GEMM | 42.983 | 0.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (nvfp4)  → 单次 **0.3758 ms** × 61 层 = **22.924 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (nvfp4)  → 单次 **0.1879 ms** × 61 层 = **11.462 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.1409 ms** × 61 层 = **8.597 ms** |
| * MoE Communication | 7835.484 | 96.5% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **64.2253 ms** × 61 层 = **3917.742 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **64.2253 ms** × 61 层 = **3917.742 ms** |
| * MoE Compute | 206.319 | 2.5% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **3.3823 ms** × 61 层 = **206.319 ms** |
| **总计** | **8122.112** | **100%** | |

> 通信合计:7835.48 ms(96.5%)  — 计算合计:286.63 ms(3.5%)  — 通信/计算 = 27.34×

## ISL=64000, `h100_sxm` (SOL), BS=1, TTFT=42718.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 33.414 | 0.9% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5478 ms** × 61 层 = **33.414 ms** |
| Logits + Other | 0.827 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.5533 ms** × 1 层 = **0.553 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2739 ms** × 1 层 = **0.274 ms** |
| * Elementwise / Norm | 54.894 | 1.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5478 ms** × 61 层 = **33.414 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.3521 ms** × 61 层 = **21.480 ms** |
| * GEMM | 282.498 | 7.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (fp8)  → 单次 **2.8499 ms** × 61 层 = **173.845 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (fp8)  → 单次 **1.4250 ms** × 61 层 = **86.923 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.3562 ms** × 61 层 = **21.731 ms** |
| * MoE Communication | 1741.219 | 47.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **14.2723 ms** × 61 层 = **870.609 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **14.2723 ms** × 61 层 = **870.609 ms** |
| * MoE Compute | 1564.607 | 42.5% | `context_moe` (query_moe, compute): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **25.6493 ms** × 61 层 = **1564.607 ms** |
| **总计** | **3677.459** | **100%** | |

> 通信合计:1741.22 ms(47.3%)  — 计算合计:1936.24 ms(52.7%)  — 通信/计算 = 0.90×

## ISL=64000, `b200_sxm` (SOL), BS=1, TTFT=17646.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.992 | 1.1% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms** |
| Logits + Other | 0.346 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.2317 ms** × 1 层 = **0.232 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 22.987 | 1.7% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.1475 ms** × 61 层 = **8.995 ms** |
| * GEMM | 66.863 | 5.1% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (nvfp4)  → 单次 **0.6263 ms** × 61 层 = **38.207 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (nvfp4)  → 单次 **0.3132 ms** × 61 层 = **19.104 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.1566 ms** × 61 层 = **9.552 ms** |
| * MoE Communication | 870.609 | 66.0% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms** |
| * MoE Compute | 343.866 | 26.1% | `context_moe` (query_moe, compute): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **5.6371 ms** × 61 层 = **343.866 ms** |
| **总计** | **1318.663** | **100%** | |

> 通信合计:870.61 ms(66.0%)  — 计算合计:448.05 ms(34.0%)  — 通信/计算 = 1.94×

## ISL=64000, `mi308x` (SOL), BS=1, TTFT=35481.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.120 | 0.2% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.3462 ms** × 61 层 = **21.120 ms** |
| Logits + Other | 0.523 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.3497 ms** × 1 层 = **0.350 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1731 ms** × 1 层 = **0.173 ms** |
| * Elementwise / Norm | 34.697 | 0.3% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.3462 ms** × 61 层 = **21.120 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.2226 ms** × 61 层 = **13.577 ms** |
| * GEMM | 1376.310 | 12.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (fp8)  → 单次 **13.8846 ms** × 61 层 = **846.960 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (fp8)  → 单次 **6.9423 ms** × 61 层 = **423.480 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **1.7356 ms** × 61 层 = **105.870 ms** |
| * MoE Communication | 1748.992 | 16.2% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=4.480e+11B/s  → 单次 **14.3360 ms** × 61 层 = **874.496 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=4.480e+11B/s  → 单次 **14.3360 ms** × 61 层 = **874.496 ms** |
| * MoE Compute | 7622.641 | 70.6% | `context_moe` (query_moe, compute): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **124.9613 ms** × 61 层 = **7622.641 ms** |
| **总计** | **10804.283** | **100%** | |

> 通信合计:1748.99 ms(16.2%)  — 计算合计:9055.29 ms(83.8%)  — 通信/计算 = 0.19×

## ISL=64000, `rtx5090` (SOL), BS=1, TTFT=91261.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 62.186 | 0.3% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.0194 ms** × 61 层 = **62.186 ms** |
| Logits + Other | 1.540 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.0298 ms** × 1 层 = **1.030 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.5097 ms** × 1 层 = **0.510 ms** |
| * Elementwise / Norm | 102.163 | 0.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.0194 ms** × 61 层 = **62.186 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.6554 ms** × 61 层 = **39.977 ms** |
| * GEMM | 358.682 | 1.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (nvfp4)  → 单次 **3.3594 ms** × 61 层 = **204.926 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (nvfp4)  → 单次 **1.6797 ms** × 61 层 = **102.463 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.8409 ms** × 61 层 = **51.293 ms** |
| * MoE Communication | 16323.925 | 87.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **133.8027 ms** × 61 层 = **8161.963 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **133.8027 ms** × 61 层 = **8161.963 ms** |
| * MoE Compute | 1844.334 | 9.9% | `context_moe` (query_moe, compute): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **30.2350 ms** × 61 层 = **1844.334 ms** |
| **总计** | **18692.830** | **100%** | |

> 通信合计:16323.93 ms(87.3%)  — 计算合计:2368.90 ms(12.7%)  — 通信/计算 = 6.89×

## ISL=64000, `ascend_950pr` (SOL), BS=1, TTFT=86372.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 69.960 | 1.5% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.1469 ms** × 61 层 = **69.960 ms** |
| Logits + Other | 1.732 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.1585 ms** × 1 层 = **1.159 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.5734 ms** × 1 层 = **0.573 ms** |
| * Elementwise / Norm | 114.934 | 2.4% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.1469 ms** × 61 层 = **69.960 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.7373 ms** × 61 层 = **44.974 ms** |
| * GEMM | 372.943 | 7.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (nvfp4)  → 单次 **3.5232 ms** × 61 层 = **214.916 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (nvfp4)  → 单次 **1.7616 ms** × 61 层 = **107.458 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.8290 ms** × 61 层 = **50.569 ms** |
| * MoE Communication | 2238.710 | 47.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 4-way, 3,670,016,000B on bw=1.500e+11B/s  → 单次 **18.3501 ms** × 61 层 = **1119.355 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 4-way, 3,670,016,000B on bw=1.500e+11B/s  → 单次 **18.3501 ms** × 61 层 = **1119.355 ms** |
| * MoE Compute | 1934.245 | 40.9% | `context_moe` (query_moe, compute): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=4  → 单次 **31.7089 ms** × 61 层 = **1934.245 ms** |
| **总计** | **4732.523** | **100%** | |

> 通信合计:2238.71 ms(47.3%)  — 计算合计:2493.81 ms(52.7%)  — 通信/计算 = 0.90×

## ISL=64000, `h800_sxm` (SOL), BS=1, TTFT=44893.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 33.414 | 0.6% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5478 ms** × 61 层 = **33.414 ms** |
| Logits + Other | 0.827 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.5533 ms** × 1 层 = **0.553 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2739 ms** × 1 层 = **0.274 ms** |
| * Elementwise / Norm | 54.894 | 0.9% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5478 ms** × 61 层 = **33.414 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.3521 ms** × 61 层 = **21.480 ms** |
| * GEMM | 282.367 | 4.8% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (fp8)  → 单次 **2.8485 ms** × 61 层 = **173.757 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (fp8)  → 单次 **1.4242 ms** × 61 层 = **86.879 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.3562 ms** × 61 层 = **21.731 ms** |
| * MoE Communication | 3917.742 | 66.9% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=200,000,000,000B/s  → 单次 **32.1126 ms** × 61 层 = **1958.871 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=200,000,000,000B/s  → 单次 **32.1126 ms** × 61 层 = **1958.871 ms** |
| * MoE Compute | 1563.816 | 26.7% | `context_moe` (query_moe, compute): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **25.6363 ms** × 61 层 = **1563.816 ms** |
| **总计** | **5853.060** | **100%** | |

> 通信合计:3917.74 ms(66.9%)  — 计算合计:1935.32 ms(33.1%)  — 通信/计算 = 2.02×

## ISL=64000, `gb200` (SOL), BS=1, TTFT=24570.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.992 | 0.2% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms** |
| Logits + Other | 0.346 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.2317 ms** × 1 层 = **0.232 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 22.987 | 0.3% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.1475 ms** × 61 层 = **8.995 ms** |
| * GEMM | 60.177 | 0.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (nvfp4)  → 单次 **0.5637 ms** × 61 层 = **34.387 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (nvfp4)  → 单次 **0.2819 ms** × 61 层 = **17.193 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.1409 ms** × 61 层 = **8.597 ms** |
| * MoE Communication | 7835.484 | 95.1% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **64.2253 ms** × 61 层 = **3917.742 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **64.2253 ms** × 61 层 = **3917.742 ms** |
| * MoE Compute | 309.479 | 3.8% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **5.0734 ms** × 61 层 = **309.479 ms** |
| **总计** | **8242.465** | **100%** | |

> 通信合计:7835.48 ms(95.1%)  — 计算合计:406.98 ms(4.9%)  — 通信/计算 = 19.25×

## ISL=64000, `rtx_pro_5000` (SOL), BS=1, TTFT=117103.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 83.285 | 0.4% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.3653 ms** × 61 层 = **83.285 ms** |
| Logits + Other | 2.062 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.3792 ms** × 1 层 = **1.379 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.6827 ms** × 1 层 = **0.683 ms** |
| * Elementwise / Norm | 136.826 | 0.7% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.3653 ms** × 61 层 = **83.285 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.8777 ms** × 61 层 = **53.541 ms** |
| * GEMM | 548.199 | 2.8% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (nvfp4)  → 单次 **5.1340 ms** × 61 层 = **313.175 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (nvfp4)  → 单次 **2.5670 ms** × 61 层 = **156.587 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **1.2858 ms** × 61 层 = **78.437 ms** |
| * MoE Communication | 16323.925 | 82.0% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **133.8027 ms** × 61 层 = **8161.963 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **133.8027 ms** × 61 层 = **8161.963 ms** |
| * MoE Compute | 2818.572 | 14.2% | `context_moe` (query_moe, compute): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **46.2061 ms** × 61 层 = **2818.572 ms** |
| **总计** | **19912.869** | **100%** | |

> 通信合计:16323.93 ms(82.0%)  — 计算合计:3588.94 ms(18.0%)  — 通信/计算 = 4.55×

## ISL=64000, `h200_sxm` (SOL), BS=1, TTFT=30897.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.320 | 0.6% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.3823 ms** × 61 层 = **23.320 ms** |
| Logits + Other | 0.577 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.3862 ms** × 1 层 = **0.386 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1911 ms** × 1 层 = **0.191 ms** |
| * Elementwise / Norm | 38.311 | 1.0% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.3823 ms** × 61 层 = **23.320 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.2458 ms** × 61 层 = **14.991 ms** |
| * GEMM | 282.498 | 7.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (fp8)  → 单次 **2.8499 ms** × 61 层 = **173.845 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (fp8)  → 单次 **1.4250 ms** × 61 层 = **86.923 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.3562 ms** × 61 层 = **21.731 ms** |
| * MoE Communication | 1741.219 | 47.7% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **14.2723 ms** × 61 层 = **870.609 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **14.2723 ms** × 61 层 = **870.609 ms** |
| * MoE Compute | 1564.607 | 42.9% | `context_moe` (query_moe, compute): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **25.6493 ms** × 61 层 = **1564.607 ms** |
| **总计** | **3650.532** | **100%** | |

> 通信合计:1741.22 ms(47.7%)  — 计算合计:1909.31 ms(52.3%)  — 通信/计算 = 0.91×

## ISL=64000, `mi355x` (SOL), BS=1, TTFT=18190.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.992 | 0.8% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms** |
| Logits + Other | 0.346 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.2317 ms** × 1 层 = **0.232 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 22.987 | 1.2% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.1475 ms** × 61 层 = **8.995 ms** |
| * GEMM | 59.782 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (nvfp4)  → 单次 **0.5600 ms** × 61 层 = **34.161 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (nvfp4)  → 单次 **0.2800 ms** × 61 层 = **17.081 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.1400 ms** × 61 层 = **8.540 ms** |
| * MoE Communication | 1457.764 | 78.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=5.375e+11B/s  → 单次 **11.9489 ms** × 61 层 = **728.882 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=5.375e+11B/s  → 单次 **11.9489 ms** × 61 层 = **728.882 ms** |
| * MoE Compute | 307.450 | 16.5% | `context_moe` (query_moe, compute): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **5.0402 ms** × 61 层 = **307.450 ms** |
| **总计** | **1862.321** | **100%** | |

> 通信合计:1457.76 ms(78.3%)  — 计算合计:404.56 ms(21.7%)  — 通信/计算 = 3.60×

## ISL=64000, `ppu_m890p` (SOL), BS=1, TTFT=49548.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 32.922 | 0.3% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5397 ms** × 61 层 = **32.922 ms** |
| Logits + Other | 0.815 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.5452 ms** × 1 层 = **0.545 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2699 ms** × 1 层 = **0.270 ms** |
| * Elementwise / Norm | 54.086 | 0.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5397 ms** × 61 层 = **32.922 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.3470 ms** × 61 层 = **21.164 ms** |
| * GEMM | 362.509 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (nvfp4)  → 单次 **3.3959 ms** × 61 层 = **207.148 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (nvfp4)  → 单次 **1.6979 ms** × 61 层 = **103.574 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.8490 ms** × 61 层 = **51.787 ms** |
| * MoE Communication | 8814.920 | 79.2% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 58,720,256,000B on bw=800,000,000,000B/s  → 单次 **72.2534 ms** × 61 层 = **4407.460 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 58,720,256,000B on bw=800,000,000,000B/s  → 单次 **72.2534 ms** × 61 层 = **4407.460 ms** |
| * MoE Compute | 1864.333 | 16.8% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **30.5628 ms** × 61 层 = **1864.333 ms** |
| **总计** | **11129.585** | **100%** | |

> 通信合计:8814.92 ms(79.2%)  — 计算合计:2314.67 ms(20.8%)  — 通信/计算 = 3.81×

## ISL=64000, `rtx4090` (SOL), BS=1, TTFT=163556.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 111.047 | 0.3% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.8204 ms** × 61 层 = **111.047 ms** |
| Logits + Other | 2.749 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.8389 ms** × 1 层 = **1.839 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.9102 ms** × 1 层 = **0.910 ms** |
| * Elementwise / Norm | 182.435 | 0.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.8204 ms** × 61 层 = **111.047 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **1.1703 ms** × 61 层 = **71.387 ms** |
| * GEMM | 845.457 | 2.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (fp8)  → 单次 **8.5282 ms** × 61 层 = **520.221 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (fp8)  → 单次 **4.2641 ms** × 61 层 = **260.110 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **1.0676 ms** × 61 层 = **65.126 ms** |
| * MoE Communication | 27983.872 | 82.8% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=28,000,000,000B/s  → 单次 **229.3760 ms** × 61 层 = **13991.936 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=28,000,000,000B/s  → 单次 **229.3760 ms** × 61 层 = **13991.936 ms** |
| * MoE Compute | 4681.985 | 13.8% | `context_moe` (query_moe, compute): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **76.7539 ms** × 61 层 = **4681.985 ms** |
| **总计** | **33807.545** | **100%** | |

> 通信合计:27983.87 ms(82.8%)  — 计算合计:5823.67 ms(17.2%)  — 通信/计算 = 4.81×

## ISL=64000, `l20` (SOL), BS=1, TTFT=190704.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 129.555 | 0.3% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **2.1239 ms** × 61 层 = **129.555 ms** |
| Logits + Other | 3.207 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **2.1454 ms** × 1 层 = **2.145 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **1.0619 ms** × 1 层 = **1.062 ms** |
| * Elementwise / Norm | 212.840 | 0.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **2.1239 ms** × 61 层 = **129.555 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **1.3653 ms** × 61 层 = **83.285 ms** |
| * GEMM | 1169.000 | 3.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (fp8)  → 单次 **11.7932 ms** × 61 层 = **719.385 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (fp8)  → 单次 **5.8966 ms** × 61 层 = **359.692 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **1.4741 ms** × 61 层 = **89.923 ms** |
| * MoE Communication | 31341.937 | 79.7% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=25,000,000,000B/s  → 单次 **256.9011 ms** × 61 层 = **15670.968 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=25,000,000,000B/s  → 单次 **256.9011 ms** × 61 层 = **15670.968 ms** |
| * MoE Compute | 6474.461 | 16.5% | `context_moe` (query_moe, compute): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **106.1387 ms** × 61 层 = **6474.461 ms** |
| **总计** | **39331.000** | **100%** | |

> 通信合计:31341.94 ms(79.7%)  — 计算合计:7989.06 ms(20.3%)  — 通信/计算 = 3.92×

## ISL=64000, `rtx_pro_6000` (SOL), BS=1, TTFT=100155.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 70.091 | 0.4% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.1490 ms** × 61 层 = **70.091 ms** |
| Logits + Other | 1.735 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.1607 ms** × 1 层 = **1.161 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.5745 ms** × 1 层 = **0.575 ms** |
| * Elementwise / Norm | 115.150 | 0.6% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.1490 ms** × 61 层 = **70.091 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.7387 ms** × 61 层 = **45.059 ms** |
| * GEMM | 303.822 | 1.7% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (nvfp4)  → 单次 **2.8186 ms** × 61 层 = **171.933 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (nvfp4)  → 单次 **1.4093 ms** × 61 层 = **85.966 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.7528 ms** × 61 层 = **45.922 ms** |
| * MoE Communication | 16323.925 | 88.9% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **133.8027 ms** × 61 层 = **8161.963 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **133.8027 ms** × 61 层 = **8161.963 ms** |
| * MoE Compute | 1547.396 | 8.4% | `context_moe` (query_moe, compute): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **25.3672 ms** × 61 层 = **1547.396 ms** |
| **总计** | **18362.119** | **100%** | |

> 通信合计:16323.93 ms(88.9%)  — 计算合计:2038.19 ms(11.1%)  — 通信/计算 = 8.01×

## ISL=64000, `ppu_m530` (SOL), BS=1, TTFT=75945.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 46.640 | 0.2% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.7646 ms** × 61 层 = **46.640 ms** |
| Logits + Other | 1.155 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.7723 ms** × 1 层 = **0.772 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.3823 ms** × 1 层 = **0.382 ms** |
| * Elementwise / Norm | 76.623 | 0.4% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.7646 ms** × 61 层 = **46.640 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.4915 ms** × 61 层 = **29.983 ms** |
| * GEMM | 612.618 | 2.8% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (nvfp4)  → 单次 **5.7405 ms** × 61 层 = **350.169 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (nvfp4)  → 单次 **2.8702 ms** × 61 层 = **175.084 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **1.4322 ms** × 61 层 = **87.364 ms** |
| * MoE Communication | 17629.839 | 81.9% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 58,720,256,000B on bw=400,000,000,000B/s  → 单次 **144.5069 ms** × 61 层 = **8814.920 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 58,720,256,000B on bw=400,000,000,000B/s  → 单次 **144.5069 ms** × 61 层 = **8814.920 ms** |
| * MoE Compute | 3151.520 | 14.6% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **51.6643 ms** × 61 层 = **3151.520 ms** |
| **总计** | **21518.394** | **100%** | |

> 通信合计:17629.84 ms(81.9%)  — 计算合计:3888.55 ms(18.1%)  — 通信/计算 = 4.53×

## ISL=64000, `ppu_m890l` (SOL), BS=1, TTFT=49734.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 32.922 | 0.3% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5397 ms** × 61 层 = **32.922 ms** |
| Logits + Other | 0.815 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **0.5452 ms** × 1 层 = **0.545 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2699 ms** × 1 层 = **0.270 ms** |
| * Elementwise / Norm | 54.086 | 0.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5397 ms** × 61 层 = **32.922 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **0.3470 ms** × 61 层 = **21.164 ms** |
| * GEMM | 392.797 | 3.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (nvfp4)  → 单次 **3.6796 ms** × 61 层 = **224.455 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (nvfp4)  → 单次 **1.8398 ms** × 61 层 = **112.228 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.9199 ms** × 61 层 = **56.114 ms** |
| * MoE Communication | 8814.920 | 77.9% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 58,720,256,000B on bw=800,000,000,000B/s  → 单次 **72.2534 ms** × 61 层 = **4407.460 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 58,720,256,000B on bw=800,000,000,000B/s  → 单次 **72.2534 ms** × 61 层 = **4407.460 ms** |
| * MoE Compute | 2020.099 | 17.9% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **33.1164 ms** × 61 层 = **2020.099 ms** |
| **总计** | **11315.640** | **100%** | |

> 通信合计:8814.92 ms(77.9%)  — 计算合计:2500.72 ms(22.1%)  — 通信/计算 = 3.52×

## ISL=64000, `rtx4090_48gb` (SOL), BS=1, TTFT=163556.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 111.047 | 0.3% | `context_attn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.8204 ms** × 61 层 = **111.047 ms** |
| Logits + Other | 2.749 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×129280×7168 (float16)  → 单次 **1.8389 ms** × 1 层 = **1.839 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.9102 ms** × 1 层 = **0.910 ms** |
| * Elementwise / Norm | 182.435 | 0.5% | `context_ffn_norm` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.8204 ms** × 61 层 = **111.047 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 1,179,648,000B  → 单次 **1.1703 ms** × 61 层 = **71.387 ms** |
| * GEMM | 845.457 | 2.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×6144×7168 (fp8)  → 单次 **8.5282 ms** × 61 层 = **520.221 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×3072 (fp8)  → 单次 **4.2641 ms** × 61 层 = **260.110 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **1.0676 ms** × 61 层 = **65.126 ms** |
| * MoE Communication | 27983.872 | 82.8% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=28,000,000,000B/s  → 单次 **229.3760 ms** × 61 层 = **13991.936 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=28,000,000,000B/s  → 单次 **229.3760 ms** × 61 层 = **13991.936 ms** |
| * MoE Compute | 4681.985 | 13.8% | `context_moe` (query_moe, compute): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **76.7539 ms** × 61 层 = **4681.985 ms** |
| **总计** | **33807.545** | **100%** | |

> 通信合计:27983.87 ms(82.8%)  — 计算合计:5823.67 ms(17.2%)  — 通信/计算 = 4.81×

## ISL=4000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=3570.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.316 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.74): mem-op 114,688,000B  → 单次 **0.0380 ms** × 61 层 = **2.316 ms** |
| Logits + Other | 0.586 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.5651 ms** × 1 层 = **0.565 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.68): mem-op 57,344,000B  → 单次 **0.0205 ms** × 1 层 = **0.020 ms** |
| * Elementwise / Norm | 3.870 | 0.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.74): mem-op 114,688,000B  → 单次 **0.0380 ms** × 61 层 = **2.316 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.71): mem-op 73,728,000B  → 单次 **0.0255 ms** × 61 层 = **1.554 ms** |
| * GEMM | 147.483 | 13.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×7168 (fp8)  → 单次 **1.4878 ms** × 61 层 = **90.759 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×3072 (fp8)  → 单次 **0.7439 ms** × 61 层 = **45.379 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.1860 ms** × 61 层 = **11.345 ms** |
| * MoE Communication | 145.102 | 13.0% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **1.1894 ms** × 61 层 = **72.551 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **1.1894 ms** × 61 层 = **72.551 ms** |
| * MoE Compute | 816.827 | 73.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **13.3906 ms** × 61 层 = **816.827 ms** |
| **总计** | **1116.182** | **100%** | |

> 通信合计:145.10 ms(13.0%)  — 计算合计:971.08 ms(87.0%)  — 通信/计算 = 0.15×

## ISL=4000, `h20` (EMPIRICAL), BS=1, TTFT=3570.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.316 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.74): mem-op 114,688,000B  → 单次 **0.0380 ms** × 61 层 = **2.316 ms** |
| Logits + Other | 0.586 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.5651 ms** × 1 层 = **0.565 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.68): mem-op 57,344,000B  → 单次 **0.0205 ms** × 1 层 = **0.020 ms** |
| * Elementwise / Norm | 3.870 | 0.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.74): mem-op 114,688,000B  → 单次 **0.0380 ms** × 61 层 = **2.316 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.71): mem-op 73,728,000B  → 单次 **0.0255 ms** × 61 层 = **1.554 ms** |
| * GEMM | 147.483 | 13.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×7168 (fp8)  → 单次 **1.4878 ms** × 61 层 = **90.759 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×3072 (fp8)  → 单次 **0.7439 ms** × 61 层 = **45.379 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.1860 ms** × 61 层 = **11.345 ms** |
| * MoE Communication | 145.102 | 13.0% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **1.1894 ms** × 61 层 = **72.551 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **1.1894 ms** × 61 层 = **72.551 ms** |
| * MoE Compute | 816.827 | 73.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **13.3906 ms** × 61 层 = **816.827 ms** |
| **总计** | **1116.182** | **100%** | |

> 通信合计:145.10 ms(13.0%)  — 计算合计:971.08 ms(87.0%)  — 通信/计算 = 0.15×

## ISL=4000, `gb300` (EMPIRICAL), BS=2, TTFT=3747.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.369 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.74): mem-op 229,376,000B  → 单次 **0.0388 ms** × 61 层 = **2.369 ms** |
| Logits + Other | 0.311 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×129280×7168 (float16)  → 单次 **0.2897 ms** × 1 层 = **0.290 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.69): mem-op 114,688,000B  → 单次 **0.0209 ms** × 1 层 = **0.021 ms** |
| * Elementwise / Norm | 3.958 | 0.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.74): mem-op 229,376,000B  → 单次 **0.0388 ms** × 61 层 = **2.369 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.71): mem-op 147,456,000B  → 单次 **0.0260 ms** × 61 层 = **1.588 ms** |
| * GEMM | 7.326 | 0.5% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×6144×7168 (nvfp4)  → 单次 **0.0587 ms** × 61 层 = **3.582 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×7168×3072 (nvfp4)  → 单次 **0.0344 ms** × 61 层 = **2.096 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×384×7168 (float16)  → 单次 **0.0270 ms** × 61 层 = **1.648 ms** |
| * MoE Communication | 1305.914 | 96.6% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **10.7042 ms** × 61 层 = **652.957 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **10.7042 ms** × 61 层 = **652.957 ms** |
| * MoE Compute | 32.237 | 2.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.5285 ms** × 61 层 = **32.237 ms** |
| **总计** | **1352.115** | **100%** | |

> 通信合计:1305.91 ms(96.6%)  — 计算合计:46.20 ms(3.4%)  — 通信/计算 = 28.27×

## ISL=4000, `gb200` (EMPIRICAL), BS=2, TTFT=3766.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.369 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.74): mem-op 229,376,000B  → 单次 **0.0388 ms** × 61 层 = **2.369 ms** |
| Logits + Other | 0.311 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×129280×7168 (float16)  → 单次 **0.2897 ms** × 1 层 = **0.290 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.69): mem-op 114,688,000B  → 单次 **0.0209 ms** × 1 层 = **0.021 ms** |
| * Elementwise / Norm | 3.958 | 0.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.74): mem-op 229,376,000B  → 单次 **0.0388 ms** × 61 层 = **2.369 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.71): mem-op 147,456,000B  → 单次 **0.0260 ms** × 61 层 = **1.588 ms** |
| * GEMM | 10.013 | 0.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×6144×7168 (nvfp4)  → 单次 **0.0881 ms** × 61 层 = **5.373 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×7168×3072 (nvfp4)  → 单次 **0.0490 ms** × 61 层 = **2.991 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×384×7168 (float16)  → 单次 **0.0270 ms** × 61 层 = **1.648 ms** |
| * MoE Communication | 1305.914 | 95.3% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **10.7042 ms** × 61 层 = **652.957 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **10.7042 ms** × 61 层 = **652.957 ms** |
| * MoE Compute | 48.356 | 3.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.7927 ms** × 61 层 = **48.356 ms** |
| **总计** | **1370.920** | **100%** | |

> 通信合计:1305.91 ms(95.3%)  — 计算合计:65.01 ms(4.7%)  — 通信/计算 = 20.09×

## ISL=4000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=3352.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.793 | 0.6% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.75): mem-op 114,688,000B  → 单次 **0.0458 ms** × 61 层 = **2.793 ms** |
| Logits + Other | 0.716 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.6917 ms** × 1 层 = **0.692 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.7): mem-op 57,344,000B  → 单次 **0.0244 ms** × 1 层 = **0.024 ms** |
| * Elementwise / Norm | 4.655 | 1.0% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.75): mem-op 114,688,000B  → 单次 **0.0458 ms** × 61 层 = **2.793 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.72): mem-op 73,728,000B  → 单次 **0.0305 ms** × 61 层 = **1.861 ms** |
| * GEMM | 22.365 | 4.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×7168 (fp8)  → 单次 **0.2225 ms** × 61 层 = **13.575 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×3072 (fp8)  → 单次 **0.1113 ms** × 61 层 = **6.787 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.0328 ms** × 61 层 = **2.003 ms** |
| * MoE Communication | 326.479 | 68.1% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 458,752,000B on bw=200,000,000,000B/s  → 单次 **2.6761 ms** × 61 层 = **163.239 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 458,752,000B on bw=200,000,000,000B/s  → 单次 **2.6761 ms** × 61 层 = **163.239 ms** |
| * MoE Compute | 122.173 | 25.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **2.0028 ms** × 61 层 = **122.173 ms** |
| **总计** | **479.181** | **100%** | |

> 通信合计:326.48 ms(68.1%)  — 计算合计:152.70 ms(31.9%)  — 通信/计算 = 2.14×

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=1, TTFT=1308.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1.276 | 1.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.69): mem-op 114,688,000B  → 单次 **0.0209 ms** × 61 层 = **1.276 ms** |
| Logits + Other | 0.302 | 0.3% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.2896 ms** × 1 层 = **0.290 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.6): mem-op 57,344,000B  → 单次 **0.0120 ms** × 1 层 = **0.012 ms** |
| * Elementwise / Norm | 2.162 | 2.0% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.69): mem-op 114,688,000B  → 单次 **0.0209 ms** × 61 层 = **1.276 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.63): mem-op 73,728,000B  → 单次 **0.0145 ms** × 61 层 = **0.886 ms** |
| * GEMM | 6.139 | 5.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×7168 (nvfp4)  → 单次 **0.0539 ms** × 61 层 = **3.290 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×3072 (nvfp4)  → 单次 **0.0295 ms** × 61 层 = **1.797 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.0172 ms** × 61 层 = **1.051 ms** |
| * MoE Communication | 72.551 | 66.4% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 458,752,000B on bw=900,000,000,000B/s  → 单次 **0.5947 ms** × 61 层 = **36.275 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 458,752,000B on bw=900,000,000,000B/s  → 单次 **0.5947 ms** × 61 层 = **36.275 ms** |
| * MoE Compute | 26.865 | 24.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.4404 ms** × 61 层 = **26.865 ms** |
| **总计** | **109.294** | **100%** | |

> 通信合计:72.55 ms(66.4%)  — 计算合计:36.74 ms(33.6%)  — 通信/计算 = 1.97×

## ISL=4000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=9406.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.690 | 0.3% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.78): mem-op 114,688,000B  → 单次 **0.1097 ms** × 61 层 = **6.690 ms** |
| Logits + Other | 1.780 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.7240 ms** × 1 层 = **1.724 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 57,344,000B  → 单次 **0.0563 ms** × 1 层 = **0.056 ms** |
| * Elementwise / Norm | 11.056 | 0.5% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.78): mem-op 114,688,000B  → 单次 **0.1097 ms** × 61 层 = **6.690 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 73,728,000B  → 单次 **0.0716 ms** × 61 层 = **4.366 ms** |
| * GEMM | 42.828 | 1.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×7168 (nvfp4)  → 单次 **0.4011 ms** × 61 层 = **24.467 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×3072 (nvfp4)  → 单次 **0.2005 ms** × 61 层 = **12.233 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.1005 ms** × 61 层 = **6.128 ms** |
| * MoE Communication | 1983.810 | 87.5% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **18.5837 ms** × 61 层 = **1133.606 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **13.9378 ms** × 61 层 = **850.204 ms** |
| * MoE Compute | 220.201 | 9.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **3.6099 ms** × 61 层 = **220.201 ms** |
| **总计** | **2266.365** | **100%** | |

> 通信合计:1983.81 ms(87.5%)  — 计算合计:282.55 ms(12.5%)  — 通信/计算 = 7.02×

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=3, TTFT=3884.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.462 | 1.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.76): mem-op 344,064,000B  → 单次 **0.0568 ms** × 61 层 = **3.462 ms** |
| Logits + Other | 0.320 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×129280×7168 (float16)  → 单次 **0.2897 ms** × 1 层 = **0.290 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.72): mem-op 172,032,000B  → 单次 **0.0299 ms** × 1 层 = **0.030 ms** |
| * Elementwise / Norm | 5.754 | 2.0% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.76): mem-op 344,064,000B  → 单次 **0.0568 ms** × 61 层 = **3.462 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.74): mem-op 221,184,000B  → 单次 **0.0376 ms** × 61 层 = **2.291 ms** |
| * GEMM | 11.754 | 4.0% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×6144×7168 (nvfp4)  → 单次 **0.1007 ms** × 61 层 = **6.140 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×7168×3072 (nvfp4)  → 单次 **0.0503 ms** × 61 层 = **3.070 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×384×7168 (float16)  → 单次 **0.0417 ms** × 61 层 = **2.544 ms** |
| * MoE Communication | 217.652 | 74.0% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 1,376,256,000B on bw=900,000,000,000B/s  → 单次 **1.7840 ms** × 61 层 = **108.826 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 1,376,256,000B on bw=900,000,000,000B/s  → 单次 **1.7840 ms** × 61 层 = **108.826 ms** |
| * MoE Compute | 55.264 | 18.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=96000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.9060 ms** × 61 层 = **55.264 ms** |
| **总计** | **294.206** | **100%** | |

> 通信合计:217.65 ms(74.0%)  — 计算合计:76.55 ms(26.0%)  — 通信/计算 = 2.84×

## ISL=4000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=3171.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.793 | 0.9% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.75): mem-op 114,688,000B  → 单次 **0.0458 ms** × 61 层 = **2.793 ms** |
| Logits + Other | 0.716 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.6917 ms** × 1 层 = **0.692 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.7): mem-op 57,344,000B  → 单次 **0.0244 ms** × 1 层 = **0.024 ms** |
| * Elementwise / Norm | 4.655 | 1.6% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.75): mem-op 114,688,000B  → 单次 **0.0458 ms** × 61 层 = **2.793 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.72): mem-op 73,728,000B  → 单次 **0.0305 ms** × 61 层 = **1.861 ms** |
| * GEMM | 22.375 | 7.5% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×7168 (fp8)  → 单次 **0.2227 ms** × 61 层 = **13.582 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×3072 (fp8)  → 单次 **0.1113 ms** × 61 层 = **6.791 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.0328 ms** × 61 层 = **2.003 ms** |
| * MoE Communication | 145.102 | 48.7% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **1.1894 ms** × 61 层 = **72.551 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **1.1894 ms** × 61 层 = **72.551 ms** |
| * MoE Compute | 122.235 | 41.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **2.0039 ms** × 61 层 = **122.235 ms** |
| **总计** | **297.876** | **100%** | |

> 通信合计:145.10 ms(48.7%)  — 计算合计:152.77 ms(51.3%)  — 通信/计算 = 0.95×

## ISL=4000, `mi355x` (EMPIRICAL), BS=3, TTFT=4018.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.462 | 0.8% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.76): mem-op 344,064,000B  → 单次 **0.0568 ms** × 61 层 = **3.462 ms** |
| Logits + Other | 0.320 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×129280×7168 (float16)  → 单次 **0.2897 ms** × 1 层 = **0.290 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.72): mem-op 172,032,000B  → 单次 **0.0299 ms** × 1 层 = **0.030 ms** |
| * Elementwise / Norm | 5.754 | 1.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.76): mem-op 344,064,000B  → 单次 **0.0568 ms** × 61 层 = **3.462 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.74): mem-op 221,184,000B  → 单次 **0.0376 ms** × 61 层 = **2.291 ms** |
| * GEMM | 14.316 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×6144×7168 (nvfp4)  → 单次 **0.1313 ms** × 61 层 = **8.007 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×7168×3072 (nvfp4)  → 单次 **0.0656 ms** × 61 层 = **4.003 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×384×7168 (float16)  → 单次 **0.0378 ms** × 61 层 = **2.307 ms** |
| * MoE Communication | 331.615 | 77.6% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 1,376,256,000B on bw=5.375e+11B/s  → 单次 **2.8005 ms** × 61 层 = **170.832 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 1,376,256,000B on bw=5.375e+11B/s  → 单次 **2.6358 ms** × 61 层 = **160.783 ms** |
| * MoE Compute | 72.059 | 16.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=96000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **1.1813 ms** × 61 层 = **72.059 ms** |
| **总计** | **427.525** | **100%** | |

> 通信合计:331.61 ms(77.6%)  — 计算合计:95.91 ms(22.4%)  — 通信/计算 = 3.46×

## ISL=4000, `mi308x` (EMPIRICAL), BS=1, TTFT=2712.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1.833 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.72): mem-op 114,688,000B  → 单次 **0.0300 ms** × 61 层 = **1.833 ms** |
| Logits + Other | 0.454 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.4372 ms** × 1 层 = **0.437 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.65): mem-op 57,344,000B  → 单次 **0.0165 ms** × 1 层 = **0.017 ms** |
| * Elementwise / Norm | 3.077 | 0.4% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.72): mem-op 114,688,000B  → 单次 **0.0300 ms** × 61 层 = **1.833 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.68): mem-op 73,728,000B  → 单次 **0.0204 ms** × 61 层 = **1.244 ms** |
| * GEMM | 107.524 | 12.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×7168 (fp8)  → 单次 **1.0847 ms** × 61 层 = **66.169 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×3072 (fp8)  → 单次 **0.5424 ms** × 61 层 = **33.084 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.1356 ms** × 61 层 = **8.271 ms** |
| * MoE Communication | 132.621 | 15.8% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 458,752,000B on bw=4.480e+11B/s  → 单次 **1.1200 ms** × 61 层 = **68.320 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 458,752,000B on bw=4.480e+11B/s  → 单次 **1.0541 ms** × 61 层 = **64.301 ms** |
| * MoE Compute | 595.519 | 70.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **9.7626 ms** × 61 层 = **595.519 ms** |
| **总计** | **841.028** | **100%** | |

> 通信合计:132.62 ms(15.8%)  — 计算合计:708.41 ms(84.2%)  — 通信/计算 = 0.19×

## ISL=4000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=6397.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.649 | 1.4% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.77): mem-op 114,688,000B  → 单次 **0.0926 ms** × 61 层 = **5.649 ms** |
| Logits + Other | 1.496 | 0.4% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.4481 ms** × 1 层 = **1.448 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 57,344,000B  → 单次 **0.0478 ms** × 1 层 = **0.048 ms** |
| * Elementwise / Norm | 9.345 | 2.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.77): mem-op 114,688,000B  → 单次 **0.0926 ms** × 61 层 = **5.649 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 73,728,000B  → 单次 **0.0606 ms** × 61 层 = **3.697 ms** |
| * GEMM | 29.136 | 7.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×7168 (nvfp4)  → 单次 **0.2753 ms** × 61 层 = **16.790 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×3072 (nvfp4)  → 单次 **0.1376 ms** × 61 层 = **8.395 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.0648 ms** × 61 层 = **3.951 ms** |
| * MoE Communication | 169.755 | 42.4% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 4-way, 229,376,000B on bw=1.500e+11B/s  → 单次 **1.4336 ms** × 61 层 = **87.450 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 4-way, 229,376,000B on bw=1.500e+11B/s  → 单次 **1.3493 ms** × 61 层 = **82.306 ms** |
| * MoE Compute | 185.154 | 46.2% | `context_moe` (query_moe, memory, empirical ÷0.8): MoE tok=16000·topk=6, H=7168, I=3072, E=384/EP=4  → 单次 **3.0353 ms** × 61 层 = **185.154 ms** |
| **总计** | **400.535** | **100%** | |

> 通信合计:169.76 ms(42.4%)  — 计算合计:230.78 ms(57.6%)  — 通信/计算 = 0.74×

## ISL=4000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=2300.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.005 | 0.7% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.73): mem-op 114,688,000B  → 单次 **0.0329 ms** × 61 层 = **2.005 ms** |
| Logits + Other | 0.501 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.4827 ms** × 1 层 = **0.483 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.67): mem-op 57,344,000B  → 单次 **0.0179 ms** × 1 层 = **0.018 ms** |
| * Elementwise / Norm | 3.359 | 1.1% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.73): mem-op 114,688,000B  → 单次 **0.0329 ms** × 61 层 = **2.005 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.69): mem-op 73,728,000B  → 单次 **0.0222 ms** × 61 层 = **1.354 ms** |
| * GEMM | 22.375 | 7.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×7168 (fp8)  → 单次 **0.2227 ms** × 61 层 = **13.582 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×3072 (fp8)  → 单次 **0.1113 ms** × 61 层 = **6.791 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.0328 ms** × 61 层 = **2.003 ms** |
| * MoE Communication | 145.102 | 49.1% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **1.1894 ms** × 61 层 = **72.551 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **1.1894 ms** × 61 层 = **72.551 ms** |
| * MoE Compute | 122.235 | 41.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **2.0039 ms** × 61 层 = **122.235 ms** |
| **总计** | **295.576** | **100%** | |

> 通信合计:145.10 ms(49.1%)  — 计算合计:150.47 ms(50.9%)  — 通信/计算 = 0.96×

## ISL=4000, `l20` (EMPIRICAL), BS=1, TTFT=15576.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 10.304 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 114,688,000B  → 单次 **0.1689 ms** × 61 层 = **10.304 ms** |
| Logits + Other | 2.768 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **2.6818 ms** × 1 层 = **2.682 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 57,344,000B  → 单次 **0.0860 ms** × 1 层 = **0.086 ms** |
| * Elementwise / Norm | 16.994 | 0.4% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 114,688,000B  → 单次 **0.1689 ms** × 61 层 = **10.304 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 73,728,000B  → 单次 **0.1097 ms** × 61 层 = **6.690 ms** |
| * GEMM | 91.328 | 2.1% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×7168 (fp8)  → 单次 **0.9213 ms** × 61 层 = **56.202 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×3072 (fp8)  → 单次 **0.4607 ms** × 61 层 = **28.101 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.1152 ms** × 61 层 = **7.025 ms** |
| * MoE Communication | 3808.916 | 85.9% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 458,752,000B on bw=25,000,000,000B/s  → 单次 **35.6807 ms** × 61 层 = **2176.523 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 458,752,000B on bw=25,000,000,000B/s  → 单次 **26.7605 ms** × 61 层 = **1632.393 ms** |
| * MoE Compute | 505.817 | 11.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **8.2921 ms** × 61 层 = **505.817 ms** |
| **总计** | **4436.128** | **100%** | |

> 通信合计:3808.92 ms(85.9%)  — 计算合计:627.21 ms(14.1%)  — 通信/计算 = 6.07×

## ISL=4000, `rtx4090` (EMPIRICAL), BS=1, TTFT=13407.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.859 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.78): mem-op 114,688,000B  → 单次 **0.1452 ms** × 61 层 = **8.859 ms** |
| Logits + Other | 2.373 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **2.2986 ms** × 1 层 = **2.299 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 57,344,000B  → 单次 **0.0741 ms** × 1 层 = **0.074 ms** |
| * Elementwise / Norm | 14.619 | 0.4% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.78): mem-op 114,688,000B  → 单次 **0.1452 ms** × 61 层 = **8.859 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 73,728,000B  → 单次 **0.0944 ms** × 61 层 = **5.760 ms** |
| * GEMM | 66.051 | 1.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×7168 (fp8)  → 单次 **0.6663 ms** × 61 层 = **40.642 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×3072 (fp8)  → 单次 **0.3331 ms** × 61 层 = **20.321 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.0834 ms** × 61 层 = **5.088 ms** |
| * MoE Communication | 3400.818 | 88.1% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 458,752,000B on bw=28,000,000,000B/s  → 单次 **31.8578 ms** × 61 层 = **1943.324 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 458,752,000B on bw=28,000,000,000B/s  → 单次 **23.8933 ms** × 61 层 = **1457.493 ms** |
| * MoE Compute | 365.780 | 9.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **5.9964 ms** × 61 层 = **365.780 ms** |
| **总计** | **3858.499** | **100%** | |

> 通信合计:3400.82 ms(88.1%)  — 计算合计:457.68 ms(11.9%)  — 通信/计算 = 7.43×

## ISL=4000, `ppu_m890l` (EMPIRICAL), BS=1, TTFT=3753.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.755 | 0.3% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.75): mem-op 114,688,000B  → 单次 **0.0452 ms** × 61 层 = **2.755 ms** |
| Logits + Other | 0.706 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.6815 ms** × 1 层 = **0.681 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.7): mem-op 57,344,000B  → 单次 **0.0241 ms** × 1 层 = **0.024 ms** |
| * Elementwise / Norm | 4.592 | 0.5% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.75): mem-op 114,688,000B  → 单次 **0.0452 ms** × 61 层 = **2.755 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.72): mem-op 73,728,000B  → 单次 **0.0301 ms** × 61 层 = **1.836 ms** |
| * GEMM | 30.687 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×7168 (nvfp4)  → 单次 **0.2875 ms** × 61 层 = **17.536 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×3072 (nvfp4)  → 单次 **0.1437 ms** × 61 层 = **8.768 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.0719 ms** × 61 层 = **4.384 ms** |
| * MoE Communication | 734.577 | 78.9% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 3,670,016,000B on bw=800,000,000,000B/s  → 单次 **6.0211 ms** × 61 层 = **367.288 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 3,670,016,000B on bw=800,000,000,000B/s  → 单次 **6.0211 ms** × 61 层 = **367.288 ms** |
| * MoE Compute | 157.820 | 16.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **2.5872 ms** × 61 层 = **157.820 ms** |
| **总计** | **931.136** | **100%** | |

> 通信合计:734.58 ms(78.9%)  — 计算合计:196.56 ms(21.1%)  — 通信/计算 = 3.74×

## ISL=4000, `ppu_m890p` (EMPIRICAL), BS=1, TTFT=3738.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.755 | 0.3% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.75): mem-op 114,688,000B  → 单次 **0.0452 ms** × 61 层 = **2.755 ms** |
| Logits + Other | 0.706 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.6815 ms** × 1 层 = **0.681 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.7): mem-op 57,344,000B  → 单次 **0.0241 ms** × 1 层 = **0.024 ms** |
| * Elementwise / Norm | 4.592 | 0.5% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.75): mem-op 114,688,000B  → 单次 **0.0452 ms** × 61 层 = **2.755 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.72): mem-op 73,728,000B  → 单次 **0.0301 ms** × 61 层 = **1.836 ms** |
| * GEMM | 28.321 | 3.1% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×7168 (nvfp4)  → 单次 **0.2653 ms** × 61 层 = **16.183 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×3072 (nvfp4)  → 单次 **0.1327 ms** × 61 层 = **8.092 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.0663 ms** × 61 层 = **4.046 ms** |
| * MoE Communication | 734.577 | 80.1% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 3,670,016,000B on bw=800,000,000,000B/s  → 单次 **6.0211 ms** × 61 层 = **367.288 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 3,670,016,000B on bw=800,000,000,000B/s  → 单次 **6.0211 ms** × 61 层 = **367.288 ms** |
| * MoE Compute | 145.651 | 15.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **2.3877 ms** × 61 层 = **145.651 ms** |
| **总计** | **916.601** | **100%** | |

> 通信合计:734.58 ms(80.1%)  — 计算合计:182.02 ms(19.9%)  — 通信/计算 = 4.04×

## ISL=4000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=13407.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.859 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.78): mem-op 114,688,000B  → 单次 **0.1452 ms** × 61 层 = **8.859 ms** |
| Logits + Other | 2.373 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **2.2986 ms** × 1 层 = **2.299 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 57,344,000B  → 单次 **0.0741 ms** × 1 层 = **0.074 ms** |
| * Elementwise / Norm | 14.619 | 0.4% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.78): mem-op 114,688,000B  → 单次 **0.1452 ms** × 61 层 = **8.859 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 73,728,000B  → 单次 **0.0944 ms** × 61 层 = **5.760 ms** |
| * GEMM | 66.051 | 1.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×7168 (fp8)  → 单次 **0.6663 ms** × 61 层 = **40.642 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×3072 (fp8)  → 单次 **0.3331 ms** × 61 层 = **20.321 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.0834 ms** × 61 层 = **5.088 ms** |
| * MoE Communication | 3400.818 | 88.1% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 458,752,000B on bw=28,000,000,000B/s  → 单次 **31.8578 ms** × 61 层 = **1943.324 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 458,752,000B on bw=28,000,000,000B/s  → 单次 **23.8933 ms** × 61 层 = **1457.493 ms** |
| * MoE Compute | 365.780 | 9.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **5.9964 ms** × 61 层 = **365.780 ms** |
| **总计** | **3858.499** | **100%** | |

> 通信合计:3400.82 ms(88.1%)  — 计算合计:457.68 ms(11.9%)  — 通信/计算 = 7.43×

## ISL=4000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=8153.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.659 | 0.3% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.77): mem-op 114,688,000B  → 单次 **0.0928 ms** × 61 层 = **5.659 ms** |
| Logits + Other | 1.499 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.4509 ms** × 1 层 = **1.451 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 57,344,000B  → 单次 **0.0479 ms** × 1 层 = **0.048 ms** |
| * Elementwise / Norm | 9.362 | 0.4% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.77): mem-op 114,688,000B  → 单次 **0.0928 ms** × 61 层 = **5.659 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 73,728,000B  → 单次 **0.0607 ms** × 61 层 = **3.703 ms** |
| * GEMM | 23.736 | 1.1% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×7168 (nvfp4)  → 单次 **0.2202 ms** × 61 层 = **13.432 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×3072 (nvfp4)  → 单次 **0.1101 ms** × 61 层 = **6.716 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.0588 ms** × 61 层 = **3.588 ms** |
| * MoE Communication | 1983.810 | 92.5% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **18.5837 ms** × 61 层 = **1133.606 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **13.9378 ms** × 61 层 = **850.204 ms** |
| * MoE Compute | 120.890 | 5.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **1.9818 ms** × 61 层 = **120.890 ms** |
| **总计** | **2144.956** | **100%** | |

> 通信合计:1983.81 ms(92.5%)  — 计算合计:161.15 ms(7.5%)  — 通信/计算 = 12.31×

## ISL=4000, `rtx5090` (EMPIRICAL), BS=1, TTFT=7501.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.041 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.77): mem-op 114,688,000B  → 单次 **0.0826 ms** × 61 层 = **5.041 ms** |
| Logits + Other | 1.330 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.2872 ms** × 1 层 = **1.287 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 57,344,000B  → 单次 **0.0428 ms** × 1 层 = **0.043 ms** |
| * Elementwise / Norm | 8.348 | 0.4% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.77): mem-op 114,688,000B  → 单次 **0.0826 ms** × 61 层 = **5.041 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 73,728,000B  → 单次 **0.0542 ms** × 61 层 = **3.306 ms** |
| * GEMM | 28.022 | 1.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×7168 (nvfp4)  → 单次 **0.2625 ms** × 61 层 = **16.010 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×3072 (nvfp4)  → 单次 **0.1312 ms** × 61 层 = **8.005 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.0657 ms** × 61 层 = **4.007 ms** |
| * MoE Communication | 1983.810 | 91.4% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **18.5837 ms** × 61 层 = **1133.606 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 458,752,000B on bw=48,000,000,000B/s  → 单次 **13.9378 ms** × 61 层 = **850.204 ms** |
| * MoE Compute | 144.089 | 6.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **2.3621 ms** × 61 层 = **144.089 ms** |
| **总计** | **2170.640** | **100%** | |

> 通信合计:1983.81 ms(91.4%)  — 计算合计:186.83 ms(8.6%)  — 通信/计算 = 10.62×

## ISL=4000, `ppu_m530` (EMPIRICAL), BS=1, TTFT=5772.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.827 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.76): mem-op 114,688,000B  → 单次 **0.0627 ms** × 61 层 = **3.827 ms** |
| Logits + Other | 0.998 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.9654 ms** × 1 层 = **0.965 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.73): mem-op 57,344,000B  → 单次 **0.0329 ms** × 1 层 = **0.033 ms** |
| * Elementwise / Norm | 6.352 | 0.4% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.76): mem-op 114,688,000B  → 单次 **0.0627 ms** × 61 层 = **3.827 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.74): mem-op 73,728,000B  → 单次 **0.0414 ms** × 61 层 = **2.525 ms** |
| * GEMM | 47.861 | 2.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×6144×7168 (nvfp4)  → 单次 **0.4485 ms** × 61 层 = **27.357 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×3072 (nvfp4)  → 单次 **0.2242 ms** × 61 层 = **13.678 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.1119 ms** × 61 层 = **6.825 ms** |
| * MoE Communication | 1469.153 | 82.8% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 3,670,016,000B on bw=400,000,000,000B/s  → 单次 **12.0422 ms** × 61 层 = **734.577 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 3,670,016,000B on bw=400,000,000,000B/s  → 单次 **12.0422 ms** × 61 层 = **734.577 ms** |
| * MoE Compute | 246.212 | 13.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **4.0363 ms** × 61 层 = **246.212 ms** |
| **总计** | **1774.404** | **100%** | |

> 通信合计:1469.15 ms(82.8%)  — 计算合计:305.25 ms(17.2%)  — 通信/计算 = 4.81×

## ISL=32000, `h20` (EMPIRICAL), BS=1, TTFT=34086.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.246 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2827 ms** × 61 层 = **17.246 ms** |
| Logits + Other | 0.708 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.5651 ms** × 1 层 = **0.565 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1429 ms** × 1 层 = **0.143 ms** |
| * Elementwise / Norm | 28.399 | 0.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2827 ms** × 61 层 = **17.246 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 589,824,000B  → 单次 **0.1828 ms** × 61 层 = **11.152 ms** |
| * GEMM | 1179.861 | 13.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (fp8)  → 单次 **11.9028 ms** × 61 层 = **726.068 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (fp8)  → 单次 **5.9514 ms** × 61 层 = **363.034 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **1.4878 ms** × 61 层 = **90.759 ms** |
| * MoE Communication | 1160.812 | 13.0% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms** |
| * MoE Compute | 6534.612 | 73.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **107.1248 ms** × 61 层 = **6534.612 ms** |
| **总计** | **8921.638** | **100%** | |

> 通信合计:1160.81 ms(13.0%)  — 计算合计:7760.83 ms(87.0%)  — 通信/计算 = 0.15×

## ISL=32000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=34086.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.246 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2827 ms** × 61 层 = **17.246 ms** |
| Logits + Other | 0.708 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.5651 ms** × 1 层 = **0.565 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1429 ms** × 1 层 = **0.143 ms** |
| * Elementwise / Norm | 28.399 | 0.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2827 ms** × 61 层 = **17.246 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 589,824,000B  → 单次 **0.1828 ms** × 61 层 = **11.152 ms** |
| * GEMM | 1179.861 | 13.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (fp8)  → 单次 **11.9028 ms** × 61 层 = **726.068 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (fp8)  → 单次 **5.9514 ms** × 61 层 = **363.034 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **1.4878 ms** × 61 层 = **90.759 ms** |
| * MoE Communication | 1160.812 | 13.0% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms** |
| * MoE Compute | 6534.612 | 73.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **107.1248 ms** × 61 层 = **6534.612 ms** |
| **总计** | **8921.638** | **100%** | |

> 通信合计:1160.81 ms(13.0%)  — 计算合计:7760.83 ms(87.0%)  — 通信/计算 = 0.15×

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=1, TTFT=13660.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.928 | 1.1% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 61 层 = **8.928 ms** |
| Logits + Other | 0.364 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.2896 ms** × 1 层 = **0.290 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 14.733 | 1.9% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 61 层 = **8.928 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 589,824,000B  → 单次 **0.0952 ms** × 61 层 = **5.805 ms** |
| * GEMM | 30.532 | 3.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (nvfp4)  → 单次 **0.2684 ms** × 61 层 = **16.375 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (nvfp4)  → 单次 **0.1342 ms** × 61 层 = **8.187 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.0979 ms** × 61 层 = **5.970 ms** |
| * MoE Communication | 580.406 | 74.2% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 3,670,016,000B on bw=900,000,000,000B/s  → 单次 **4.7574 ms** × 61 层 = **290.203 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 3,670,016,000B on bw=900,000,000,000B/s  → 单次 **4.7574 ms** × 61 层 = **290.203 ms** |
| * MoE Compute | 147.371 | 18.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **2.4159 ms** × 61 层 = **147.371 ms** |
| **总计** | **782.334** | **100%** | |

> 通信合计:580.41 ms(74.2%)  — 计算合计:201.93 ms(25.8%)  — 通信/计算 = 2.87×

## ISL=32000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=94768.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 52.236 | 0.3% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.8563 ms** × 61 层 = **52.236 ms** |
| Logits + Other | 2.154 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.7240 ms** × 1 层 = **1.724 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.4297 ms** × 1 层 = **0.430 ms** |
| * Elementwise / Norm | 85.882 | 0.5% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.8563 ms** × 61 层 = **52.236 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 589,824,000B  → 单次 **0.5516 ms** × 61 层 = **33.646 ms** |
| * GEMM | 342.624 | 1.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (nvfp4)  → 单次 **3.2088 ms** × 61 层 = **195.734 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (nvfp4)  → 单次 **1.6044 ms** × 61 层 = **97.867 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.8037 ms** × 61 层 = **49.023 ms** |
| * MoE Communication | 15870.483 | 87.6% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **148.6696 ms** × 61 层 = **9068.847 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **111.5022 ms** × 61 层 = **6801.636 ms** |
| * MoE Compute | 1761.608 | 9.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **28.8788 ms** × 61 层 = **1761.608 ms** |
| **总计** | **18114.987** | **100%** | |

> 通信合计:15870.48 ms(87.6%)  — 计算合计:2244.50 ms(12.4%)  — 通信/计算 = 7.07×

## ISL=32000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=133204.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 69.587 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **1.1408 ms** × 61 层 = **69.587 ms** |
| Logits + Other | 2.871 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **2.2986 ms** × 1 层 = **2.299 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 458,752,000B  → 单次 **0.5719 ms** × 1 层 = **0.572 ms** |
| * Elementwise / Norm | 114.388 | 0.4% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **1.1408 ms** × 61 层 = **69.587 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 589,824,000B  → 单次 **0.7344 ms** × 61 层 = **44.800 ms** |
| * GEMM | 528.411 | 1.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (fp8)  → 单次 **5.3301 ms** × 61 层 = **325.138 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (fp8)  → 单次 **2.6651 ms** × 61 层 = **162.569 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.6673 ms** × 61 层 = **40.704 ms** |
| * MoE Communication | 27206.542 | 88.2% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 3,670,016,000B on bw=28,000,000,000B/s  → 单次 **254.8622 ms** × 61 层 = **15546.596 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 3,670,016,000B on bw=28,000,000,000B/s  → 单次 **191.1467 ms** × 61 层 = **11659.947 ms** |
| * MoE Compute | 2926.241 | 9.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **47.9712 ms** × 61 层 = **2926.241 ms** |
| **总计** | **30848.039** | **100%** | |

> 通信合计:27206.54 ms(88.2%)  — 计算合计:3641.50 ms(11.8%)  — 通信/计算 = 7.47×

## ISL=32000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=67306.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 43.908 | 1.5% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.7198 ms** × 61 层 = **43.908 ms** |
| Logits + Other | 1.810 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.4481 ms** × 1 层 = **1.448 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.3614 ms** × 1 层 = **0.361 ms** |
| * Elementwise / Norm | 72.200 | 2.5% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.7198 ms** × 61 层 = **43.908 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 589,824,000B  → 单次 **0.4638 ms** × 61 层 = **28.292 ms** |
| * GEMM | 233.089 | 8.0% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (nvfp4)  → 单次 **2.2020 ms** × 61 层 = **134.323 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (nvfp4)  → 单次 **1.1010 ms** × 61 层 = **67.161 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.5181 ms** × 61 层 = **31.605 ms** |
| * MoE Communication | 1358.041 | 46.5% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 4-way, 1,835,008,000B on bw=1.500e+11B/s  → 单次 **11.4688 ms** × 61 层 = **699.597 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 4-way, 1,835,008,000B on bw=1.500e+11B/s  → 单次 **10.7942 ms** × 61 层 = **658.444 ms** |
| * MoE Compute | 1208.903 | 41.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=6, H=7168, I=3072, E=384/EP=4  → 单次 **19.8181 ms** × 61 层 = **1208.903 ms** |
| **总计** | **2917.950** | **100%** | |

> 通信合计:1358.04 ms(46.5%)  — 计算合计:1559.91 ms(53.5%)  — 通信/计算 = 0.87×

## ISL=32000, `gb300` (EMPIRICAL), BS=1, TTFT=18281.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.928 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 61 层 = **8.928 ms** |
| Logits + Other | 0.364 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.2896 ms** × 1 层 = **0.290 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 14.733 | 0.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 61 层 = **8.928 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 589,824,000B  → 单次 **0.0952 ms** × 61 层 = **5.805 ms** |
| * GEMM | 26.865 | 0.5% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (nvfp4)  → 单次 **0.2349 ms** × 61 层 = **14.328 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (nvfp4)  → 单次 **0.1174 ms** × 61 层 = **7.164 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.0881 ms** × 61 层 = **5.373 ms** |
| * MoE Communication | 5223.656 | 96.7% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **42.8169 ms** × 61 层 = **2611.828 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **42.8169 ms** × 61 层 = **2611.828 ms** |
| * MoE Compute | 128.950 | 2.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **2.1139 ms** × 61 层 = **128.950 ms** |
| **总计** | **5403.495** | **100%** | |

> 通信合计:5223.66 ms(96.7%)  — 计算合计:179.84 ms(3.3%)  — 通信/计算 = 29.05×

## ISL=32000, `mi308x` (EMPIRICAL), BS=1, TTFT=26188.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.383 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2194 ms** × 61 层 = **13.383 ms** |
| Logits + Other | 0.548 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.4372 ms** × 1 层 = **0.437 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1112 ms** × 1 层 = **0.111 ms** |
| * Elementwise / Norm | 22.052 | 0.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2194 ms** × 61 层 = **13.383 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 589,824,000B  → 单次 **0.1421 ms** × 61 层 = **8.669 ms** |
| * GEMM | 860.194 | 12.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (fp8)  → 单次 **8.6779 ms** × 61 层 = **529.350 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (fp8)  → 单次 **4.3389 ms** × 61 层 = **264.675 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **1.0847 ms** × 61 层 = **66.169 ms** |
| * MoE Communication | 1060.969 | 15.8% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 3,670,016,000B on bw=4.480e+11B/s  → 单次 **8.9600 ms** × 61 层 = **546.560 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 3,670,016,000B on bw=4.480e+11B/s  → 单次 **8.4329 ms** × 61 层 = **514.409 ms** |
| * MoE Compute | 4764.151 | 70.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **78.1008 ms** × 61 层 = **4764.151 ms** |
| **总计** | **6721.297** | **100%** | |

> 通信合计:1060.97 ms(15.8%)  — 计算合计:5660.33 ms(84.2%)  — 通信/计算 = 0.19×

## ISL=32000, `gb200` (EMPIRICAL), BS=1, TTFT=18356.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.928 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 61 层 = **8.928 ms** |
| Logits + Other | 0.364 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.2896 ms** × 1 层 = **0.290 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 14.733 | 0.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 61 层 = **8.928 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 589,824,000B  → 单次 **0.0952 ms** × 61 层 = **5.805 ms** |
| * GEMM | 37.610 | 0.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (nvfp4)  → 单次 **0.3523 ms** × 61 层 = **21.492 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (nvfp4)  → 单次 **0.1762 ms** × 61 层 = **10.746 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.0881 ms** × 61 层 = **5.373 ms** |
| * MoE Communication | 5223.656 | 95.3% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **42.8169 ms** × 61 层 = **2611.828 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **42.8169 ms** × 61 层 = **2611.828 ms** |
| * MoE Compute | 193.425 | 3.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **3.1709 ms** × 61 层 = **193.425 ms** |
| **总计** | **5478.716** | **100%** | |

> 通信合计:5223.66 ms(95.3%)  — 计算合计:255.06 ms(4.7%)  — 通信/计算 = 20.48×

## ISL=32000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=33170.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.066 | 0.9% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3454 ms** × 61 层 = **21.066 ms** |
| Logits + Other | 0.866 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.6917 ms** × 1 层 = **0.692 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.1742 ms** × 1 层 = **0.174 ms** |
| * Elementwise / Norm | 34.675 | 1.5% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3454 ms** × 61 层 = **21.066 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 589,824,000B  → 单次 **0.2231 ms** × 61 层 = **13.608 ms** |
| * GEMM | 176.562 | 7.4% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (fp8)  → 单次 **1.7812 ms** × 61 层 = **108.653 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (fp8)  → 单次 **0.8906 ms** × 61 层 = **54.327 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.2227 ms** × 61 层 = **13.582 ms** |
| * MoE Communication | 1160.812 | 48.9% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms** |
| * MoE Compute | 977.879 | 41.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **16.0308 ms** × 61 层 = **977.879 ms** |
| **总计** | **2371.860** | **100%** | |

> 通信合计:1160.81 ms(48.9%)  — 计算合计:1211.05 ms(51.1%)  — 通信/计算 = 0.96×

## ISL=32000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=34621.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.066 | 0.6% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3454 ms** × 61 层 = **21.066 ms** |
| Logits + Other | 0.866 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.6917 ms** × 1 层 = **0.692 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.1742 ms** × 1 层 = **0.174 ms** |
| * Elementwise / Norm | 34.675 | 0.9% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3454 ms** × 61 层 = **21.066 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 589,824,000B  → 单次 **0.2231 ms** × 61 层 = **13.608 ms** |
| * GEMM | 176.479 | 4.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (fp8)  → 单次 **1.7803 ms** × 61 层 = **108.598 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (fp8)  → 单次 **0.8902 ms** × 61 层 = **54.299 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.2227 ms** × 61 层 = **13.582 ms** |
| * MoE Communication | 2611.828 | 68.3% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 3,670,016,000B on bw=200,000,000,000B/s  → 单次 **21.4084 ms** × 61 层 = **1305.914 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 3,670,016,000B on bw=200,000,000,000B/s  → 单次 **21.4084 ms** × 61 层 = **1305.914 ms** |
| * MoE Compute | 977.385 | 25.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **16.0227 ms** × 61 层 = **977.385 ms** |
| **总计** | **3822.299** | **100%** | |

> 通信合计:2611.83 ms(68.3%)  — 计算合计:1210.47 ms(31.7%)  — 通信/计算 = 2.16×

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=1, TTFT=13738.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.928 | 1.0% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 61 层 = **8.928 ms** |
| Logits + Other | 0.364 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.2896 ms** × 1 层 = **0.290 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 14.733 | 1.7% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 61 层 = **8.928 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 589,824,000B  → 单次 **0.0952 ms** × 61 层 = **5.805 ms** |
| * GEMM | 41.789 | 4.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (nvfp4)  → 单次 **0.3915 ms** × 61 层 = **23.880 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (nvfp4)  → 单次 **0.1957 ms** × 61 层 = **11.940 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.0979 ms** × 61 层 = **5.970 ms** |
| * MoE Communication | 580.406 | 67.4% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 3,670,016,000B on bw=900,000,000,000B/s  → 单次 **4.7574 ms** × 61 层 = **290.203 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 3,670,016,000B on bw=900,000,000,000B/s  → 单次 **4.7574 ms** × 61 层 = **290.203 ms** |
| * MoE Compute | 214.916 | 25.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **3.5232 ms** × 61 层 = **214.916 ms** |
| **总计** | **861.137** | **100%** | |

> 通信合计:580.41 ms(67.4%)  — 计算合计:280.73 ms(32.6%)  — 通信/计算 = 2.07×

## ISL=32000, `rtx5090` (EMPIRICAL), BS=1, TTFT=74586.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 39.049 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.6402 ms** × 61 层 = **39.049 ms** |
| Logits + Other | 1.609 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.2872 ms** × 1 层 = **1.287 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.3216 ms** × 1 层 = **0.322 ms** |
| * Elementwise / Norm | 64.218 | 0.4% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.6402 ms** × 61 层 = **39.049 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 589,824,000B  → 单次 **0.4126 ms** × 61 层 = **25.169 ms** |
| * GEMM | 224.176 | 1.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (nvfp4)  → 单次 **2.0997 ms** × 61 层 = **128.079 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (nvfp4)  → 单次 **1.0498 ms** × 61 层 = **64.039 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.5255 ms** × 61 层 = **32.058 ms** |
| * MoE Communication | 15870.483 | 91.5% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **148.6696 ms** × 61 层 = **9068.847 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **111.5022 ms** × 61 层 = **6801.636 ms** |
| * MoE Compute | 1152.709 | 6.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **18.8969 ms** × 61 层 = **1152.709 ms** |
| **总计** | **17352.244** | **100%** | |

> 通信合计:15870.48 ms(91.5%)  — 计算合计:1481.76 ms(8.5%)  — 通信/计算 = 10.71×

## ISL=32000, `rtx4090` (EMPIRICAL), BS=1, TTFT=133204.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 69.587 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **1.1408 ms** × 61 层 = **69.587 ms** |
| Logits + Other | 2.871 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **2.2986 ms** × 1 层 = **2.299 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 458,752,000B  → 单次 **0.5719 ms** × 1 层 = **0.572 ms** |
| * Elementwise / Norm | 114.388 | 0.4% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **1.1408 ms** × 61 层 = **69.587 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 589,824,000B  → 单次 **0.7344 ms** × 61 层 = **44.800 ms** |
| * GEMM | 528.411 | 1.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (fp8)  → 单次 **5.3301 ms** × 61 层 = **325.138 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (fp8)  → 单次 **2.6651 ms** × 61 层 = **162.569 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.6673 ms** × 61 层 = **40.704 ms** |
| * MoE Communication | 27206.542 | 88.2% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 3,670,016,000B on bw=28,000,000,000B/s  → 单次 **254.8622 ms** × 61 层 = **15546.596 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 3,670,016,000B on bw=28,000,000,000B/s  → 单次 **191.1467 ms** × 61 层 = **11659.947 ms** |
| * MoE Compute | 2926.241 | 9.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **47.9712 ms** × 61 层 = **2926.241 ms** |
| **总计** | **30848.039** | **100%** | |

> 通信合计:27206.54 ms(88.2%)  — 计算合计:3641.50 ms(11.8%)  — 通信/计算 = 7.47×

## ISL=32000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=23849.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.758 | 0.6% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2419 ms** × 61 层 = **14.758 ms** |
| Logits + Other | 0.605 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.4827 ms** × 1 层 = **0.483 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1225 ms** × 1 层 = **0.122 ms** |
| * Elementwise / Norm | 24.311 | 1.0% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2419 ms** × 61 层 = **14.758 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 589,824,000B  → 单次 **0.1566 ms** × 61 层 = **9.553 ms** |
| * GEMM | 176.562 | 7.5% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (fp8)  → 单次 **1.7812 ms** × 61 层 = **108.653 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (fp8)  → 单次 **0.8906 ms** × 61 层 = **54.327 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.2227 ms** × 61 层 = **13.582 ms** |
| * MoE Communication | 1160.812 | 49.3% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms** |
| * MoE Compute | 977.879 | 41.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **16.0308 ms** × 61 层 = **977.879 ms** |
| **总计** | **2354.927** | **100%** | |

> 通信合计:1160.81 ms(49.3%)  — 计算合计:1194.11 ms(50.7%)  — 通信/计算 = 0.97×

## ISL=32000, `ppu_m530` (EMPIRICAL), BS=1, TTFT=57110.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.333 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.4809 ms** × 61 层 = **29.333 ms** |
| Logits + Other | 1.207 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.9654 ms** × 1 层 = **0.965 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.2419 ms** × 1 层 = **0.242 ms** |
| * Elementwise / Norm | 48.255 | 0.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.4809 ms** × 61 层 = **29.333 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 589,824,000B  → 单次 **0.3102 ms** × 61 层 = **18.922 ms** |
| * GEMM | 382.886 | 2.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (nvfp4)  → 单次 **3.5878 ms** × 61 层 = **218.856 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (nvfp4)  → 单次 **1.7939 ms** × 61 层 = **109.428 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.8951 ms** × 61 层 = **54.603 ms** |
| * MoE Communication | 11753.226 | 82.9% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 29,360,128,000B on bw=400,000,000,000B/s  → 单次 **96.3379 ms** × 61 层 = **5876.613 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 29,360,128,000B on bw=400,000,000,000B/s  → 单次 **96.3379 ms** × 61 层 = **5876.613 ms** |
| * MoE Compute | 1969.700 | 13.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **32.2902 ms** × 61 层 = **1969.700 ms** |
| **总计** | **14184.607** | **100%** | |

> 通信合计:11753.23 ms(82.9%)  — 计算合计:2431.38 ms(17.1%)  — 通信/计算 = 4.83×

## ISL=32000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=81655.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 43.990 | 0.3% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.7211 ms** × 61 层 = **43.990 ms** |
| Logits + Other | 1.813 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.4509 ms** × 1 层 = **1.451 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.3621 ms** × 1 层 = **0.362 ms** |
| * Elementwise / Norm | 72.335 | 0.4% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.7211 ms** × 61 层 = **43.990 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 589,824,000B  → 单次 **0.4647 ms** × 61 层 = **28.345 ms** |
| * GEMM | 189.889 | 1.1% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (nvfp4)  → 单次 **1.7616 ms** × 61 层 = **107.458 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (nvfp4)  → 单次 **0.8808 ms** × 61 层 = **53.729 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.4705 ms** × 61 层 = **28.701 ms** |
| * MoE Communication | 15870.483 | 92.6% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **148.6696 ms** × 61 层 = **9068.847 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 3,670,016,000B on bw=48,000,000,000B/s  → 单次 **111.5022 ms** × 61 层 = **6801.636 ms** |
| * MoE Compute | 967.123 | 5.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **15.8545 ms** × 61 层 = **967.123 ms** |
| **总计** | **17145.632** | **100%** | |

> 通信合计:15870.48 ms(92.6%)  — 计算合计:1275.15 ms(7.4%)  — 通信/计算 = 12.45×

## ISL=32000, `l20` (EMPIRICAL), BS=1, TTFT=154882.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 81.155 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **1.3304 ms** × 61 层 = **81.155 ms** |
| Logits + Other | 3.348 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **2.6818 ms** × 1 层 = **2.682 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 458,752,000B  → 单次 **0.6667 ms** × 1 层 = **0.667 ms** |
| * Elementwise / Norm | 133.391 | 0.4% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **1.3304 ms** × 61 层 = **81.155 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 589,824,000B  → 单次 **0.8563 ms** × 61 层 = **52.236 ms** |
| * GEMM | 730.625 | 2.1% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (fp8)  → 单次 **7.3707 ms** × 61 层 = **449.615 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (fp8)  → 单次 **3.6854 ms** × 61 层 = **224.808 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.9213 ms** × 61 层 = **56.202 ms** |
| * MoE Communication | 30471.327 | 85.9% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 3,670,016,000B on bw=25,000,000,000B/s  → 单次 **285.4457 ms** × 61 层 = **17412.187 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 3,670,016,000B on bw=25,000,000,000B/s  → 单次 **214.0843 ms** × 61 层 = **13059.140 ms** |
| * MoE Compute | 4046.538 | 11.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **66.3367 ms** × 61 层 = **4046.538 ms** |
| **总计** | **35466.385** | **100%** | |

> 通信合计:30471.33 ms(85.9%)  — 计算合计:4995.06 ms(14.1%)  — 通信/计算 = 6.10×

## ISL=32000, `ppu_m890p` (EMPIRICAL), BS=1, TTFT=37624.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.759 | 0.3% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3403 ms** × 61 层 = **20.759 ms** |
| Logits + Other | 0.853 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.6815 ms** × 1 层 = **0.681 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.1717 ms** × 1 层 = **0.172 ms** |
| * Elementwise / Norm | 34.170 | 0.5% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3403 ms** × 61 层 = **20.759 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 589,824,000B  → 单次 **0.2198 ms** × 61 层 = **13.411 ms** |
| * GEMM | 226.568 | 3.1% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (nvfp4)  → 单次 **2.1224 ms** × 61 层 = **129.468 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (nvfp4)  → 单次 **1.0612 ms** × 61 层 = **64.734 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.5306 ms** × 61 层 = **32.367 ms** |
| * MoE Communication | 5876.613 | 80.2% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 29,360,128,000B on bw=800,000,000,000B/s  → 单次 **48.1690 ms** × 61 层 = **2938.307 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 29,360,128,000B on bw=800,000,000,000B/s  → 单次 **48.1690 ms** × 61 层 = **2938.307 ms** |
| * MoE Compute | 1165.208 | 15.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **19.1018 ms** × 61 层 = **1165.208 ms** |
| **总计** | **7324.172** | **100%** | |

> 通信合计:5876.61 ms(80.2%)  — 计算合计:1447.56 ms(19.8%)  — 通信/计算 = 4.06×

## ISL=32000, `mi355x` (EMPIRICAL), BS=1, TTFT=14015.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.928 | 0.8% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 61 层 = **8.928 ms** |
| Logits + Other | 0.364 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.2896 ms** × 1 层 = **0.290 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 14.733 | 1.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 61 层 = **8.928 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 589,824,000B  → 单次 **0.0952 ms** × 61 层 = **5.805 ms** |
| * GEMM | 37.364 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (nvfp4)  → 单次 **0.3500 ms** × 61 层 = **21.351 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (nvfp4)  → 单次 **0.1750 ms** × 61 层 = **10.675 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.0875 ms** × 61 层 = **5.337 ms** |
| * MoE Communication | 884.306 | 77.7% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 3,670,016,000B on bw=5.375e+11B/s  → 单次 **7.4681 ms** × 61 层 = **455.551 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 3,670,016,000B on bw=5.375e+11B/s  → 单次 **7.0288 ms** × 61 层 = **428.754 ms** |
| * MoE Compute | 192.156 | 16.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **3.1501 ms** × 61 层 = **192.156 ms** |
| **总计** | **1137.850** | **100%** | |

> 通信合计:884.31 ms(77.7%)  — 计算合计:253.54 ms(22.3%)  — 通信/计算 = 3.49×

## ISL=32000, `ppu_m890l` (EMPIRICAL), BS=1, TTFT=37741.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 20.759 | 0.3% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3403 ms** × 61 层 = **20.759 ms** |
| Logits + Other | 0.853 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.6815 ms** × 1 层 = **0.681 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.1717 ms** × 1 层 = **0.172 ms** |
| * Elementwise / Norm | 34.170 | 0.5% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3403 ms** × 61 层 = **20.759 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 589,824,000B  → 单次 **0.2198 ms** × 61 层 = **13.411 ms** |
| * GEMM | 245.498 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×6144×7168 (nvfp4)  → 单次 **2.2997 ms** × 61 层 = **140.285 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×3072 (nvfp4)  → 单次 **1.1499 ms** × 61 层 = **70.142 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.5749 ms** × 61 层 = **35.071 ms** |
| * MoE Communication | 5876.613 | 79.0% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 29,360,128,000B on bw=800,000,000,000B/s  → 单次 **48.1690 ms** × 61 层 = **2938.307 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 29,360,128,000B on bw=800,000,000,000B/s  → 单次 **48.1690 ms** × 61 层 = **2938.307 ms** |
| * MoE Compute | 1262.562 | 17.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **20.6977 ms** × 61 层 = **1262.562 ms** |
| **总计** | **7440.456** | **100%** | |

> 通信合计:5876.61 ms(79.0%)  — 计算合计:1563.84 ms(21.0%)  — 通信/计算 = 3.76×

## ISL=64000, `h20` (EMPIRICAL), BS=1, TTFT=75840.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.310 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.5625 ms** × 61 层 = **34.310 ms** |
| Logits + Other | 0.848 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.5651 ms** × 1 层 = **0.565 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2827 ms** × 1 层 = **0.283 ms** |
| * Elementwise / Norm | 56.431 | 0.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.5625 ms** × 61 层 = **34.310 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.3626 ms** × 61 层 = **22.122 ms** |
| * GEMM | 2359.721 | 13.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (fp8)  → 单次 **23.8055 ms** × 61 层 = **1452.136 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (fp8)  → 单次 **11.9028 ms** × 61 层 = **726.068 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **2.9757 ms** × 61 层 = **181.517 ms** |
| * MoE Communication | 2321.625 | 13.0% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **19.0297 ms** × 61 层 = **1160.812 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **19.0297 ms** × 61 层 = **1160.812 ms** |
| * MoE Compute | 13069.225 | 73.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **214.2496 ms** × 61 层 = **13069.225 ms** |
| **总计** | **17842.159** | **100%** | |

> 通信合计:2321.62 ms(13.0%)  — 计算合计:15520.53 ms(87.0%)  — 通信/计算 = 0.15×

## ISL=64000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=78626.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 41.950 | 0.5% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6877 ms** × 61 层 = **41.950 ms** |
| Logits + Other | 1.037 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.6917 ms** × 1 层 = **0.692 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3454 ms** × 1 层 = **0.345 ms** |
| * Elementwise / Norm | 68.983 | 0.9% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6877 ms** × 61 层 = **41.950 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.4432 ms** × 61 层 = **27.033 ms** |
| * GEMM | 352.958 | 4.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (fp8)  → 单次 **3.5606 ms** × 61 层 = **217.197 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (fp8)  → 单次 **1.7803 ms** × 61 层 = **108.598 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.4453 ms** × 61 层 = **27.163 ms** |
| * MoE Communication | 5223.656 | 68.3% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 7,340,032,000B on bw=200,000,000,000B/s  → 单次 **42.8169 ms** × 61 层 = **2611.828 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 7,340,032,000B on bw=200,000,000,000B/s  → 单次 **42.8169 ms** × 61 层 = **2611.828 ms** |
| * MoE Compute | 1954.770 | 25.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **32.0454 ms** × 61 层 = **1954.770 ms** |
| **总计** | **7643.355** | **100%** | |

> 通信合计:5223.66 ms(68.3%)  — 计算合计:2419.70 ms(31.7%)  — 通信/计算 = 2.16×

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=1, TTFT=31408.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.673 | 1.0% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms** |
| Logits + Other | 0.436 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.2896 ms** × 1 层 = **0.290 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 29.099 | 1.7% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.1873 ms** × 61 层 = **11.427 ms** |
| * GEMM | 83.578 | 4.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (nvfp4)  → 单次 **0.7829 ms** × 61 层 = **47.759 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (nvfp4)  → 单次 **0.3915 ms** × 61 层 = **23.880 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.1957 ms** × 61 层 = **11.940 ms** |
| * MoE Communication | 1160.812 | 67.4% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms** |
| * MoE Compute | 429.832 | 25.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **7.0464 ms** × 61 层 = **429.832 ms** |
| **总计** | **1721.432** | **100%** | |

> 通信合计:1160.81 ms(67.4%)  — 计算合计:560.62 ms(32.6%)  — 通信/计算 = 2.07×

## ISL=64000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=154270.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 87.633 | 1.5% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.4366 ms** × 61 层 = **87.633 ms** |
| Logits + Other | 2.168 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.4481 ms** × 1 层 = **1.448 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.7198 ms** × 1 层 = **0.720 ms** |
| * Elementwise / Norm | 144.033 | 2.5% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.4366 ms** × 61 层 = **87.633 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 1,179,648,000B  → 单次 **0.9246 ms** × 61 层 = **56.401 ms** |
| * GEMM | 466.178 | 8.0% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (nvfp4)  → 单次 **4.4040 ms** × 61 层 = **268.645 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (nvfp4)  → 单次 **2.2020 ms** × 61 层 = **134.323 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **1.0362 ms** × 61 层 = **63.211 ms** |
| * MoE Communication | 2716.082 | 46.6% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 4-way, 3,670,016,000B on bw=1.500e+11B/s  → 单次 **22.9376 ms** × 61 层 = **1399.194 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 4-way, 3,670,016,000B on bw=1.500e+11B/s  → 单次 **21.5883 ms** × 61 层 = **1316.888 ms** |
| * MoE Compute | 2417.807 | 41.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=6, H=7168, I=3072, E=384/EP=4  → 单次 **39.6362 ms** × 61 层 = **2417.807 ms** |
| **总计** | **5833.900** | **100%** | |

> 通信合计:2716.08 ms(46.6%)  — 计算合计:3117.82 ms(53.4%)  — 通信/计算 = 0.87×

## ISL=64000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=75840.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 34.310 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.5625 ms** × 61 层 = **34.310 ms** |
| Logits + Other | 0.848 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.5651 ms** × 1 层 = **0.565 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2827 ms** × 1 层 = **0.283 ms** |
| * Elementwise / Norm | 56.431 | 0.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.5625 ms** × 61 层 = **34.310 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.3626 ms** × 61 层 = **22.122 ms** |
| * GEMM | 2359.721 | 13.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (fp8)  → 单次 **23.8055 ms** × 61 层 = **1452.136 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (fp8)  → 单次 **11.9028 ms** × 61 层 = **726.068 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **2.9757 ms** × 61 层 = **181.517 ms** |
| * MoE Communication | 2321.625 | 13.0% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **19.0297 ms** × 61 层 = **1160.812 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **19.0297 ms** × 61 层 = **1160.812 ms** |
| * MoE Compute | 13069.225 | 73.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **214.2496 ms** × 61 层 = **13069.225 ms** |
| **总计** | **17842.159** | **100%** | |

> 通信合计:2321.62 ms(13.0%)  — 计算合计:15520.53 ms(87.0%)  — 通信/计算 = 0.15×

## ISL=64000, `mi308x` (EMPIRICAL), BS=1, TTFT=58308.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.583 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.4358 ms** × 61 层 = **26.583 ms** |
| Logits + Other | 0.657 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.4372 ms** × 1 层 = **0.437 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2194 ms** × 1 层 = **0.219 ms** |
| * Elementwise / Norm | 43.737 | 0.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.4358 ms** × 61 层 = **26.583 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.2812 ms** × 61 层 = **17.154 ms** |
| * GEMM | 1720.388 | 12.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (fp8)  → 单次 **17.3557 ms** × 61 层 = **1058.700 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (fp8)  → 单次 **8.6779 ms** × 61 层 = **529.350 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **2.1695 ms** × 61 层 = **132.338 ms** |
| * MoE Communication | 2121.939 | 15.8% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 7,340,032,000B on bw=4.480e+11B/s  → 单次 **17.9200 ms** × 61 层 = **1093.120 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 7,340,032,000B on bw=4.480e+11B/s  → 单次 **16.8659 ms** × 61 层 = **1028.819 ms** |
| * MoE Compute | 9528.302 | 70.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **156.2017 ms** × 61 层 = **9528.302 ms** |
| **总计** | **13441.605** | **100%** | |

> 通信合计:2121.94 ms(15.8%)  — 计算合计:11319.67 ms(84.2%)  — 通信/计算 = 0.19×

## ISL=64000, `gb200` (EMPIRICAL), BS=1, TTFT=40643.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.673 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms** |
| Logits + Other | 0.436 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.2896 ms** × 1 层 = **0.290 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 29.099 | 0.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.1873 ms** × 61 层 = **11.427 ms** |
| * GEMM | 75.221 | 0.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (nvfp4)  → 单次 **0.7046 ms** × 61 层 = **42.983 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (nvfp4)  → 单次 **0.3523 ms** × 61 层 = **21.492 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.1762 ms** × 61 层 = **10.746 ms** |
| * MoE Communication | 10447.312 | 95.4% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **85.6337 ms** × 61 层 = **5223.656 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **85.6337 ms** × 61 层 = **5223.656 ms** |
| * MoE Compute | 386.849 | 3.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **6.3418 ms** × 61 层 = **386.849 ms** |
| **总计** | **10956.590** | **100%** | |

> 通信合计:10447.31 ms(95.4%)  — 计算合计:509.28 ms(4.6%)  — 通信/计算 = 20.51×

## ISL=64000, `gb300` (EMPIRICAL), BS=1, TTFT=40493.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.673 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms** |
| Logits + Other | 0.436 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.2896 ms** × 1 层 = **0.290 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 29.099 | 0.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.1873 ms** × 61 层 = **11.427 ms** |
| * GEMM | 53.729 | 0.5% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (nvfp4)  → 单次 **0.4698 ms** × 61 层 = **28.655 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (nvfp4)  → 单次 **0.2349 ms** × 61 层 = **14.328 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.1762 ms** × 61 层 = **10.746 ms** |
| * MoE Communication | 10447.312 | 96.7% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **85.6337 ms** × 61 层 = **5223.656 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **85.6337 ms** × 61 层 = **5223.656 ms** |
| * MoE Compute | 257.899 | 2.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **4.2279 ms** × 61 层 = **257.899 ms** |
| **总计** | **10806.149** | **100%** | |

> 通信合计:10447.31 ms(96.7%)  — 计算合计:358.84 ms(3.3%)  — 通信/计算 = 29.11×

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=1, TTFT=31251.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.673 | 1.1% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms** |
| Logits + Other | 0.436 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.2896 ms** × 1 层 = **0.290 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 29.099 | 1.9% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.1873 ms** × 61 层 = **11.427 ms** |
| * GEMM | 61.063 | 3.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (nvfp4)  → 单次 **0.5369 ms** × 61 层 = **32.749 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (nvfp4)  → 单次 **0.2684 ms** × 61 层 = **16.375 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.1957 ms** × 61 层 = **11.940 ms** |
| * MoE Communication | 1160.812 | 74.2% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms** |
| * MoE Compute | 294.742 | 18.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **4.8318 ms** × 61 层 = **294.742 ms** |
| **总计** | **1563.826** | **100%** | |

> 通信合计:1160.81 ms(74.2%)  — 计算合计:403.01 ms(25.8%)  — 通信/计算 = 2.88×

## ISL=64000, `rtx4090` (EMPIRICAL), BS=1, TTFT=297599.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 138.992 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **2.2786 ms** × 61 层 = **138.992 ms** |
| Logits + Other | 3.439 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **2.2986 ms** × 1 层 = **2.299 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **1.1408 ms** × 1 层 = **1.141 ms** |
| * Elementwise / Norm | 228.409 | 0.4% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **2.2786 ms** × 61 层 = **138.992 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 1,179,648,000B  → 单次 **1.4659 ms** × 61 层 = **89.417 ms** |
| * GEMM | 1056.821 | 1.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (fp8)  → 单次 **10.6603 ms** × 61 层 = **650.276 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (fp8)  → 单次 **5.3301 ms** × 61 层 = **325.138 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **1.3346 ms** × 61 层 = **81.408 ms** |
| * MoE Communication | 54413.084 | 88.2% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 7,340,032,000B on bw=28,000,000,000B/s  → 单次 **509.7244 ms** × 61 层 = **31093.191 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 7,340,032,000B on bw=28,000,000,000B/s  → 单次 **382.2933 ms** × 61 层 = **23319.893 ms** |
| * MoE Compute | 5852.482 | 9.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **95.9423 ms** × 61 层 = **5852.482 ms** |
| **总计** | **61693.228** | **100%** | |

> 通信合计:54413.08 ms(88.2%)  — 计算合计:7280.14 ms(11.8%)  — 通信/计算 = 7.47×

## ISL=64000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=54249.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.333 | 0.6% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.4809 ms** × 61 层 = **29.333 ms** |
| Logits + Other | 0.725 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.4827 ms** × 1 层 = **0.483 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2419 ms** × 1 层 = **0.242 ms** |
| * Elementwise / Norm | 48.255 | 1.0% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.4809 ms** × 61 层 = **29.333 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.3102 ms** × 61 层 = **18.922 ms** |
| * GEMM | 353.123 | 7.5% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (fp8)  → 单次 **3.5624 ms** × 61 层 = **217.307 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (fp8)  → 单次 **1.7812 ms** × 61 层 = **108.653 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.4453 ms** × 61 层 = **27.163 ms** |
| * MoE Communication | 2321.625 | 49.3% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **19.0297 ms** × 61 层 = **1160.812 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **19.0297 ms** × 61 层 = **1160.812 ms** |
| * MoE Compute | 1955.759 | 41.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **32.0616 ms** × 61 层 = **1955.759 ms** |
| **总计** | **4708.819** | **100%** | |

> 通信合计:2321.62 ms(49.3%)  — 计算合计:2387.19 ms(50.7%)  — 通信/计算 = 0.97×

## ISL=64000, `l20` (EMPIRICAL), BS=1, TTFT=346153.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 162.127 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **2.6578 ms** × 61 层 = **162.127 ms** |
| Logits + Other | 4.012 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **2.6818 ms** × 1 层 = **2.682 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **1.3304 ms** × 1 层 = **1.330 ms** |
| * Elementwise / Norm | 266.416 | 0.4% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **2.6578 ms** × 61 层 = **162.127 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 1,179,648,000B  → 单次 **1.7097 ms** × 61 层 = **104.290 ms** |
| * GEMM | 1461.250 | 2.1% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (fp8)  → 单次 **14.7415 ms** × 61 层 = **899.231 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (fp8)  → 单次 **7.3707 ms** × 61 层 = **449.615 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **1.8427 ms** × 61 层 = **112.404 ms** |
| * MoE Communication | 60942.655 | 85.9% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 7,340,032,000B on bw=25,000,000,000B/s  → 单次 **570.8914 ms** × 61 层 = **34824.374 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 7,340,032,000B on bw=25,000,000,000B/s  → 单次 **428.1685 ms** × 61 层 = **26118.281 ms** |
| * MoE Compute | 8093.076 | 11.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **132.6734 ms** × 61 层 = **8093.076 ms** |
| **总计** | **70929.536** | **100%** | |

> 通信合计:60942.65 ms(85.9%)  — 计算合计:9986.88 ms(14.1%)  — 通信/计算 = 6.10×

## ISL=64000, `mi355x` (EMPIRICAL), BS=1, TTFT=31962.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.673 | 0.8% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms** |
| Logits + Other | 0.436 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.2896 ms** × 1 层 = **0.290 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 29.099 | 1.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.1873 ms** × 61 层 = **11.427 ms** |
| * GEMM | 74.727 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (nvfp4)  → 单次 **0.7000 ms** × 61 层 = **42.701 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (nvfp4)  → 单次 **0.3500 ms** × 61 层 = **21.351 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.1750 ms** × 61 层 = **10.675 ms** |
| * MoE Communication | 1768.611 | 77.7% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.8): reduce_scatter 8-way, 7,340,032,000B on bw=5.375e+11B/s  → 单次 **14.9361 ms** × 61 层 = **911.103 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.85): all_gather 8-way, 7,340,032,000B on bw=5.375e+11B/s  → 单次 **14.0575 ms** × 61 层 = **857.509 ms** |
| * MoE Compute | 384.313 | 16.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **6.3002 ms** × 61 层 = **384.313 ms** |
| **总计** | **2274.859** | **100%** | |

> 通信合计:1768.61 ms(77.7%)  — 计算合计:506.25 ms(22.3%)  — 通信/计算 = 3.49×

## ISL=64000, `rtx5090` (EMPIRICAL), BS=1, TTFT=166646.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 77.916 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.2773 ms** × 61 层 = **77.916 ms** |
| Logits + Other | 1.927 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.2872 ms** × 1 层 = **1.287 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.6402 ms** × 1 层 = **0.640 ms** |
| * Elementwise / Norm | 128.070 | 0.4% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.2773 ms** × 61 层 = **77.916 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 1,179,648,000B  → 单次 **0.8222 ms** × 61 层 = **50.154 ms** |
| * GEMM | 448.352 | 1.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (nvfp4)  → 单次 **4.1993 ms** × 61 层 = **256.157 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (nvfp4)  → 单次 **2.0997 ms** × 61 层 = **128.079 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **1.0511 ms** × 61 层 = **64.116 ms** |
| * MoE Communication | 31740.966 | 91.5% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **297.3393 ms** × 61 层 = **18137.695 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **223.0044 ms** × 61 层 = **13603.271 ms** |
| * MoE Compute | 2305.417 | 6.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **37.7937 ms** × 61 层 = **2305.417 ms** |
| **总计** | **34702.649** | **100%** | |

> 通信合计:31740.97 ms(91.5%)  — 计算合计:2961.68 ms(8.5%)  — 通信/计算 = 10.72×

## ISL=64000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=297599.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 138.992 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **2.2786 ms** × 61 层 = **138.992 ms** |
| Logits + Other | 3.439 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **2.2986 ms** × 1 层 = **2.299 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **1.1408 ms** × 1 层 = **1.141 ms** |
| * Elementwise / Norm | 228.409 | 0.4% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **2.2786 ms** × 61 层 = **138.992 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 1,179,648,000B  → 单次 **1.4659 ms** × 61 层 = **89.417 ms** |
| * GEMM | 1056.821 | 1.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (fp8)  → 单次 **10.6603 ms** × 61 层 = **650.276 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (fp8)  → 单次 **5.3301 ms** × 61 层 = **325.138 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **1.3346 ms** × 61 层 = **81.408 ms** |
| * MoE Communication | 54413.084 | 88.2% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 7,340,032,000B on bw=28,000,000,000B/s  → 单次 **509.7244 ms** × 61 层 = **31093.191 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 7,340,032,000B on bw=28,000,000,000B/s  → 单次 **382.2933 ms** × 61 层 = **23319.893 ms** |
| * MoE Compute | 5852.482 | 9.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **95.9423 ms** × 61 层 = **5852.482 ms** |
| **总计** | **61693.228** | **100%** | |

> 通信合计:54413.08 ms(88.2%)  — 计算合计:7280.14 ms(11.8%)  — 通信/计算 = 7.47×

## ISL=64000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=75725.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 41.950 | 0.9% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6877 ms** × 61 层 = **41.950 ms** |
| Logits + Other | 1.037 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.6917 ms** × 1 层 = **0.692 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3454 ms** × 1 层 = **0.345 ms** |
| * Elementwise / Norm | 68.983 | 1.5% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6877 ms** × 61 层 = **41.950 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.4432 ms** × 61 层 = **27.033 ms** |
| * GEMM | 353.123 | 7.4% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (fp8)  → 单次 **3.5624 ms** × 61 层 = **217.307 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (fp8)  → 单次 **1.7812 ms** × 61 层 = **108.653 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.4453 ms** × 61 层 = **27.163 ms** |
| * MoE Communication | 2321.625 | 49.0% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **19.0297 ms** × 61 层 = **1160.812 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **19.0297 ms** × 61 层 = **1160.812 ms** |
| * MoE Compute | 1955.759 | 41.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **32.0616 ms** × 61 层 = **1955.759 ms** |
| **总计** | **4742.477** | **100%** | |

> 通信合计:2321.62 ms(49.0%)  — 计算合计:2420.85 ms(51.0%)  — 通信/计算 = 0.96×

## ISL=64000, `ppu_m530` (EMPIRICAL), BS=1, TTFT=127325.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 58.483 | 0.2% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.9587 ms** × 61 层 = **58.483 ms** |
| Logits + Other | 1.446 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.9654 ms** × 1 层 = **0.965 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.4809 ms** × 1 层 = **0.481 ms** |
| * Elementwise / Norm | 96.144 | 0.3% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.9587 ms** × 61 层 = **58.483 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 1,179,648,000B  → 单次 **0.6174 ms** × 61 层 = **37.661 ms** |
| * GEMM | 765.772 | 2.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (nvfp4)  → 单次 **7.1756 ms** × 61 层 = **437.711 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (nvfp4)  → 单次 **3.5878 ms** × 61 层 = **218.856 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **1.7903 ms** × 61 层 = **109.205 ms** |
| * MoE Communication | 23506.452 | 82.9% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 58,720,256,000B on bw=400,000,000,000B/s  → 单次 **192.6758 ms** × 61 层 = **11753.226 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 58,720,256,000B on bw=400,000,000,000B/s  → 单次 **192.6758 ms** × 61 层 = **11753.226 ms** |
| * MoE Compute | 3939.400 | 13.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **64.5803 ms** × 61 层 = **3939.400 ms** |
| **总计** | **28367.697** | **100%** | |

> 通信合计:23506.45 ms(82.9%)  — 计算合计:4861.24 ms(17.1%)  — 通信/计算 = 4.84×

## ISL=64000, `ppu_m890p` (EMPIRICAL), BS=1, TTFT=84499.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 41.336 | 0.3% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6776 ms** × 61 层 = **41.336 ms** |
| Logits + Other | 1.022 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.6815 ms** × 1 层 = **0.681 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3403 ms** × 1 层 = **0.340 ms** |
| * Elementwise / Norm | 67.974 | 0.5% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6776 ms** × 61 层 = **41.336 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.4367 ms** × 61 层 = **26.638 ms** |
| * GEMM | 453.136 | 3.1% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (nvfp4)  → 单次 **4.2448 ms** × 61 层 = **258.935 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (nvfp4)  → 单次 **2.1224 ms** × 61 层 = **129.468 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **1.0612 ms** × 61 层 = **64.734 ms** |
| * MoE Communication | 11753.226 | 80.2% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 58,720,256,000B on bw=800,000,000,000B/s  → 单次 **96.3379 ms** × 61 层 = **5876.613 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 58,720,256,000B on bw=800,000,000,000B/s  → 单次 **96.3379 ms** × 61 层 = **5876.613 ms** |
| * MoE Compute | 2330.416 | 15.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **38.2035 ms** × 61 层 = **2330.416 ms** |
| **总计** | **14647.110** | **100%** | |

> 通信合计:11753.23 ms(80.2%)  — 计算合计:2893.88 ms(19.8%)  — 通信/计算 = 4.06×

## ISL=64000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=183004.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 87.797 | 0.3% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.4393 ms** × 61 层 = **87.797 ms** |
| Logits + Other | 2.172 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.4509 ms** × 1 层 = **1.451 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.7211 ms** × 1 层 = **0.721 ms** |
| * Elementwise / Norm | 144.303 | 0.4% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.4393 ms** × 61 层 = **87.797 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 1,179,648,000B  → 单次 **0.9263 ms** × 61 层 = **56.506 ms** |
| * GEMM | 379.777 | 1.1% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (nvfp4)  → 单次 **3.5232 ms** × 61 层 = **214.916 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (nvfp4)  → 单次 **1.7616 ms** × 61 层 = **107.458 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.9410 ms** × 61 层 = **57.403 ms** |
| * MoE Communication | 31740.966 | 92.6% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **297.3393 ms** × 61 层 = **18137.695 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **223.0044 ms** × 61 层 = **13603.271 ms** |
| * MoE Compute | 1934.245 | 5.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **31.7089 ms** × 61 层 = **1934.245 ms** |
| **总计** | **34289.260** | **100%** | |

> 通信合计:31740.97 ms(92.6%)  — 计算合计:2548.29 ms(7.4%)  — 通信/计算 = 12.46×

## ISL=64000, `ppu_m890l` (EMPIRICAL), BS=1, TTFT=84732.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 41.336 | 0.3% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6776 ms** × 61 层 = **41.336 ms** |
| Logits + Other | 1.022 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **0.6815 ms** × 1 层 = **0.681 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3403 ms** × 1 层 = **0.340 ms** |
| * Elementwise / Norm | 67.974 | 0.5% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6776 ms** × 61 层 = **41.336 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.4367 ms** × 61 层 = **26.638 ms** |
| * GEMM | 490.996 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (nvfp4)  → 单次 **4.5995 ms** × 61 层 = **280.569 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (nvfp4)  → 单次 **2.2997 ms** × 61 层 = **140.285 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **1.1499 ms** × 61 层 = **70.142 ms** |
| * MoE Communication | 11753.226 | 79.0% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 58,720,256,000B on bw=800,000,000,000B/s  → 单次 **96.3379 ms** × 61 层 = **5876.613 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 58,720,256,000B on bw=800,000,000,000B/s  → 单次 **96.3379 ms** × 61 层 = **5876.613 ms** |
| * MoE Compute | 2525.124 | 17.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **41.3955 ms** × 61 层 = **2525.124 ms** |
| **总计** | **14879.679** | **100%** | |

> 通信合计:11753.23 ms(79.0%)  — 计算合计:3126.45 ms(21.0%)  — 通信/计算 = 3.76×

## ISL=64000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=212937.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 104.290 | 0.3% | `context_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.7097 ms** × 61 层 = **104.290 ms** |
| Logits + Other | 2.580 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×129280×7168 (float16)  → 单次 **1.7240 ms** × 1 层 = **1.724 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.8563 ms** × 1 层 = **0.856 ms** |
| * Elementwise / Norm | 171.398 | 0.5% | `context_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.7097 ms** × 61 层 = **104.290 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 1,179,648,000B  → 单次 **1.1001 ms** × 61 层 = **67.109 ms** |
| * GEMM | 685.248 | 1.9% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×6144×7168 (nvfp4)  → 单次 **6.4175 ms** × 61 层 = **391.468 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×3072 (nvfp4)  → 单次 **3.2088 ms** × 61 层 = **195.734 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **1.6073 ms** × 61 层 = **98.046 ms** |
| * MoE Communication | 31740.966 | 87.6% | `context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.45): reduce_scatter 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **297.3393 ms** × 61 层 = **18137.695 ms**<br>`context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.6): all_gather 8-way, 7,340,032,000B on bw=48,000,000,000B/s  → 单次 **223.0044 ms** × 61 层 = **13603.271 ms** |
| * MoE Compute | 3523.215 | 9.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **57.7576 ms** × 61 层 = **3523.215 ms** |
| **总计** | **36227.698** | **100%** | |

> 通信合计:31740.97 ms(87.6%)  — 计算合计:4486.73 ms(12.4%)  — 通信/计算 = 7.07×

## 通信 vs 计算汇总


**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 109.31 | 16.2% | 566.28 | 83.8% | 0.19× |
| 32000 | 874.50 | 16.2% | 4527.82 | 83.8% | 0.19× |
| 64000 | 1748.99 | 16.2% | 9055.29 | 83.8% | 0.19× |

**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 139.92 | 43.2% | 184.18 | 56.8% | 0.76× |
| 32000 | 1119.35 | 47.3% | 1247.49 | 52.7% | 0.90× |
| 64000 | 2238.71 | 47.3% | 2493.81 | 52.7% | 0.90× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1748.99 | 82.7% | 365.70 | 17.3% | 4.78× |
| 32000 | 13991.94 | 82.8% | 2912.76 | 17.2% | 4.80× |
| 64000 | 27983.87 | 82.8% | 5823.67 | 17.2% | 4.81× |

**`ppu_m890l` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 550.93 | 77.8% | 156.81 | 22.2% | 3.51× |
| 32000 | 4407.46 | 77.9% | 1250.63 | 22.1% | 3.52× |
| 64000 | 8814.92 | 77.9% | 2500.72 | 22.1% | 3.52× |

**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 217.65 | 73.0% | 80.67 | 27.0% | 2.70× |
| 32000 | 435.30 | 73.0% | 161.10 | 27.0% | 2.70× |
| 64000 | 870.61 | 73.0% | 321.97 | 27.0% | 2.70× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1748.99 | 82.7% | 365.70 | 17.3% | 4.78× |
| 32000 | 13991.94 | 82.8% | 2912.76 | 17.2% | 4.80× |
| 64000 | 27983.87 | 82.8% | 5823.67 | 17.2% | 4.81× |

**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 108.83 | 12.3% | 776.42 | 87.7% | 0.14× |
| 32000 | 870.61 | 12.3% | 6208.22 | 87.7% | 0.14× |
| 64000 | 1741.22 | 12.3% | 12415.99 | 87.7% | 0.14× |

**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1020.25 | 88.8% | 128.48 | 11.2% | 7.94× |
| 32000 | 8161.96 | 88.9% | 1019.68 | 11.1% | 8.00× |
| 64000 | 16323.93 | 88.9% | 2038.19 | 11.1% | 8.01× |

**`ppu_m890p` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1101.86 | 79.2% | 289.81 | 20.8% | 3.80× |
| 32000 | 4407.46 | 79.2% | 1157.61 | 20.8% | 3.81× |
| 64000 | 8814.92 | 79.2% | 2314.67 | 20.8% | 3.81× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 364.44 | 78.2% | 101.31 | 21.8% | 3.60× |
| 32000 | 728.88 | 78.3% | 202.39 | 21.7% | 3.60× |
| 64000 | 1457.76 | 78.3% | 404.56 | 21.7% | 3.60× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 244.86 | 66.8% | 121.48 | 33.2% | 2.02× |
| 32000 | 1958.87 | 66.9% | 967.94 | 33.1% | 2.02× |
| 64000 | 3917.74 | 66.9% | 1935.32 | 33.1% | 2.02× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1020.25 | 87.3% | 149.02 | 12.7% | 6.85× |
| 32000 | 8161.96 | 87.3% | 1184.97 | 12.7% | 6.89× |
| 64000 | 16323.93 | 87.3% | 2368.90 | 12.7% | 6.89× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1958.87 | 79.6% | 501.33 | 20.4% | 3.91× |
| 32000 | 15670.97 | 79.7% | 3995.60 | 20.3% | 3.92× |
| 64000 | 31341.94 | 79.7% | 7989.06 | 20.3% | 3.92× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 108.83 | 12.3% | 776.42 | 87.7% | 0.14× |
| 32000 | 870.61 | 12.3% | 6208.22 | 87.7% | 0.14× |
| 64000 | 1741.22 | 12.3% | 12415.99 | 87.7% | 0.14× |

**`ppu_m530` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1101.86 | 81.9% | 243.76 | 18.1% | 4.52× |
| 32000 | 8814.92 | 81.9% | 1944.66 | 18.1% | 4.53× |
| 64000 | 17629.84 | 81.9% | 3888.55 | 18.1% | 4.53× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1020.25 | 81.9% | 225.60 | 18.1% | 4.52× |
| 32000 | 8161.96 | 82.0% | 1795.16 | 18.0% | 4.55× |
| 64000 | 16323.93 | 82.0% | 3588.94 | 18.0% | 4.55× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 108.83 | 47.2% | 121.53 | 52.8% | 0.90× |
| 32000 | 870.61 | 47.3% | 968.40 | 52.7% | 0.90× |
| 64000 | 1741.22 | 47.3% | 1936.24 | 52.7% | 0.90× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1958.87 | 95.1% | 101.92 | 4.9% | 19.22× |
| 32000 | 3917.74 | 95.1% | 203.61 | 4.9% | 19.24× |
| 64000 | 7835.48 | 95.1% | 406.98 | 4.9% | 19.25× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 108.83 | 47.6% | 119.69 | 52.4% | 0.91× |
| 32000 | 870.61 | 47.7% | 954.85 | 52.3% | 0.91× |
| 64000 | 1741.22 | 47.7% | 1909.31 | 52.3% | 0.91× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 54.41 | 65.8% | 28.22 | 34.2% | 1.93× |
| 32000 | 435.30 | 66.0% | 224.14 | 34.0% | 1.94× |
| 64000 | 870.61 | 66.0% | 448.05 | 34.0% | 1.94× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1958.87 | 96.5% | 71.83 | 3.5% | 27.27× |
| 32000 | 3917.74 | 96.5% | 143.43 | 3.5% | 27.31× |
| 64000 | 7835.48 | 96.5% | 286.63 | 3.5% | 27.34× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 145.10 | 13.0% | 971.08 | 87.0% | 0.15× |
| 32000 | 1160.81 | 13.0% | 7760.83 | 87.0% | 0.15× |
| 64000 | 2321.62 | 13.0% | 15520.53 | 87.0% | 0.15× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 145.10 | 13.0% | 971.08 | 87.0% | 0.15× |
| 32000 | 1160.81 | 13.0% | 7760.83 | 87.0% | 0.15× |
| 64000 | 2321.62 | 13.0% | 15520.53 | 87.0% | 0.15× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1305.91 | 96.6% | 46.20 | 3.4% | 28.27× |
| 32000 | 5223.66 | 96.7% | 179.84 | 3.3% | 29.05× |
| 64000 | 10447.31 | 96.7% | 358.84 | 3.3% | 29.11× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1305.91 | 95.3% | 65.01 | 4.7% | 20.09× |
| 32000 | 5223.66 | 95.3% | 255.06 | 4.7% | 20.48× |
| 64000 | 10447.31 | 95.4% | 509.28 | 4.6% | 20.51× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 326.48 | 68.1% | 152.70 | 31.9% | 2.14× |
| 32000 | 2611.83 | 68.3% | 1210.47 | 31.7% | 2.16× |
| 64000 | 5223.66 | 68.3% | 2419.70 | 31.7% | 2.16× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 72.55 | 66.4% | 36.74 | 33.6% | 1.97× |
| 32000 | 580.41 | 67.4% | 280.73 | 32.6% | 2.07× |
| 64000 | 1160.81 | 67.4% | 560.62 | 32.6% | 2.07× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1983.81 | 87.5% | 282.55 | 12.5% | 7.02× |
| 32000 | 15870.48 | 87.6% | 2244.50 | 12.4% | 7.07× |
| 64000 | 31740.97 | 87.6% | 4486.73 | 12.4% | 7.07× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 217.65 | 74.0% | 76.55 | 26.0% | 2.84× |
| 32000 | 580.41 | 74.2% | 201.93 | 25.8% | 2.87× |
| 64000 | 1160.81 | 74.2% | 403.01 | 25.8% | 2.88× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 145.10 | 48.7% | 152.77 | 51.3% | 0.95× |
| 32000 | 1160.81 | 48.9% | 1211.05 | 51.1% | 0.96× |
| 64000 | 2321.62 | 49.0% | 2420.85 | 51.0% | 0.96× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 331.61 | 77.6% | 95.91 | 22.4% | 3.46× |
| 32000 | 884.31 | 77.7% | 253.54 | 22.3% | 3.49× |
| 64000 | 1768.61 | 77.7% | 506.25 | 22.3% | 3.49× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 132.62 | 15.8% | 708.41 | 84.2% | 0.19× |
| 32000 | 1060.97 | 15.8% | 5660.33 | 84.2% | 0.19× |
| 64000 | 2121.94 | 15.8% | 11319.67 | 84.2% | 0.19× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 169.76 | 42.4% | 230.78 | 57.6% | 0.74× |
| 32000 | 1358.04 | 46.5% | 1559.91 | 53.5% | 0.87× |
| 64000 | 2716.08 | 46.6% | 3117.82 | 53.4% | 0.87× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 145.10 | 49.1% | 150.47 | 50.9% | 0.96× |
| 32000 | 1160.81 | 49.3% | 1194.11 | 50.7% | 0.97× |
| 64000 | 2321.62 | 49.3% | 2387.19 | 50.7% | 0.97× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3808.92 | 85.9% | 627.21 | 14.1% | 6.07× |
| 32000 | 30471.33 | 85.9% | 4995.06 | 14.1% | 6.10× |
| 64000 | 60942.65 | 85.9% | 9986.88 | 14.1% | 6.10× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3400.82 | 88.1% | 457.68 | 11.9% | 7.43× |
| 32000 | 27206.54 | 88.2% | 3641.50 | 11.8% | 7.47× |
| 64000 | 54413.08 | 88.2% | 7280.14 | 11.8% | 7.47× |

**`ppu_m890l` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 734.58 | 78.9% | 196.56 | 21.1% | 3.74× |
| 32000 | 5876.61 | 79.0% | 1563.84 | 21.0% | 3.76× |
| 64000 | 11753.23 | 79.0% | 3126.45 | 21.0% | 3.76× |

**`ppu_m890p` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 734.58 | 80.1% | 182.02 | 19.9% | 4.04× |
| 32000 | 5876.61 | 80.2% | 1447.56 | 19.8% | 4.06× |
| 64000 | 11753.23 | 80.2% | 2893.88 | 19.8% | 4.06× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3400.82 | 88.1% | 457.68 | 11.9% | 7.43× |
| 32000 | 27206.54 | 88.2% | 3641.50 | 11.8% | 7.47× |
| 64000 | 54413.08 | 88.2% | 7280.14 | 11.8% | 7.47× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1983.81 | 92.5% | 161.15 | 7.5% | 12.31× |
| 32000 | 15870.48 | 92.6% | 1275.15 | 7.4% | 12.45× |
| 64000 | 31740.97 | 92.6% | 2548.29 | 7.4% | 12.46× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1983.81 | 91.4% | 186.83 | 8.6% | 10.62× |
| 32000 | 15870.48 | 91.5% | 1481.76 | 8.5% | 10.71× |
| 64000 | 31740.97 | 91.5% | 2961.68 | 8.5% | 10.72× |

**`ppu_m530` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1469.15 | 82.8% | 305.25 | 17.2% | 4.81× |
| 32000 | 11753.23 | 82.9% | 2431.38 | 17.1% | 4.83× |
| 64000 | 23506.45 | 82.9% | 4861.24 | 17.1% | 4.84× |

# 系统对比总览

## 硬件规格对比

| 指标 | mi308x | ascend_950pr | rtx4090 | ppu_m890l | b300_sxm | rtx4090_48gb | h20_96gb | rtx_pro_6000 | ppu_m890p | mi355x | h800_sxm | rtx5090 | l20 | h20 | ppu_m530 | rtx_pro_5000 | h100_sxm | gb200 | h200_sxm | b200_sxm | gb300 | 对比(vs mi308x) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 192 GiB | 128 GiB | 24 GiB | 96 GiB | 288 GiB | 48 GiB | 96 GiB | 96 GiB | 144 GiB | 288 GiB | 80 GiB | 32 GiB | 48 GiB | 141 GiB | 64 GiB | 72 GiB | 80 GiB | 185 GiB | 141 GiB | 180 GiB | 278 GiB | ascend_950pr=0.67×, rtx4090=0.12×, ppu_m890l=0.50×, b300_sxm=1.50×, rtx4090_48gb=0.25×, h20_96gb=0.50×, rtx_pro_6000=0.50×, ppu_m890p=0.75×, mi355x=1.50×, h800_sxm=0.42×, rtx5090=0.17×, l20=0.25×, h20=0.73×, ppu_m530=0.33×, rtx_pro_5000=0.38×, h100_sxm=0.42×, gb200=0.96×, h200_sxm=0.73×, b200_sxm=0.94×, gb300=1.45× |
| HBM 带宽 | 5.3 TB/s | 1.6 TB/s | 1.0 TB/s | 3.4 TB/s | 8.0 TB/s | 1.0 TB/s | 4.1 TB/s | 1.6 TB/s | 3.4 TB/s | 8.0 TB/s | 3.4 TB/s | 1.8 TB/s | 0.9 TB/s | 4.1 TB/s | 2.4 TB/s | 1.3 TB/s | 3.4 TB/s | 8.0 TB/s | 4.8 TB/s | 8.0 TB/s | 8.0 TB/s | ascend_950pr=0.30×, rtx4090=0.19×, ppu_m890l=0.64×, b300_sxm=1.51×, rtx4090_48gb=0.19×, h20_96gb=0.77×, rtx_pro_6000=0.30×, ppu_m890p=0.64×, mi355x=1.51×, h800_sxm=0.63×, rtx5090=0.34×, l20=0.16×, h20=0.77×, ppu_m530=0.45×, rtx_pro_5000=0.25×, h100_sxm=0.63×, gb200=1.51×, h200_sxm=0.91×, b200_sxm=1.51×, gb300=1.51× |
| BF16/FP16 TFLOPS | 203 TFLOPS | 425 TFLOPS | 330 TFLOPS | 383 TFLOPS | 2250 TFLOPS | 330 TFLOPS | 148 TFLOPS | 468 TFLOPS | 415 TFLOPS | 2517 TFLOPS | 989 TFLOPS | 419 TFLOPS | 239 TFLOPS | 148 TFLOPS | 246 TFLOPS | 274 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | ascend_950pr=2.09×, rtx4090=1.63×, ppu_m890l=1.89×, b300_sxm=11.08×, rtx4090_48gb=1.63×, h20_96gb=0.73×, rtx_pro_6000=2.31×, ppu_m890p=2.04×, mi355x=12.40×, h800_sxm=4.87×, rtx5090=2.06×, l20=1.18×, h20=0.73×, ppu_m530=1.21×, rtx_pro_5000=1.35×, h100_sxm=4.87×, gb200=12.32×, h200_sxm=4.87×, b200_sxm=11.08×, gb300=12.32× |
| FP8 TFLOPS | 406 TFLOPS | 800 TFLOPS | 661 TFLOPS | 766 TFLOPS | 4500 TFLOPS | 661 TFLOPS | 296 TFLOPS | 1000 TFLOPS | 830 TFLOPS | 5033 TFLOPS | 1979 TFLOPS | 838 TFLOPS | 478 TFLOPS | 296 TFLOPS | 491 TFLOPS | 549 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | ascend_950pr=1.97×, rtx4090=1.63×, ppu_m890l=1.89×, b300_sxm=11.08×, rtx4090_48gb=1.63×, h20_96gb=0.73×, rtx_pro_6000=2.46×, ppu_m890p=2.04×, mi355x=12.40×, h800_sxm=4.87×, rtx5090=2.06×, l20=1.18×, h20=0.73×, ppu_m530=1.21×, rtx_pro_5000=1.35×, h100_sxm=4.87×, gb200=12.32×, h200_sxm=4.87×, b200_sxm=11.08×, gb300=12.32× |
| FP4 TFLOPS | — | 1600 TFLOPS | — | 1532 TFLOPS | 13125 TFLOPS | — | — | 2000 TFLOPS | 1660 TFLOPS | 10066 TFLOPS | — | 1678 TFLOPS | — | — | 982 TFLOPS | 1098 TFLOPS | — | 10000 TFLOPS | — | 9000 TFLOPS | 15000 TFLOPS | ascend_950pr=—, rtx4090=—, ppu_m890l=—, b300_sxm=—, rtx4090_48gb=—, h20_96gb=—, rtx_pro_6000=—, ppu_m890p=—, mi355x=—, h800_sxm=—, rtx5090=—, l20=—, h20=—, ppu_m530=—, rtx_pro_5000=—, h100_sxm=—, gb200=—, h200_sxm=—, b200_sxm=—, gb300=— |
| TDP | 650 W | 600 W | 450 W | 850 W | 1400 W | 450 W | 500 W | 600 W | 1000 W | 750 W | 700 W | 575 W | 275 W | 400 W | 450 W | 250 W | 700 W | 1200 W | 700 W | 1000 W | 1400 W | ascend_950pr=0.92×, rtx4090=0.69×, ppu_m890l=1.31×, b300_sxm=2.15×, rtx4090_48gb=0.69×, h20_96gb=0.77×, rtx_pro_6000=0.92×, ppu_m890p=1.54×, mi355x=1.15×, h800_sxm=1.08×, rtx5090=0.88×, l20=0.42×, h20=0.62×, ppu_m530=0.69×, rtx_pro_5000=0.38×, h100_sxm=1.08×, gb200=1.85×, h200_sxm=1.08×, b200_sxm=1.54×, gb300=2.15× |
| SM 架构版本 | 0 | 0 | 89 | 0 | 103 | 89 | 90 | 100 | 0 | 0 | 90 | 100 | 89 | 90 | 0 | 100 | 90 | 100 | 90 | 100 | 103 | — |
| 每节点 GPU 数 | 8 | 4 | 8 | 64 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 4 | 8 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 448 GB/s | 150 GB/s | 28 GB/s | 800 GB/s | 900 GB/s | 28 GB/s | 450 GB/s | 48 GB/s | 800 GB/s | 538 GB/s | 200 GB/s | 48 GB/s | 25 GB/s | 450 GB/s | 400 GB/s | 48 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | ascend_950pr=0.33×, rtx4090=0.06×, ppu_m890l=1.79×, b300_sxm=2.01×, rtx4090_48gb=0.06×, h20_96gb=1.00×, rtx_pro_6000=0.11×, ppu_m890p=1.79×, mi355x=1.20×, h800_sxm=0.45×, rtx5090=0.11×, l20=0.06×, h20=1.00×, ppu_m530=0.89×, rtx_pro_5000=0.11×, h100_sxm=1.00×, gb200=2.01×, h200_sxm=1.00×, b200_sxm=2.01×, gb300=2.01× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | ascend_950pr=1.00×, rtx4090=1.00×, ppu_m890l=16.00×, b300_sxm=2.00×, rtx4090_48gb=1.00×, h20_96gb=1.00×, rtx_pro_6000=1.00×, ppu_m890p=16.00×, mi355x=1.00×, h800_sxm=1.00×, rtx5090=1.00×, l20=1.00×, h20=1.00×, ppu_m530=8.00×, rtx_pro_5000=1.00×, h100_sxm=1.00×, gb200=18.00×, h200_sxm=1.00×, b200_sxm=2.00×, gb300=18.00× |
| 互联拓扑 | fullmesh | fullmesh | pcie | icn_switch | nvswitch | pcie | nvswitch | pcie | icn_switch | fullmesh | nvswitch | pcie | pcie | nvswitch | icn_switch | pcie | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | ascend_950pr=1.00×, rtx4090=0.50×, ppu_m890l=2.00×, b300_sxm=2.00×, rtx4090_48gb=0.50×, h20_96gb=1.00×, rtx_pro_6000=1.00×, ppu_m890p=2.00×, mi355x=1.00×, h800_sxm=1.00×, rtx5090=1.00×, l20=0.50×, h20=1.00×, ppu_m530=2.00×, rtx_pro_5000=1.00×, h100_sxm=1.00×, gb200=1.00×, h200_sxm=1.00×, b200_sxm=2.00×, gb300=1.00× |

## 端到端对比

| 指标 | mi308x | ascend_950pr | rtx4090 | ppu_m890l | b300_sxm | rtx4090_48gb | h20_96gb | rtx_pro_6000 | ppu_m890p | mi355x | h800_sxm | rtx5090 | l20 | h20 | ppu_m530 | rtx_pro_5000 | h100_sxm | gb200 | h200_sxm | b200_sxm | gb300 | 对比(vs mi308x) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **4** | **1** | **1** | **1** | **2** | **4** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **4** | **1** | **1** | **4** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 4 | 8 | 64 | 32 | 8 | 8 | 8 | 128 | 32 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 256 | 8 | 8 | 256 | — |
| TTFT | 1704.676 ms | 3622.650 ms | 7366.754 ms | 2259.996 ms | 2930.735 ms | 7366.754 ms | 2235.357 ms | 4453.465 ms | 4491.154 ms | 3098.170 ms | 1946.656 ms | 4101.310 ms | 8587.601 ms | 2235.357 ms | 3544.656 ms | 5172.690 ms | 1810.681 ms | 4693.206 ms | 1331.453 ms | 742.343 ms | 4663.118 ms | ascend_950pr=2.13×, rtx4090=4.32×, ppu_m890l=1.33×, b300_sxm=1.72×, rtx4090_48gb=4.32×, h20_96gb=1.31×, rtx_pro_6000=2.61×, ppu_m890p=2.63×, mi355x=1.82×, h800_sxm=1.14×, rtx5090=2.41×, l20=5.04×, h20=1.31×, ppu_m530=2.08×, rtx_pro_5000=3.03×, h100_sxm=1.06×, gb200=2.75×, h200_sxm=0.78×, b200_sxm=0.44×, gb300=2.74×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | ascend_950pr=—, rtx4090=—, ppu_m890l=—, b300_sxm=—, rtx4090_48gb=—, h20_96gb=—, rtx_pro_6000=—, ppu_m890p=—, mi355x=—, h800_sxm=—, rtx5090=—, l20=—, h20=—, ppu_m530=—, rtx_pro_5000=—, h100_sxm=—, gb200=—, h200_sxm=—, b200_sxm=—, gb300=—  (越低越好) |
| tokens/s/gpu | 0.587 | 0.276 | 0.136 | 0.442 | 1.365 | 0.136 | 0.447 | 0.225 | 0.445 | 1.291 | 0.514 | 0.244 | 0.116 | 0.447 | 0.282 | 0.193 | 0.552 | 0.852 | 0.751 | 1.347 | 0.858 | ascend_950pr=0.47×, rtx4090=0.23×, ppu_m890l=0.75×, b300_sxm=2.33×, rtx4090_48gb=0.23×, h20_96gb=0.76×, rtx_pro_6000=0.38×, ppu_m890p=0.76×, mi355x=2.20×, h800_sxm=0.88×, rtx5090=0.42×, l20=0.20×, h20=0.76×, ppu_m530=0.48×, rtx_pro_5000=0.33×, h100_sxm=0.94×, gb200=1.45×, h200_sxm=1.28×, b200_sxm=2.29×, gb300=1.46×  (越高越好) |
| Σ sol_math(SDK 口径) | 562.444 ms | 144.204 ms | 345.471 ms | 150.811 ms | 71.164 ms | 345.471 ms | 771.460 ms | 115.705 ms | 278.364 ms | 91.811 ms | 115.388 ms | 137.693 ms | 477.724 ms | 771.460 ms | 235.266 ms | 210.430 ms | 115.446 ms | 92.417 ms | 115.446 ms | 25.671 ms | 62.329 ms | ascend_950pr=0.26×, rtx4090=0.61×, ppu_m890l=0.27×, b300_sxm=0.13×, rtx4090_48gb=0.61×, h20_96gb=1.37×, rtx_pro_6000=0.21×, ppu_m890p=0.49×, mi355x=0.16×, h800_sxm=0.21×, rtx5090=0.24×, l20=0.85×, h20=1.37×, ppu_m530=0.42×, rtx_pro_5000=0.37×, h100_sxm=0.21×, gb200=0.16×, h200_sxm=0.21×, b200_sxm=0.05×, gb300=0.11×  (越低越好) |
| Σ sol_mem(SDK 口径) | 158.765 ms | 306.743 ms | 2009.014 ms | 569.437 ms | 254.239 ms | 2009.014 ms | 172.754 ms | 1119.254 ms | 1133.564 ms | 401.028 ms | 323.098 ms | 1108.088 ms | 2262.230 ms | 172.754 ms | 1128.080 ms | 1137.892 ms | 187.066 ms | 1983.558 ms | 163.431 ms | 74.178 ms | 1983.558 ms | ascend_950pr=1.93×, rtx4090=12.65×, ppu_m890l=3.59×, b300_sxm=1.60×, rtx4090_48gb=12.65×, h20_96gb=1.09×, rtx_pro_6000=7.05×, ppu_m890p=7.14×, mi355x=2.53×, h800_sxm=2.04×, rtx5090=6.98×, l20=14.25×, h20=1.09×, ppu_m530=7.11×, rtx_pro_5000=7.17×, h100_sxm=1.18×, gb200=12.49×, h200_sxm=1.03×, b200_sxm=0.47×, gb300=12.49×  (越低越好) |
| MFU | 83.25 % | 44.49 % | 16.34 % | 21.31 % | 23.86 % | 16.34 % | 87.15 % | 10.07 % | 20.00 % | 19.71 % | 31.50 % | 11.78 % | 19.42 % | 87.15 % | 17.48 % | 16.89 % | 50.12 % | 4.48 % | 50.52 % | 31.07 % | 3.07 % | ascend_950pr=0.53×, rtx4090=0.20×, ppu_m890l=0.26×, b300_sxm=0.29×, rtx4090_48gb=0.20×, h20_96gb=1.05×, rtx_pro_6000=0.12×, ppu_m890p=0.24×, mi355x=0.24×, h800_sxm=0.38×, rtx5090=0.14×, l20=0.23×, h20=1.05×, ppu_m530=0.21×, rtx_pro_5000=0.20×, h100_sxm=0.60×, gb200=0.05×, h200_sxm=0.61×, b200_sxm=0.37×, gb300=0.04×  (越高越好) |
| MBU | 23.50 % | 94.64 % | 95.00 % | 80.46 % | 85.22 % | 95.00 % | 19.51 % | 97.43 % | 81.45 % | 86.10 % | 88.20 % | 94.77 % | 91.95 % | 19.51 % | 83.83 % | 91.33 % | 81.21 % | 96.25 % | 71.52 % | 89.77 % | 97.68 % | ascend_950pr=4.03×, rtx4090=4.04×, ppu_m890l=3.42×, b300_sxm=3.63×, rtx4090_48gb=4.04×, h20_96gb=0.83×, rtx_pro_6000=4.15×, ppu_m890p=3.47×, mi355x=3.66×, h800_sxm=3.75×, rtx5090=4.03×, l20=3.91×, h20=0.83×, ppu_m530=3.57×, rtx_pro_5000=3.89×, h100_sxm=3.46×, gb200=4.10×, h200_sxm=3.04×, b200_sxm=3.82×, gb300=4.16×  (越高越好) |
| 显存合计 / 容量 | 250.1 / 192 GiB (❌ OOM) | 264.7 / 128 GiB (❌ OOM) | 250.1 / 24 GiB (❌ OOM) | 74.7 / 96 GiB (✅) | 271.3 / 288 GiB (✅) | 250.1 / 48 GiB (❌ OOM) | 250.1 / 96 GiB (❌ OOM) | 163.4 / 96 GiB (❌ OOM) | 110.7 / 144 GiB (✅) | 271.3 / 288 GiB (✅) | 250.1 / 80 GiB (❌ OOM) | 163.4 / 32 GiB (❌ OOM) | 250.1 / 48 GiB (❌ OOM) | 250.1 / 141 GiB (❌ OOM) | 74.7 / 64 GiB (❌ OOM) | 163.4 / 72 GiB (❌ OOM) | 250.1 / 80 GiB (❌ OOM) | 182.7 / 185 GiB (✅) | 250.1 / 141 GiB (❌ OOM) | 163.4 / 180 GiB (✅) | 182.7 / 278 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | mi308x | ascend_950pr | rtx4090 | ppu_m890l | b300_sxm | rtx4090_48gb | h20_96gb | rtx_pro_6000 | ppu_m890p | mi355x | h800_sxm | rtx5090 | l20 | h20 | ppu_m530 | rtx_pro_5000 | h100_sxm | gb200 | h200_sxm | b200_sxm | gb300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | max_bs=1  TPOT=2260.00ms  tok/s/gpu=113276.0 | max_bs=4  TPOT=2930.74ms  tok/s/gpu=43676.0 | — | — | — | — | — | — | max_bs=2  TPOT=4491.15ms  tok/s/gpu=114000.0 | max_bs=4  TPOT=3098.17ms  tok/s/gpu=41316.0 | — | — | — | — | — | — | — | max_bs=4  TPOT=4693.21ms  tok/s/gpu=218188.0 | — | max_bs=1  TPOT=742.34ms  tok/s/gpu=43108.0 | max_bs=4  TPOT=4663.12ms  tok/s/gpu=219596.0 |

## 大类耗时对比

| 算子大类 | mi308x | ascend_950pr | rtx4090 | ppu_m890l | b300_sxm | rtx4090_48gb | h20_96gb | rtx_pro_6000 | ppu_m890p | mi355x | h800_sxm | rtx5090 | l20 | h20 | ppu_m530 | rtx_pro_5000 | h100_sxm | gb200 | h200_sxm | b200_sxm | gb300 | 差值(vs mi308x) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 109.312 ms | 139.919 ms | 1748.992 ms | 550.932 ms | 217.652 ms | 1748.992 ms | 108.826 ms | 1020.245 ms | 1101.865 ms | 364.441 ms | 244.859 ms | 1020.245 ms | 1958.871 ms | 108.826 ms | 1101.865 ms | 1020.245 ms | 108.826 ms | 1958.871 ms | 108.826 ms | 54.413 ms | 1958.871 ms | +30.607 ms | 1.28× |
| MoE 计算 | 476.415 ms | 148.124 ms | 292.624 ms | 126.256 ms | 58.948 ms | 292.624 ms | 653.461 ms | 96.712 ms | 233.042 ms | 76.863 ms | 97.739 ms | 115.271 ms | 404.654 ms | 653.461 ms | 196.970 ms | 176.161 ms | 97.788 ms | 77.370 ms | 97.788 ms | 21.492 ms | 51.580 ms | -328.292 ms | 0.31× |
| GEMM | 86.369 ms | 24.467 ms | 54.680 ms | 25.095 ms | 12.445 ms | 54.680 ms | 118.438 ms | 20.150 ms | 45.859 ms | 15.177 ms | 18.201 ms | 23.447 ms | 75.208 ms | 118.438 ms | 39.061 ms | 35.642 ms | 18.209 ms | 15.276 ms | 18.042 ms | 4.411 ms | 10.978 ms | -61.902 ms | 0.28× |
| Elementwise / Norm | 3.499 ms | 11.592 ms | 18.399 ms | 5.455 ms | 9.273 ms | 18.399 ms | 4.524 ms | 11.613 ms | 10.910 ms | 9.273 ms | 5.536 ms | 10.304 ms | 21.466 ms | 4.524 ms | 7.728 ms | 13.800 ms | 5.536 ms | 9.273 ms | 3.864 ms | 2.318 ms | 9.273 ms | +8.092 ms | 3.31× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`ascend_950pr` 单卡吞吐(tokens/s/gpu)= **0.3**,`mi308x` = **0.6**,后者高 **2.13×**。问:为什么 `ascend_950pr` 吞吐更低?

### 第一步:`ascend_950pr` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `ascend_950pr` 的 TTFT?

| 算子大类 | `ascend_950pr` ms(占比) | `mi308x` ms(占比) |
|---|---|---|
| MoE 计算 | 148.124  (45.7%) | 476.415  (70.5%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 139.919  (43.2%) | 109.312  (16.2%) |
| GEMM | 24.467  (7.5%) | 86.369  (12.8%) |
| Elementwise / Norm | 11.592  (3.6%) | 3.499  (0.5%) |

### 第三步:根因 —— 哪个硬件轴让 `ascend_950pr` 受限?

- **MoE 计算**(`ascend_950pr` 耗 **148.12 ms**,占 46%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ascend_950pr` 此轴 = 5.300e+12,`mi308x` = 1.600e+12(差 **0.30×**)。  若 `ascend_950pr` 拥有 `mi308x` 的 mem_bw,这段延时会降到 ≈ 490.66 ms(省 -342.54 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`ascend_950pr` 耗 **139.92 ms**,占 43%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ascend_950pr` 此轴 = 5.300e+12,`mi308x` = 1.600e+12(差 **0.30×**)。  若 `ascend_950pr` 拥有 `mi308x` 的 mem_bw,这段延时会降到 ≈ 463.48 ms(省 -323.56 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`ascend_950pr` 耗 **24.47 ms**,占 8%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ascend_950pr` 此轴 = 5.300e+12,`mi308x` = 1.600e+12(差 **0.30×**)。  若 `ascend_950pr` 拥有 `mi308x` 的 mem_bw,这段延时会降到 ≈ 81.05 ms(省 -56.58 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1704.676 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 562.444 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 158.765 ms |
| MFU(Σ sol_math / 每步实测) | 83.25% |
| MBU(Σ sol_mem / 每步实测)  | 23.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **250.10** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 476.415 | 70.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 109.312 | 16.2% | 2 |
| GEMM | 86.369 | 12.8% | 4 |
| Elementwise / Norm | 3.499 | 0.5% | 4 |
| **合计** | **675.596** | 100.0% | 11 |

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


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 3622.650 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 144.204 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 306.743 ms |
| MFU(Σ sol_math / 每步实测) | 44.49% |
| MBU(Σ sol_mem / 每步实测)  | 94.64% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 224.55 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **264.72** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 148.124 | 45.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 139.919 | 43.2% | 2 |
| GEMM | 24.467 | 7.5% | 4 |
| Elementwise / Norm | 11.592 | 3.6% | 4 |
| **合计** | **324.102** | 100.0% | 11 |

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
| `tc_flops_float16` | `425,000,000,000,000` |
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 7366.754 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 345.471 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2009.014 ms |
| MFU(Σ sol_math / 每步实测) | 16.34% |
| MBU(Σ sol_mem / 每步实测)  | 95.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **250.10** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1748.992 | 82.7% | 2 |
| MoE 计算 | 292.624 | 13.8% | 1 |
| GEMM | 54.680 | 2.6% | 4 |
| Elementwise / Norm | 18.399 | 0.9% | 4 |
| **合计** | **2114.696** | 100.0% | 11 |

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

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2259.996 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **113276.0** |
| prefill tokens/s(单 prefill worker) | 113276.0 |
| seq/s(请求速率) | 28.319 |
| seq/s/gpu | 0.4420 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.442 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 0.04 |
| 激活 activations | 35.94 |
| NCCL / 其他       | 4.20 |
| **合计**          | **74.73** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 2259.996 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 150.811 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 569.437 ms |
| MFU(Σ sol_math / 每步实测) | 21.31% |
| MBU(Σ sol_mem / 每步实测)  | 80.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.73** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 550.932 | 77.8% | 2 |
| MoE 计算 | 126.256 | 17.8% | 1 |
| GEMM | 25.095 | 3.5% | 4 |
| Elementwise / Norm | 5.455 | 0.8% | 4 |
| **合计** | **707.739** | 100.0% | 11 |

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
| `tc_flops_float16` | `383,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2930.735 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **43676.0** |
| prefill tokens/s(单 prefill worker) | 43676.0 |
| seq/s(请求速率) | 10.919 |
| seq/s/gpu | 1.3650 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.365 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 0.15 |
| 激活 activations | 143.75 |
| NCCL / 其他       | 4.20 |
| **合计**          | **271.32** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 2930.735 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 71.164 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 254.239 ms |
| MFU(Σ sol_math / 每步实测) | 23.86% |
| MBU(Σ sol_mem / 每步实测)  | 85.22% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 143.75 |
| NCCL / 其他        | 4.20 |
| **合计**           | **271.32** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 217.652 | 73.0% | 2 |
| MoE 计算 | 58.948 | 19.8% | 1 |
| GEMM | 12.445 | 4.2% | 4 |
| Elementwise / Norm | 9.273 | 3.1% | 4 |
| **合计** | **298.319** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 7366.754 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 345.471 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2009.014 ms |
| MFU(Σ sol_math / 每步实测) | 16.34% |
| MBU(Σ sol_mem / 每步实测)  | 95.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **250.10** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1748.992 | 82.7% | 2 |
| MoE 计算 | 292.624 | 13.8% | 1 |
| GEMM | 54.680 | 2.6% | 4 |
| Elementwise / Norm | 18.399 | 0.9% | 4 |
| **合计** | **2114.696** | 100.0% | 11 |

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


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 2235.357 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 771.460 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 172.754 ms |
| MFU(Σ sol_math / 每步实测) | 87.15% |
| MBU(Σ sol_mem / 每步实测)  | 19.51% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **250.10** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 653.461 | 73.8% | 1 |
| GEMM | 118.438 | 13.4% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 108.826 | 12.3% | 2 |
| Elementwise / Norm | 4.524 | 0.5% | 4 |
| **合计** | **885.249** | 100.0% | 11 |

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


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 4453.465 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 115.705 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1119.254 ms |
| MFU(Σ sol_math / 每步实测) | 10.07% |
| MBU(Σ sol_mem / 每步实测)  | 97.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **163.39** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1020.245 | 88.8% | 2 |
| MoE 计算 | 96.712 | 8.4% | 1 |
| GEMM | 20.150 | 1.8% | 4 |
| Elementwise / Norm | 11.613 | 1.0% | 4 |
| **合计** | **1148.721** | 100.0% | 11 |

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
| `tc_flops_float16` | `468,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4491.154 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **114000.0** |
| prefill tokens/s(单 prefill worker) | 114000.0 |
| seq/s(请求速率) | 28.500 |
| seq/s/gpu | 0.4450 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.445 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 0.07 |
| 激活 activations | 71.88 |
| NCCL / 其他       | 4.20 |
| **合计**          | **110.71** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4491.154 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 278.364 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1133.564 ms |
| MFU(Σ sol_math / 每步实测) | 20.00% |
| MBU(Σ sol_mem / 每步实测)  | 81.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.07 |
| 激活 activations  | 71.88 |
| NCCL / 其他        | 4.20 |
| **合计**           | **110.71** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1101.865 | 79.2% | 2 |
| MoE 计算 | 233.042 | 16.7% | 1 |
| GEMM | 45.859 | 3.3% | 4 |
| Elementwise / Norm | 10.910 | 0.8% | 4 |
| **合计** | **1391.675** | 100.0% | 11 |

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
| `tc_flops_float16` | `415,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3098.170 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **41316.0** |
| prefill tokens/s(单 prefill worker) | 41316.0 |
| seq/s(请求速率) | 10.329 |
| seq/s/gpu | 1.2910 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.291 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 0.15 |
| 激活 activations | 143.75 |
| NCCL / 其他       | 4.20 |
| **合计**          | **271.32** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 3098.170 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 91.811 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 401.028 ms |
| MFU(Σ sol_math / 每步实测) | 19.71% |
| MBU(Σ sol_mem / 每步实测)  | 86.10% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 143.75 |
| NCCL / 其他        | 4.20 |
| **合计**           | **271.32** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 364.441 | 78.2% | 2 |
| MoE 计算 | 76.863 | 16.5% | 1 |
| GEMM | 15.177 | 3.3% | 4 |
| Elementwise / Norm | 9.273 | 2.0% | 4 |
| **合计** | **465.754** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1946.656 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 115.388 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 323.098 ms |
| MFU(Σ sol_math / 每步实测) | 31.50% |
| MBU(Σ sol_mem / 每步实测)  | 88.20% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **250.10** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 244.859 | 66.8% | 2 |
| MoE 计算 | 97.739 | 26.7% | 1 |
| GEMM | 18.201 | 5.0% | 4 |
| Elementwise / Norm | 5.536 | 1.5% | 4 |
| **合计** | **366.335** | 100.0% | 11 |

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


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 4101.310 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 137.693 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1108.088 ms |
| MFU(Σ sol_math / 每步实测) | 11.78% |
| MBU(Σ sol_mem / 每步实测)  | 94.77% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **163.39** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1020.245 | 87.3% | 2 |
| MoE 计算 | 115.271 | 9.9% | 1 |
| GEMM | 23.447 | 2.0% | 4 |
| Elementwise / Norm | 10.304 | 0.9% | 4 |
| **合计** | **1169.267** | 100.0% | 11 |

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
| `tc_flops_float16` | `419,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 8587.601 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 477.724 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2262.230 ms |
| MFU(Σ sol_math / 每步实测) | 19.42% |
| MBU(Σ sol_mem / 每步实测)  | 91.95% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **250.10** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1958.871 | 79.6% | 2 |
| MoE 计算 | 404.654 | 16.4% | 1 |
| GEMM | 75.208 | 3.1% | 4 |
| Elementwise / Norm | 21.466 | 0.9% | 4 |
| **合计** | **2460.199** | 100.0% | 11 |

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


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 2235.357 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 771.460 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 172.754 ms |
| MFU(Σ sol_math / 每步实测) | 87.15% |
| MBU(Σ sol_mem / 每步实测)  | 19.51% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **250.10** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 653.461 | 73.8% | 1 |
| GEMM | 118.438 | 13.4% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 108.826 | 12.3% | 2 |
| Elementwise / Norm | 4.524 | 0.5% | 4 |
| **合计** | **885.249** | 100.0% | 11 |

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


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 3544.656 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 235.266 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1128.080 ms |
| MFU(Σ sol_math / 每步实测) | 17.48% |
| MBU(Σ sol_mem / 每步实测)  | 83.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.73** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1101.865 | 81.9% | 2 |
| MoE 计算 | 196.970 | 14.6% | 1 |
| GEMM | 39.061 | 2.9% | 4 |
| Elementwise / Norm | 7.728 | 0.6% | 4 |
| **合计** | **1345.624** | 100.0% | 11 |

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
| `tc_flops_float16` | `246,000,000,000,000` |
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 5172.690 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 210.430 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1137.892 ms |
| MFU(Σ sol_math / 每步实测) | 16.89% |
| MBU(Σ sol_mem / 每步实测)  | 91.33% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **163.39** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1020.245 | 81.9% | 2 |
| MoE 计算 | 176.161 | 14.1% | 1 |
| GEMM | 35.642 | 2.9% | 4 |
| Elementwise / Norm | 13.800 | 1.1% | 4 |
| **合计** | **1245.847** | 100.0% | 11 |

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
| `tc_flops_float16` | `274,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1810.681 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 115.446 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 187.066 ms |
| MFU(Σ sol_math / 每步实测) | 50.12% |
| MBU(Σ sol_mem / 每步实测)  | 81.21% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **250.10** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 108.826 | 47.2% | 2 |
| MoE 计算 | 97.788 | 42.5% | 1 |
| GEMM | 18.209 | 7.9% | 4 |
| Elementwise / Norm | 5.536 | 2.4% | 4 |
| **合计** | **230.360** | 100.0% | 11 |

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


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4693.206 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **218188.0** |
| prefill tokens/s(单 prefill worker) | 218188.0 |
| seq/s(请求速率) | 54.547 |
| seq/s/gpu | 0.8520 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.852 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 0.15 |
| 激活 activations | 143.75 |
| NCCL / 其他       | 4.20 |
| **合计**          | **182.65** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 4693.206 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 92.417 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1983.558 ms |
| MFU(Σ sol_math / 每步实测) | 4.48% |
| MBU(Σ sol_mem / 每步实测)  | 96.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.15 |
| 激活 activations  | 143.75 |
| NCCL / 其他        | 4.20 |
| **合计**           | **182.65** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1958.871 | 95.1% | 2 |
| MoE 计算 | 77.370 | 3.8% | 1 |
| GEMM | 15.276 | 0.7% | 4 |
| Elementwise / Norm | 9.273 | 0.4% | 4 |
| **合计** | **2060.790** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1331.453 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 115.446 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 163.431 ms |
| MFU(Σ sol_math / 每步实测) | 50.52% |
| MBU(Σ sol_mem / 每步实测)  | 71.52% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **250.10** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 108.826 | 47.6% | 2 |
| MoE 计算 | 97.788 | 42.8% | 1 |
| GEMM | 18.042 | 7.9% | 4 |
| Elementwise / Norm | 3.864 | 1.7% | 4 |
| **合计** | **228.520** | 100.0% | 11 |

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

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 742.343 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **43108.0** |
| prefill tokens/s(单 prefill worker) | 43108.0 |
| seq/s(请求速率) | 10.777 |
| seq/s/gpu | 1.3470 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.347 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 0.04 |
| 激活 activations | 35.94 |
| NCCL / 其他       | 4.20 |
| **合计**          | **163.39** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 742.343 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 25.671 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 74.178 ms |
| MFU(Σ sol_math / 每步实测) | 31.07% |
| MBU(Σ sol_mem / 每步实测)  | 89.77% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **163.39** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 54.413 | 65.8% | 2 |
| MoE 计算 | 21.492 | 26.0% | 1 |
| GEMM | 4.411 | 5.3% | 4 |
| Elementwise / Norm | 2.318 | 2.8% | 4 |
| **合计** | **82.634** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4663.118 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **219596.0** |
| prefill tokens/s(单 prefill worker) | 219596.0 |
| seq/s(请求速率) | 54.899 |
| seq/s/gpu | 0.8580 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.858 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 0.15 |
| 激活 activations | 143.75 |
| NCCL / 其他       | 4.20 |
| **合计**          | **182.65** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 4663.118 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 62.329 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1983.558 ms |
| MFU(Σ sol_math / 每步实测) | 3.07% |
| MBU(Σ sol_mem / 每步实测)  | 97.68% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.15 |
| 激活 activations  | 143.75 |
| NCCL / 其他        | 4.20 |
| **合计**           | **182.65** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1958.871 | 96.5% | 2 |
| MoE 计算 | 51.580 | 2.5% | 1 |
| GEMM | 10.978 | 0.5% | 4 |
| Elementwise / Norm | 9.273 | 0.5% | 4 |
| **合计** | **2030.702** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | gb200 | gb300 | l20 | b200_sxm | b300_sxm | h20_96gb | h800_sxm | rtx5090 | h200_sxm | rtx4090_48gb | ascend_950pr | h100_sxm | mi308x | rtx_pro_5000 | rtx_pro_6000 | ppu_m530 | rtx4090 | mi355x | ppu_m890p | ppu_m890l | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 185 GiB | 278 GiB | 48 GiB | 180 GiB | 288 GiB | 96 GiB | 80 GiB | 32 GiB | 141 GiB | 48 GiB | 128 GiB | 80 GiB | 192 GiB | 72 GiB | 96 GiB | 64 GiB | 24 GiB | 288 GiB | 144 GiB | 96 GiB | gb200=1.31×, gb300=1.97×, l20=0.34×, b200_sxm=1.28×, b300_sxm=2.04×, h20_96gb=0.68×, h800_sxm=0.57×, rtx5090=0.23×, h200_sxm=1.00×, rtx4090_48gb=0.34×, ascend_950pr=0.91×, h100_sxm=0.57×, mi308x=1.36×, rtx_pro_5000=0.51×, rtx_pro_6000=0.68×, ppu_m530=0.45×, rtx4090=0.17×, mi355x=2.04×, ppu_m890p=1.02×, ppu_m890l=0.68× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 0.9 TB/s | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 3.4 TB/s | 1.8 TB/s | 4.8 TB/s | 1.0 TB/s | 1.6 TB/s | 3.4 TB/s | 5.3 TB/s | 1.3 TB/s | 1.6 TB/s | 2.4 TB/s | 1.0 TB/s | 8.0 TB/s | 3.4 TB/s | 3.4 TB/s | gb200=1.95×, gb300=1.95×, l20=0.21×, b200_sxm=1.95×, b300_sxm=1.95×, h20_96gb=1.00×, h800_sxm=0.82×, rtx5090=0.44×, h200_sxm=1.17×, rtx4090_48gb=0.25×, ascend_950pr=0.39×, h100_sxm=0.82×, mi308x=1.29×, rtx_pro_5000=0.33×, rtx_pro_6000=0.39×, ppu_m530=0.59×, rtx4090=0.25×, mi355x=1.95×, ppu_m890p=0.83×, ppu_m890l=0.83× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 239 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 989 TFLOPS | 419 TFLOPS | 989 TFLOPS | 330 TFLOPS | 425 TFLOPS | 989 TFLOPS | 203 TFLOPS | 274 TFLOPS | 468 TFLOPS | 246 TFLOPS | 330 TFLOPS | 2517 TFLOPS | 415 TFLOPS | 383 TFLOPS | gb200=16.89×, gb300=16.89×, l20=1.61×, b200_sxm=15.20×, b300_sxm=15.20×, h20_96gb=1.00×, h800_sxm=6.68×, rtx5090=2.83×, h200_sxm=6.68×, rtx4090_48gb=2.23×, ascend_950pr=2.87×, h100_sxm=6.68×, mi308x=1.37×, rtx_pro_5000=1.85×, rtx_pro_6000=3.16×, ppu_m530=1.66×, rtx4090=2.23×, mi355x=17.00×, ppu_m890p=2.80×, ppu_m890l=2.59× |
| FP8 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 478 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 1979 TFLOPS | 838 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 800 TFLOPS | 1978 TFLOPS | 406 TFLOPS | 549 TFLOPS | 1000 TFLOPS | 491 TFLOPS | 661 TFLOPS | 5033 TFLOPS | 830 TFLOPS | 766 TFLOPS | gb200=16.89×, gb300=16.89×, l20=1.61×, b200_sxm=15.20×, b300_sxm=15.20×, h20_96gb=1.00×, h800_sxm=6.69×, rtx5090=2.83×, h200_sxm=6.68×, rtx4090_48gb=2.23×, ascend_950pr=2.70×, h100_sxm=6.68×, mi308x=1.37×, rtx_pro_5000=1.85×, rtx_pro_6000=3.38×, ppu_m530=1.66×, rtx4090=2.23×, mi355x=17.00×, ppu_m890p=2.80×, ppu_m890l=2.59× |
| FP4 TFLOPS | — | 10000 TFLOPS | 15000 TFLOPS | — | 9000 TFLOPS | 13125 TFLOPS | — | — | 1678 TFLOPS | — | — | 1600 TFLOPS | — | — | 1098 TFLOPS | 2000 TFLOPS | 982 TFLOPS | — | 10066 TFLOPS | 1660 TFLOPS | 1532 TFLOPS | gb200=—, gb300=—, l20=—, b200_sxm=—, b300_sxm=—, h20_96gb=—, h800_sxm=—, rtx5090=—, h200_sxm=—, rtx4090_48gb=—, ascend_950pr=—, h100_sxm=—, mi308x=—, rtx_pro_5000=—, rtx_pro_6000=—, ppu_m530=—, rtx4090=—, mi355x=—, ppu_m890p=—, ppu_m890l=— |
| TDP | 400 W | 1200 W | 1400 W | 275 W | 1000 W | 1400 W | 500 W | 700 W | 575 W | 700 W | 450 W | 600 W | 700 W | 650 W | 250 W | 600 W | 450 W | 450 W | 750 W | 1000 W | 850 W | gb200=3.00×, gb300=3.50×, l20=0.69×, b200_sxm=2.50×, b300_sxm=3.50×, h20_96gb=1.25×, h800_sxm=1.75×, rtx5090=1.44×, h200_sxm=1.75×, rtx4090_48gb=1.12×, ascend_950pr=1.50×, h100_sxm=1.75×, mi308x=1.62×, rtx_pro_5000=0.62×, rtx_pro_6000=1.50×, ppu_m530=1.12×, rtx4090=1.12×, mi355x=1.88×, ppu_m890p=2.50×, ppu_m890l=2.12× |
| SM 架构版本 | 90 | 100 | 103 | 89 | 100 | 103 | 90 | 90 | 100 | 90 | 89 | 0 | 90 | 0 | 100 | 100 | 0 | 89 | 0 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 64 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 900 GB/s | 25 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 200 GB/s | 48 GB/s | 450 GB/s | 28 GB/s | 150 GB/s | 450 GB/s | 448 GB/s | 48 GB/s | 48 GB/s | 400 GB/s | 28 GB/s | 538 GB/s | 800 GB/s | 800 GB/s | gb200=2.00×, gb300=2.00×, l20=0.06×, b200_sxm=2.00×, b300_sxm=2.00×, h20_96gb=1.00×, h800_sxm=0.44×, rtx5090=0.11×, h200_sxm=1.00×, rtx4090_48gb=0.06×, ascend_950pr=0.33×, h100_sxm=1.00×, mi308x=1.00×, rtx_pro_5000=0.11×, rtx_pro_6000=0.11×, ppu_m530=0.89×, rtx4090=0.06×, mi355x=1.19×, ppu_m890p=1.78×, ppu_m890l=1.78× |
| 节点间单 GPU 带宽 | 50 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 800 GB/s | gb200=18.00×, gb300=18.00×, l20=1.00×, b200_sxm=2.00×, b300_sxm=2.00×, h20_96gb=1.00×, h800_sxm=1.00×, rtx5090=1.00×, h200_sxm=1.00×, rtx4090_48gb=1.00×, ascend_950pr=1.00×, h100_sxm=1.00×, mi308x=1.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, ppu_m530=8.00×, rtx4090=1.00×, mi355x=1.00×, ppu_m890p=16.00×, ppu_m890l=16.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | pcie | nvswitch | nvswitch | nvswitch | nvswitch | pcie | nvswitch | pcie | fullmesh | nvswitch | fullmesh | pcie | pcie | icn_switch | pcie | fullmesh | icn_switch | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | gb200=1.00×, gb300=1.00×, l20=0.50×, b200_sxm=2.00×, b300_sxm=2.00×, h20_96gb=1.00×, h800_sxm=1.00×, rtx5090=1.00×, h200_sxm=1.00×, rtx4090_48gb=0.50×, ascend_950pr=1.00×, h100_sxm=1.00×, mi308x=1.00×, rtx_pro_5000=1.00×, rtx_pro_6000=1.00×, ppu_m530=2.00×, rtx4090=0.50×, mi355x=1.00×, ppu_m890p=2.00×, ppu_m890l=2.00× |

## 端到端对比

| 指标 | h20 | gb200 | gb300 | l20 | b200_sxm | b300_sxm | h20_96gb | h800_sxm | rtx5090 | h200_sxm | rtx4090_48gb | ascend_950pr | h100_sxm | mi308x | rtx_pro_5000 | rtx_pro_6000 | ppu_m530 | rtx4090 | mi355x | ppu_m890p | ppu_m890l | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 8 | 64 | 64 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 64 | 64 | — |
| TTFT | 20919.448 ms | 11204.103 ms | 11143.927 ms | 85345.439 ms | 7742.202 ms | 7679.160 ms | 20919.448 ms | 19866.072 ms | 40825.841 ms | 13647.655 ms | 73200.863 ms | 37780.616 ms | 18778.272 ms | 16109.211 ms | 52116.381 ms | 44661.941 ms | 34368.767 ms | 73200.863 ms | 8014.032 ms | 22230.371 ms | 22323.399 ms | gb200=0.54×, gb300=0.53×, l20=4.08×, b200_sxm=0.37×, b300_sxm=0.37×, h20_96gb=1.00×, h800_sxm=0.95×, rtx5090=1.95×, h200_sxm=0.65×, rtx4090_48gb=3.50×, ascend_950pr=1.81×, h100_sxm=0.90×, mi308x=0.77×, rtx_pro_5000=2.49×, rtx_pro_6000=2.13×, ppu_m530=1.64×, rtx4090=3.50×, mi355x=0.38×, ppu_m890p=1.06×, ppu_m890l=1.07×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | gb200=—, gb300=—, l20=—, b200_sxm=—, b300_sxm=—, h20_96gb=—, h800_sxm=—, rtx5090=—, h200_sxm=—, rtx4090_48gb=—, ascend_950pr=—, h100_sxm=—, mi308x=—, rtx_pro_5000=—, rtx_pro_6000=—, ppu_m530=—, rtx4090=—, mi355x=—, ppu_m890p=—, ppu_m890l=—  (越低越好) |
| tokens/s/gpu | 0.048 | 0.089 | 0.090 | 0.012 | 0.129 | 0.130 | 0.048 | 0.050 | 0.024 | 0.073 | 0.014 | 0.026 | 0.053 | 0.062 | 0.019 | 0.022 | 0.029 | 0.014 | 0.125 | 0.045 | 0.045 | gb200=1.85×, gb300=1.88×, l20=0.25×, b200_sxm=2.69×, b300_sxm=2.71×, h20_96gb=1.00×, h800_sxm=1.04×, rtx5090=0.50×, h200_sxm=1.52×, rtx4090_48gb=0.29×, ascend_950pr=0.54×, h100_sxm=1.10×, mi308x=1.29×, rtx_pro_5000=0.40×, rtx_pro_6000=0.46×, ppu_m530=0.60×, rtx4090=0.29×, mi355x=2.60×, ppu_m890p=0.94×, ppu_m890l=0.94×  (越高越好) |
| Σ sol_math(SDK 口径) | 6171.591 ms | 184.829 ms | 124.652 ms | 3821.738 ms | 205.365 ms | 142.323 ms | 6171.591 ms | 923.093 ms | 1101.512 ms | 923.555 ms | 2763.727 ms | 1153.598 ms | 923.555 ms | 4499.485 ms | 1683.392 ms | 925.613 ms | 1882.076 ms | 2763.727 ms | 183.617 ms | 1113.425 ms | 1206.453 ms | gb200=0.03×, gb300=0.02×, l20=0.62×, b200_sxm=0.03×, b300_sxm=0.02×, h20_96gb=1.00×, h800_sxm=0.15×, rtx5090=0.18×, h200_sxm=0.15×, rtx4090_48gb=0.45×, ascend_950pr=0.19×, h100_sxm=0.15×, mi308x=0.73×, rtx_pro_5000=0.27×, rtx_pro_6000=0.15×, ppu_m530=0.30×, rtx4090=0.45×, mi355x=0.03×, ppu_m890p=0.18×, ppu_m890l=0.20×  (越低越好) |
| Σ sol_mem(SDK 口径) | 1041.174 ms | 3964.859 ms | 3964.859 ms | 16480.360 ms | 494.322 ms | 494.322 ms | 1041.174 ms | 2167.622 ms | 8424.260 ms | 1016.300 ms | 14685.701 ms | 1482.440 ms | 1079.360 ms | 1006.442 ms | 8513.253 ms | 8457.601 ms | 8971.975 ms | 14685.701 ms | 787.899 ms | 4518.323 ms | 4518.323 ms | gb200=3.81×, gb300=3.81×, l20=15.83×, b200_sxm=0.47×, b300_sxm=0.47×, h20_96gb=1.00×, h800_sxm=2.08×, rtx5090=8.09×, h200_sxm=0.98×, rtx4090_48gb=14.10×, ascend_950pr=1.42×, h100_sxm=1.04×, mi308x=0.97×, rtx_pro_5000=8.18×, rtx_pro_6000=8.12×, ppu_m530=8.62×, rtx4090=14.10×, mi355x=0.76×, ppu_m890p=4.34×, ppu_m890l=4.34×  (越低越好) |
| MFU | 87.18 % | 4.48 % | 3.07 % | 19.43 % | 31.14 % | 23.86 % | 87.18 % | 31.54 % | 11.78 % | 50.59 % | 16.35 % | 48.74 % | 50.22 % | 83.29 % | 16.91 % | 10.08 % | 17.49 % | 16.35 % | 19.72 % | 20.01 % | 21.32 % | gb200=0.05×, gb300=0.04×, l20=0.22×, b200_sxm=0.36×, b300_sxm=0.27×, h20_96gb=1.00×, h800_sxm=0.36×, rtx5090=0.14×, h200_sxm=0.58×, rtx4090_48gb=0.19×, ascend_950pr=0.56×, h100_sxm=0.58×, mi308x=0.96×, rtx_pro_5000=0.19×, rtx_pro_6000=0.12×, ppu_m530=0.20×, rtx4090=0.19×, mi355x=0.23×, ppu_m890p=0.23×, ppu_m890l=0.24×  (越高越好) |
| MBU | 14.71 % | 96.20 % | 97.63 % | 83.80 % | 74.96 % | 82.88 % | 14.71 % | 74.06 % | 90.13 % | 55.67 % | 86.87 % | 62.63 % | 58.69 % | 18.63 % | 85.50 % | 92.11 % | 83.39 % | 86.87 % | 84.60 % | 81.19 % | 79.86 % | gb200=6.54×, gb300=6.64×, l20=5.70×, b200_sxm=5.10×, b300_sxm=5.64×, h20_96gb=1.00×, h800_sxm=5.04×, rtx5090=6.13×, h200_sxm=3.79×, rtx4090_48gb=5.91×, ascend_950pr=4.26×, h100_sxm=3.99×, mi308x=1.27×, rtx_pro_5000=5.81×, rtx_pro_6000=6.26×, ppu_m530=5.67×, rtx4090=5.91×, mi355x=5.75×, ppu_m890p=5.52×, ppu_m890l=5.43×  (越高越好) |
| 显存合计 / 容量 | 501.8 / 141 GiB (❌ OOM) | 326.4 / 185 GiB (❌ OOM) | 326.4 / 278 GiB (❌ OOM) | 501.8 / 48 GiB (❌ OOM) | 415.1 / 180 GiB (❌ OOM) | 415.1 / 288 GiB (❌ OOM) | 501.8 / 96 GiB (❌ OOM) | 501.8 / 80 GiB (❌ OOM) | 415.1 / 32 GiB (❌ OOM) | 501.8 / 141 GiB (❌ OOM) | 501.8 / 48 GiB (❌ OOM) | 516.4 / 128 GiB (❌ OOM) | 501.8 / 80 GiB (❌ OOM) | 501.8 / 192 GiB (❌ OOM) | 415.1 / 72 GiB (❌ OOM) | 415.1 / 96 GiB (❌ OOM) | 326.4 / 64 GiB (❌ OOM) | 501.8 / 24 GiB (❌ OOM) | 415.1 / 288 GiB (❌ OOM) | 326.4 / 144 GiB (❌ OOM) | 326.4 / 96 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | h20 | gb200 | gb300 | l20 | b200_sxm | b300_sxm | h20_96gb | h800_sxm | rtx5090 | h200_sxm | rtx4090_48gb | ascend_950pr | h100_sxm | mi308x | rtx_pro_5000 | rtx_pro_6000 | ppu_m530 | rtx4090 | mi355x | ppu_m890p | ppu_m890l | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 ms | 3917.742 ms | 3917.742 ms | 15670.968 ms | 435.305 ms | 435.305 ms | 870.609 ms | 1958.871 ms | 8161.963 ms | 870.609 ms | 13991.936 ms | 1119.355 ms | 870.609 ms | 874.496 ms | 8161.963 ms | 8161.963 ms | 8814.920 ms | 13991.936 ms | 728.882 ms | 4407.460 ms | 4407.460 ms | +3047.133 ms | 4.50× |
| MoE 计算 | 5227.690 ms | 154.740 ms | 103.160 ms | 3237.231 ms | 171.933 ms | 117.897 ms | 5227.690 ms | 781.908 ms | 922.167 ms | 782.303 ms | 2340.993 ms | 967.123 ms | 782.303 ms | 3811.321 ms | 1409.286 ms | 773.698 ms | 1575.760 ms | 2340.993 ms | 153.725 ms | 932.166 ms | 1010.050 ms | -5072.950 ms | 0.03× |
| GEMM | 944.341 ms | 30.320 ms | 21.723 ms | 586.645 ms | 33.663 ms | 24.657 ms | 944.341 ms | 141.737 ms | 180.371 ms | 141.635 ms | 424.567 ms | 187.630 ms | 141.803 ms | 688.505 ms | 275.478 ms | 153.072 ms | 307.081 ms | 424.567 ms | 30.123 ms | 181.800 ms | 196.944 ms | -914.021 ms | 0.03× |
| Elementwise / Norm | 36.189 ms | 18.547 ms | 18.547 ms | 171.729 ms | 18.547 ms | 18.547 ms | 36.189 ms | 44.291 ms | 82.430 ms | 30.911 ms | 147.196 ms | 92.733 ms | 44.291 ms | 27.995 ms | 110.397 ms | 92.908 ms | 61.822 ms | 147.196 ms | 18.547 ms | 43.639 ms | 43.639 ms | -17.642 ms | 0.51× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`gb200` = **0.1**,后者高 **1.85×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `gb200` ms(占比) |
|---|---|---|
| MoE 计算 | 5227.690  (73.8%) | 154.740  (3.8%) |
| GEMM | 944.341  (13.3%) | 30.320  (0.7%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609  (12.3%) | 3917.742  (95.1%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **5227.69 ms**,占 74%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`gb200` = 5.000e+15(差 **16.89×**)。  若 `h20` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 309.48 ms(省 4918.21 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **944.34 ms**,占 13%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`gb200` = 5.000e+15(差 **16.89×**)。  若 `h20` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 55.90 ms(省 888.44 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **870.61 ms**,占 12%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`gb200` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `gb200` 的 mem_bw,这段延时会降到 ≈ 446.19 ms(省 424.42 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 20919.448 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6171.591 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1041.174 ms |
| MFU(Σ sol_math / 每步实测) | 87.18% |
| MBU(Σ sol_mem / 每步实测)  | 14.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **501.78** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5227.690 | 73.8% | 1 |
| GEMM | 944.341 | 13.3% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 | 12.3% | 2 |
| Elementwise / Norm | 36.189 | 0.5% | 4 |
| **合计** | **7078.828** | 100.0% | 11 |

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


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 11204.103 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 184.829 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 3964.859 ms |
| MFU(Σ sol_math / 每步实测) | 4.48% |
| MBU(Σ sol_mem / 每步实测)  | 96.20% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **326.41** / 185.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3917.742 | 95.1% | 2 |
| MoE 计算 | 154.740 | 3.8% | 1 |
| GEMM | 30.320 | 0.7% | 4 |
| Elementwise / Norm | 18.547 | 0.5% | 4 |
| **合计** | **4121.348** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 11143.927 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 124.652 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 3964.859 ms |
| MFU(Σ sol_math / 每步实测) | 3.07% |
| MBU(Σ sol_mem / 每步实测)  | 97.63% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **326.41** / 277.5  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3917.742 | 96.5% | 2 |
| MoE 计算 | 103.160 | 2.5% | 1 |
| GEMM | 21.723 | 0.5% | 4 |
| Elementwise / Norm | 18.547 | 0.5% | 4 |
| **合计** | **4061.172** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 85345.439 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3821.738 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16480.360 ms |
| MFU(Σ sol_math / 每步实测) | 19.43% |
| MBU(Σ sol_mem / 每步实测)  | 83.80% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **501.78** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 15670.968 | 79.7% | 2 |
| MoE 计算 | 3237.231 | 16.5% | 1 |
| GEMM | 586.645 | 3.0% | 4 |
| Elementwise / Norm | 171.729 | 0.9% | 4 |
| **合计** | **19666.573** | 100.0% | 11 |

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

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 7742.202 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 205.365 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 494.322 ms |
| MFU(Σ sol_math / 每步实测) | 31.14% |
| MBU(Σ sol_mem / 每步实测)  | 74.96% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **415.07** / 180.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 435.305 | 66.0% | 2 |
| MoE 计算 | 171.933 | 26.1% | 1 |
| GEMM | 33.663 | 5.1% | 4 |
| Elementwise / Norm | 18.547 | 2.8% | 4 |
| **合计** | **659.447** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 7679.160 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 142.323 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 494.322 ms |
| MFU(Σ sol_math / 每步实测) | 23.86% |
| MBU(Σ sol_mem / 每步实测)  | 82.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **415.07** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 435.305 | 73.0% | 2 |
| MoE 计算 | 117.897 | 19.8% | 1 |
| GEMM | 24.657 | 4.1% | 4 |
| Elementwise / Norm | 18.547 | 3.1% | 4 |
| **合计** | **596.405** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 20919.448 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6171.591 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1041.174 ms |
| MFU(Σ sol_math / 每步实测) | 87.18% |
| MBU(Σ sol_mem / 每步实测)  | 14.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **501.78** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5227.690 | 73.8% | 1 |
| GEMM | 944.341 | 13.3% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 | 12.3% | 2 |
| Elementwise / Norm | 36.189 | 0.5% | 4 |
| **合计** | **7078.828** | 100.0% | 11 |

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


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 19866.072 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 923.093 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2167.622 ms |
| MFU(Σ sol_math / 每步实测) | 31.54% |
| MBU(Σ sol_mem / 每步实测)  | 74.06% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **501.78** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1958.871 | 66.9% | 2 |
| MoE 计算 | 781.908 | 26.7% | 1 |
| GEMM | 141.737 | 4.8% | 4 |
| Elementwise / Norm | 44.291 | 1.5% | 4 |
| **合计** | **2926.806** | 100.0% | 11 |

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


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 40825.841 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1101.512 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8424.260 ms |
| MFU(Σ sol_math / 每步实测) | 11.78% |
| MBU(Σ sol_mem / 每步实测)  | 90.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **415.07** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8161.963 | 87.3% | 2 |
| MoE 计算 | 922.167 | 9.9% | 1 |
| GEMM | 180.371 | 1.9% | 4 |
| Elementwise / Norm | 82.430 | 0.9% | 4 |
| **合计** | **9346.930** | 100.0% | 11 |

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
| `tc_flops_float16` | `419,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 13647.655 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 923.555 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1016.300 ms |
| MFU(Σ sol_math / 每步实测) | 50.59% |
| MBU(Σ sol_mem / 每步实测)  | 55.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **501.78** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 | 47.7% | 2 |
| MoE 计算 | 782.303 | 42.9% | 1 |
| GEMM | 141.635 | 7.8% | 4 |
| Elementwise / Norm | 30.911 | 1.7% | 4 |
| **合计** | **1825.459** | 100.0% | 11 |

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

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 73200.863 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2763.727 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14685.701 ms |
| MFU(Σ sol_math / 每步实测) | 16.35% |
| MBU(Σ sol_mem / 每步实测)  | 86.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **501.78** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 13991.936 | 82.8% | 2 |
| MoE 计算 | 2340.993 | 13.8% | 1 |
| GEMM | 424.567 | 2.5% | 4 |
| Elementwise / Norm | 147.196 | 0.9% | 4 |
| **合计** | **16904.692** | 100.0% | 11 |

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


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 37780.616 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1153.598 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1482.440 ms |
| MFU(Σ sol_math / 每步实测) | 48.74% |
| MBU(Σ sol_mem / 每步实测)  | 62.63% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 224.55 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **516.40** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1119.355 | 47.3% | 2 |
| MoE 计算 | 967.123 | 40.9% | 1 |
| GEMM | 187.630 | 7.9% | 4 |
| Elementwise / Norm | 92.733 | 3.9% | 4 |
| **合计** | **2366.841** | 100.0% | 11 |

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
| `tc_flops_float16` | `425,000,000,000,000` |
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 18778.272 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 923.555 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1079.360 ms |
| MFU(Σ sol_math / 每步实测) | 50.22% |
| MBU(Σ sol_mem / 每步实测)  | 58.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **501.78** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 | 47.3% | 2 |
| MoE 计算 | 782.303 | 42.5% | 1 |
| GEMM | 141.803 | 7.7% | 4 |
| Elementwise / Norm | 44.291 | 2.4% | 4 |
| **合计** | **1839.006** | 100.0% | 11 |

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


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 16109.211 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4499.485 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1006.442 ms |
| MFU(Σ sol_math / 每步实测) | 83.29% |
| MBU(Σ sol_mem / 每步实测)  | 18.63% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **501.78** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 3811.321 | 70.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 874.496 | 16.2% | 2 |
| GEMM | 688.505 | 12.7% | 4 |
| Elementwise / Norm | 27.995 | 0.5% | 4 |
| **合计** | **5402.317** | 100.0% | 11 |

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


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 52116.381 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1683.392 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8513.253 ms |
| MFU(Σ sol_math / 每步实测) | 16.91% |
| MBU(Σ sol_mem / 每步实测)  | 85.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **415.07** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8161.963 | 82.0% | 2 |
| MoE 计算 | 1409.286 | 14.2% | 1 |
| GEMM | 275.478 | 2.8% | 4 |
| Elementwise / Norm | 110.397 | 1.1% | 4 |
| **合计** | **9957.124** | 100.0% | 11 |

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
| `tc_flops_float16` | `274,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 44661.941 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 925.613 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8457.601 ms |
| MFU(Σ sol_math / 每步实测) | 10.08% |
| MBU(Σ sol_mem / 每步实测)  | 92.11% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **415.07** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8161.963 | 88.9% | 2 |
| MoE 计算 | 773.698 | 8.4% | 1 |
| GEMM | 153.072 | 1.7% | 4 |
| Elementwise / Norm | 92.908 | 1.0% | 4 |
| **合计** | **9181.640** | 100.0% | 11 |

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
| `tc_flops_float16` | `468,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 34368.767 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1882.076 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8971.975 ms |
| MFU(Σ sol_math / 每步实测) | 17.49% |
| MBU(Σ sol_mem / 每步实测)  | 83.39% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **326.41** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8814.920 | 81.9% | 2 |
| MoE 计算 | 1575.760 | 14.6% | 1 |
| GEMM | 307.081 | 2.9% | 4 |
| Elementwise / Norm | 61.822 | 0.6% | 4 |
| **合计** | **10759.583** | 100.0% | 11 |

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
| `tc_flops_float16` | `246,000,000,000,000` |
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 73200.863 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2763.727 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14685.701 ms |
| MFU(Σ sol_math / 每步实测) | 16.35% |
| MBU(Σ sol_mem / 每步实测)  | 86.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **501.78** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 13991.936 | 82.8% | 2 |
| MoE 计算 | 2340.993 | 13.8% | 1 |
| GEMM | 424.567 | 2.5% | 4 |
| Elementwise / Norm | 147.196 | 0.9% | 4 |
| **合计** | **16904.692** | 100.0% | 11 |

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


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 8014.032 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 183.617 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 787.899 ms |
| MFU(Σ sol_math / 每步实测) | 19.72% |
| MBU(Σ sol_mem / 每步实测)  | 84.60% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **415.07** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 728.882 | 78.3% | 2 |
| MoE 计算 | 153.725 | 16.5% | 1 |
| GEMM | 30.123 | 3.2% | 4 |
| Elementwise / Norm | 18.547 | 2.0% | 4 |
| **合计** | **931.276** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 22230.371 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1113.425 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4518.323 ms |
| MFU(Σ sol_math / 每步实测) | 20.01% |
| MBU(Σ sol_mem / 每步实测)  | 81.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **326.41** / 144.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4407.460 | 79.2% | 2 |
| MoE 计算 | 932.166 | 16.8% | 1 |
| GEMM | 181.800 | 3.3% | 4 |
| Elementwise / Norm | 43.639 | 0.8% | 4 |
| **合计** | **5565.065** | 100.0% | 11 |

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
| `tc_flops_float16` | `415,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 22323.399 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1206.453 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4518.323 ms |
| MFU(Σ sol_math / 每步实测) | 21.32% |
| MBU(Σ sol_mem / 每步实测)  | 79.86% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **326.41** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4407.460 | 77.9% | 2 |
| MoE 计算 | 1010.050 | 17.9% | 1 |
| GEMM | 196.944 | 3.5% | 4 |
| Elementwise / Norm | 43.639 | 0.8% | 4 |
| **合计** | **5658.093** | 100.0% | 11 |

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
| `tc_flops_float16` | `383,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | b300_sxm | gb300 | h100_sxm | b200_sxm | mi308x | rtx5090 | ascend_950pr | h800_sxm | gb200 | rtx_pro_5000 | h200_sxm | mi355x | ppu_m890p | rtx4090 | l20 | rtx_pro_6000 | ppu_m530 | ppu_m890l | rtx4090_48gb | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 288 GiB | 278 GiB | 80 GiB | 180 GiB | 192 GiB | 32 GiB | 128 GiB | 80 GiB | 185 GiB | 72 GiB | 141 GiB | 288 GiB | 144 GiB | 24 GiB | 48 GiB | 96 GiB | 64 GiB | 96 GiB | 48 GiB | h20_96gb=0.68×, b300_sxm=2.04×, gb300=1.97×, h100_sxm=0.57×, b200_sxm=1.28×, mi308x=1.36×, rtx5090=0.23×, ascend_950pr=0.91×, h800_sxm=0.57×, gb200=1.31×, rtx_pro_5000=0.51×, h200_sxm=1.00×, mi355x=2.04×, ppu_m890p=1.02×, rtx4090=0.17×, l20=0.34×, rtx_pro_6000=0.68×, ppu_m530=0.45×, ppu_m890l=0.68×, rtx4090_48gb=0.34× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 5.3 TB/s | 1.8 TB/s | 1.6 TB/s | 3.4 TB/s | 8.0 TB/s | 1.3 TB/s | 4.8 TB/s | 8.0 TB/s | 3.4 TB/s | 1.0 TB/s | 0.9 TB/s | 1.6 TB/s | 2.4 TB/s | 3.4 TB/s | 1.0 TB/s | h20_96gb=1.00×, b300_sxm=1.95×, gb300=1.95×, h100_sxm=0.82×, b200_sxm=1.95×, mi308x=1.29×, rtx5090=0.44×, ascend_950pr=0.39×, h800_sxm=0.82×, gb200=1.95×, rtx_pro_5000=0.33×, h200_sxm=1.17×, mi355x=1.95×, ppu_m890p=0.83×, rtx4090=0.25×, l20=0.21×, rtx_pro_6000=0.39×, ppu_m530=0.59×, ppu_m890l=0.83×, rtx4090_48gb=0.25× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 203 TFLOPS | 419 TFLOPS | 425 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 274 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 415 TFLOPS | 330 TFLOPS | 239 TFLOPS | 468 TFLOPS | 246 TFLOPS | 383 TFLOPS | 330 TFLOPS | h20_96gb=1.00×, b300_sxm=15.20×, gb300=16.89×, h100_sxm=6.68×, b200_sxm=15.20×, mi308x=1.37×, rtx5090=2.83×, ascend_950pr=2.87×, h800_sxm=6.68×, gb200=16.89×, rtx_pro_5000=1.85×, h200_sxm=6.68×, mi355x=17.00×, ppu_m890p=2.80×, rtx4090=2.23×, l20=1.61×, rtx_pro_6000=3.16×, ppu_m530=1.66×, ppu_m890l=2.59×, rtx4090_48gb=2.23× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 406 TFLOPS | 838 TFLOPS | 800 TFLOPS | 1979 TFLOPS | 5000 TFLOPS | 549 TFLOPS | 1978 TFLOPS | 5033 TFLOPS | 830 TFLOPS | 661 TFLOPS | 478 TFLOPS | 1000 TFLOPS | 491 TFLOPS | 766 TFLOPS | 661 TFLOPS | h20_96gb=1.00×, b300_sxm=15.20×, gb300=16.89×, h100_sxm=6.68×, b200_sxm=15.20×, mi308x=1.37×, rtx5090=2.83×, ascend_950pr=2.70×, h800_sxm=6.69×, gb200=16.89×, rtx_pro_5000=1.85×, h200_sxm=6.68×, mi355x=17.00×, ppu_m890p=2.80×, rtx4090=2.23×, l20=1.61×, rtx_pro_6000=3.38×, ppu_m530=1.66×, ppu_m890l=2.59×, rtx4090_48gb=2.23× |
| FP4 TFLOPS | — | — | 13125 TFLOPS | 15000 TFLOPS | — | 9000 TFLOPS | — | 1678 TFLOPS | 1600 TFLOPS | — | 10000 TFLOPS | 1098 TFLOPS | — | 10066 TFLOPS | 1660 TFLOPS | — | — | 2000 TFLOPS | 982 TFLOPS | 1532 TFLOPS | — | h20_96gb=—, b300_sxm=—, gb300=—, h100_sxm=—, b200_sxm=—, mi308x=—, rtx5090=—, ascend_950pr=—, h800_sxm=—, gb200=—, rtx_pro_5000=—, h200_sxm=—, mi355x=—, ppu_m890p=—, rtx4090=—, l20=—, rtx_pro_6000=—, ppu_m530=—, ppu_m890l=—, rtx4090_48gb=— |
| TDP | 400 W | 500 W | 1400 W | 1400 W | 700 W | 1000 W | 650 W | 575 W | 600 W | 700 W | 1200 W | 250 W | 700 W | 750 W | 1000 W | 450 W | 275 W | 600 W | 450 W | 850 W | 450 W | h20_96gb=1.25×, b300_sxm=3.50×, gb300=3.50×, h100_sxm=1.75×, b200_sxm=2.50×, mi308x=1.62×, rtx5090=1.44×, ascend_950pr=1.50×, h800_sxm=1.75×, gb200=3.00×, rtx_pro_5000=0.62×, h200_sxm=1.75×, mi355x=1.88×, ppu_m890p=2.50×, rtx4090=1.12×, l20=0.69×, rtx_pro_6000=1.50×, ppu_m530=1.12×, ppu_m890l=2.12×, rtx4090_48gb=1.12× |
| SM 架构版本 | 90 | 90 | 103 | 103 | 90 | 100 | 0 | 100 | 0 | 90 | 100 | 100 | 90 | 0 | 0 | 89 | 89 | 100 | 0 | 0 | 89 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 64 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 448 GB/s | 48 GB/s | 150 GB/s | 200 GB/s | 900 GB/s | 48 GB/s | 450 GB/s | 538 GB/s | 800 GB/s | 28 GB/s | 25 GB/s | 48 GB/s | 400 GB/s | 800 GB/s | 28 GB/s | h20_96gb=1.00×, b300_sxm=2.00×, gb300=2.00×, h100_sxm=1.00×, b200_sxm=2.00×, mi308x=1.00×, rtx5090=0.11×, ascend_950pr=0.33×, h800_sxm=0.44×, gb200=2.00×, rtx_pro_5000=0.11×, h200_sxm=1.00×, mi355x=1.19×, ppu_m890p=1.78×, rtx4090=0.06×, l20=0.06×, rtx_pro_6000=0.11×, ppu_m530=0.89×, ppu_m890l=1.78×, rtx4090_48gb=0.06× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 800 GB/s | 50 GB/s | h20_96gb=1.00×, b300_sxm=2.00×, gb300=18.00×, h100_sxm=1.00×, b200_sxm=2.00×, mi308x=1.00×, rtx5090=1.00×, ascend_950pr=1.00×, h800_sxm=1.00×, gb200=18.00×, rtx_pro_5000=1.00×, h200_sxm=1.00×, mi355x=1.00×, ppu_m890p=16.00×, rtx4090=1.00×, l20=1.00×, rtx_pro_6000=1.00×, ppu_m530=8.00×, ppu_m890l=16.00×, rtx4090_48gb=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | pcie | fullmesh | nvswitch | nvswitch | pcie | nvswitch | fullmesh | icn_switch | pcie | pcie | pcie | icn_switch | icn_switch | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 32 GB/s | h20_96gb=1.00×, b300_sxm=2.00×, gb300=1.00×, h100_sxm=1.00×, b200_sxm=2.00×, mi308x=1.00×, rtx5090=1.00×, ascend_950pr=1.00×, h800_sxm=1.00×, gb200=1.00×, rtx_pro_5000=1.00×, h200_sxm=1.00×, mi355x=1.00×, ppu_m890p=2.00×, rtx4090=0.50×, l20=0.50×, rtx_pro_6000=1.00×, ppu_m530=2.00×, ppu_m890l=2.00×, rtx4090_48gb=0.50× |

## 端到端对比

| 指标 | h20 | h20_96gb | b300_sxm | gb300 | h100_sxm | b200_sxm | mi308x | rtx5090 | ascend_950pr | h800_sxm | gb200 | rtx_pro_5000 | h200_sxm | mi355x | ppu_m890p | rtx4090 | l20 | rtx_pro_6000 | ppu_m530 | ppu_m890l | rtx4090_48gb | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 4 | 8 | 64 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 64 | 64 | 8 | — |
| TTFT | 46056.352 ms | 46056.352 ms | 17520.601 ms | 24450.134 ms | 42718.206 ms | 17646.685 ms | 35480.982 ms | 91261.816 ms | 86372.633 ms | 44893.807 ms | 24570.487 ms | 117103.476 ms | 30897.721 ms | 18190.343 ms | 49548.460 ms | 163556.062 ms | 190704.270 ms | 100155.591 ms | 75945.133 ms | 49734.515 ms | 163556.062 ms | h20_96gb=1.00×, b300_sxm=0.38×, gb300=0.53×, h100_sxm=0.93×, b200_sxm=0.38×, mi308x=0.77×, rtx5090=1.98×, ascend_950pr=1.88×, h800_sxm=0.97×, gb200=0.53×, rtx_pro_5000=2.54×, h200_sxm=0.67×, mi355x=0.39×, ppu_m890p=1.08×, rtx4090=3.55×, l20=4.14×, rtx_pro_6000=2.17×, ppu_m530=1.65×, ppu_m890l=1.08×, rtx4090_48gb=3.55×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20_96gb=—, b300_sxm=—, gb300=—, h100_sxm=—, b200_sxm=—, mi308x=—, rtx5090=—, ascend_950pr=—, h800_sxm=—, gb200=—, rtx_pro_5000=—, h200_sxm=—, mi355x=—, ppu_m890p=—, rtx4090=—, l20=—, rtx_pro_6000=—, ppu_m530=—, ppu_m890l=—, rtx4090_48gb=—  (越低越好) |
| tokens/s/gpu | 0.022 | 0.022 | 0.057 | 0.041 | 0.023 | 0.057 | 0.028 | 0.011 | 0.012 | 0.022 | 0.041 | 0.009 | 0.032 | 0.055 | 0.020 | 0.006 | 0.005 | 0.010 | 0.013 | 0.020 | 0.006 | h20_96gb=1.00×, b300_sxm=2.59×, gb300=1.86×, h100_sxm=1.05×, b200_sxm=2.59×, mi308x=1.27×, rtx5090=0.50×, ascend_950pr=0.55×, h800_sxm=1.00×, gb200=1.86×, rtx_pro_5000=0.41×, h200_sxm=1.45×, mi355x=2.50×, ppu_m890p=0.91×, rtx4090=0.27×, l20=0.23×, rtx_pro_6000=0.45×, ppu_m530=0.59×, ppu_m890l=0.91×, rtx4090_48gb=0.27×  (越高越好) |
| Σ sol_math(SDK 口径) | 12343.169 ms | 12343.169 ms | 284.645 ms | 249.303 ms | 1847.107 ms | 410.729 ms | 8998.961 ms | 2203.020 ms | 2307.192 ms | 1846.185 ms | 369.656 ms | 3366.778 ms | 1847.107 ms | 367.232 ms | 2226.846 ms | 5527.448 ms | 7643.469 ms | 1851.222 ms | 3764.145 ms | 2412.901 ms | 5527.448 ms | h20_96gb=1.00×, b300_sxm=0.02×, gb300=0.02×, h100_sxm=0.15×, b200_sxm=0.03×, mi308x=0.73×, rtx5090=0.18×, ascend_950pr=0.19×, h800_sxm=0.15×, gb200=0.03×, rtx_pro_5000=0.27×, h200_sxm=0.15×, mi355x=0.03×, ppu_m890p=0.18×, rtx4090=0.45×, l20=0.62×, rtx_pro_6000=0.15×, ppu_m530=0.30×, ppu_m890l=0.20×, rtx4090_48gb=0.45×  (越低越好) |
| Σ sol_mem(SDK 口径) | 2033.654 ms | 2033.654 ms | 974.486 ms | 7927.460 ms | 2099.125 ms | 974.486 ms | 1975.216 ms | 16785.599 ms | 2826.093 ms | 4275.648 ms | 7927.460 ms | 16942.238 ms | 1991.007 ms | 1561.641 ms | 9031.335 ms | 29173.342 ms | 32729.652 ms | 16844.283 ms | 17936.427 ms | 9031.335 ms | 29173.342 ms | h20_96gb=1.00×, b300_sxm=0.48×, gb300=3.90×, h100_sxm=1.03×, b200_sxm=0.48×, mi308x=0.97×, rtx5090=8.25×, ascend_950pr=1.39×, h800_sxm=2.10×, gb200=3.90×, rtx_pro_5000=8.33×, h200_sxm=0.98×, mi355x=0.77×, ppu_m890p=4.44×, rtx4090=14.35×, l20=16.09×, rtx_pro_6000=8.28×, ppu_m530=8.82×, ppu_m890l=4.44×, rtx4090_48gb=14.35×  (越低越好) |
| MFU | 87.19 % | 87.19 % | 23.87 % | 3.07 % | 50.23 % | 31.15 % | 83.29 % | 11.79 % | 48.75 % | 31.54 % | 4.48 % | 16.91 % | 50.60 % | 19.72 % | 20.01 % | 16.35 % | 19.43 % | 10.08 % | 17.49 % | 21.32 % | 16.35 % | h20_96gb=1.00×, b300_sxm=0.27×, gb300=0.04×, h100_sxm=0.58×, b200_sxm=0.36×, mi308x=0.96×, rtx5090=0.14×, ascend_950pr=0.56×, h800_sxm=0.36×, gb200=0.05×, rtx_pro_5000=0.19×, h200_sxm=0.58×, mi355x=0.23×, ppu_m890p=0.23×, rtx4090=0.19×, l20=0.22×, rtx_pro_6000=0.12×, ppu_m530=0.20×, ppu_m890l=0.24×, rtx4090_48gb=0.19×  (越高越好) |
| MBU | 14.36 % | 14.36 % | 81.71 % | 97.60 % | 57.08 % | 73.90 % | 18.28 % | 89.80 % | 59.72 % | 73.05 % | 96.18 % | 85.08 % | 54.54 % | 83.85 % | 81.15 % | 86.29 % | 83.22 % | 91.73 % | 83.35 % | 79.81 % | 86.29 % | h20_96gb=1.00×, b300_sxm=5.69×, gb300=6.79×, h100_sxm=3.97×, b200_sxm=5.14×, mi308x=1.27×, rtx5090=6.25×, ascend_950pr=4.16×, h800_sxm=5.09×, gb200=6.70×, rtx_pro_5000=5.92×, h200_sxm=3.80×, mi355x=5.84×, ppu_m890p=5.65×, rtx4090=6.01×, l20=5.79×, rtx_pro_6000=6.39×, ppu_m530=5.80×, ppu_m890l=5.56×, rtx4090_48gb=6.01×  (越高越好) |
| 显存合计 / 容量 | 789.4 / 141 GiB (❌ OOM) | 789.4 / 96 GiB (❌ OOM) | 702.7 / 288 GiB (❌ OOM) | 614.0 / 278 GiB (❌ OOM) | 789.4 / 80 GiB (❌ OOM) | 702.7 / 180 GiB (❌ OOM) | 789.4 / 192 GiB (❌ OOM) | 702.7 / 32 GiB (❌ OOM) | 804.0 / 128 GiB (❌ OOM) | 789.4 / 80 GiB (❌ OOM) | 614.0 / 185 GiB (❌ OOM) | 702.7 / 72 GiB (❌ OOM) | 789.4 / 141 GiB (❌ OOM) | 702.7 / 288 GiB (❌ OOM) | 614.0 / 144 GiB (❌ OOM) | 789.4 / 24 GiB (❌ OOM) | 789.4 / 48 GiB (❌ OOM) | 702.7 / 96 GiB (❌ OOM) | 614.0 / 64 GiB (❌ OOM) | 614.0 / 96 GiB (❌ OOM) | 789.4 / 48 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b300_sxm | gb300 | h100_sxm | b200_sxm | mi308x | rtx5090 | ascend_950pr | h800_sxm | gb200 | rtx_pro_5000 | h200_sxm | mi355x | ppu_m890p | rtx4090 | l20 | rtx_pro_6000 | ppu_m530 | ppu_m890l | rtx4090_48gb | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.219 ms | 1741.219 ms | 870.609 ms | 7835.484 ms | 1741.219 ms | 870.609 ms | 1748.992 ms | 16323.925 ms | 2238.710 ms | 3917.742 ms | 7835.484 ms | 16323.925 ms | 1741.219 ms | 1457.764 ms | 8814.920 ms | 27983.872 ms | 31341.937 ms | 16323.925 ms | 17629.839 ms | 8814.920 ms | 27983.872 ms | 0.000 ms | 1.00× |
| MoE 计算 | 10455.380 ms | 10455.380 ms | 235.794 ms | 206.319 ms | 1564.607 ms | 343.866 ms | 7622.641 ms | 1844.334 ms | 1934.245 ms | 1563.816 ms | 309.479 ms | 2818.572 ms | 1564.607 ms | 307.450 ms | 1864.333 ms | 4681.985 ms | 6474.461 ms | 1547.396 ms | 3151.520 ms | 2020.099 ms | 4681.985 ms | 0.000 ms | 1.00× |
| GEMM | 1888.229 ms | 1888.229 ms | 49.082 ms | 43.215 ms | 283.052 ms | 67.095 ms | 1376.660 ms | 359.711 ms | 374.101 ms | 282.920 ms | 60.408 ms | 549.578 ms | 282.885 ms | 60.013 ms | 363.054 ms | 847.296 ms | 1171.145 ms | 304.982 ms | 613.390 ms | 393.342 ms | 847.296 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 72.377 ms | 72.377 ms | 37.093 ms | 37.093 ms | 88.581 ms | 37.093 ms | 55.990 ms | 164.859 ms | 185.467 ms | 88.581 ms | 37.093 ms | 220.794 ms | 61.822 ms | 37.093 ms | 87.279 ms | 294.392 ms | 343.457 ms | 185.815 ms | 123.645 ms | 87.279 ms | 294.392 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`h20_96gb` = **0.0**,后者高 **1.00×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| MoE 计算 | 10455.380  (73.9%) | 10455.380  (73.9%) |
| GEMM | 1888.229  (13.3%) | 1888.229  (13.3%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.219  (12.3%) | 1741.219  (12.3%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **10455.38 ms**,占 74%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 10455.38 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **1888.23 ms**,占 13%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 1888.23 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **1741.22 ms**,占 12%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 1741.22 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 46056.352 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12343.169 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2033.654 ms |
| MFU(Σ sol_math / 每步实测) | 87.19% |
| MBU(Σ sol_mem / 每步实测)  | 14.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **789.42** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 10455.380 | 73.9% | 1 |
| GEMM | 1888.229 | 13.3% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.219 | 12.3% | 2 |
| Elementwise / Norm | 72.377 | 0.5% | 4 |
| **合计** | **14157.205** | 100.0% | 11 |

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


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 46056.352 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12343.169 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2033.654 ms |
| MFU(Σ sol_math / 每步实测) | 87.19% |
| MBU(Σ sol_mem / 每步实测)  | 14.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **789.42** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 10455.380 | 73.9% | 1 |
| GEMM | 1888.229 | 13.3% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.219 | 12.3% | 2 |
| Elementwise / Norm | 72.377 | 0.5% | 4 |
| **合计** | **14157.205** | 100.0% | 11 |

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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 17520.601 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 284.645 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 974.486 ms |
| MFU(Σ sol_math / 每步实测) | 23.87% |
| MBU(Σ sol_mem / 每步实测)  | 81.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **702.71** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 | 73.0% | 2 |
| MoE 计算 | 235.794 | 19.8% | 1 |
| GEMM | 49.082 | 4.1% | 4 |
| Elementwise / Norm | 37.093 | 3.1% | 4 |
| **合计** | **1192.579** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 24450.134 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 249.303 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7927.460 ms |
| MFU(Σ sol_math / 每步实测) | 3.07% |
| MBU(Σ sol_mem / 每步实测)  | 97.60% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **614.04** / 277.5  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7835.484 | 96.5% | 2 |
| MoE 计算 | 206.319 | 2.5% | 1 |
| GEMM | 43.215 | 0.5% | 4 |
| Elementwise / Norm | 37.093 | 0.5% | 4 |
| **合计** | **8122.112** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 42718.206 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1847.107 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2099.125 ms |
| MFU(Σ sol_math / 每步实测) | 50.23% |
| MBU(Σ sol_mem / 每步实测)  | 57.08% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **789.42** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.219 | 47.3% | 2 |
| MoE 计算 | 1564.607 | 42.5% | 1 |
| GEMM | 283.052 | 7.7% | 4 |
| Elementwise / Norm | 88.581 | 2.4% | 4 |
| **合计** | **3677.459** | 100.0% | 11 |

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


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 17646.685 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 410.729 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 974.486 ms |
| MFU(Σ sol_math / 每步实测) | 31.15% |
| MBU(Σ sol_mem / 每步实测)  | 73.90% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **702.71** / 180.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 | 66.0% | 2 |
| MoE 计算 | 343.866 | 26.1% | 1 |
| GEMM | 67.095 | 5.1% | 4 |
| Elementwise / Norm | 37.093 | 2.8% | 4 |
| **合计** | **1318.663** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 35480.982 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8998.961 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1975.216 ms |
| MFU(Σ sol_math / 每步实测) | 83.29% |
| MBU(Σ sol_mem / 每步实测)  | 18.28% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **789.42** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7622.641 | 70.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1748.992 | 16.2% | 2 |
| GEMM | 1376.660 | 12.7% | 4 |
| Elementwise / Norm | 55.990 | 0.5% | 4 |
| **合计** | **10804.283** | 100.0% | 11 |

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


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 91261.816 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2203.020 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16785.599 ms |
| MFU(Σ sol_math / 每步实测) | 11.79% |
| MBU(Σ sol_mem / 每步实测)  | 89.80% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **702.71** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 16323.925 | 87.3% | 2 |
| MoE 计算 | 1844.334 | 9.9% | 1 |
| GEMM | 359.711 | 1.9% | 4 |
| Elementwise / Norm | 164.859 | 0.9% | 4 |
| **合计** | **18692.830** | 100.0% | 11 |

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
| `tc_flops_float16` | `419,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 86372.633 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2307.192 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2826.093 ms |
| MFU(Σ sol_math / 每步实测) | 48.75% |
| MBU(Σ sol_mem / 每步实测)  | 59.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 224.55 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **804.03** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2238.710 | 47.3% | 2 |
| MoE 计算 | 1934.245 | 40.9% | 1 |
| GEMM | 374.101 | 7.9% | 4 |
| Elementwise / Norm | 185.467 | 3.9% | 4 |
| **合计** | **4732.523** | 100.0% | 11 |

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
| `tc_flops_float16` | `425,000,000,000,000` |
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 44893.807 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1846.185 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4275.648 ms |
| MFU(Σ sol_math / 每步实测) | 31.54% |
| MBU(Σ sol_mem / 每步实测)  | 73.05% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **789.42** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3917.742 | 66.9% | 2 |
| MoE 计算 | 1563.816 | 26.7% | 1 |
| GEMM | 282.920 | 4.8% | 4 |
| Elementwise / Norm | 88.581 | 1.5% | 4 |
| **合计** | **5853.060** | 100.0% | 11 |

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

## TTFT SLO 扫描:`gb200` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 24570.487 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 369.656 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7927.460 ms |
| MFU(Σ sol_math / 每步实测) | 4.48% |
| MBU(Σ sol_mem / 每步实测)  | 96.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **614.04** / 185.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7835.484 | 95.1% | 2 |
| MoE 计算 | 309.479 | 3.8% | 1 |
| GEMM | 60.408 | 0.7% | 4 |
| Elementwise / Norm | 37.093 | 0.5% | 4 |
| **合计** | **8242.465** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 117103.476 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3366.778 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16942.238 ms |
| MFU(Σ sol_math / 每步实测) | 16.91% |
| MBU(Σ sol_mem / 每步实测)  | 85.08% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **702.71** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 16323.925 | 82.0% | 2 |
| MoE 计算 | 2818.572 | 14.2% | 1 |
| GEMM | 549.578 | 2.8% | 4 |
| Elementwise / Norm | 220.794 | 1.1% | 4 |
| **合计** | **19912.869** | 100.0% | 11 |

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
| `tc_flops_float16` | `274,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 30897.721 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1847.107 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1991.007 ms |
| MFU(Σ sol_math / 每步实测) | 50.60% |
| MBU(Σ sol_mem / 每步实测)  | 54.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **789.42** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.219 | 47.7% | 2 |
| MoE 计算 | 1564.607 | 42.9% | 1 |
| GEMM | 282.885 | 7.7% | 4 |
| Elementwise / Norm | 61.822 | 1.7% | 4 |
| **合计** | **3650.532** | 100.0% | 11 |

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


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 18190.343 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 367.232 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1561.641 ms |
| MFU(Σ sol_math / 每步实测) | 19.72% |
| MBU(Σ sol_mem / 每步实测)  | 83.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **702.71** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1457.764 | 78.3% | 2 |
| MoE 计算 | 307.450 | 16.5% | 1 |
| GEMM | 60.013 | 3.2% | 4 |
| Elementwise / Norm | 37.093 | 2.0% | 4 |
| **合计** | **1862.321** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 49548.460 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2226.846 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9031.335 ms |
| MFU(Σ sol_math / 每步实测) | 20.01% |
| MBU(Σ sol_mem / 每步实测)  | 81.15% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **614.04** / 144.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8814.920 | 79.2% | 2 |
| MoE 计算 | 1864.333 | 16.8% | 1 |
| GEMM | 363.054 | 3.3% | 4 |
| Elementwise / Norm | 87.279 | 0.8% | 4 |
| **合计** | **11129.585** | 100.0% | 11 |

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
| `tc_flops_float16` | `415,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 163556.062 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5527.448 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29173.342 ms |
| MFU(Σ sol_math / 每步实测) | 16.35% |
| MBU(Σ sol_mem / 每步实测)  | 86.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **789.42** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 27983.872 | 82.8% | 2 |
| MoE 计算 | 4681.985 | 13.8% | 1 |
| GEMM | 847.296 | 2.5% | 4 |
| Elementwise / Norm | 294.392 | 0.9% | 4 |
| **合计** | **33807.545** | 100.0% | 11 |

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

## TTFT SLO 扫描:`l20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 190704.270 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7643.469 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 32729.652 ms |
| MFU(Σ sol_math / 每步实测) | 19.43% |
| MBU(Σ sol_mem / 每步实测)  | 83.22% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **789.42** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 31341.937 | 79.7% | 2 |
| MoE 计算 | 6474.461 | 16.5% | 1 |
| GEMM | 1171.145 | 3.0% | 4 |
| Elementwise / Norm | 343.457 | 0.9% | 4 |
| **合计** | **39331.000** | 100.0% | 11 |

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


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 100155.591 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1851.222 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16844.283 ms |
| MFU(Σ sol_math / 每步实测) | 10.08% |
| MBU(Σ sol_mem / 每步实测)  | 91.73% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **702.71** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 16323.925 | 88.9% | 2 |
| MoE 计算 | 1547.396 | 8.4% | 1 |
| GEMM | 304.982 | 1.7% | 4 |
| Elementwise / Norm | 185.815 | 1.0% | 4 |
| **合计** | **18362.119** | 100.0% | 11 |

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
| `tc_flops_float16` | `468,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 75945.133 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3764.145 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 17936.427 ms |
| MFU(Σ sol_math / 每步实测) | 17.49% |
| MBU(Σ sol_mem / 每步实测)  | 83.35% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **614.04** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 17629.839 | 81.9% | 2 |
| MoE 计算 | 3151.520 | 14.6% | 1 |
| GEMM | 613.390 | 2.9% | 4 |
| Elementwise / Norm | 123.645 | 0.6% | 4 |
| **合计** | **21518.394** | 100.0% | 11 |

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
| `tc_flops_float16` | `246,000,000,000,000` |
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 49734.515 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2412.901 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9031.335 ms |
| MFU(Σ sol_math / 每步实测) | 21.32% |
| MBU(Σ sol_mem / 每步实测)  | 79.81% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **614.04** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8814.920 | 77.9% | 2 |
| MoE 计算 | 2020.099 | 17.9% | 1 |
| GEMM | 393.342 | 3.5% | 4 |
| Elementwise / Norm | 87.279 | 0.8% | 4 |
| **合计** | **11315.640** | 100.0% | 11 |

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
| `tc_flops_float16` | `383,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 163556.062 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5527.448 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29173.342 ms |
| MFU(Σ sol_math / 每步实测) | 16.35% |
| MBU(Σ sol_mem / 每步实测)  | 86.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **789.42** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 27983.872 | 82.8% | 2 |
| MoE 计算 | 4681.985 | 13.8% | 1 |
| GEMM | 847.296 | 2.5% | 4 |
| Elementwise / Norm | 294.392 | 0.9% | 4 |
| **合计** | **33807.545** | 100.0% | 11 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | h20_96gb | h20 | gb300 | gb200 | h800_sxm | b200_sxm | rtx_pro_5000 | b300_sxm | h100_sxm | mi355x | mi308x | ascend_950pr | h200_sxm | l20 | rtx4090 | ppu_m890l | ppu_m890p | rtx4090_48gb | rtx_pro_6000 | rtx5090 | ppu_m530 | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 141 GiB | 278 GiB | 185 GiB | 80 GiB | 180 GiB | 72 GiB | 288 GiB | 80 GiB | 288 GiB | 192 GiB | 128 GiB | 141 GiB | 48 GiB | 24 GiB | 96 GiB | 144 GiB | 48 GiB | 96 GiB | 32 GiB | 64 GiB | h20=1.47×, gb300=2.89×, gb200=1.93×, h800_sxm=0.83×, b200_sxm=1.88×, rtx_pro_5000=0.75×, b300_sxm=3.00×, h100_sxm=0.83×, mi355x=3.00×, mi308x=2.00×, ascend_950pr=1.33×, h200_sxm=1.47×, l20=0.50×, rtx4090=0.25×, ppu_m890l=1.00×, ppu_m890p=1.50×, rtx4090_48gb=0.50×, rtx_pro_6000=1.00×, rtx5090=0.33×, ppu_m530=0.67× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 1.3 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 5.3 TB/s | 1.6 TB/s | 4.8 TB/s | 0.9 TB/s | 1.0 TB/s | 3.4 TB/s | 3.4 TB/s | 1.0 TB/s | 1.6 TB/s | 1.8 TB/s | 2.4 TB/s | h20=1.00×, gb300=1.95×, gb200=1.95×, h800_sxm=0.82×, b200_sxm=1.95×, rtx_pro_5000=0.33×, b300_sxm=1.95×, h100_sxm=0.82×, mi355x=1.95×, mi308x=1.29×, ascend_950pr=0.39×, h200_sxm=1.17×, l20=0.21×, rtx4090=0.25×, ppu_m890l=0.83×, ppu_m890p=0.83×, rtx4090_48gb=0.25×, rtx_pro_6000=0.39×, rtx5090=0.44×, ppu_m530=0.59× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 274 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 203 TFLOPS | 425 TFLOPS | 989 TFLOPS | 239 TFLOPS | 330 TFLOPS | 383 TFLOPS | 415 TFLOPS | 330 TFLOPS | 468 TFLOPS | 419 TFLOPS | 246 TFLOPS | h20=1.00×, gb300=16.89×, gb200=16.89×, h800_sxm=6.68×, b200_sxm=15.20×, rtx_pro_5000=1.85×, b300_sxm=15.20×, h100_sxm=6.68×, mi355x=17.00×, mi308x=1.37×, ascend_950pr=2.87×, h200_sxm=6.68×, l20=1.61×, rtx4090=2.23×, ppu_m890l=2.59×, ppu_m890p=2.80×, rtx4090_48gb=2.23×, rtx_pro_6000=3.16×, rtx5090=2.83×, ppu_m530=1.66× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 1979 TFLOPS | 4500 TFLOPS | 549 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 5033 TFLOPS | 406 TFLOPS | 800 TFLOPS | 1978 TFLOPS | 478 TFLOPS | 661 TFLOPS | 766 TFLOPS | 830 TFLOPS | 661 TFLOPS | 1000 TFLOPS | 838 TFLOPS | 491 TFLOPS | h20=1.00×, gb300=16.89×, gb200=16.89×, h800_sxm=6.69×, b200_sxm=15.20×, rtx_pro_5000=1.85×, b300_sxm=15.20×, h100_sxm=6.68×, mi355x=17.00×, mi308x=1.37×, ascend_950pr=2.70×, h200_sxm=6.68×, l20=1.61×, rtx4090=2.23×, ppu_m890l=2.59×, ppu_m890p=2.80×, rtx4090_48gb=2.23×, rtx_pro_6000=3.38×, rtx5090=2.83×, ppu_m530=1.66× |
| FP4 TFLOPS | — | — | 15000 TFLOPS | 10000 TFLOPS | — | 9000 TFLOPS | 1098 TFLOPS | 13125 TFLOPS | — | 10066 TFLOPS | — | 1600 TFLOPS | — | — | — | 1532 TFLOPS | 1660 TFLOPS | — | 2000 TFLOPS | 1678 TFLOPS | 982 TFLOPS | h20=—, gb300=—, gb200=—, h800_sxm=—, b200_sxm=—, rtx_pro_5000=—, b300_sxm=—, h100_sxm=—, mi355x=—, mi308x=—, ascend_950pr=—, h200_sxm=—, l20=—, rtx4090=—, ppu_m890l=—, ppu_m890p=—, rtx4090_48gb=—, rtx_pro_6000=—, rtx5090=—, ppu_m530=— |
| TDP | 500 W | 400 W | 1400 W | 1200 W | 700 W | 1000 W | 250 W | 1400 W | 700 W | 750 W | 650 W | 600 W | 700 W | 275 W | 450 W | 850 W | 1000 W | 450 W | 600 W | 575 W | 450 W | h20=0.80×, gb300=2.80×, gb200=2.40×, h800_sxm=1.40×, b200_sxm=2.00×, rtx_pro_5000=0.50×, b300_sxm=2.80×, h100_sxm=1.40×, mi355x=1.50×, mi308x=1.30×, ascend_950pr=1.20×, h200_sxm=1.40×, l20=0.55×, rtx4090=0.90×, ppu_m890l=1.70×, ppu_m890p=2.00×, rtx4090_48gb=0.90×, rtx_pro_6000=1.20×, rtx5090=1.15×, ppu_m530=0.90× |
| SM 架构版本 | 90 | 90 | 103 | 100 | 90 | 100 | 100 | 103 | 90 | 0 | 0 | 0 | 90 | 89 | 89 | 0 | 0 | 89 | 100 | 100 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 64 | 64 | 8 | 8 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 200 GB/s | 900 GB/s | 48 GB/s | 900 GB/s | 450 GB/s | 538 GB/s | 448 GB/s | 150 GB/s | 450 GB/s | 25 GB/s | 28 GB/s | 800 GB/s | 800 GB/s | 28 GB/s | 48 GB/s | 48 GB/s | 400 GB/s | h20=1.00×, gb300=2.00×, gb200=2.00×, h800_sxm=0.44×, b200_sxm=2.00×, rtx_pro_5000=0.11×, b300_sxm=2.00×, h100_sxm=1.00×, mi355x=1.19×, mi308x=1.00×, ascend_950pr=0.33×, h200_sxm=1.00×, l20=0.06×, rtx4090=0.06×, ppu_m890l=1.78×, ppu_m890p=1.78×, rtx4090_48gb=0.06×, rtx_pro_6000=0.11×, rtx5090=0.11×, ppu_m530=0.89× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | h20=1.00×, gb300=18.00×, gb200=18.00×, h800_sxm=1.00×, b200_sxm=2.00×, rtx_pro_5000=1.00×, b300_sxm=2.00×, h100_sxm=1.00×, mi355x=1.00×, mi308x=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, l20=1.00×, rtx4090=1.00×, ppu_m890l=16.00×, ppu_m890p=16.00×, rtx4090_48gb=1.00×, rtx_pro_6000=1.00×, rtx5090=1.00×, ppu_m530=8.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | nvswitch | nvswitch | fullmesh | fullmesh | fullmesh | nvswitch | pcie | pcie | icn_switch | icn_switch | pcie | pcie | pcie | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | h20=1.00×, gb300=1.00×, gb200=1.00×, h800_sxm=1.00×, b200_sxm=2.00×, rtx_pro_5000=1.00×, b300_sxm=2.00×, h100_sxm=1.00×, mi355x=1.00×, mi308x=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, l20=0.50×, rtx4090=0.50×, ppu_m890l=2.00×, ppu_m890p=2.00×, rtx4090_48gb=0.50×, rtx_pro_6000=1.00×, rtx5090=1.00×, ppu_m530=2.00× |

## 端到端对比

| 指标 | h20_96gb | h20 | gb300 | gb200 | h800_sxm | b200_sxm | rtx_pro_5000 | b300_sxm | h100_sxm | mi355x | mi308x | ascend_950pr | h200_sxm | l20 | rtx4090 | ppu_m890l | ppu_m890p | rtx4090_48gb | rtx_pro_6000 | rtx5090 | ppu_m530 | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **2** | **2** | **1** | **1** | **1** | **3** | **1** | **3** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 8 | 128 | 128 | 8 | 8 | 8 | 24 | 8 | 24 | 8 | 4 | 8 | 8 | 8 | 64 | 64 | 8 | 8 | 8 | 64 | — |
| TTFT | 3570.924 ms | 3570.924 ms | 3747.167 ms | 3765.972 ms | 3352.491 ms | 1308.765 ms | 9406.079 ms | 3884.838 ms | 3171.187 ms | 4018.156 ms | 2712.082 ms | 6397.895 ms | 2300.908 ms | 15576.858 ms | 13407.697 ms | 3753.423 ms | 3738.888 ms | 13407.697 ms | 8153.583 ms | 7501.626 ms | 5772.644 ms | h20=1.00×, gb300=1.05×, gb200=1.05×, h800_sxm=0.94×, b200_sxm=0.37×, rtx_pro_5000=2.63×, b300_sxm=1.09×, h100_sxm=0.89×, mi355x=1.13×, mi308x=0.76×, ascend_950pr=1.79×, h200_sxm=0.64×, l20=4.36×, rtx4090=3.75×, ppu_m890l=1.05×, ppu_m890p=1.05×, rtx4090_48gb=3.75×, rtx_pro_6000=2.28×, rtx5090=2.10×, ppu_m530=1.62×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, gb300=—, gb200=—, h800_sxm=—, b200_sxm=—, rtx_pro_5000=—, b300_sxm=—, h100_sxm=—, mi355x=—, mi308x=—, ascend_950pr=—, h200_sxm=—, l20=—, rtx4090=—, ppu_m890l=—, ppu_m890p=—, rtx4090_48gb=—, rtx_pro_6000=—, rtx5090=—, ppu_m530=—  (越低越好) |
| tokens/s/gpu | 0.280 | 0.280 | 0.534 | 0.531 | 0.298 | 0.764 | 0.106 | 0.772 | 0.315 | 0.747 | 0.369 | 0.156 | 0.435 | 0.064 | 0.075 | 0.266 | 0.267 | 0.075 | 0.123 | 0.133 | 0.173 | h20=1.00×, gb300=1.91×, gb200=1.90×, h800_sxm=1.06×, b200_sxm=2.73×, rtx_pro_5000=0.38×, b300_sxm=2.76×, h100_sxm=1.12×, mi355x=2.67×, mi308x=1.32×, ascend_950pr=0.56×, h200_sxm=1.55×, l20=0.23×, rtx4090=0.27×, ppu_m890l=0.95×, ppu_m890p=0.95×, rtx4090_48gb=0.27×, rtx_pro_6000=0.44×, rtx5090=0.47×, ppu_m530=0.62×  (越高越好) |
| Σ sol_math(SDK 口径) | 771.460 ms | 771.460 ms | 31.164 ms | 46.208 ms | 115.388 ms | 25.671 ms | 210.430 ms | 53.373 ms | 115.446 ms | 68.858 ms | 562.444 ms | 144.204 ms | 115.446 ms | 477.724 ms | 345.471 ms | 150.811 ms | 139.182 ms | 345.471 ms | 115.705 ms | 137.693 ms | 235.266 ms | h20=1.00×, gb300=0.04×, gb200=0.06×, h800_sxm=0.15×, b200_sxm=0.03×, rtx_pro_5000=0.27×, b300_sxm=0.07×, h100_sxm=0.15×, mi355x=0.09×, mi308x=0.73×, ascend_950pr=0.19×, h200_sxm=0.15×, l20=0.62×, rtx4090=0.45×, ppu_m890l=0.20×, ppu_m890p=0.18×, rtx4090_48gb=0.45×, rtx_pro_6000=0.15×, rtx5090=0.18×, ppu_m530=0.30×  (越低越好) |
| Σ sol_mem(SDK 口径) | 172.754 ms | 172.754 ms | 992.908 ms | 992.908 ms | 323.098 ms | 74.178 ms | 1137.892 ms | 194.219 ms | 187.066 ms | 304.310 ms | 158.765 ms | 306.743 ms | 163.431 ms | 2262.230 ms | 2009.014 ms | 569.437 ms | 569.437 ms | 2009.014 ms | 1119.254 ms | 1108.088 ms | 1128.080 ms | h20=1.00×, gb300=5.75×, gb200=5.75×, h800_sxm=1.87×, b200_sxm=0.43×, rtx_pro_5000=6.59×, b300_sxm=1.12×, h100_sxm=1.08×, mi355x=1.76×, mi308x=0.92×, ascend_950pr=1.78×, h200_sxm=0.95×, l20=13.10×, rtx4090=11.63×, ppu_m890l=3.30×, ppu_m890p=3.30×, rtx4090_48gb=11.63×, rtx_pro_6000=6.48×, rtx5090=6.41×, ppu_m530=6.53×  (越低越好) |
| MFU | 69.12 % | 69.12 % | 2.30 % | 3.37 % | 24.08 % | 23.49 % | 9.28 % | 18.14 % | 38.76 % | 16.11 % | 66.88 % | 36.00 % | 39.06 % | 10.77 % | 8.95 % | 16.20 % | 15.18 % | 8.95 % | 5.39 % | 6.34 % | 13.26 % | h20=1.00×, gb300=0.03×, gb200=0.05×, h800_sxm=0.35×, b200_sxm=0.34×, rtx_pro_5000=0.13×, b300_sxm=0.26×, h100_sxm=0.56×, mi355x=0.23×, mi308x=0.97×, ascend_950pr=0.52×, h200_sxm=0.57×, l20=0.16×, rtx4090=0.13×, ppu_m890l=0.23×, ppu_m890p=0.22×, rtx4090_48gb=0.13×, rtx_pro_6000=0.08×, rtx5090=0.09×, ppu_m530=0.19×  (越高越好) |
| MBU | 15.48 % | 15.48 % | 73.43 % | 72.43 % | 67.43 % | 67.87 % | 50.21 % | 66.01 % | 62.80 % | 71.18 % | 18.88 % | 76.58 % | 55.29 % | 51.00 % | 52.07 % | 61.16 % | 62.12 % | 52.07 % | 52.18 % | 51.05 % | 63.58 % | h20=1.00×, gb300=4.74×, gb200=4.68×, h800_sxm=4.36×, b200_sxm=4.39×, rtx_pro_5000=3.24×, b300_sxm=4.27×, h100_sxm=4.06×, mi355x=4.60×, mi308x=1.22×, ascend_950pr=4.95×, h200_sxm=3.57×, l20=3.29×, rtx4090=3.36×, ppu_m890l=3.95×, ppu_m890p=4.01×, rtx4090_48gb=3.36×, rtx_pro_6000=3.37×, rtx5090=3.30×, ppu_m530=4.11×  (越高越好) |
| 显存合计 / 容量 | 250.1 / 96 GiB (❌ OOM) | 250.1 / 141 GiB (❌ OOM) | 110.7 / 278 GiB (✅) | 110.7 / 185 GiB (✅) | 250.1 / 80 GiB (❌ OOM) | 163.4 / 180 GiB (✅) | 163.4 / 72 GiB (❌ OOM) | 235.3 / 288 GiB (✅) | 250.1 / 80 GiB (❌ OOM) | 235.3 / 288 GiB (✅) | 250.1 / 192 GiB (❌ OOM) | 264.7 / 128 GiB (❌ OOM) | 250.1 / 141 GiB (❌ OOM) | 250.1 / 48 GiB (❌ OOM) | 250.1 / 24 GiB (❌ OOM) | 74.7 / 96 GiB (✅) | 74.7 / 144 GiB (✅) | 250.1 / 48 GiB (❌ OOM) | 163.4 / 96 GiB (❌ OOM) | 163.4 / 32 GiB (❌ OOM) | 74.7 / 64 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | h20_96gb | h20 | gb300 | gb200 | h800_sxm | b200_sxm | rtx_pro_5000 | b300_sxm | h100_sxm | mi355x | mi308x | ascend_950pr | h200_sxm | l20 | rtx4090 | ppu_m890l | ppu_m890p | rtx4090_48gb | rtx_pro_6000 | rtx5090 | ppu_m530 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | — | — | max_bs=2  TPOT=3747.17ms  tok/s/gpu=136636.0 | max_bs=2  TPOT=3765.97ms  tok/s/gpu=135956.0 | — | max_bs=1  TPOT=1308.77ms  tok/s/gpu=24452.0 | — | max_bs=3  TPOT=3884.84ms  tok/s/gpu=24712.0 | — | max_bs=3  TPOT=4018.16ms  tok/s/gpu=23892.0 | — | — | — | — | — | max_bs=1  TPOT=3753.42ms  tok/s/gpu=68204.0 | max_bs=1  TPOT=3738.89ms  tok/s/gpu=68468.0 | — | — | — | — |

## 大类耗时对比

| 算子大类 | h20_96gb | h20 | gb300 | gb200 | h800_sxm | b200_sxm | rtx_pro_5000 | b300_sxm | h100_sxm | mi355x | mi308x | ascend_950pr | h200_sxm | l20 | rtx4090 | ppu_m890l | ppu_m890p | rtx4090_48gb | rtx_pro_6000 | rtx5090 | ppu_m530 | 差值(vs h20_96gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 145.102 ms | 145.102 ms | 1305.914 ms | 1305.914 ms | 326.479 ms | 72.551 ms | 1983.810 ms | 217.652 ms | 145.102 ms | 331.615 ms | 132.621 ms | 169.755 ms | 145.102 ms | 3808.916 ms | 3400.818 ms | 734.577 ms | 734.577 ms | 3400.818 ms | 1983.810 ms | 1983.810 ms | 1469.153 ms | 0.000 ms | 1.00× |
| MoE 计算 | 816.827 ms | 816.827 ms | 32.237 ms | 48.356 ms | 122.173 ms | 26.865 ms | 220.201 ms | 55.264 ms | 122.235 ms | 72.059 ms | 595.519 ms | 185.154 ms | 122.235 ms | 505.817 ms | 365.780 ms | 157.820 ms | 145.651 ms | 365.780 ms | 120.890 ms | 144.089 ms | 246.212 ms | 0.000 ms | 1.00× |
| GEMM | 148.048 ms | 148.048 ms | 7.616 ms | 10.302 ms | 23.057 ms | 6.428 ms | 44.552 ms | 12.044 ms | 23.067 ms | 14.606 ms | 107.961 ms | 30.584 ms | 22.858 ms | 94.010 ms | 68.350 ms | 31.369 ms | 29.003 ms | 68.350 ms | 25.187 ms | 29.309 ms | 48.826 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 6.206 ms | 6.206 ms | 6.348 ms | 6.348 ms | 7.472 ms | 3.450 ms | 17.802 ms | 9.246 ms | 7.472 ms | 9.246 ms | 4.926 ms | 15.042 ms | 5.382 ms | 27.385 ms | 23.551 ms | 7.371 ms | 7.371 ms | 23.551 ms | 15.069 ms | 13.432 ms | 10.212 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **0.3**,`h20` = **0.3**,后者高 **1.00×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TTFT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| MoE 计算 | 816.827  (73.2%) | 816.827  (73.2%) |
| GEMM | 148.048  (13.3%) | 148.048  (13.3%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 145.102  (13.0%) | 145.102  (13.0%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **MoE 计算**(`h20_96gb` 耗 **816.83 ms**,占 73%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 816.83 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20_96gb` 耗 **148.05 ms**,占 13%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 148.05 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20_96gb` 耗 **145.10 ms**,占 13%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 145.10 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 3570.924 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 771.460 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 172.754 ms |
| MFU(Σ sol_math / 每步实测) | 69.12% |
| MBU(Σ sol_mem / 每步实测)  | 15.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **250.10** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 816.827 | 73.2% | 1 |
| GEMM | 148.048 | 13.3% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 145.102 | 13.0% | 2 |
| Elementwise / Norm | 6.206 | 0.6% | 4 |
| **合计** | **1116.182** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.682829` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.736785` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.736785` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.705801` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 3570.924 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 771.460 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 172.754 ms |
| MFU(Σ sol_math / 每步实测) | 69.12% |
| MBU(Σ sol_mem / 每步实测)  | 15.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **250.10** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 816.827 | 73.2% | 1 |
| GEMM | 148.048 | 13.3% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 145.102 | 13.0% | 2 |
| Elementwise / Norm | 6.206 | 0.6% | 4 |
| **合计** | **1116.182** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.682829` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.736785` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.736785` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.705801` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3747.167 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **136636.0** |
| prefill tokens/s(单 prefill worker) | 136636.0 |
| seq/s(请求速率) | 34.159 |
| seq/s/gpu | 0.5340 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.534 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 0.07 |
| 激活 activations | 71.88 |
| NCCL / 其他       | 4.20 |
| **合计**          | **110.71** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 3747.167 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 31.164 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 992.908 ms |
| MFU(Σ sol_math / 每步实测) | 2.30% |
| MBU(Σ sol_mem / 每步实测)  | 73.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.07 |
| 激活 activations  | 71.88 |
| NCCL / 其他        | 4.20 |
| **合计**           | **110.71** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1305.914 | 96.6% | 2 |
| MoE 计算 | 32.237 | 2.4% | 1 |
| GEMM | 7.616 | 0.6% | 4 |
| Elementwise / Norm | 6.348 | 0.5% | 4 |
| **合计** | **1352.115** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.685277` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.738208` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.738208` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.707834` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3765.972 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **135956.0** |
| prefill tokens/s(单 prefill worker) | 135956.0 |
| seq/s(请求速率) | 33.989 |
| seq/s/gpu | 0.5310 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.531 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 0.07 |
| 激活 activations | 71.88 |
| NCCL / 其他       | 4.20 |
| **合计**          | **110.71** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 3765.972 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 46.208 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 992.908 ms |
| MFU(Σ sol_math / 每步实测) | 3.37% |
| MBU(Σ sol_mem / 每步实测)  | 72.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.07 |
| 激活 activations  | 71.88 |
| NCCL / 其他        | 4.20 |
| **合计**           | **110.71** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1305.914 | 95.3% | 2 |
| MoE 计算 | 48.356 | 3.5% | 1 |
| GEMM | 10.302 | 0.8% | 4 |
| Elementwise / Norm | 6.348 | 0.5% | 4 |
| **合计** | **1370.920** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.685277` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.738208` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.738208` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.707834` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 3352.491 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 115.388 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 323.098 ms |
| MFU(Σ sol_math / 每步实测) | 24.08% |
| MBU(Σ sol_mem / 每步实测)  | 67.43% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **250.10** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 326.479 | 68.1% | 2 |
| MoE 计算 | 122.173 | 25.5% | 1 |
| GEMM | 23.057 | 4.8% | 4 |
| Elementwise / Norm | 7.472 | 1.6% | 4 |
| **合计** | **479.181** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.701627` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.747591` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.747591` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.721338` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1308.765 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **24452.0** |
| prefill tokens/s(单 prefill worker) | 24452.0 |
| seq/s(请求速率) | 6.113 |
| seq/s/gpu | 0.7640 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.764 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 0.04 |
| 激活 activations | 35.94 |
| NCCL / 其他       | 4.20 |
| **合计**          | **163.39** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1308.765 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 25.671 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 74.178 ms |
| MFU(Σ sol_math / 每步实测) | 23.49% |
| MBU(Σ sol_mem / 每步实测)  | 67.87% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **163.39** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 72.551 | 66.4% | 2 |
| MoE 计算 | 26.865 | 24.6% | 1 |
| GEMM | 6.428 | 5.9% | 4 |
| Elementwise / Norm | 3.450 | 3.2% | 4 |
| **合计** | **109.294** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.599331` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.685277` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.685277` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.634711` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 9406.079 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 210.430 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1137.892 ms |
| MFU(Σ sol_math / 每步实测) | 9.28% |
| MBU(Σ sol_mem / 每步实测)  | 50.21% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **163.39** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1983.810 | 87.5% | 2 |
| MoE 计算 | 220.201 | 9.7% | 1 |
| GEMM | 44.552 | 2.0% | 4 |
| Elementwise / Norm | 17.802 | 0.8% | 4 |
| **合计** | **2266.365** | 100.0% | 11 |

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
| `tc_flops_float16` | `274,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.757396` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.778116` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.778116` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.766467` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3884.838 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **24712.0** |
| prefill tokens/s(单 prefill worker) | 24712.0 |
| seq/s(请求速率) | 6.178 |
| seq/s/gpu | 0.7720 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.772 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 0.11 |
| 激活 activations | 107.81 |
| NCCL / 其他       | 4.20 |
| **合计**          | **235.34** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 3884.838 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 53.373 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 194.219 ms |
| MFU(Σ sol_math / 每步实测) | 18.14% |
| MBU(Σ sol_mem / 每步实测)  | 66.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.11 |
| 激活 activations  | 107.81 |
| NCCL / 其他        | 4.20 |
| **合计**           | **235.34** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 217.652 | 74.0% | 2 |
| MoE 计算 | 55.264 | 18.8% | 1 |
| GEMM | 12.044 | 4.1% | 4 |
| Elementwise / Norm | 9.246 | 3.1% | 4 |
| **合计** | **294.206** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.719679` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.757717` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.757717` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.736102` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 3171.187 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 115.446 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 187.066 ms |
| MFU(Σ sol_math / 每步实测) | 38.76% |
| MBU(Σ sol_mem / 每步实测)  | 62.80% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **250.10** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 145.102 | 48.7% | 2 |
| MoE 计算 | 122.235 | 41.0% | 1 |
| GEMM | 23.067 | 7.7% | 4 |
| Elementwise / Norm | 7.472 | 2.5% | 4 |
| **合计** | **297.876** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.701627` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.747591` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.747591` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.721338` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4018.156 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **23892.0** |
| prefill tokens/s(单 prefill worker) | 23892.0 |
| seq/s(请求速率) | 5.973 |
| seq/s/gpu | 0.7470 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.747 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 123.22 |
| KV cache         | 0.11 |
| 激活 activations | 107.81 |
| NCCL / 其他       | 4.20 |
| **合计**          | **235.34** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4018.156 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 68.858 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 304.310 ms |
| MFU(Σ sol_math / 每步实测) | 16.11% |
| MBU(Σ sol_mem / 每步实测)  | 71.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.11 |
| 激活 activations  | 107.81 |
| NCCL / 其他        | 4.20 |
| **合计**           | **235.34** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 331.615 | 77.6% | 2 |
| MoE 计算 | 72.059 | 16.9% | 1 |
| GEMM | 14.606 | 3.4% | 4 |
| Elementwise / Norm | 9.246 | 2.2% | 4 |
| **合计** | **427.525** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.719679` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.757717` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.757717` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.736102` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 2712.082 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 562.444 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 158.765 ms |
| MFU(Σ sol_math / 每步实测) | 66.88% |
| MBU(Σ sol_mem / 每步实测)  | 18.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **250.10** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 595.519 | 70.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 132.621 | 15.8% | 2 |
| GEMM | 107.961 | 12.8% | 4 |
| Elementwise / Norm | 4.926 | 0.6% | 4 |
| **合计** | **841.028** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.654761` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.720131` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.720131` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.682288` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 6397.895 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 144.204 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 306.743 ms |
| MFU(Σ sol_math / 每步实测) | 36.00% |
| MBU(Σ sol_mem / 每步实测)  | 76.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 224.55 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **264.72** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 185.154 | 46.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 169.755 | 42.4% | 2 |
| GEMM | 30.584 | 7.6% | 4 |
| Elementwise / Norm | 15.042 | 3.8% | 4 |
| **合计** | **400.535** | 100.0% | 11 |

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
| `tc_flops_float16` | `425,000,000,000,000` |
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.749791` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.774082` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.774082` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.760396` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 2300.908 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 115.446 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 163.431 ms |
| MFU(Σ sol_math / 每步实测) | 39.06% |
| MBU(Σ sol_mem / 每步实测)  | 55.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **250.10** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 145.102 | 49.1% | 2 |
| MoE 计算 | 122.235 | 41.4% | 1 |
| GEMM | 22.858 | 7.7% | 4 |
| Elementwise / Norm | 5.382 | 1.8% | 4 |
| **合计** | **295.576** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.666171` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.726978` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.726978` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.691892` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 15576.858 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 477.724 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2262.230 ms |
| MFU(Σ sol_math / 每步实测) | 10.77% |
| MBU(Σ sol_mem / 每步实测)  | 51.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **250.10** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3808.916 | 85.9% | 2 |
| MoE 计算 | 505.817 | 11.4% | 1 |
| GEMM | 94.010 | 2.1% | 4 |
| Elementwise / Norm | 27.385 | 0.6% | 4 |
| **合计** | **4436.128** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.772081` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.785793` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.785793` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.778116` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 13407.697 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 345.471 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2009.014 ms |
| MFU(Σ sol_math / 每步实测) | 8.95% |
| MBU(Σ sol_mem / 每步实测)  | 52.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **250.10** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3400.818 | 88.1% | 2 |
| MoE 计算 | 365.780 | 9.5% | 1 |
| GEMM | 68.350 | 1.8% | 4 |
| Elementwise / Norm | 23.551 | 0.6% | 4 |
| **合计** | **3858.499** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767616` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.783474` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.783474` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.774584` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3753.423 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **68204.0** |
| prefill tokens/s(单 prefill worker) | 68204.0 |
| seq/s(请求速率) | 17.051 |
| seq/s/gpu | 0.2660 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.266 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 0.04 |
| 激活 activations | 35.94 |
| NCCL / 其他       | 4.20 |
| **合计**          | **74.73** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 3753.423 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 150.811 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 569.437 ms |
| MFU(Σ sol_math / 每步实测) | 16.20% |
| MBU(Σ sol_mem / 每步实测)  | 61.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.73** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 734.577 | 78.9% | 2 |
| MoE 计算 | 157.820 | 16.9% | 1 |
| GEMM | 31.369 | 3.4% | 4 |
| Elementwise / Norm | 7.371 | 0.8% | 4 |
| **合计** | **931.136** | 100.0% | 11 |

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
| `tc_flops_float16` | `383,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.700342` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.746861` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.746861` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.720281` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3738.888 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **68468.0** |
| prefill tokens/s(单 prefill worker) | 68468.0 |
| seq/s(请求速率) | 17.117 |
| seq/s/gpu | 0.2670 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.267 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 34.56 |
| KV cache         | 0.04 |
| 激活 activations | 35.94 |
| NCCL / 其他       | 4.20 |
| **合计**          | **74.73** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 3738.888 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 139.182 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 569.437 ms |
| MFU(Σ sol_math / 每步实测) | 15.18% |
| MBU(Σ sol_mem / 每步实测)  | 62.12% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.73** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 734.577 | 80.1% | 2 |
| MoE 计算 | 145.651 | 15.9% | 1 |
| GEMM | 29.003 | 3.2% | 4 |
| Elementwise / Norm | 7.371 | 0.8% | 4 |
| **合计** | **916.601** | 100.0% | 11 |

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
| `tc_flops_float16` | `415,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.700342` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.746861` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.746861` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.720281` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 13407.697 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 345.471 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2009.014 ms |
| MFU(Σ sol_math / 每步实测) | 8.95% |
| MBU(Σ sol_mem / 每步实测)  | 52.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **250.10** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3400.818 | 88.1% | 2 |
| MoE 计算 | 365.780 | 9.5% | 1 |
| GEMM | 68.350 | 1.8% | 4 |
| Elementwise / Norm | 23.551 | 0.6% | 4 |
| **合计** | **3858.499** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767616` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.783474` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.783474` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.774584` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 8153.583 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 115.705 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1119.254 ms |
| MFU(Σ sol_math / 每步实测) | 5.39% |
| MBU(Σ sol_mem / 每步实测)  | 52.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **163.39** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1983.810 | 92.5% | 2 |
| MoE 计算 | 120.890 | 5.6% | 1 |
| GEMM | 25.187 | 1.2% | 4 |
| Elementwise / Norm | 15.069 | 0.7% | 4 |
| **合计** | **2144.956** | 100.0% | 11 |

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
| `tc_flops_float16` | `468,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.749879` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.774129` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.774129` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.760467` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 7501.626 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 137.693 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1108.088 ms |
| MFU(Σ sol_math / 每步实测) | 6.34% |
| MBU(Σ sol_mem / 每步实测)  | 51.05% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **163.39** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1983.810 | 91.4% | 2 |
| MoE 计算 | 144.089 | 6.6% | 1 |
| GEMM | 29.309 | 1.4% | 4 |
| Elementwise / Norm | 13.432 | 0.6% | 4 |
| **合计** | **2170.640** | 100.0% | 11 |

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
| `tc_flops_float16` | `419,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.743954` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.77096` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.77096` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.75572` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 5772.644 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 235.266 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1128.080 ms |
| MFU(Σ sol_math / 每步实测) | 13.26% |
| MBU(Σ sol_mem / 每步实测)  | 63.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.04 |
| 激活 activations  | 35.94 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.73** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1469.153 | 82.8% | 2 |
| MoE 计算 | 246.212 | 13.9% | 1 |
| GEMM | 48.826 | 2.8% | 4 |
| Elementwise / Norm | 10.212 | 0.6% | 4 |
| **合计** | **1774.404** | 100.0% | 11 |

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
| `tc_flops_float16` | `246,000,000,000,000` |
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.726978` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.761743` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.761743` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.742029` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | b300_sxm | rtx_pro_5000 | rtx4090_48gb | ascend_950pr | gb300 | mi308x | gb200 | h100_sxm | h800_sxm | b200_sxm | rtx5090 | rtx4090 | h200_sxm | ppu_m530 | rtx_pro_6000 | l20 | ppu_m890p | mi355x | ppu_m890l | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 288 GiB | 72 GiB | 48 GiB | 128 GiB | 278 GiB | 192 GiB | 185 GiB | 80 GiB | 80 GiB | 180 GiB | 32 GiB | 24 GiB | 141 GiB | 64 GiB | 96 GiB | 48 GiB | 144 GiB | 288 GiB | 96 GiB | h20_96gb=0.68×, b300_sxm=2.04×, rtx_pro_5000=0.51×, rtx4090_48gb=0.34×, ascend_950pr=0.91×, gb300=1.97×, mi308x=1.36×, gb200=1.31×, h100_sxm=0.57×, h800_sxm=0.57×, b200_sxm=1.28×, rtx5090=0.23×, rtx4090=0.17×, h200_sxm=1.00×, ppu_m530=0.45×, rtx_pro_6000=0.68×, l20=0.34×, ppu_m890p=1.02×, mi355x=2.04×, ppu_m890l=0.68× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 1.3 TB/s | 1.0 TB/s | 1.6 TB/s | 8.0 TB/s | 5.3 TB/s | 8.0 TB/s | 3.4 TB/s | 3.4 TB/s | 8.0 TB/s | 1.8 TB/s | 1.0 TB/s | 4.8 TB/s | 2.4 TB/s | 1.6 TB/s | 0.9 TB/s | 3.4 TB/s | 8.0 TB/s | 3.4 TB/s | h20_96gb=1.00×, b300_sxm=1.95×, rtx_pro_5000=0.33×, rtx4090_48gb=0.25×, ascend_950pr=0.39×, gb300=1.95×, mi308x=1.29×, gb200=1.95×, h100_sxm=0.82×, h800_sxm=0.82×, b200_sxm=1.95×, rtx5090=0.44×, rtx4090=0.25×, h200_sxm=1.17×, ppu_m530=0.59×, rtx_pro_6000=0.39×, l20=0.21×, ppu_m890p=0.83×, mi355x=1.95×, ppu_m890l=0.83× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 274 TFLOPS | 330 TFLOPS | 425 TFLOPS | 2500 TFLOPS | 203 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 419 TFLOPS | 330 TFLOPS | 989 TFLOPS | 246 TFLOPS | 468 TFLOPS | 239 TFLOPS | 415 TFLOPS | 2517 TFLOPS | 383 TFLOPS | h20_96gb=1.00×, b300_sxm=15.20×, rtx_pro_5000=1.85×, rtx4090_48gb=2.23×, ascend_950pr=2.87×, gb300=16.89×, mi308x=1.37×, gb200=16.89×, h100_sxm=6.68×, h800_sxm=6.68×, b200_sxm=15.20×, rtx5090=2.83×, rtx4090=2.23×, h200_sxm=6.68×, ppu_m530=1.66×, rtx_pro_6000=3.16×, l20=1.61×, ppu_m890p=2.80×, mi355x=17.00×, ppu_m890l=2.59× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 549 TFLOPS | 661 TFLOPS | 800 TFLOPS | 5000 TFLOPS | 406 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 1979 TFLOPS | 4500 TFLOPS | 838 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 491 TFLOPS | 1000 TFLOPS | 478 TFLOPS | 830 TFLOPS | 5033 TFLOPS | 766 TFLOPS | h20_96gb=1.00×, b300_sxm=15.20×, rtx_pro_5000=1.85×, rtx4090_48gb=2.23×, ascend_950pr=2.70×, gb300=16.89×, mi308x=1.37×, gb200=16.89×, h100_sxm=6.68×, h800_sxm=6.69×, b200_sxm=15.20×, rtx5090=2.83×, rtx4090=2.23×, h200_sxm=6.68×, ppu_m530=1.66×, rtx_pro_6000=3.38×, l20=1.61×, ppu_m890p=2.80×, mi355x=17.00×, ppu_m890l=2.59× |
| FP4 TFLOPS | — | — | 13125 TFLOPS | 1098 TFLOPS | — | 1600 TFLOPS | 15000 TFLOPS | — | 10000 TFLOPS | — | — | 9000 TFLOPS | 1678 TFLOPS | — | — | 982 TFLOPS | 2000 TFLOPS | — | 1660 TFLOPS | 10066 TFLOPS | 1532 TFLOPS | h20_96gb=—, b300_sxm=—, rtx_pro_5000=—, rtx4090_48gb=—, ascend_950pr=—, gb300=—, mi308x=—, gb200=—, h100_sxm=—, h800_sxm=—, b200_sxm=—, rtx5090=—, rtx4090=—, h200_sxm=—, ppu_m530=—, rtx_pro_6000=—, l20=—, ppu_m890p=—, mi355x=—, ppu_m890l=— |
| TDP | 400 W | 500 W | 1400 W | 250 W | 450 W | 600 W | 1400 W | 650 W | 1200 W | 700 W | 700 W | 1000 W | 575 W | 450 W | 700 W | 450 W | 600 W | 275 W | 1000 W | 750 W | 850 W | h20_96gb=1.25×, b300_sxm=3.50×, rtx_pro_5000=0.62×, rtx4090_48gb=1.12×, ascend_950pr=1.50×, gb300=3.50×, mi308x=1.62×, gb200=3.00×, h100_sxm=1.75×, h800_sxm=1.75×, b200_sxm=2.50×, rtx5090=1.44×, rtx4090=1.12×, h200_sxm=1.75×, ppu_m530=1.12×, rtx_pro_6000=1.50×, l20=0.69×, ppu_m890p=2.50×, mi355x=1.88×, ppu_m890l=2.12× |
| SM 架构版本 | 90 | 90 | 103 | 100 | 89 | 0 | 103 | 0 | 100 | 90 | 90 | 100 | 100 | 89 | 90 | 0 | 100 | 89 | 0 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 64 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 48 GB/s | 28 GB/s | 150 GB/s | 900 GB/s | 448 GB/s | 900 GB/s | 450 GB/s | 200 GB/s | 900 GB/s | 48 GB/s | 28 GB/s | 450 GB/s | 400 GB/s | 48 GB/s | 25 GB/s | 800 GB/s | 538 GB/s | 800 GB/s | h20_96gb=1.00×, b300_sxm=2.00×, rtx_pro_5000=0.11×, rtx4090_48gb=0.06×, ascend_950pr=0.33×, gb300=2.00×, mi308x=1.00×, gb200=2.00×, h100_sxm=1.00×, h800_sxm=0.44×, b200_sxm=2.00×, rtx5090=0.11×, rtx4090=0.06×, h200_sxm=1.00×, ppu_m530=0.89×, rtx_pro_6000=0.11×, l20=0.06×, ppu_m890p=1.78×, mi355x=1.19×, ppu_m890l=1.78× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 800 GB/s | h20_96gb=1.00×, b300_sxm=2.00×, rtx_pro_5000=1.00×, rtx4090_48gb=1.00×, ascend_950pr=1.00×, gb300=18.00×, mi308x=1.00×, gb200=18.00×, h100_sxm=1.00×, h800_sxm=1.00×, b200_sxm=2.00×, rtx5090=1.00×, rtx4090=1.00×, h200_sxm=1.00×, ppu_m530=8.00×, rtx_pro_6000=1.00×, l20=1.00×, ppu_m890p=16.00×, mi355x=1.00×, ppu_m890l=16.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | pcie | pcie | fullmesh | nvswitch | fullmesh | nvswitch | nvswitch | nvswitch | nvswitch | pcie | pcie | nvswitch | icn_switch | pcie | pcie | icn_switch | fullmesh | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | h20_96gb=1.00×, b300_sxm=2.00×, rtx_pro_5000=1.00×, rtx4090_48gb=0.50×, ascend_950pr=1.00×, gb300=1.00×, mi308x=1.00×, gb200=1.00×, h100_sxm=1.00×, h800_sxm=1.00×, b200_sxm=2.00×, rtx5090=1.00×, rtx4090=0.50×, h200_sxm=1.00×, ppu_m530=2.00×, rtx_pro_6000=1.00×, l20=0.50×, ppu_m890p=2.00×, mi355x=1.00×, ppu_m890l=2.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | b300_sxm | rtx_pro_5000 | rtx4090_48gb | ascend_950pr | gb300 | mi308x | gb200 | h100_sxm | h800_sxm | b200_sxm | rtx5090 | rtx4090 | h200_sxm | ppu_m530 | rtx_pro_6000 | l20 | ppu_m890p | mi355x | ppu_m890l | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 8 | 8 | 8 | 8 | 8 | 4 | 64 | 8 | 64 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 64 | 8 | 64 | — |
| TTFT | 34086.401 ms | 34086.401 ms | 13660.071 ms | 94768.180 ms | 133204.714 ms | 67306.633 ms | 18281.232 ms | 26188.378 ms | 18356.452 ms | 33170.525 ms | 34620.964 ms | 13738.873 ms | 74586.628 ms | 133204.714 ms | 23849.829 ms | 57110.396 ms | 81655.270 ms | 154882.505 ms | 37624.728 ms | 14015.587 ms | 37741.012 ms | h20_96gb=1.00×, b300_sxm=0.40×, rtx_pro_5000=2.78×, rtx4090_48gb=3.91×, ascend_950pr=1.97×, gb300=0.54×, mi308x=0.77×, gb200=0.54×, h100_sxm=0.97×, h800_sxm=1.02×, b200_sxm=0.40×, rtx5090=2.19×, rtx4090=3.91×, h200_sxm=0.70×, ppu_m530=1.68×, rtx_pro_6000=2.40×, l20=4.54×, ppu_m890p=1.10×, mi355x=0.41×, ppu_m890l=1.11×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20_96gb=—, b300_sxm=—, rtx_pro_5000=—, rtx4090_48gb=—, ascend_950pr=—, gb300=—, mi308x=—, gb200=—, h100_sxm=—, h800_sxm=—, b200_sxm=—, rtx5090=—, rtx4090=—, h200_sxm=—, ppu_m530=—, rtx_pro_6000=—, l20=—, ppu_m890p=—, mi355x=—, ppu_m890l=—  (越低越好) |
| tokens/s/gpu | 0.029 | 0.029 | 0.073 | 0.011 | 0.008 | 0.015 | 0.055 | 0.038 | 0.054 | 0.030 | 0.029 | 0.073 | 0.013 | 0.008 | 0.042 | 0.018 | 0.012 | 0.006 | 0.027 | 0.071 | 0.026 | h20_96gb=1.00×, b300_sxm=2.52×, rtx_pro_5000=0.38×, rtx4090_48gb=0.28×, ascend_950pr=0.52×, gb300=1.90×, mi308x=1.31×, gb200=1.86×, h100_sxm=1.03×, h800_sxm=1.00×, b200_sxm=2.52×, rtx5090=0.45×, rtx4090=0.28×, h200_sxm=1.45×, ppu_m530=0.62×, rtx_pro_6000=0.41×, l20=0.21×, ppu_m890p=0.93×, mi355x=2.45×, ppu_m890l=0.90×  (越高越好) |
| Σ sol_math(SDK 口径) | 6171.591 ms | 6171.591 ms | 142.323 ms | 1683.392 ms | 2763.727 ms | 1153.598 ms | 124.652 ms | 4499.485 ms | 184.829 ms | 923.555 ms | 923.093 ms | 205.365 ms | 1101.512 ms | 2763.727 ms | 923.555 ms | 1882.076 ms | 925.613 ms | 3821.738 ms | 1113.425 ms | 183.617 ms | 1206.453 ms | h20_96gb=1.00×, b300_sxm=0.02×, rtx_pro_5000=0.27×, rtx4090_48gb=0.45×, ascend_950pr=0.19×, gb300=0.02×, mi308x=0.73×, gb200=0.03×, h100_sxm=0.15×, h800_sxm=0.15×, b200_sxm=0.03×, rtx5090=0.18×, rtx4090=0.45×, h200_sxm=0.15×, ppu_m530=0.30×, rtx_pro_6000=0.15×, l20=0.62×, ppu_m890p=0.18×, mi355x=0.03×, ppu_m890l=0.20×  (越低越好) |
| Σ sol_mem(SDK 口径) | 1041.174 ms | 1041.174 ms | 494.322 ms | 8513.253 ms | 14685.701 ms | 1482.440 ms | 3964.859 ms | 1006.442 ms | 3964.859 ms | 1079.360 ms | 2167.622 ms | 494.322 ms | 8424.260 ms | 14685.701 ms | 1016.300 ms | 8971.975 ms | 8457.601 ms | 16480.360 ms | 4518.323 ms | 787.899 ms | 4518.323 ms | h20_96gb=1.00×, b300_sxm=0.47×, rtx_pro_5000=8.18×, rtx4090_48gb=14.10×, ascend_950pr=1.42×, gb300=3.81×, mi308x=0.97×, gb200=3.81×, h100_sxm=1.04×, h800_sxm=2.08×, b200_sxm=0.47×, rtx5090=8.09×, rtx4090=14.10×, h200_sxm=0.98×, ppu_m530=8.62×, rtx_pro_6000=8.12×, l20=15.83×, ppu_m890p=4.34×, mi355x=0.76×, ppu_m890l=4.34×  (越低越好) |
| MFU | 69.18 % | 69.18 % | 18.19 % | 9.29 % | 8.96 % | 39.53 % | 2.31 % | 66.94 % | 3.37 % | 38.94 % | 24.15 % | 23.85 % | 6.35 % | 8.96 % | 39.22 % | 13.27 % | 5.40 % | 10.78 % | 15.20 % | 16.14 % | 16.21 % | h20_96gb=1.00×, b300_sxm=0.26×, rtx_pro_5000=0.13×, rtx4090_48gb=0.13×, ascend_950pr=0.57×, gb300=0.03×, mi308x=0.97×, gb200=0.05×, h100_sxm=0.56×, h800_sxm=0.35×, b200_sxm=0.34×, rtx5090=0.09×, rtx4090=0.13×, h200_sxm=0.57×, ppu_m530=0.19×, rtx_pro_6000=0.08×, l20=0.16×, ppu_m890p=0.22×, mi355x=0.23×, ppu_m890l=0.23×  (越高越好) |
| MBU | 11.67 % | 11.67 % | 63.19 % | 47.00 % | 47.61 % | 50.80 % | 73.38 % | 14.97 % | 72.37 % | 45.51 % | 56.71 % | 57.40 % | 48.55 % | 47.61 % | 43.16 % | 63.25 % | 49.33 % | 46.47 % | 61.69 % | 69.24 % | 60.73 % | h20_96gb=1.00×, b300_sxm=5.41×, rtx_pro_5000=4.03×, rtx4090_48gb=4.08×, ascend_950pr=4.35×, gb300=6.29×, mi308x=1.28×, gb200=6.20×, h100_sxm=3.90×, h800_sxm=4.86×, b200_sxm=4.92×, rtx5090=4.16×, rtx4090=4.08×, h200_sxm=3.70×, ppu_m530=5.42×, rtx_pro_6000=4.23×, l20=3.98×, ppu_m890p=5.29×, mi355x=5.93×, ppu_m890l=5.20×  (越高越好) |
| 显存合计 / 容量 | 501.8 / 141 GiB (❌ OOM) | 501.8 / 96 GiB (❌ OOM) | 415.1 / 288 GiB (❌ OOM) | 415.1 / 72 GiB (❌ OOM) | 501.8 / 48 GiB (❌ OOM) | 516.4 / 128 GiB (❌ OOM) | 326.4 / 278 GiB (❌ OOM) | 501.8 / 192 GiB (❌ OOM) | 326.4 / 185 GiB (❌ OOM) | 501.8 / 80 GiB (❌ OOM) | 501.8 / 80 GiB (❌ OOM) | 415.1 / 180 GiB (❌ OOM) | 415.1 / 32 GiB (❌ OOM) | 501.8 / 24 GiB (❌ OOM) | 501.8 / 141 GiB (❌ OOM) | 326.4 / 64 GiB (❌ OOM) | 415.1 / 96 GiB (❌ OOM) | 501.8 / 48 GiB (❌ OOM) | 326.4 / 144 GiB (❌ OOM) | 415.1 / 288 GiB (❌ OOM) | 326.4 / 96 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b300_sxm | rtx_pro_5000 | rtx4090_48gb | ascend_950pr | gb300 | mi308x | gb200 | h100_sxm | h800_sxm | b200_sxm | rtx5090 | rtx4090 | h200_sxm | ppu_m530 | rtx_pro_6000 | l20 | ppu_m890p | mi355x | ppu_m890l | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812 ms | 1160.812 ms | 580.406 ms | 15870.483 ms | 27206.542 ms | 1358.041 ms | 5223.656 ms | 1060.969 ms | 5223.656 ms | 1160.812 ms | 2611.828 ms | 580.406 ms | 15870.483 ms | 27206.542 ms | 1160.812 ms | 11753.226 ms | 15870.483 ms | 30471.327 ms | 5876.613 ms | 884.306 ms | 5876.613 ms | 0.000 ms | 1.00× |
| MoE 计算 | 6534.612 ms | 6534.612 ms | 147.371 ms | 1761.608 ms | 2926.241 ms | 1208.903 ms | 128.950 ms | 4764.151 ms | 193.425 ms | 977.879 ms | 977.385 ms | 214.916 ms | 1152.709 ms | 2926.241 ms | 977.879 ms | 1969.700 ms | 967.123 ms | 4046.538 ms | 1165.208 ms | 192.156 ms | 1262.562 ms | 0.000 ms | 1.00× |
| GEMM | 1180.426 ms | 1180.426 ms | 30.821 ms | 344.348 ms | 530.709 ms | 234.537 ms | 27.154 ms | 860.631 ms | 37.900 ms | 177.253 ms | 177.171 ms | 42.079 ms | 225.463 ms | 530.709 ms | 177.044 ms | 383.851 ms | 191.339 ms | 733.307 ms | 227.250 ms | 37.653 ms | 246.180 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 45.788 ms | 45.788 ms | 23.735 ms | 138.548 ms | 184.547 ms | 116.469 ms | 23.735 ms | 35.546 ms | 23.735 ms | 55.915 ms | 55.915 ms | 23.735 ms | 103.589 ms | 184.547 ms | 39.191 ms | 77.830 ms | 116.687 ms | 215.213 ms | 55.101 ms | 23.735 ms | 55.101 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`h20_96gb` = **0.0**,后者高 **1.00×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| MoE 计算 | 6534.612  (73.2%) | 6534.612  (73.2%) |
| GEMM | 1180.426  (13.2%) | 1180.426  (13.2%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812  (13.0%) | 1160.812  (13.0%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **6534.61 ms**,占 73%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 6534.61 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **1180.43 ms**,占 13%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 1180.43 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **1160.81 ms**,占 13%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 1160.81 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 34086.401 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6171.591 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1041.174 ms |
| MFU(Σ sol_math / 每步实测) | 69.18% |
| MBU(Σ sol_mem / 每步实测)  | 11.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **501.78** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6534.612 | 73.2% | 1 |
| GEMM | 1180.426 | 13.2% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812 | 13.0% | 2 |
| Elementwise / Norm | 45.788 | 0.5% | 4 |
| **合计** | **8921.638** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783201` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.791511` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.791511` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.786873` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 34086.401 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6171.591 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1041.174 ms |
| MFU(Σ sol_math / 每步实测) | 69.18% |
| MBU(Σ sol_mem / 每步实测)  | 11.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **501.78** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6534.612 | 73.2% | 1 |
| GEMM | 1180.426 | 13.2% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812 | 13.0% | 2 |
| Elementwise / Norm | 45.788 | 0.5% | 4 |
| **合计** | **8921.638** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783201` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.791511` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.791511` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.786873` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 13660.071 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 142.323 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 494.322 ms |
| MFU(Σ sol_math / 每步实测) | 18.19% |
| MBU(Σ sol_mem / 每步实测)  | 63.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **415.07** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 580.406 | 74.2% | 2 |
| MoE 计算 | 147.371 | 18.8% | 1 |
| GEMM | 30.821 | 3.9% | 4 |
| Elementwise / Norm | 23.735 | 3.0% | 4 |
| **合计** | **782.334** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.774779` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 94768.180 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1683.392 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8513.253 ms |
| MFU(Σ sol_math / 每步实测) | 9.29% |
| MBU(Σ sol_mem / 每步实测)  | 47.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **415.07** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 15870.483 | 87.6% | 2 |
| MoE 计算 | 1761.608 | 9.7% | 1 |
| GEMM | 344.348 | 1.9% | 4 |
| Elementwise / Norm | 138.548 | 0.8% | 4 |
| **合计** | **18114.987** | 100.0% | 11 |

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
| `tc_flops_float16` | `274,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.794414` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.797197` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.797197` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.795649` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 133204.714 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2763.727 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14685.701 ms |
| MFU(Σ sol_math / 每步实测) | 8.96% |
| MBU(Σ sol_mem / 每步实测)  | 47.61% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **501.78** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 27206.542 | 88.2% | 2 |
| MoE 计算 | 2926.241 | 9.5% | 1 |
| GEMM | 530.709 | 1.7% | 4 |
| Elementwise / Norm | 184.547 | 0.6% | 4 |
| **合计** | **30848.039** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.795803` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.796732` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 67306.633 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1153.598 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1482.440 ms |
| MFU(Σ sol_math / 每步实测) | 39.53% |
| MBU(Σ sol_mem / 每步实测)  | 50.80% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 224.55 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **516.40** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1358.041 | 46.5% | 2 |
| MoE 计算 | 1208.903 | 41.4% | 1 |
| GEMM | 234.537 | 8.0% | 4 |
| Elementwise / Norm | 116.469 | 4.0% | 4 |
| **合计** | **2917.950** | 100.0% | 11 |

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
| `tc_flops_float16` | `425,000,000,000,000` |
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793359` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.796666` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.796666` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.794825` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 18281.232 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 124.652 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 3964.859 ms |
| MFU(Σ sol_math / 每步实测) | 2.31% |
| MBU(Σ sol_mem / 每步实测)  | 73.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **326.41** / 277.5  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5223.656 | 96.7% | 2 |
| MoE 计算 | 128.950 | 2.4% | 1 |
| GEMM | 27.154 | 0.5% | 4 |
| Elementwise / Norm | 23.735 | 0.4% | 4 |
| **合计** | **5403.495** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.774779` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 26188.378 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4499.485 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1006.442 ms |
| MFU(Σ sol_math / 每步实测) | 66.94% |
| MBU(Σ sol_mem / 每步实测)  | 14.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **501.78** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 4764.151 | 70.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1060.969 | 15.8% | 2 |
| GEMM | 860.631 | 12.8% | 4 |
| Elementwise / Norm | 35.546 | 0.5% | 4 |
| **合计** | **6721.297** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.778417` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.789061` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.789061` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.783112` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 18356.452 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 184.829 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 3964.859 ms |
| MFU(Σ sol_math / 每步实测) | 3.37% |
| MBU(Σ sol_mem / 每步实测)  | 72.37% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **326.41** / 185.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5223.656 | 95.3% | 2 |
| MoE 计算 | 193.425 | 3.5% | 1 |
| GEMM | 37.900 | 0.7% | 4 |
| Elementwise / Norm | 23.735 | 0.4% | 4 |
| **合计** | **5478.716** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.774779` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 33170.525 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 923.555 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1079.360 ms |
| MFU(Σ sol_math / 每步实测) | 38.94% |
| MBU(Σ sol_mem / 每步实测)  | 45.51% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **501.78** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812 | 48.9% | 2 |
| MoE 计算 | 977.879 | 41.2% | 1 |
| GEMM | 177.253 | 7.5% | 4 |
| Elementwise / Norm | 55.915 | 2.4% | 4 |
| **合计** | **2371.860** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786221` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.793051` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.793051` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.789242` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 34620.964 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 923.093 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2167.622 ms |
| MFU(Σ sol_math / 每步实测) | 24.15% |
| MBU(Σ sol_mem / 每步实测)  | 56.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **501.78** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2611.828 | 68.3% | 2 |
| MoE 计算 | 977.385 | 25.6% | 1 |
| GEMM | 177.171 | 4.6% | 4 |
| Elementwise / Norm | 55.915 | 1.5% | 4 |
| **合计** | **3822.299** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786221` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.793051` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.793051` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.789242` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 13738.873 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 205.365 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 494.322 ms |
| MFU(Σ sol_math / 每步实测) | 23.85% |
| MBU(Σ sol_mem / 每步实测)  | 57.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **415.07** / 180.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 580.406 | 67.4% | 2 |
| MoE 计算 | 214.916 | 25.0% | 1 |
| GEMM | 42.079 | 4.9% | 4 |
| Elementwise / Norm | 23.735 | 2.8% | 4 |
| **合计** | **861.137** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.774779` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 74586.628 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1101.512 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8424.260 ms |
| MFU(Σ sol_math / 每步实测) | 6.35% |
| MBU(Σ sol_mem / 每步实测)  | 48.55% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **415.07** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 15870.483 | 91.5% | 2 |
| MoE 计算 | 1152.709 | 6.6% | 1 |
| GEMM | 225.463 | 1.3% | 4 |
| Elementwise / Norm | 103.589 | 0.6% | 4 |
| **合计** | **17352.244** | 100.0% | 11 |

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
| `tc_flops_float16` | `419,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792537` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.796251` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.796251` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.794183` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 133204.714 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2763.727 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14685.701 ms |
| MFU(Σ sol_math / 每步实测) | 8.96% |
| MBU(Σ sol_mem / 每步实测)  | 47.61% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **501.78** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 27206.542 | 88.2% | 2 |
| MoE 计算 | 2926.241 | 9.5% | 1 |
| GEMM | 530.709 | 1.7% | 4 |
| Elementwise / Norm | 184.547 | 0.6% | 4 |
| **合计** | **30848.039** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.795803` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.796732` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 23849.829 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 923.555 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1016.300 ms |
| MFU(Σ sol_math / 每步实测) | 39.22% |
| MBU(Σ sol_mem / 每步实测)  | 43.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **501.78** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812 | 49.3% | 2 |
| MoE 计算 | 977.879 | 41.5% | 1 |
| GEMM | 177.044 | 7.5% | 4 |
| Elementwise / Norm | 39.191 | 1.7% | 4 |
| **合计** | **2354.927** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780403` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.79008` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.79008` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.784674` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 57110.396 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1882.076 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8971.975 ms |
| MFU(Σ sol_math / 每步实测) | 13.27% |
| MBU(Σ sol_mem / 每步实测)  | 63.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **326.41** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 11753.226 | 82.9% | 2 |
| MoE 计算 | 1969.700 | 13.9% | 1 |
| GEMM | 383.851 | 2.7% | 4 |
| Elementwise / Norm | 77.830 | 0.5% | 4 |
| **合计** | **14184.607** | 100.0% | 11 |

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
| `tc_flops_float16` | `246,000,000,000,000` |
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.79008` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.795009` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.795009` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.792263` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 81655.270 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 925.613 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8457.601 ms |
| MFU(Σ sol_math / 每步实测) | 5.40% |
| MBU(Σ sol_mem / 每步实测)  | 49.33% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **415.07** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 15870.483 | 92.6% | 2 |
| MoE 计算 | 967.123 | 5.6% | 1 |
| GEMM | 191.339 | 1.1% | 4 |
| Elementwise / Norm | 116.687 | 0.7% | 4 |
| **合计** | **17145.632** | 100.0% | 11 |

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
| `tc_flops_float16` | `468,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793372` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.796672` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.796672` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.794835` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 154882.505 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3821.738 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16480.360 ms |
| MFU(Σ sol_math / 每步实测) | 10.78% |
| MBU(Σ sol_mem / 每步实测)  | 46.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **501.78** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 30471.327 | 85.9% | 2 |
| MoE 计算 | 4046.538 | 11.4% | 1 |
| GEMM | 733.307 | 2.1% | 4 |
| Elementwise / Norm | 215.213 | 0.6% | 4 |
| **合计** | **35466.385** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.7964` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.798196` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.798196` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.797197` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 37624.728 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1113.425 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4518.323 ms |
| MFU(Σ sol_math / 每步实测) | 15.20% |
| MBU(Σ sol_mem / 每步实测)  | 61.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **326.41** / 144.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5876.613 | 80.2% | 2 |
| MoE 计算 | 1165.208 | 15.9% | 1 |
| GEMM | 227.250 | 3.1% | 4 |
| Elementwise / Norm | 55.101 | 0.8% | 4 |
| **合计** | **7324.172** | 100.0% | 11 |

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
| `tc_flops_float16` | `415,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786019` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.792948` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.792948` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.789083` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 14015.587 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 183.617 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 787.899 ms |
| MFU(Σ sol_math / 每步实测) | 16.14% |
| MBU(Σ sol_mem / 每步实测)  | 69.24% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **415.07** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 884.306 | 77.7% | 2 |
| MoE 计算 | 192.156 | 16.9% | 1 |
| GEMM | 37.653 | 3.3% | 4 |
| Elementwise / Norm | 23.735 | 2.1% | 4 |
| **合计** | **1137.850** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.774779` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 37741.012 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1206.453 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4518.323 ms |
| MFU(Σ sol_math / 每步实测) | 16.21% |
| MBU(Σ sol_mem / 每步实测)  | 60.73% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.15 |
| 激活 activations  | 287.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **326.41** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5876.613 | 79.0% | 2 |
| MoE 计算 | 1262.562 | 17.0% | 1 |
| GEMM | 246.180 | 3.3% | 4 |
| Elementwise / Norm | 55.101 | 0.7% | 4 |
| **合计** | **7440.456** | 100.0% | 11 |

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
| `tc_flops_float16` | `383,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786019` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.792948` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.792948` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.789083` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h800_sxm | b200_sxm | ascend_950pr | h20_96gb | mi308x | gb200 | gb300 | b300_sxm | rtx4090 | h200_sxm | l20 | mi355x | rtx5090 | rtx4090_48gb | h100_sxm | ppu_m530 | ppu_m890p | rtx_pro_6000 | ppu_m890l | rtx_pro_5000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 80 GiB | 180 GiB | 128 GiB | 96 GiB | 192 GiB | 185 GiB | 278 GiB | 288 GiB | 24 GiB | 141 GiB | 48 GiB | 288 GiB | 32 GiB | 48 GiB | 80 GiB | 64 GiB | 144 GiB | 96 GiB | 96 GiB | 72 GiB | h800_sxm=0.57×, b200_sxm=1.28×, ascend_950pr=0.91×, h20_96gb=0.68×, mi308x=1.36×, gb200=1.31×, gb300=1.97×, b300_sxm=2.04×, rtx4090=0.17×, h200_sxm=1.00×, l20=0.34×, mi355x=2.04×, rtx5090=0.23×, rtx4090_48gb=0.34×, h100_sxm=0.57×, ppu_m530=0.45×, ppu_m890p=1.02×, rtx_pro_6000=0.68×, ppu_m890l=0.68×, rtx_pro_5000=0.51× |
| HBM 带宽 | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 1.6 TB/s | 4.1 TB/s | 5.3 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 1.0 TB/s | 4.8 TB/s | 0.9 TB/s | 8.0 TB/s | 1.8 TB/s | 1.0 TB/s | 3.4 TB/s | 2.4 TB/s | 3.4 TB/s | 1.6 TB/s | 3.4 TB/s | 1.3 TB/s | h800_sxm=0.82×, b200_sxm=1.95×, ascend_950pr=0.39×, h20_96gb=1.00×, mi308x=1.29×, gb200=1.95×, gb300=1.95×, b300_sxm=1.95×, rtx4090=0.25×, h200_sxm=1.17×, l20=0.21×, mi355x=1.95×, rtx5090=0.44×, rtx4090_48gb=0.25×, h100_sxm=0.82×, ppu_m530=0.59×, ppu_m890p=0.83×, rtx_pro_6000=0.39×, ppu_m890l=0.83×, rtx_pro_5000=0.33× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 425 TFLOPS | 148 TFLOPS | 203 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 330 TFLOPS | 989 TFLOPS | 239 TFLOPS | 2517 TFLOPS | 419 TFLOPS | 330 TFLOPS | 989 TFLOPS | 246 TFLOPS | 415 TFLOPS | 468 TFLOPS | 383 TFLOPS | 274 TFLOPS | h800_sxm=6.68×, b200_sxm=15.20×, ascend_950pr=2.87×, h20_96gb=1.00×, mi308x=1.37×, gb200=16.89×, gb300=16.89×, b300_sxm=15.20×, rtx4090=2.23×, h200_sxm=6.68×, l20=1.61×, mi355x=17.00×, rtx5090=2.83×, rtx4090_48gb=2.23×, h100_sxm=6.68×, ppu_m530=1.66×, ppu_m890p=2.80×, rtx_pro_6000=3.16×, ppu_m890l=2.59×, rtx_pro_5000=1.85× |
| FP8 TFLOPS | 296 TFLOPS | 1979 TFLOPS | 4500 TFLOPS | 800 TFLOPS | 296 TFLOPS | 406 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 478 TFLOPS | 5033 TFLOPS | 838 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 491 TFLOPS | 830 TFLOPS | 1000 TFLOPS | 766 TFLOPS | 549 TFLOPS | h800_sxm=6.69×, b200_sxm=15.20×, ascend_950pr=2.70×, h20_96gb=1.00×, mi308x=1.37×, gb200=16.89×, gb300=16.89×, b300_sxm=15.20×, rtx4090=2.23×, h200_sxm=6.68×, l20=1.61×, mi355x=17.00×, rtx5090=2.83×, rtx4090_48gb=2.23×, h100_sxm=6.68×, ppu_m530=1.66×, ppu_m890p=2.80×, rtx_pro_6000=3.38×, ppu_m890l=2.59×, rtx_pro_5000=1.85× |
| FP4 TFLOPS | — | — | 9000 TFLOPS | 1600 TFLOPS | — | — | 10000 TFLOPS | 15000 TFLOPS | 13125 TFLOPS | — | — | — | 10066 TFLOPS | 1678 TFLOPS | — | — | 982 TFLOPS | 1660 TFLOPS | 2000 TFLOPS | 1532 TFLOPS | 1098 TFLOPS | h800_sxm=—, b200_sxm=—, ascend_950pr=—, h20_96gb=—, mi308x=—, gb200=—, gb300=—, b300_sxm=—, rtx4090=—, h200_sxm=—, l20=—, mi355x=—, rtx5090=—, rtx4090_48gb=—, h100_sxm=—, ppu_m530=—, ppu_m890p=—, rtx_pro_6000=—, ppu_m890l=—, rtx_pro_5000=— |
| TDP | 400 W | 700 W | 1000 W | 600 W | 500 W | 650 W | 1200 W | 1400 W | 1400 W | 450 W | 700 W | 275 W | 750 W | 575 W | 450 W | 700 W | 450 W | 1000 W | 600 W | 850 W | 250 W | h800_sxm=1.75×, b200_sxm=2.50×, ascend_950pr=1.50×, h20_96gb=1.25×, mi308x=1.62×, gb200=3.00×, gb300=3.50×, b300_sxm=3.50×, rtx4090=1.12×, h200_sxm=1.75×, l20=0.69×, mi355x=1.88×, rtx5090=1.44×, rtx4090_48gb=1.12×, h100_sxm=1.75×, ppu_m530=1.12×, ppu_m890p=2.50×, rtx_pro_6000=1.50×, ppu_m890l=2.12×, rtx_pro_5000=0.62× |
| SM 架构版本 | 90 | 90 | 100 | 0 | 90 | 0 | 100 | 103 | 103 | 89 | 90 | 89 | 0 | 100 | 89 | 90 | 0 | 0 | 100 | 0 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 4 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 8 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 200 GB/s | 900 GB/s | 150 GB/s | 450 GB/s | 448 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 28 GB/s | 450 GB/s | 25 GB/s | 538 GB/s | 48 GB/s | 28 GB/s | 450 GB/s | 400 GB/s | 800 GB/s | 48 GB/s | 800 GB/s | 48 GB/s | h800_sxm=0.44×, b200_sxm=2.00×, ascend_950pr=0.33×, h20_96gb=1.00×, mi308x=1.00×, gb200=2.00×, gb300=2.00×, b300_sxm=2.00×, rtx4090=0.06×, h200_sxm=1.00×, l20=0.06×, mi355x=1.19×, rtx5090=0.11×, rtx4090_48gb=0.06×, h100_sxm=1.00×, ppu_m530=0.89×, ppu_m890p=1.78×, rtx_pro_6000=0.11×, ppu_m890l=1.78×, rtx_pro_5000=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 800 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | h800_sxm=1.00×, b200_sxm=2.00×, ascend_950pr=1.00×, h20_96gb=1.00×, mi308x=1.00×, gb200=18.00×, gb300=18.00×, b300_sxm=2.00×, rtx4090=1.00×, h200_sxm=1.00×, l20=1.00×, mi355x=1.00×, rtx5090=1.00×, rtx4090_48gb=1.00×, h100_sxm=1.00×, ppu_m530=8.00×, ppu_m890p=16.00×, rtx_pro_6000=1.00×, ppu_m890l=16.00×, rtx_pro_5000=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | fullmesh | nvswitch | nvswitch | nvswitch | pcie | nvswitch | pcie | fullmesh | pcie | pcie | nvswitch | icn_switch | icn_switch | pcie | icn_switch | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | h800_sxm=1.00×, b200_sxm=2.00×, ascend_950pr=1.00×, h20_96gb=1.00×, mi308x=1.00×, gb200=1.00×, gb300=1.00×, b300_sxm=2.00×, rtx4090=0.50×, h200_sxm=1.00×, l20=0.50×, mi355x=1.00×, rtx5090=1.00×, rtx4090_48gb=0.50×, h100_sxm=1.00×, ppu_m530=2.00×, ppu_m890p=2.00×, rtx_pro_6000=1.00×, ppu_m890l=2.00×, rtx_pro_5000=1.00× |

## 端到端对比

| 指标 | h20 | h800_sxm | b200_sxm | ascend_950pr | h20_96gb | mi308x | gb200 | gb300 | b300_sxm | rtx4090 | h200_sxm | l20 | mi355x | rtx5090 | rtx4090_48gb | h100_sxm | ppu_m530 | ppu_m890p | rtx_pro_6000 | ppu_m890l | rtx_pro_5000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 8 | 8 | 8 | 4 | 8 | 8 | 64 | 64 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 64 | 8 | 64 | 8 | — |
| TTFT | 75840.610 ms | 78626.533 ms | 31408.744 ms | 154270.463 ms | 75840.610 ms | 58308.331 ms | 40643.903 ms | 40493.461 ms | 31251.139 ms | 297599.623 ms | 54249.162 ms | 346153.663 ms | 31962.172 ms | 166646.260 ms | 297599.623 ms | 75725.655 ms | 127325.406 ms | 84499.610 ms | 183004.664 ms | 84732.179 ms | 212937.891 ms | h800_sxm=1.04×, b200_sxm=0.41×, ascend_950pr=2.03×, h20_96gb=1.00×, mi308x=0.77×, gb200=0.54×, gb300=0.53×, b300_sxm=0.41×, rtx4090=3.92×, h200_sxm=0.72×, l20=4.56×, mi355x=0.42×, rtx5090=2.20×, rtx4090_48gb=3.92×, h100_sxm=1.00×, ppu_m530=1.68×, ppu_m890p=1.11×, rtx_pro_6000=2.41×, ppu_m890l=1.12×, rtx_pro_5000=2.81×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h800_sxm=—, b200_sxm=—, ascend_950pr=—, h20_96gb=—, mi308x=—, gb200=—, gb300=—, b300_sxm=—, rtx4090=—, h200_sxm=—, l20=—, mi355x=—, rtx5090=—, rtx4090_48gb=—, h100_sxm=—, ppu_m530=—, ppu_m890p=—, rtx_pro_6000=—, ppu_m890l=—, rtx_pro_5000=—  (越低越好) |
| tokens/s/gpu | 0.013 | 0.013 | 0.032 | 0.006 | 0.013 | 0.017 | 0.025 | 0.025 | 0.032 | 0.003 | 0.018 | 0.003 | 0.031 | 0.006 | 0.003 | 0.013 | 0.008 | 0.012 | 0.005 | 0.012 | 0.005 | h800_sxm=1.00×, b200_sxm=2.46×, ascend_950pr=0.46×, h20_96gb=1.00×, mi308x=1.31×, gb200=1.92×, gb300=1.92×, b300_sxm=2.46×, rtx4090=0.23×, h200_sxm=1.38×, l20=0.23×, mi355x=2.38×, rtx5090=0.46×, rtx4090_48gb=0.23×, h100_sxm=1.00×, ppu_m530=0.62×, ppu_m890p=0.92×, rtx_pro_6000=0.38×, ppu_m890l=0.92×, rtx_pro_5000=0.38×  (越高越好) |
| Σ sol_math(SDK 口径) | 12343.169 ms | 1846.185 ms | 410.729 ms | 2307.192 ms | 12343.169 ms | 8998.961 ms | 369.656 ms | 249.303 ms | 284.645 ms | 5527.448 ms | 1847.107 ms | 7643.469 ms | 367.232 ms | 2203.020 ms | 5527.448 ms | 1847.107 ms | 3764.145 ms | 2226.846 ms | 1851.222 ms | 2412.901 ms | 3366.778 ms | h800_sxm=0.15×, b200_sxm=0.03×, ascend_950pr=0.19×, h20_96gb=1.00×, mi308x=0.73×, gb200=0.03×, gb300=0.02×, b300_sxm=0.02×, rtx4090=0.45×, h200_sxm=0.15×, l20=0.62×, mi355x=0.03×, rtx5090=0.18×, rtx4090_48gb=0.45×, h100_sxm=0.15×, ppu_m530=0.30×, ppu_m890p=0.18×, rtx_pro_6000=0.15×, ppu_m890l=0.20×, rtx_pro_5000=0.27×  (越低越好) |
| Σ sol_mem(SDK 口径) | 2033.654 ms | 4275.648 ms | 974.486 ms | 2826.093 ms | 2033.654 ms | 1975.216 ms | 7927.460 ms | 7927.460 ms | 974.486 ms | 29173.342 ms | 1991.007 ms | 32729.652 ms | 1561.641 ms | 16785.599 ms | 29173.342 ms | 2099.125 ms | 17936.427 ms | 9031.335 ms | 16844.283 ms | 9031.335 ms | 16942.238 ms | h800_sxm=2.10×, b200_sxm=0.48×, ascend_950pr=1.39×, h20_96gb=1.00×, mi308x=0.97×, gb200=3.90×, gb300=3.90×, b300_sxm=0.48×, rtx4090=14.35×, h200_sxm=0.98×, l20=16.09×, mi355x=0.77×, rtx5090=8.25×, rtx4090_48gb=14.35×, h100_sxm=1.03×, ppu_m530=8.82×, ppu_m890p=4.44×, rtx_pro_6000=8.28×, ppu_m890l=4.44×, rtx_pro_5000=8.33×  (越低越好) |
| MFU | 69.18 % | 24.15 % | 23.86 % | 39.55 % | 69.18 % | 66.95 % | 3.37 % | 2.31 % | 18.20 % | 8.96 % | 39.23 % | 10.78 % | 16.14 % | 6.35 % | 8.96 % | 38.95 % | 13.27 % | 15.20 % | 5.40 % | 16.22 % | 9.29 % | h800_sxm=0.35×, b200_sxm=0.34×, ascend_950pr=0.57×, h20_96gb=1.00×, mi308x=0.97×, gb200=0.05×, gb300=0.03×, b300_sxm=0.26×, rtx4090=0.13×, h200_sxm=0.57×, l20=0.16×, mi355x=0.23×, rtx5090=0.09×, rtx4090_48gb=0.13×, h100_sxm=0.56×, ppu_m530=0.19×, ppu_m890p=0.22×, rtx_pro_6000=0.08×, ppu_m890l=0.23×, rtx_pro_5000=0.13×  (越高越好) |
| MBU | 11.40 % | 55.94 % | 56.61 % | 48.44 % | 11.40 % | 14.69 % | 72.35 % | 73.36 % | 62.31 % | 47.29 % | 42.28 % | 46.14 % | 68.65 % | 48.37 % | 47.29 % | 44.26 % | 63.23 % | 61.66 % | 49.12 % | 60.70 % | 46.77 % | h800_sxm=4.91×, b200_sxm=4.97×, ascend_950pr=4.25×, h20_96gb=1.00×, mi308x=1.29×, gb200=6.35×, gb300=6.44×, b300_sxm=5.47×, rtx4090=4.15×, h200_sxm=3.71×, l20=4.05×, mi355x=6.02×, rtx5090=4.24×, rtx4090_48gb=4.15×, h100_sxm=3.88×, ppu_m530=5.55×, ppu_m890p=5.41×, rtx_pro_6000=4.31×, ppu_m890l=5.33×, rtx_pro_5000=4.10×  (越高越好) |
| 显存合计 / 容量 | 789.4 / 141 GiB (❌ OOM) | 789.4 / 80 GiB (❌ OOM) | 702.7 / 180 GiB (❌ OOM) | 804.0 / 128 GiB (❌ OOM) | 789.4 / 96 GiB (❌ OOM) | 789.4 / 192 GiB (❌ OOM) | 614.0 / 185 GiB (❌ OOM) | 614.0 / 278 GiB (❌ OOM) | 702.7 / 288 GiB (❌ OOM) | 789.4 / 24 GiB (❌ OOM) | 789.4 / 141 GiB (❌ OOM) | 789.4 / 48 GiB (❌ OOM) | 702.7 / 288 GiB (❌ OOM) | 702.7 / 32 GiB (❌ OOM) | 789.4 / 48 GiB (❌ OOM) | 789.4 / 80 GiB (❌ OOM) | 614.0 / 64 GiB (❌ OOM) | 614.0 / 144 GiB (❌ OOM) | 702.7 / 96 GiB (❌ OOM) | 614.0 / 96 GiB (❌ OOM) | 702.7 / 72 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | h20 | h800_sxm | b200_sxm | ascend_950pr | h20_96gb | mi308x | gb200 | gb300 | b300_sxm | rtx4090 | h200_sxm | l20 | mi355x | rtx5090 | rtx4090_48gb | h100_sxm | ppu_m530 | ppu_m890p | rtx_pro_6000 | ppu_m890l | rtx_pro_5000 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2321.625 ms | 5223.656 ms | 1160.812 ms | 2716.082 ms | 2321.625 ms | 2121.939 ms | 10447.312 ms | 10447.312 ms | 1160.812 ms | 54413.084 ms | 2321.625 ms | 60942.655 ms | 1768.611 ms | 31740.966 ms | 54413.084 ms | 2321.625 ms | 23506.452 ms | 11753.226 ms | 31740.966 ms | 11753.226 ms | 31740.966 ms | +2902.031 ms | 2.25× |
| MoE 计算 | 13069.225 ms | 1954.770 ms | 429.832 ms | 2417.807 ms | 13069.225 ms | 9528.302 ms | 386.849 ms | 257.899 ms | 294.742 ms | 5852.482 ms | 1955.759 ms | 8093.076 ms | 384.313 ms | 2305.417 ms | 5852.482 ms | 1955.759 ms | 3939.400 ms | 2330.416 ms | 1934.245 ms | 2525.124 ms | 3523.215 ms | -11114.454 ms | 0.15× |
| GEMM | 2360.286 ms | 353.650 ms | 83.868 ms | 467.627 ms | 2360.286 ms | 1720.825 ms | 75.510 ms | 54.019 ms | 61.353 ms | 1059.120 ms | 353.606 ms | 1463.932 ms | 75.017 ms | 449.639 ms | 1059.120 ms | 353.815 ms | 766.737 ms | 453.818 ms | 381.228 ms | 491.678 ms | 686.972 ms | -2006.636 ms | 0.15× |
| Elementwise / Norm | 91.024 ms | 111.278 ms | 46.919 ms | 232.386 ms | 91.024 ms | 70.540 ms | 46.919 ms | 46.919 ms | 46.919 ms | 368.542 ms | 77.830 ms | 429.873 ms | 46.919 ms | 206.626 ms | 368.542 ms | 111.278 ms | 155.108 ms | 109.650 ms | 232.821 ms | 109.650 ms | 276.544 ms | +20.255 ms | 1.22× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`h800_sxm` = **0.0**,后者高 **1.00×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `h800_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 13069.225  (73.2%) | 1954.770  (25.6%) |
| GEMM | 2360.286  (13.2%) | 353.650  (4.6%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2321.625  (13.0%) | 5223.656  (68.3%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **13069.22 ms**,占 73%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h800_sxm` = 1.979e+15(差 **6.69×**)。  若 `h20` 拥有 `h800_sxm` 的 tc_flops,这段延时会降到 ≈ 1954.77 ms(省 11114.45 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **2360.29 ms**,占 13%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h800_sxm` = 1.979e+15(差 **6.69×**)。  若 `h20` 拥有 `h800_sxm` 的 tc_flops,这段延时会降到 ≈ 353.03 ms(省 2007.26 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **2321.62 ms**,占 13%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h800_sxm` = 3.350e+12(差 **0.82×**)。  若 `h20` 拥有 `h800_sxm` 的 mem_bw,这段延时会降到 ≈ 2841.39 ms(省 -519.77 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 75840.610 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12343.169 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2033.654 ms |
| MFU(Σ sol_math / 每步实测) | 69.18% |
| MBU(Σ sol_mem / 每步实测)  | 11.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **789.42** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 13069.225 | 73.2% | 1 |
| GEMM | 2360.286 | 13.2% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2321.625 | 13.0% | 2 |
| Elementwise / Norm | 91.024 | 0.5% | 4 |
| **合计** | **17842.159** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791511` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.795733` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.795733` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.793382` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 78626.533 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1846.185 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4275.648 ms |
| MFU(Σ sol_math / 每步实测) | 24.15% |
| MBU(Σ sol_mem / 每步实测)  | 55.94% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **789.42** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5223.656 | 68.3% | 2 |
| MoE 计算 | 1954.770 | 25.6% | 1 |
| GEMM | 353.650 | 4.6% | 4 |
| Elementwise / Norm | 111.278 | 1.5% | 4 |
| **合计** | **7643.355** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793051` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.79651` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.79651` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.794584` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 31408.744 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 410.729 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 974.486 ms |
| MFU(Σ sol_math / 每步实测) | 23.86% |
| MBU(Σ sol_mem / 每步实测)  | 56.61% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **702.71** / 180.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812 | 67.4% | 2 |
| MoE 计算 | 429.832 | 25.0% | 1 |
| GEMM | 83.868 | 4.9% | 4 |
| Elementwise / Norm | 46.919 | 2.7% | 4 |
| **合计** | **1721.432** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.787188` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 154270.463 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2307.192 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2826.093 ms |
| MFU(Σ sol_math / 每步实测) | 39.55% |
| MBU(Σ sol_mem / 每步实测)  | 48.44% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 224.55 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **804.03** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2716.082 | 46.6% | 2 |
| MoE 计算 | 2417.807 | 41.4% | 1 |
| GEMM | 467.627 | 8.0% | 4 |
| Elementwise / Norm | 232.386 | 4.0% | 4 |
| **合计** | **5833.900** | 100.0% | 11 |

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
| `tc_flops_float16` | `425,000,000,000,000` |
| `p2p_bw_Bps` | `150000.00M` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.796666` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.798329` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.798329` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.797404` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 75840.610 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 12343.169 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2033.654 ms |
| MFU(Σ sol_math / 每步实测) | 69.18% |
| MBU(Σ sol_mem / 每步实测)  | 11.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **789.42** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 13069.225 | 73.2% | 1 |
| GEMM | 2360.286 | 13.2% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2321.625 | 13.0% | 2 |
| Elementwise / Norm | 91.024 | 0.5% | 4 |
| **合计** | **17842.159** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791511` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.795733` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.795733` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.793382` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 58308.331 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 8998.961 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1975.216 ms |
| MFU(Σ sol_math / 每步实测) | 66.95% |
| MBU(Σ sol_mem / 每步实测)  | 14.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **789.42** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 9528.302 | 70.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2121.939 | 15.8% | 2 |
| GEMM | 1720.825 | 12.8% | 4 |
| Elementwise / Norm | 70.540 | 0.5% | 4 |
| **合计** | **13441.605** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.789061` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.794493` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.794493` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.791466` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 40643.903 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 369.656 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7927.460 ms |
| MFU(Σ sol_math / 每步实测) | 3.37% |
| MBU(Σ sol_mem / 每步实测)  | 72.35% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **614.04** / 185.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 10447.312 | 95.4% | 2 |
| MoE 计算 | 386.849 | 3.5% | 1 |
| GEMM | 75.510 | 0.7% | 4 |
| Elementwise / Norm | 46.919 | 0.4% | 4 |
| **合计** | **10956.590** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.787188` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 40493.461 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 249.303 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7927.460 ms |
| MFU(Σ sol_math / 每步实测) | 2.31% |
| MBU(Σ sol_mem / 每步实测)  | 73.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **614.04** / 277.5  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 10447.312 | 96.7% | 2 |
| MoE 计算 | 257.899 | 2.4% | 1 |
| GEMM | 54.019 | 0.5% | 4 |
| Elementwise / Norm | 46.919 | 0.4% | 4 |
| **合计** | **10806.149** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `4` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.787188` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 31251.139 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 284.645 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 974.486 ms |
| MFU(Σ sol_math / 每步实测) | 18.20% |
| MBU(Σ sol_mem / 每步实测)  | 62.31% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **702.71** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812 | 74.2% | 2 |
| MoE 计算 | 294.742 | 18.8% | 1 |
| GEMM | 61.353 | 3.9% | 4 |
| Elementwise / Norm | 46.919 | 3.0% | 4 |
| **合计** | **1563.826** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `p2p_bw_Bps` | `900,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.787188` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 297599.623 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5527.448 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29173.342 ms |
| MFU(Σ sol_math / 每步实测) | 8.96% |
| MBU(Σ sol_mem / 每步实测)  | 47.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **789.42** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 54413.084 | 88.2% | 2 |
| MoE 计算 | 5852.482 | 9.5% | 1 |
| GEMM | 1059.120 | 1.7% | 4 |
| Elementwise / Norm | 368.542 | 0.6% | 4 |
| **合计** | **61693.228** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.798947` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.798947` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.798363` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 54249.162 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1847.107 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1991.007 ms |
| MFU(Σ sol_math / 每步实测) | 39.23% |
| MBU(Σ sol_mem / 每步实测)  | 42.28% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **789.42** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2321.625 | 49.3% | 2 |
| MoE 计算 | 1955.759 | 41.5% | 1 |
| GEMM | 353.606 | 7.5% | 4 |
| Elementwise / Norm | 77.830 | 1.7% | 4 |
| **合计** | **4708.819** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.79008` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.795009` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.795009` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.792263` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 346153.663 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7643.469 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 32729.652 ms |
| MFU(Σ sol_math / 每步实测) | 10.78% |
| MBU(Σ sol_mem / 每步实测)  | 46.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **789.42** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 60942.655 | 85.9% | 2 |
| MoE 计算 | 8093.076 | 11.4% | 1 |
| GEMM | 1463.932 | 2.1% | 4 |
| Elementwise / Norm | 429.873 | 0.6% | 4 |
| **合计** | **70929.536** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.798196` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.799097` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.799097` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.798596` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 31962.172 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 367.232 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1561.641 ms |
| MFU(Σ sol_math / 每步实测) | 16.14% |
| MBU(Σ sol_mem / 每步实测)  | 68.65% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **702.71** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1768.611 | 77.7% | 2 |
| MoE 计算 | 384.313 | 16.9% | 1 |
| GEMM | 75.017 | 3.3% | 4 |
| Elementwise / Norm | 46.919 | 2.1% | 4 |
| **合计** | **2274.859** | 100.0% | 11 |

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
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `p2p_bw_Bps` | `537500.00M` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `fullmesh` |
| `nccl_empirical_scale` | `0.85` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.787188` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.85` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 166646.260 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2203.020 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16785.599 ms |
| MFU(Σ sol_math / 每步实测) | 6.35% |
| MBU(Σ sol_mem / 每步实测)  | 48.37% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **702.71** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 31740.966 | 91.5% | 2 |
| MoE 计算 | 2305.417 | 6.6% | 1 |
| GEMM | 449.639 | 1.3% | 4 |
| Elementwise / Norm | 206.626 | 0.6% | 4 |
| **合计** | **34702.649** | 100.0% | 11 |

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
| `tc_flops_float16` | `419,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.796251` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.798121` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.798121` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.797081` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 297599.623 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5527.448 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 29173.342 ms |
| MFU(Σ sol_math / 每步实测) | 8.96% |
| MBU(Σ sol_mem / 每步实测)  | 47.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **789.42** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 54413.084 | 88.2% | 2 |
| MoE 计算 | 5852.482 | 9.5% | 1 |
| GEMM | 1059.120 | 1.7% | 4 |
| Elementwise / Norm | 368.542 | 0.6% | 4 |
| **合计** | **61693.228** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.798947` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.798947` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.798363` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 75725.655 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1847.107 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2099.125 ms |
| MFU(Σ sol_math / 每步实测) | 38.95% |
| MBU(Σ sol_mem / 每步实测)  | 44.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 209.93 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **789.42** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2321.625 | 49.0% | 2 |
| MoE 计算 | 1955.759 | 41.2% | 1 |
| GEMM | 353.815 | 7.5% | 4 |
| Elementwise / Norm | 111.278 | 2.3% | 4 |
| **合计** | **4742.477** | 100.0% | 11 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793051` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.79651` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.79651` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.794584` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 127325.406 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3764.145 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 17936.427 ms |
| MFU(Σ sol_math / 每步实测) | 13.27% |
| MBU(Σ sol_mem / 每步实测)  | 63.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **614.04** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 23506.452 | 82.9% | 2 |
| MoE 计算 | 3939.400 | 13.9% | 1 |
| GEMM | 766.737 | 2.7% | 4 |
| Elementwise / Norm | 155.108 | 0.5% | 4 |
| **合计** | **28367.697** | 100.0% | 11 |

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
| `tc_flops_float16` | `246,000,000,000,000` |
| `p2p_bw_Bps` | `400,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.795009` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.797497` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.797497` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.796113` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 84499.610 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2226.846 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9031.335 ms |
| MFU(Σ sol_math / 每步实测) | 15.20% |
| MBU(Σ sol_mem / 每步实测)  | 61.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **614.04** / 144.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 11753.226 | 80.2% | 2 |
| MoE 计算 | 2330.416 | 15.9% | 1 |
| GEMM | 453.818 | 3.1% | 4 |
| Elementwise / Norm | 109.650 | 0.7% | 4 |
| **合计** | **14647.110** | 100.0% | 11 |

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
| `tc_flops_float16` | `415,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792948` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.796458` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.796458` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.794504` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 183004.664 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1851.222 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16844.283 ms |
| MFU(Σ sol_math / 每步实测) | 5.40% |
| MBU(Σ sol_mem / 每步实测)  | 49.12% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **702.71** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 31740.966 | 92.6% | 2 |
| MoE 计算 | 1934.245 | 5.6% | 1 |
| GEMM | 381.228 | 1.1% | 4 |
| Elementwise / Norm | 232.821 | 0.7% | 4 |
| **合计** | **34289.260** | 100.0% | 11 |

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
| `tc_flops_float16` | `468,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.796672` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.798333` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.798333` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.797409` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 84732.179 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2412.901 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9031.335 ms |
| MFU(Σ sol_math / 每步实测) | 16.22% |
| MBU(Σ sol_mem / 每步实测)  | 60.70% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 34.56 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **614.04** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 11753.226 | 79.0% | 2 |
| MoE 计算 | 2525.124 | 17.0% | 1 |
| GEMM | 491.678 | 3.3% | 4 |
| Elementwise / Norm | 109.650 | 0.7% | 4 |
| **合计** | **14879.679** | 100.0% | 11 |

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
| `tc_flops_float16` | `383,000,000,000,000` |
| `p2p_bw_Bps` | `800,000,000,000` |
| `num_gpus_per_node` | `64` |
| `nccl_topo_kind` | `nvswitch` |
| `nccl_empirical_scale` | `0.75` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792948` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.796458` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.796458` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.794504` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V4`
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
| TTFT(单请求 prefill) | 212937.891 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3366.778 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16942.238 ms |
| MFU(Σ sol_math / 每步实测) | 9.29% |
| MBU(Σ sol_mem / 每步实测)  | 46.77% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 123.22 |
| KV cache          | 0.28 |
| 激活 activations  | 575.00 |
| NCCL / 其他        | 4.20 |
| **合计**           | **702.71** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 31740.966 | 87.6% | 2 |
| MoE 计算 | 3523.215 | 9.7% | 1 |
| GEMM | 686.972 | 1.9% | 4 |
| Elementwise / Norm | 276.544 | 0.8% | 4 |
| **合计** | **36227.698** | 100.0% | 11 |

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
| `tc_flops_float16` | `274,000,000,000,000` |
| `p2p_bw_Bps` | `48,000,000,000` |
| `num_gpus_per_node` | `8` |
| `nccl_topo_kind` | `pcie` |
| `nccl_empirical_scale` | `0.6` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.797197` | `final = sol_time / scale` |
| `query_mem_op/context_attn_norm/EMPIRICAL` | `0.798596` | `final = sol_time / scale` |
| `query_mem_op/context_ffn_norm/EMPIRICAL` | `0.798596` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.797818` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.45` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

