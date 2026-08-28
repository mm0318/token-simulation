# Prefill 拆解分析 (KV cache hit=50%)

```bash
python -m tools.prefill_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e vera_rubin --model deepseek-ai/DeepSeek-V3 --best-parallel --quant best --db-mode sol empirical --ttft-slo 5 --isl 4000 32000 64000 --kv-cache-hit-ratio 0.5 --wordy --report results/custom/llm-prefill-DeepSeek-V3-84e54a.md
```

> **KV cache hit ratio = 0.50** → prefix = floor(ISL × 0.50) tokens(每个 ISL 单独折算);prefill 实际只对 ISL−prefix 的尾部计算,decode KV 长度仍按完整序列计。

# 紧凑汇总

> **模型**:deepseek-ai/DeepSeek-V3  **量化**:`fp8`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k TTFT | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k TTFT | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k TTFT | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20_96gb` | `SOL` | 1/8/8 | 2 | 1.79s | **4468** | 99.8% | 1.00x | 1 | 18.50s | **1728** | 99.9% | 1.00x | 1 | 62.94s | **1016** | 99.9% | 1.00x |
| `h20` | `SOL` | 1/8/8 | 5 | 4.47s | **4470** | 99.8% | 1.00x | 1 | 18.50s | **1728** | 99.9% | 1.00x | 1 | 62.94s | **1016** | 99.9% | 1.00x |
| `mi355x` | `SOL` | 1/8/8 | 52 | 4.98s | **41754** | 98.9% | 9.34x | 3 | 4.30s | **22320** | 99.4% | 12.92x | 1 | 4.39s | **14568** | 99.6% | 14.34x |
| `rtx4090_48gb` | `SOL` | 1/8/8 | 1 | 1.27s | **3157** | 99.3% | 0.71x | 1 | 15.22s | **2104** | 99.6% | 1.22x | 1 | 42.06s | **1520** | 99.7% | 1.50x |
| `ascend_950pr` | `SOL` | 1/4/4 | 11 | 4.84s | **9098** | 98.8% | 2.04x | 1 | 7.47s | **4288** | 99.4% | 2.48x | 1 | 23.97s | **2672** | 99.6% | 2.63x |
| `mi308x` | `SOL` | 1/8/8 | 7 | 4.76s | **5886** | 99.8% | 1.32x | 1 | 13.71s | **2336** | 99.9% | 1.35x | 1 | 46.32s | **1384** | 99.9% | 1.36x |
| `h800_sxm` | `SOL` | 1/8/8 | 1 | 253ms | **15838** | 99.0% | 3.54x | 1 | 3.71s | **8628** | 99.5% | 4.99x | 1 | 11.30s | **5664** | 99.6% | 5.57x |
| `rtx_pro_5000` | `SOL` | 1/8/8 | 5 | 4.39s | **4554** | 99.3% | 1.02x | 1 | 13.15s | **2432** | 99.6% | 1.41x | 1 | 40.31s | **1584** | 99.7% | 1.56x |
| `rtx5090` | `SOL` | 1/8/8 | 1 | 754ms | **5304** | 99.4% | 1.19x | 1 | 10.03s | **3188** | 99.6% | 1.84x | 1 | 29.22s | **2192** | 99.7% | 2.16x |
| `b300_sxm` | `SOL` | 1/8/8 | 64 | 4.38s | **58458** | 98.4% | 13.08x | 3 | 3.88s | **24732** | 99.3% | 14.31x | 1 | 4.29s | **14904** | 99.6% | 14.67x |
| `rtx_pro_6000` | `SOL` | 1/8/8 | 6 | 4.35s | **5512** | 99.3% | 1.23x | 1 | 9.39s | **3408** | 99.5% | 1.97x | 1 | 26.99s | **2368** | 99.7% | 2.33x |
| `rtx4090` | `SOL` | 1/8/8 | 1 | 1.27s | **3157** | 99.3% | 0.71x | 1 | 15.22s | **2104** | 99.6% | 1.22x | 1 | 42.06s | **1520** | 99.7% | 1.50x |
| `h100_sxm` | `SOL` | 1/8/8 | 1 | 184ms | **21738** | 98.6% | 4.86x | 1 | 3.16s | **10124** | 99.4% | 5.86x | 1 | 10.20s | **6272** | 99.6% | 6.17x |
| `l20` | `SOL` | 1/8/8 | 1 | 1.52s | **2636** | 99.3% | 0.59x | 1 | 19.16s | **1672** | 99.6% | 0.97x | 1 | 54.37s | **1176** | 99.7% | 1.16x |
| `vera_rubin` | `SOL` | 1/64/64 | 64 | 1.56s | **163746** | 98.4% | 36.64x | 12 | 4.65s | **82631** | 99.2% | 47.82x | 4 | 4.85s | **52752** | 99.5% | 51.92x |
| `b200_sxm` | `SOL` | 1/8/8 | 64 | 4.61s | **55508** | 98.5% | 12.42x | 3 | 3.97s | **24188** | 99.4% | 14.00x | 1 | 4.35s | **14704** | 99.6% | 14.47x |
| `gb200` | `SOL` | 1/64/64 | 64 | 4.33s | **59078** | 98.4% | 13.22x | 4 | 4.85s | **26372** | 99.3% | 15.26x | 1 | 3.96s | **16151** | 99.6% | 15.90x |
| `h200_sxm` | `SOL` | 1/8/8 | 25 | 4.55s | **21970** | 99.0% | 4.92x | 1 | 3.16s | **10144** | 99.5% | 5.87x | 1 | 10.19s | **6280** | 99.7% | 6.18x |
| `gb300` | `SOL` | 1/64/64 | 64 | 4.11s | **62270** | 98.3% | 13.93x | 4 | 4.74s | **26989** | 99.3% | 15.62x | 1 | 3.91s | **16381** | 99.6% | 16.12x |
| `gb200` | `EMPIRICAL` | 1/64/64 | 42 | 4.92s | **34117** | 56.8% | 11.63x | 2 | 4.12s | **15548** | 58.6% | 14.50x | 1 | 6.67s | **9588** | 59.1% | 15.37x |
| `h20_96gb` | `EMPIRICAL` | 1/8/8 | 2 | 2.73s | **2934** | 65.5% | 1.00x | 1 | 29.81s | **1072** | 62.0% | 1.00x | 1 | 102.83s | **624** | 61.2% | 1.00x |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 40 | 4.96s | **32252** | 57.3% | 10.99x | 2 | 4.47s | **14308** | 58.8% | 13.35x | 1 | 7.32s | **8744** | 59.3% | 14.01x |
| `h20` | `EMPIRICAL` | 1/8/8 | 3 | 4.09s | **2934** | 65.5% | 1.00x | 1 | 29.81s | **1072** | 62.0% | 1.00x | 1 | 102.83s | **624** | 61.2% | 1.00x |
| `l20` | `EMPIRICAL` | 1/8/8 | 1 | 2.76s | **1447** | 54.5% | 0.49x | 1 | 33.80s | **948** | 56.4% | 0.88x | 1 | 94.37s | **680** | 57.4% | 1.09x |
| `ascend_950pr` | `EMPIRICAL` | 1/4/4 | 6 | 4.62s | **5192** | 56.4% | 1.77x | 1 | 12.75s | **2512** | 58.3% | 2.34x | 1 | 40.54s | **1584** | 58.9% | 2.54x |
| `h800_sxm` | `EMPIRICAL` | 1/8/8 | 1 | 441ms | **9074** | 56.7% | 3.09x | 1 | 6.33s | **5056** | 58.3% | 4.72x | 1 | 19.12s | **3344** | 58.9% | 5.36x |
| `gb300` | `EMPIRICAL` | 1/64/64 | 44 | 4.97s | **35429** | 56.0% | 12.07x | 2 | 4.05s | **15814** | 58.2% | 14.75x | 1 | 6.61s | **9689** | 58.9% | 15.53x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/8/8 | 1 | 2.34s | **1712** | 53.8% | 0.58x | 1 | 27.16s | **1180** | 55.8% | 1.10x | 1 | 73.70s | **872** | 56.9% | 1.40x |
| `b300_sxm` | `EMPIRICAL` | 1/8/8 | 41 | 4.90s | **33480** | 56.4% | 11.41x | 2 | 4.40s | **14544** | 58.4% | 13.57x | 1 | 7.24s | **8832** | 59.0% | 14.15x |
| `h200_sxm` | `EMPIRICAL` | 1/8/8 | 16 | 4.79s | **13371** | 60.3% | 4.56x | 1 | 5.22s | **6124** | 60.1% | 5.71x | 1 | 16.91s | **3784** | 60.1% | 6.06x |
| `mi355x` | `EMPIRICAL` | 1/8/8 | 28 | 4.86s | **23046** | 54.6% | 7.85x | 1 | 2.50s | **12788** | 57.0% | 11.93x | 1 | 7.54s | **8480** | 58.0% | 13.59x |
| `mi308x` | `EMPIRICAL` | 1/8/8 | 4 | 4.19s | **3818** | 64.7% | 1.30x | 1 | 22.16s | **1444** | 61.8% | 1.35x | 1 | 75.83s | **840** | 61.0% | 1.35x |
| `rtx5090` | `EMPIRICAL` | 1/8/8 | 1 | 1.40s | **2852** | 53.4% | 0.97x | 1 | 17.87s | **1792** | 55.9% | 1.67x | 1 | 51.00s | **1256** | 57.1% | 2.01x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/8/8 | 3 | 4.78s | **2510** | 54.7% | 0.86x | 1 | 22.96s | **1392** | 57.1% | 1.30x | 1 | 69.26s | **928** | 58.1% | 1.49x |
| `h100_sxm` | `EMPIRICAL` | 1/8/8 | 1 | 304ms | **13172** | 59.8% | 4.49x | 1 | 5.23s | **6116** | 60.0% | 5.71x | 1 | 16.93s | **3784** | 60.0% | 6.06x |
| `vera_rubin` | `EMPIRICAL` | 1/64/64 | 64 | 2.83s | **90356** | 54.3% | 30.79x | 7 | 4.72s | **47476** | 57.0% | 44.29x | 2 | 4.16s | **30768** | 58.0% | 49.31x |
| `rtx4090` | `EMPIRICAL` | 1/8/8 | 1 | 2.34s | **1712** | 53.8% | 0.58x | 1 | 27.16s | **1180** | 55.8% | 1.10x | 1 | 73.70s | **872** | 56.9% | 1.40x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/8/8 | 3 | 4.07s | **2946** | 53.1% | 1.00x | 1 | 16.84s | **1900** | 55.5% | 1.77x | 1 | 47.34s | **1352** | 56.8% | 2.17x |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (prefill)

> **模型**:deepseek-ai/DeepSeek-V3  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`fp8` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TTFT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TTFT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TTFT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20_96gb` | `SOL` | 2 | 1790.7 ms | **4468** | 1 | 18503.9 ms | **1728** | 1 | 62937.6 ms | **1016** |
| `h20` | `SOL` | 5 | 4474.9 ms | **4470** | 1 | 18503.9 ms | **1728** | 1 | 62937.6 ms | **1016** |
| `mi355x` | `SOL` | 52 | 4981.6 ms | **41754** | 3 | 4301.4 ms | **22320** | 1 | 4393.0 ms | **14568** |
| `rtx4090_48gb` | `SOL` | 1 | 1267.0 ms | **3157** | 1 | 15215.6 ms | **2104** | 1 | 42059.6 ms | **1520** |
| `ascend_950pr` | `SOL` | 11 | 4836.3 ms | **9098** | 1 | 7468.3 ms | **4288** | 1 | 23965.5 ms | **2672** |
| `mi308x` | `SOL` | 7 | 4756.6 ms | **5886** | 1 | 13707.0 ms | **2336** | 1 | 46318.1 ms | **1384** |
| `h800_sxm` | `SOL` | 1 | 252.6 ms | **15838** | 1 | 3709.7 ms | **8628** | 1 | 11298.7 ms | **5664** |
| `rtx_pro_5000` | `SOL` | 5 | 4391.8 ms | **4554** | 1 | 13154.1 ms | **2432** | 1 | 40313.4 ms | **1584** |
| `rtx5090` | `SOL` | 1 | 754.1 ms | **5304** | 1 | 10031.5 ms | **3188** | 1 | 29221.2 ms | **2192** |
| `b300_sxm` | `SOL` | 64 | 4379.2 ms | **58458** | 3 | 3881.7 ms | **24732** | 1 | 4293.9 ms | **14904** |
| `rtx_pro_6000` | `SOL` | 6 | 4354.3 ms | **5512** | 1 | 9393.1 ms | **3408** | 1 | 26985.3 ms | **2368** |
| `rtx4090` | `SOL` | 1 | 1267.0 ms | **3157** | 1 | 15215.6 ms | **2104** | 1 | 42059.6 ms | **1520** |
| `h100_sxm` | `SOL` | 1 | 184.0 ms | **21738** | 1 | 3161.2 ms | **10124** | 1 | 10201.7 ms | **6272** |
| `l20` | `SOL` | 1 | 1517.5 ms | **2636** | 1 | 19157.1 ms | **1672** | 1 | 54370.7 ms | **1176** |
| `vera_rubin` | `SOL` | 64 | 1563.4 ms | **163746** | 12 | 4647.2 ms | **82631** | 4 | 4852.9 ms | **52752** |
| `b200_sxm` | `SOL` | 64 | 4611.9 ms | **55508** | 3 | 3968.9 ms | **24188** | 1 | 4352.0 ms | **14704** |
| `gb200` | `SOL` | 64 | 4333.2 ms | **59078** | 4 | 4853.7 ms | **26372** | 1 | 3962.6 ms | **16151** |
| `h200_sxm` | `SOL` | 25 | 4551.7 ms | **21970** | 1 | 3155.1 ms | **10144** | 1 | 10189.4 ms | **6280** |
| `gb300` | `SOL` | 64 | 4111.1 ms | **62270** | 4 | 4742.6 ms | **26989** | 1 | 3907.0 ms | **16381** |
| `gb200` | `EMPIRICAL` | 42 | 4924.2 ms | **34117** | 2 | 4116.3 ms | **15548** | 1 | 6674.9 ms | **9588** |
| `h20_96gb` | `EMPIRICAL` | 2 | 2727.0 ms | **2934** | 1 | 29807.7 ms | **1072** | 1 | 102831.0 ms | **624** |
| `b200_sxm` | `EMPIRICAL` | 40 | 4960.9 ms | **32252** | 2 | 4473.5 ms | **14308** | 1 | 7316.3 ms | **8744** |
| `h20` | `EMPIRICAL` | 3 | 4089.2 ms | **2934** | 1 | 29807.7 ms | **1072** | 1 | 102831.0 ms | **624** |
| `l20` | `EMPIRICAL` | 1 | 2764.4 ms | **1447** | 1 | 33804.2 ms | **948** | 1 | 94368.4 ms | **680** |
| `ascend_950pr` | `EMPIRICAL` | 6 | 4622.1 ms | **5192** | 1 | 12746.3 ms | **2512** | 1 | 40540.0 ms | **1584** |
| `h800_sxm` | `EMPIRICAL` | 1 | 440.8 ms | **9074** | 1 | 6329.0 ms | **5056** | 1 | 19122.7 ms | **3344** |
| `gb300` | `EMPIRICAL` | 44 | 4967.7 ms | **35429** | 2 | 4046.9 ms | **15814** | 1 | 6605.5 ms | **9689** |
| `rtx4090_48gb` | `EMPIRICAL` | 1 | 2337.3 ms | **1712** | 1 | 27158.5 ms | **1180** | 1 | 73697.0 ms | **872** |
| `b300_sxm` | `EMPIRICAL` | 41 | 4898.5 ms | **33480** | 2 | 4400.8 ms | **14544** | 1 | 7243.6 ms | **8832** |
| `h200_sxm` | `EMPIRICAL` | 16 | 4786.6 ms | **13371** | 1 | 5224.2 ms | **6124** | 1 | 16913.0 ms | **3784** |
| `mi355x` | `EMPIRICAL` | 28 | 4859.9 ms | **23046** | 1 | 2502.5 ms | **12788** | 1 | 7543.9 ms | **8480** |
| `mi308x` | `EMPIRICAL` | 4 | 4190.9 ms | **3818** | 1 | 22164.2 ms | **1444** | 1 | 75834.5 ms | **840** |
| `rtx5090` | `EMPIRICAL` | 1 | 1402.2 ms | **2852** | 1 | 17869.2 ms | **1792** | 1 | 51001.2 ms | **1256** |
| `rtx_pro_5000` | `EMPIRICAL` | 3 | 4781.4 ms | **2510** | 1 | 22958.8 ms | **1392** | 1 | 69259.0 ms | **928** |
| `h100_sxm` | `EMPIRICAL` | 1 | 303.7 ms | **13172** | 1 | 5231.9 ms | **6116** | 1 | 16928.4 ms | **3784** |
| `vera_rubin` | `EMPIRICAL` | 64 | 2833.2 ms | **90356** | 7 | 4718.1 ms | **47476** | 2 | 4160.2 ms | **30768** |
| `rtx4090` | `EMPIRICAL` | 1 | 2337.3 ms | **1712** | 1 | 27158.5 ms | **1180** | 1 | 73697.0 ms | **872** |
| `rtx_pro_6000` | `EMPIRICAL` | 3 | 4073.1 ms | **2946** | 1 | 16836.3 ms | **1900** | 1 | 47337.2 ms | **1352** |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20_96gb` | `SOL` | 99.8% | 5.0% | 0% | 99.9% | 1.5% | 0% | 99.9% | 0.8% | 0% |
| `h20` | `SOL` | 99.8% | 4.1% | 0% | 99.9% | 1.5% | 0% | 99.9% | 0.8% | 0% |
| `mi355x` | `SOL` | 98.9% | 15.6% | 0% | 99.4% | 8.5% | 0% | 99.6% | 5.6% | 0% |
| `rtx4090_48gb` | `SOL` | 99.3% | 18.8% | 0% | 99.6% | 7.5% | 0% | 99.7% | 5.1% | 0% |
| `ascend_950pr` | `SOL` | 98.8% | 18.4% | 0% | 99.4% | 8.9% | 0% | 99.6% | 5.3% | 0% |
| `mi308x` | `SOL` | 99.8% | 4.0% | 0% | 99.9% | 1.6% | 0% | 99.9% | 0.9% | 0% |
| `h800_sxm` | `SOL` | 99.0% | 28.4% | 0% | 99.5% | 9.2% | 0% | 99.6% | 5.8% | 0% |
| `rtx_pro_5000` | `SOL` | 99.3% | 11.2% | 0% | 99.6% | 5.8% | 0% | 99.7% | 3.6% | 0% |
| `rtx5090` | `SOL` | 99.4% | 14.0% | 0% | 99.6% | 5.6% | 0% | 99.7% | 3.7% | 0% |
| `b300_sxm` | `SOL` | 98.4% | 21.8% | 0% | 99.3% | 9.4% | 0% | 99.6% | 5.7% | 0% |
| `rtx_pro_6000` | `SOL` | 99.3% | 11.2% | 0% | 99.5% | 6.8% | 0% | 99.7% | 4.6% | 0% |
| `rtx4090` | `SOL` | 99.3% | 18.8% | 0% | 99.6% | 7.5% | 0% | 99.7% | 5.1% | 0% |
| `h100_sxm` | `SOL` | 98.6% | 39.0% | 0% | 99.4% | 10.8% | 0% | 99.6% | 6.4% | 0% |
| `l20` | `SOL` | 99.3% | 18.4% | 0% | 99.6% | 6.9% | 0% | 99.7% | 4.6% | 0% |
| `vera_rubin` | `SOL` | 98.4% | 22.1% | 0% | 99.2% | 11.1% | 0% | 99.5% | 7.1% | 0% |
| `b200_sxm` | `SOL` | 98.5% | 20.7% | 0% | 99.4% | 9.2% | 0% | 99.6% | 5.6% | 0% |
| `gb200` | `SOL` | 98.4% | 21.9% | 0% | 99.3% | 9.8% | 0% | 99.6% | 6.1% | 0% |
| `h200_sxm` | `SOL` | 99.0% | 15.3% | 0% | 99.5% | 7.6% | 0% | 99.7% | 4.5% | 0% |
| `gb300` | `SOL` | 98.3% | 23.1% | 0% | 99.3% | 10.1% | 0% | 99.6% | 6.2% | 0% |
| `gb200` | `EMPIRICAL` | 56.8% | 12.7% | 0% | 58.6% | 5.8% | 0% | 59.1% | 3.6% | 0% |
| `h20_96gb` | `EMPIRICAL` | 65.5% | 3.3% | 0% | 62.0% | 0.9% | 0% | 61.2% | 0.5% | 0% |
| `b200_sxm` | `EMPIRICAL` | 57.3% | 12.1% | 0% | 58.8% | 5.5% | 0% | 59.3% | 3.4% | 0% |
| `h20` | `EMPIRICAL` | 65.5% | 3.0% | 0% | 62.0% | 0.9% | 0% | 61.2% | 0.5% | 0% |
| `l20` | `EMPIRICAL` | 54.5% | 10.1% | 0% | 56.4% | 3.9% | 0% | 57.4% | 2.7% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 56.4% | 11.2% | 0% | 58.3% | 5.2% | 0% | 58.9% | 3.1% | 0% |
| `h800_sxm` | `EMPIRICAL` | 56.7% | 16.3% | 0% | 58.3% | 5.4% | 0% | 58.9% | 3.4% | 0% |
| `gb300` | `EMPIRICAL` | 56.0% | 13.2% | 0% | 58.2% | 5.9% | 0% | 58.9% | 3.6% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 53.8% | 10.2% | 0% | 55.8% | 4.2% | 0% | 56.9% | 2.9% | 0% |
| `b300_sxm` | `EMPIRICAL` | 56.4% | 12.6% | 0% | 58.4% | 5.6% | 0% | 59.0% | 3.4% | 0% |
| `h200_sxm` | `EMPIRICAL` | 60.3% | 9.5% | 0% | 60.1% | 4.6% | 0% | 60.1% | 2.7% | 0% |
| `mi355x` | `EMPIRICAL` | 54.6% | 8.7% | 0% | 57.0% | 5.1% | 0% | 58.0% | 3.3% | 0% |
| `mi308x` | `EMPIRICAL` | 64.7% | 2.8% | 0% | 61.8% | 1.0% | 0% | 61.0% | 0.5% | 0% |
| `rtx5090` | `EMPIRICAL` | 53.4% | 7.5% | 0% | 55.9% | 3.2% | 0% | 57.1% | 2.1% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 54.7% | 6.6% | 0% | 57.1% | 3.3% | 0% | 58.1% | 2.1% | 0% |
| `h100_sxm` | `EMPIRICAL` | 59.8% | 23.7% | 0% | 60.0% | 6.5% | 0% | 60.0% | 3.8% | 0% |
| `vera_rubin` | `EMPIRICAL` | 54.3% | 12.2% | 0% | 57.0% | 6.4% | 0% | 58.0% | 4.2% | 0% |
| `rtx4090` | `EMPIRICAL` | 53.8% | 10.2% | 0% | 55.8% | 4.2% | 0% | 56.9% | 2.9% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 53.1% | 6.6% | 0% | 55.5% | 3.8% | 0% | 56.8% | 2.6% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TTFT ms | `h20_96gb` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TTFT ms | `h20` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TTFT ms | `mi355x` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TTFT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TTFT ms | `ascend_950pr` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TTFT ms | `mi308x` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TTFT ms | `h800_sxm` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TTFT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TTFT ms | `rtx5090` (SOL) tok/s/gpu | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TTFT ms | `b300_sxm` (SOL) tok/s/gpu | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TTFT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TTFT ms | `rtx4090` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TTFT ms | `h100_sxm` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TTFT ms | `l20` (SOL) tok/s/gpu | `vera_rubin` (SOL) BS | `vera_rubin` (SOL) TTFT ms | `vera_rubin` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TTFT ms | `b200_sxm` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TTFT ms | `gb200` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TTFT ms | `h200_sxm` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TTFT ms | `gb300` (SOL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TTFT ms | `gb200` (EMPIRICAL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TTFT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TTFT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TTFT ms | `h20` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TTFT ms | `l20` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TTFT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TTFT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TTFT ms | `gb300` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TTFT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TTFT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TTFT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TTFT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TTFT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TTFT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TTFT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TTFT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `vera_rubin` (EMPIRICAL) BS | `vera_rubin` (EMPIRICAL) TTFT ms | `vera_rubin` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TTFT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TTFT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 2 | 1790.7 | **4468** | 5 | 4474.9 | **4470** | 52 | 4981.6 | **41754** | 1 | 1267.0 | **3157** | 11 | 4836.3 | **9098** | 7 | 4756.6 | **5886** | 1 | 252.6 | **15838** | 5 | 4391.8 | **4554** | 1 | 754.1 | **5304** | 64 | 4379.2 | **58458** | 6 | 4354.3 | **5512** | 1 | 1267.0 | **3157** | 1 | 184.0 | **21738** | 1 | 1517.5 | **2636** | 64 | 1563.4 | **163746** | 64 | 4611.9 | **55508** | 64 | 4333.2 | **59078** | 25 | 4551.7 | **21970** | 64 | 4111.1 | **62270** | 42 | 4924.2 | **34117** | 2 | 2727.0 | **2934** | 40 | 4960.9 | **32252** | 3 | 4089.2 | **2934** | 1 | 2764.4 | **1447** | 6 | 4622.1 | **5192** | 1 | 440.8 | **9074** | 44 | 4967.7 | **35429** | 1 | 2337.3 | **1712** | 41 | 4898.5 | **33480** | 16 | 4786.6 | **13371** | 28 | 4859.9 | **23046** | 4 | 4190.9 | **3818** | 1 | 1402.2 | **2852** | 3 | 4781.4 | **2510** | 1 | 303.7 | **13172** | 64 | 2833.2 | **90356** | 1 | 2337.3 | **1712** | 3 | 4073.1 | **2946** |
| 32000 | 1 | 18503.9 | **1728** | 1 | 18503.9 | **1728** | 3 | 4301.4 | **22320** | 1 | 15215.6 | **2104** | 1 | 7468.3 | **4288** | 1 | 13707.0 | **2336** | 1 | 3709.7 | **8628** | 1 | 13154.1 | **2432** | 1 | 10031.5 | **3188** | 3 | 3881.7 | **24732** | 1 | 9393.1 | **3408** | 1 | 15215.6 | **2104** | 1 | 3161.2 | **10124** | 1 | 19157.1 | **1672** | 12 | 4647.2 | **82631** | 3 | 3968.9 | **24188** | 4 | 4853.7 | **26372** | 1 | 3155.1 | **10144** | 4 | 4742.6 | **26989** | 2 | 4116.3 | **15548** | 1 | 29807.7 | **1072** | 2 | 4473.5 | **14308** | 1 | 29807.7 | **1072** | 1 | 33804.2 | **948** | 1 | 12746.3 | **2512** | 1 | 6329.0 | **5056** | 2 | 4046.9 | **15814** | 1 | 27158.5 | **1180** | 2 | 4400.8 | **14544** | 1 | 5224.2 | **6124** | 1 | 2502.5 | **12788** | 1 | 22164.2 | **1444** | 1 | 17869.2 | **1792** | 1 | 22958.8 | **1392** | 1 | 5231.9 | **6116** | 7 | 4718.1 | **47476** | 1 | 27158.5 | **1180** | 1 | 16836.3 | **1900** |
| 64000 | 1 | 62937.6 | **1016** | 1 | 62937.6 | **1016** | 1 | 4393.0 | **14568** | 1 | 42059.6 | **1520** | 1 | 23965.5 | **2672** | 1 | 46318.1 | **1384** | 1 | 11298.7 | **5664** | 1 | 40313.4 | **1584** | 1 | 29221.2 | **2192** | 1 | 4293.9 | **14904** | 1 | 26985.3 | **2368** | 1 | 42059.6 | **1520** | 1 | 10201.7 | **6272** | 1 | 54370.7 | **1176** | 4 | 4852.9 | **52752** | 1 | 4352.0 | **14704** | 1 | 3962.6 | **16151** | 1 | 10189.4 | **6280** | 1 | 3907.0 | **16381** | 1 | 6674.9 | **9588** | 1 | 102831.0 | **624** | 1 | 7316.3 | **8744** | 1 | 102831.0 | **624** | 1 | 94368.4 | **680** | 1 | 40540.0 | **1584** | 1 | 19122.7 | **3344** | 1 | 6605.5 | **9689** | 1 | 73697.0 | **872** | 1 | 7243.6 | **8832** | 1 | 16913.0 | **3784** | 1 | 7543.9 | **8480** | 1 | 75834.5 | **840** | 1 | 51001.2 | **1256** | 1 | 69259.0 | **928** | 1 | 16928.4 | **3784** | 2 | 4160.2 | **30768** | 1 | 73697.0 | **872** | 1 | 47337.2 | **1352** |
# 各 ISL 详细拆解

## ISL=4000, `h20_96gb` (SOL), BS=2, TTFT=1790.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 997.155 | 55.7% | `context_attention` (query_wideep_context_mla, compute): attn b=2 s=2000 n=?/n_kv=? h=?  → 单次 **15.9376 ms** × 61 层 = **972.196 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.4092 ms** × 61 层 = **24.959 ms** |
| Logits + Other | 0.014 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0140 ms** × 1 层 = **0.014 ms** |
| * Elementwise / Norm | 4.144 | 0.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0559 ms** × 61 层 = **3.413 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0120 ms** × 61 层 = **0.731 ms** |
| * GEMM | 97.565 | 5.4% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (fp8)  → 单次 **0.7935 ms** × 61 层 = **48.405 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.4092 ms** × 61 层 = **24.959 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (fp8)  → 单次 **0.3968 ms** × 61 层 = **24.202 ms** |
| * MoE Communication | 110.961 | 6.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=4000·topk=8, H=7168, D+C=229,376,000+458,752,000B, intra on bw=450,000,000,000B/s  → 单次 **1.8190 ms** × 61 层 = **110.961 ms** |
| * MoE Compute | 580.854 | 32.4% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **9.5222 ms** × 61 层 = **580.854 ms** |
| **总计** | **1790.693** | **100%** | |

> 通信合计:110.96 ms(6.2%)  — 计算合计:1679.73 ms(93.8%)  — 通信/计算 = 0.07×

## ISL=4000, `h20` (SOL), BS=5, TTFT=4474.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2492.888 | 55.7% | `context_attention` (query_wideep_context_mla, compute): attn b=5 s=2000 n=?/n_kv=? h=?  → 单次 **39.8441 ms** × 61 层 = **2430.491 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 10000×2112×7168 (fp8)  → 单次 **1.0229 ms** × 61 层 = **62.396 ms** |
| Logits + Other | 0.035 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 143,360,000B  → 单次 **0.0350 ms** × 1 层 = **0.035 ms** |
| * Elementwise / Norm | 10.360 | 0.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 573,440,000B  → 单次 **0.1399 ms** × 61 层 = **8.532 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 122,880,000B  → 单次 **0.0300 ms** × 61 层 = **1.828 ms** |
| * GEMM | 243.913 | 5.5% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 10000×4096×7168 (fp8)  → 单次 **1.9838 ms** × 61 层 = **121.011 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 10000×2112×7168 (fp8)  → 单次 **1.0229 ms** × 61 层 = **62.396 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 10000×7168×2048 (fp8)  → 单次 **0.9919 ms** × 61 层 = **60.506 ms** |
| * MoE Communication | 275.572 | 6.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=10000·topk=8, H=7168, D+C=573,440,000+1,146,880,000B, intra on bw=450,000,000,000B/s  → 单次 **4.5176 ms** × 61 层 = **275.572 ms** |
| * MoE Compute | 1452.136 | 32.5% | `context_moe` (query_moe, compute): MoE tok=80000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **23.8055 ms** × 61 层 = **1452.136 ms** |
| **总计** | **4474.904** | **100%** | |

> 通信合计:275.57 ms(6.2%)  — 计算合计:4199.33 ms(93.8%)  — 通信/计算 = 0.07×

## ISL=4000, `mi355x` (SOL), BS=52, TTFT=4981.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1505.616 | 30.2% | `context_attention` (query_wideep_context_mla, compute): attn b=52 s=2000 n=?/n_kv=? h=?  → 单次 **24.3694 ms** × 61 层 = **1486.534 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 104000×2112×7168 (nvfp4)  → 单次 **0.3128 ms** × 61 层 = **19.082 ms** |
| Logits + Other | 0.186 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,490,944,000B  → 单次 **0.1864 ms** × 1 层 = **0.186 ms** |
| * Elementwise / Norm | 55.218 | 1.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 5,963,776,000B  → 单次 **0.7455 ms** × 61 层 = **45.474 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 1,277,952,000B  → 单次 **0.1597 ms** × 61 层 = **9.744 ms** |
| * GEMM | 74.594 | 1.5% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 104000×4096×7168 (nvfp4)  → 单次 **0.6067 ms** × 61 层 = **37.008 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 104000×2112×7168 (nvfp4)  → 单次 **0.3128 ms** × 61 层 = **19.082 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 104000×7168×2048 (nvfp4)  → 单次 **0.3033 ms** × 61 层 = **18.504 ms** |
| * MoE Communication | 2901.874 | 58.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=104000·topk=8, H=7168, D+C=5,963,776,000+11,927,552,000B, intra on bw=5.375e+11B/s  → 单次 **47.5717 ms** × 61 层 = **2901.874 ms** |
| * MoE Compute | 444.095 | 8.9% | `context_moe` (query_moe, compute): MoE tok=832000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **7.2802 ms** × 61 层 = **444.095 ms** |
| **总计** | **4981.583** | **100%** | |

> 通信合计:2901.87 ms(58.3%)  — 计算合计:2079.71 ms(41.7%)  — 通信/计算 = 1.40×

## ISL=4000, `rtx4090_48gb` (SOL), BS=1, TTFT=1267.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 223.596 | 17.6% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **3.5739 ms** × 61 层 = **218.008 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 2000×2112×7168 (fp8)  → 单次 **0.0916 ms** × 61 层 = **5.588 ms** |
| Logits + Other | 0.028 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 28,672,000B  → 单次 **0.0284 ms** × 1 层 = **0.028 ms** |
| * Elementwise / Norm | 8.428 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.1138 ms** × 61 层 = **6.940 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0244 ms** × 61 层 = **1.487 ms** |
| * GEMM | 21.845 | 1.7% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 2000×4096×7168 (fp8)  → 单次 **0.1777 ms** × 61 层 = **10.838 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 2000×2112×7168 (fp8)  → 单次 **0.0916 ms** × 61 层 = **5.588 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 2000×7168×2048 (fp8)  → 单次 **0.0888 ms** × 61 层 = **5.419 ms** |
| * MoE Communication | 883.065 | 69.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=2000·topk=8, H=7168, D+C=114,688,000+229,376,000B, intra on bw=28,000,000,000B/s  → 单次 **14.4765 ms** × 61 层 = **883.065 ms** |
| * MoE Compute | 130.055 | 10.3% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **2.1321 ms** × 61 层 = **130.055 ms** |
| **总计** | **1267.017** | **100%** | |

> 通信合计:883.06 ms(69.7%)  — 计算合计:383.95 ms(30.3%)  — 通信/计算 = 2.30×

## ISL=4000, `ascend_950pr` (SOL), BS=11, TTFT=4836.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1887.438 | 39.0% | `context_attention` (query_wideep_context_mla, compute): attn b=11 s=2000 n=?/n_kv=? h=?  → 单次 **30.5253 ms** × 61 层 = **1862.042 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 22000×2112×7168 (nvfp4)  → 单次 **0.4163 ms** × 61 层 = **25.395 ms** |
| Logits + Other | 0.197 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 315,392,000B  → 单次 **0.1971 ms** × 1 层 = **0.197 ms** |
| * Elementwise / Norm | 58.404 | 1.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,261,568,000B  → 单次 **0.7885 ms** × 61 层 = **48.097 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 270,336,000B  → 单次 **0.1690 ms** × 61 层 = **10.307 ms** |
| * GEMM | 99.273 | 2.1% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 22000×4096×7168 (nvfp4)  → 单次 **0.8074 ms** × 61 层 = **49.252 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 22000×2112×7168 (nvfp4)  → 单次 **0.4163 ms** × 61 层 = **25.395 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 22000×7168×2048 (nvfp4)  → 单次 **0.4037 ms** × 61 层 = **24.626 ms** |
| * MoE Communication | 2199.953 | 45.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=22000·topk=8, H=7168, D+C=1,261,568,000+2,523,136,000B, intra on bw=1.500e+11B/s  → 单次 **36.0648 ms** × 61 层 = **2199.953 ms** |
| * MoE Compute | 591.019 | 12.2% | `context_moe` (query_moe, compute): MoE tok=88000·topk=8, H=7168, I=2048, E=256/EP=4  → 单次 **9.6888 ms** × 61 层 = **591.019 ms** |
| **总计** | **4836.283** | **100%** | |

> 通信合计:2199.95 ms(45.5%)  — 计算合计:2636.33 ms(54.5%)  — 通信/计算 = 0.83×

## ISL=4000, `mi308x` (SOL), BS=7, TTFT=4756.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2544.465 | 53.5% | `context_attention` (query_wideep_context_mla, compute): attn b=7 s=2000 n=?/n_kv=? h=?  → 单次 **40.6685 ms** × 61 层 = **2480.777 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 14000×2112×7168 (fp8)  → 单次 **1.0441 ms** × 61 层 = **63.687 ms** |
| Logits + Other | 0.038 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 200,704,000B  → 单次 **0.0379 ms** × 1 层 = **0.038 ms** |
| * Elementwise / Norm | 11.220 | 0.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 802,816,000B  → 单次 **0.1515 ms** × 61 层 = **9.240 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 172,032,000B  → 单次 **0.0325 ms** × 61 层 = **1.980 ms** |
| * GEMM | 248.960 | 5.2% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 14000×4096×7168 (fp8)  → 单次 **2.0248 ms** × 61 层 = **123.515 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 14000×2112×7168 (fp8)  → 单次 **1.0441 ms** × 61 层 = **63.687 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 14000×7168×2048 (fp8)  → 单次 **1.0124 ms** × 61 层 = **61.758 ms** |
| * MoE Communication | 469.700 | 9.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=14000·topk=8, H=7168, D+C=802,816,000+1,605,632,000B, intra on bw=4.480e+11B/s  → 单次 **7.7000 ms** × 61 层 = **469.700 ms** |
| * MoE Compute | 1482.180 | 31.2% | `context_moe` (query_moe, compute): MoE tok=112000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **24.2980 ms** × 61 层 = **1482.180 ms** |
| **总计** | **4756.563** | **100%** | |

> 通信合计:469.70 ms(9.9%)  — 计算合计:4286.86 ms(90.1%)  — 通信/计算 = 0.11×

## ISL=4000, `h800_sxm` (SOL), BS=1, TTFT=252.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 74.609 | 29.5% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **1.1925 ms** × 61 层 = **72.743 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 2000×2112×7168 (fp8)  → 单次 **0.0306 ms** × 61 层 = **1.867 ms** |
| Logits + Other | 0.009 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 28,672,000B  → 单次 **0.0086 ms** × 1 层 = **0.009 ms** |
| * Elementwise / Norm | 2.536 | 1.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0342 ms** × 61 层 = **2.088 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0073 ms** × 61 层 = **0.448 ms** |
| * GEMM | 7.296 | 2.9% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 2000×4096×7168 (fp8)  → 单次 **0.0593 ms** × 61 层 = **3.620 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 2000×2112×7168 (fp8)  → 单次 **0.0306 ms** × 61 层 = **1.867 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 2000×7168×2048 (fp8)  → 单次 **0.0297 ms** × 61 层 = **1.810 ms** |
| * MoE Communication | 124.678 | 49.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=2000·topk=8, H=7168, D+C=114,688,000+229,376,000B, intra on bw=200,000,000,000B/s  → 单次 **2.0439 ms** × 61 层 = **124.678 ms** |
| * MoE Compute | 43.439 | 17.2% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.7121 ms** × 61 层 = **43.439 ms** |
| **总计** | **252.568** | **100%** | |

> 通信合计:124.68 ms(49.4%)  — 计算合计:127.89 ms(50.6%)  — 通信/计算 = 0.97×

## ISL=4000, `rtx_pro_5000` (SOL), BS=5, TTFT=4391.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1329.641 | 30.3% | `context_attention` (query_wideep_context_mla, compute): attn b=5 s=2000 n=?/n_kv=? h=?  → 单次 **21.5216 ms** × 61 层 = **1312.820 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 10000×2112×7168 (nvfp4)  → 单次 **0.2758 ms** × 61 层 = **16.821 ms** |
| Logits + Other | 0.107 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 143,360,000B  → 单次 **0.1067 ms** × 1 层 = **0.107 ms** |
| * Elementwise / Norm | 31.604 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 573,440,000B  → 单次 **0.4267 ms** × 61 层 = **26.027 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 122,880,000B  → 单次 **0.0914 ms** × 61 层 = **5.577 ms** |
| * GEMM | 65.754 | 1.5% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 10000×4096×7168 (nvfp4)  → 单次 **0.5348 ms** × 61 层 = **32.622 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 10000×2112×7168 (nvfp4)  → 单次 **0.2758 ms** × 61 层 = **16.821 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 10000×7168×2048 (nvfp4)  → 单次 **0.2674 ms** × 61 层 = **16.311 ms** |
| * MoE Communication | 2573.267 | 58.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=10000·topk=8, H=7168, D+C=573,440,000+1,146,880,000B, intra on bw=48,000,000,000B/s  → 单次 **42.1847 ms** × 61 层 = **2573.267 ms** |
| * MoE Compute | 391.468 | 8.9% | `context_moe` (query_moe, compute): MoE tok=80000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **6.4175 ms** × 61 层 = **391.468 ms** |
| **总计** | **4391.841** | **100%** | |

> 通信合计:2573.27 ms(58.6%)  — 计算合计:1818.57 ms(41.4%)  — 通信/计算 = 1.41×

## ISL=4000, `rtx5090` (SOL), BS=1, TTFT=754.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 173.902 | 23.1% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **2.8148 ms** × 61 层 = **171.701 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 2000×2112×7168 (nvfp4)  → 单次 **0.0361 ms** × 61 层 = **2.201 ms** |
| Logits + Other | 0.016 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 28,672,000B  → 单次 **0.0159 ms** × 1 层 = **0.016 ms** |
| * Elementwise / Norm | 4.720 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0637 ms** × 61 层 = **3.887 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0137 ms** × 61 层 = **0.833 ms** |
| * GEMM | 8.605 | 1.1% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 2000×4096×7168 (nvfp4)  → 单次 **0.0700 ms** × 61 层 = **4.269 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 2000×2112×7168 (nvfp4)  → 单次 **0.0361 ms** × 61 层 = **2.201 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 2000×7168×2048 (nvfp4)  → 单次 **0.0350 ms** × 61 层 = **2.135 ms** |
| * MoE Communication | 515.629 | 68.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=2000·topk=8, H=7168, D+C=114,688,000+229,376,000B, intra on bw=48,000,000,000B/s  → 单次 **8.4529 ms** × 61 层 = **515.629 ms** |
| * MoE Compute | 51.231 | 6.8% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.8399 ms** × 61 层 = **51.231 ms** |
| **总计** | **754.104** | **100%** | |

> 通信合计:515.63 ms(68.4%)  — 计算合计:238.47 ms(31.6%)  — 通信/计算 = 2.16×

## ISL=4000, `b300_sxm` (SOL), BS=64, TTFT=4379.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2064.378 | 47.1% | `context_attention` (query_wideep_context_mla, compute): attn b=64 s=2000 n=?/n_kv=? h=?  → 单次 **33.5470 ms** × 61 层 = **2046.366 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 128000×2112×7168 (nvfp4)  → 单次 **0.2953 ms** × 61 层 = **18.012 ms** |
| Logits + Other | 0.229 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 1 层 = **0.229 ms** |
| * Elementwise / Norm | 67.961 | 1.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 7,340,032,000B  → 单次 **0.9175 ms** × 61 层 = **55.968 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 61 层 = **11.993 ms** |
| * GEMM | 70.411 | 1.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 128000×4096×7168 (nvfp4)  → 单次 **0.5727 ms** × 61 层 = **34.932 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 128000×2112×7168 (nvfp4)  → 单次 **0.2953 ms** × 61 层 = **18.012 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 128000×7168×2048 (nvfp4)  → 单次 **0.2863 ms** × 61 层 = **17.466 ms** |
| * MoE Communication | 1757.071 | 40.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=7168, D+C=7,340,032,000+14,680,064,000B, intra on bw=900,000,000,000B/s  → 单次 **28.8044 ms** × 61 层 = **1757.071 ms** |
| * MoE Compute | 419.189 | 9.6% | `context_moe` (query_moe, compute): MoE tok=1024000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **6.8719 ms** × 61 层 = **419.189 ms** |
| **总计** | **4379.238** | **100%** | |

> 通信合计:1757.07 ms(40.1%)  — 计算合计:2622.17 ms(59.9%)  — 通信/计算 = 0.67×

## ISL=4000, `rtx_pro_6000` (SOL), BS=6, TTFT=4354.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 933.422 | 21.4% | `context_attention` (query_wideep_context_mla, compute): attn b=6 s=2000 n=?/n_kv=? h=?  → 单次 **15.1203 ms** × 61 层 = **922.340 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 12000×2112×7168 (nvfp4)  → 单次 **0.1817 ms** × 61 层 = **11.082 ms** |
| Logits + Other | 0.108 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 172,032,000B  → 单次 **0.1077 ms** × 1 层 = **0.108 ms** |
| * Elementwise / Norm | 31.916 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 688,128,000B  → 单次 **0.4309 ms** × 61 层 = **26.284 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 147,456,000B  → 单次 **0.0923 ms** × 61 层 = **5.632 ms** |
| * GEMM | 43.319 | 1.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 12000×4096×7168 (nvfp4)  → 单次 **0.3523 ms** × 61 层 = **21.492 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 12000×2112×7168 (nvfp4)  → 单次 **0.1817 ms** × 61 层 = **11.082 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 12000×7168×2048 (nvfp4)  → 单次 **0.1762 ms** × 61 层 = **10.746 ms** |
| * MoE Communication | 3087.676 | 70.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=12000·topk=8, H=7168, D+C=688,128,000+1,376,256,000B, intra on bw=48,000,000,000B/s  → 单次 **50.6176 ms** × 61 层 = **3087.676 ms** |
| * MoE Compute | 257.899 | 5.9% | `context_moe` (query_moe, compute): MoE tok=96000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **4.2279 ms** × 61 层 = **257.899 ms** |
| **总计** | **4354.341** | **100%** | |

> 通信合计:3087.68 ms(70.9%)  — 计算合计:1266.66 ms(29.1%)  — 通信/计算 = 2.44×

## ISL=4000, `rtx4090` (SOL), BS=1, TTFT=1267.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 223.596 | 17.6% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **3.5739 ms** × 61 层 = **218.008 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 2000×2112×7168 (fp8)  → 单次 **0.0916 ms** × 61 层 = **5.588 ms** |
| Logits + Other | 0.028 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 28,672,000B  → 单次 **0.0284 ms** × 1 层 = **0.028 ms** |
| * Elementwise / Norm | 8.428 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.1138 ms** × 61 层 = **6.940 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0244 ms** × 61 层 = **1.487 ms** |
| * GEMM | 21.845 | 1.7% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 2000×4096×7168 (fp8)  → 单次 **0.1777 ms** × 61 层 = **10.838 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 2000×2112×7168 (fp8)  → 单次 **0.0916 ms** × 61 层 = **5.588 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 2000×7168×2048 (fp8)  → 单次 **0.0888 ms** × 61 层 = **5.419 ms** |
| * MoE Communication | 883.065 | 69.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=2000·topk=8, H=7168, D+C=114,688,000+229,376,000B, intra on bw=28,000,000,000B/s  → 单次 **14.4765 ms** × 61 层 = **883.065 ms** |
| * MoE Compute | 130.055 | 10.3% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **2.1321 ms** × 61 层 = **130.055 ms** |
| **总计** | **1267.017** | **100%** | |

> 通信合计:883.06 ms(69.7%)  — 计算合计:383.95 ms(30.3%)  — 通信/计算 = 2.30×

## ISL=4000, `h100_sxm` (SOL), BS=1, TTFT=184.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 74.610 | 40.5% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **1.1925 ms** × 61 层 = **72.743 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 2000×2112×7168 (fp8)  → 单次 **0.0306 ms** × 61 层 = **1.867 ms** |
| Logits + Other | 0.009 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 28,672,000B  → 单次 **0.0086 ms** × 1 层 = **0.009 ms** |
| * Elementwise / Norm | 2.536 | 1.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.0342 ms** × 61 层 = **2.088 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0073 ms** × 61 层 = **0.448 ms** |
| * GEMM | 7.300 | 4.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 2000×4096×7168 (fp8)  → 单次 **0.0594 ms** × 61 层 = **3.622 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 2000×2112×7168 (fp8)  → 单次 **0.0306 ms** × 61 层 = **1.867 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 2000×7168×2048 (fp8)  → 单次 **0.0297 ms** × 61 层 = **1.811 ms** |
| * MoE Communication | 56.090 | 30.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=2000·topk=8, H=7168, D+C=114,688,000+229,376,000B, intra on bw=450,000,000,000B/s  → 单次 **0.9195 ms** × 61 层 = **56.090 ms** |
| * MoE Compute | 43.461 | 23.6% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.7125 ms** × 61 层 = **43.461 ms** |
| **总计** | **184.006** | **100%** | |

> 通信合计:56.09 ms(30.5%)  — 计算合计:127.92 ms(69.5%)  — 通信/计算 = 0.44×

## ISL=4000, `l20` (SOL), BS=1, TTFT=1517.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 308.743 | 20.3% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **4.9347 ms** × 61 层 = **301.015 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 2000×2112×7168 (fp8)  → 单次 **0.1267 ms** × 61 层 = **7.728 ms** |
| Logits + Other | 0.033 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 28,672,000B  → 单次 **0.0332 ms** × 1 层 = **0.033 ms** |
| * Elementwise / Norm | 9.832 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 114,688,000B  → 单次 **0.1327 ms** × 61 层 = **8.097 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 24,576,000B  → 单次 **0.0284 ms** × 61 层 = **1.735 ms** |
| * GEMM | 30.209 | 2.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 2000×4096×7168 (fp8)  → 单次 **0.2457 ms** × 61 层 = **14.987 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 2000×2112×7168 (fp8)  → 单次 **0.1267 ms** × 61 层 = **7.728 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 2000×7168×2048 (fp8)  → 单次 **0.1228 ms** × 61 层 = **7.494 ms** |
| * MoE Communication | 988.886 | 65.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=2000·topk=8, H=7168, D+C=114,688,000+229,376,000B, intra on bw=25,000,000,000B/s  → 单次 **16.2112 ms** × 61 层 = **988.886 ms** |
| * MoE Compute | 179.846 | 11.9% | `context_moe` (query_moe, compute): MoE tok=16000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **2.9483 ms** × 61 层 = **179.846 ms** |
| **总计** | **1517.549** | **100%** | |

> 通信合计:988.89 ms(65.2%)  — 计算合计:528.66 ms(34.8%)  — 通信/计算 = 1.87×

## ISL=4000, `vera_rubin` (SOL), BS=64, TTFT=1563.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 530.936 | 34.0% | `context_attention` (query_wideep_context_mla, compute): attn b=64 s=2000 n=?/n_kv=? h=?  → 单次 **8.6264 ms** × 61 层 = **526.208 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 128000×2112×7168 (nvfp4)  → 单次 **0.0775 ms** × 61 层 = **4.728 ms** |
| Logits + Other | 0.083 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.0834 ms** × 1 层 = **0.083 ms** |
| * Elementwise / Norm | 24.713 | 1.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 7,340,032,000B  → 单次 **0.3336 ms** × 61 层 = **20.352 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.0715 ms** × 61 层 = **4.361 ms** |
| * GEMM | 18.483 | 1.2% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 128000×4096×7168 (nvfp4)  → 单次 **0.1503 ms** × 61 层 = **9.170 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 128000×2112×7168 (nvfp4)  → 单次 **0.0775 ms** × 61 层 = **4.728 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 128000×7168×2048 (nvfp4)  → 单次 **0.0752 ms** × 61 层 = **4.585 ms** |
| * MoE Communication | 879.145 | 56.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=7168, D+C=7,340,032,000+14,680,064,000B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 110.037 | 7.0% | `context_moe` (query_moe, compute): MoE tok=8192000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **1.8039 ms** × 61 层 = **110.037 ms** |
| **总计** | **1563.398** | **100%** | |

> 通信合计:879.15 ms(56.2%)  — 计算合计:684.25 ms(43.8%)  — 通信/计算 = 1.28×

## ISL=4000, `b200_sxm` (SOL), BS=64, TTFT=4611.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2072.633 | 44.9% | `context_attention` (query_wideep_context_mla, compute): attn b=64 s=2000 n=?/n_kv=? h=?  → 单次 **33.5470 ms** × 61 层 = **2046.366 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 128000×2112×7168 (nvfp4)  → 单次 **0.4306 ms** × 61 层 = **26.268 ms** |
| Logits + Other | 0.229 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 1 层 = **0.229 ms** |
| * Elementwise / Norm | 67.961 | 1.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 7,340,032,000B  → 单次 **0.9175 ms** × 61 层 = **55.968 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 61 层 = **11.993 ms** |
| * GEMM | 102.682 | 2.2% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 128000×4096×7168 (nvfp4)  → 单次 **0.8351 ms** × 61 层 = **50.943 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 128000×2112×7168 (nvfp4)  → 单次 **0.4306 ms** × 61 层 = **26.268 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 128000×7168×2048 (nvfp4)  → 单次 **0.4176 ms** × 61 层 = **25.472 ms** |
| * MoE Communication | 1757.071 | 38.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=7168, D+C=7,340,032,000+14,680,064,000B, intra on bw=900,000,000,000B/s  → 单次 **28.8044 ms** × 61 层 = **1757.071 ms** |
| * MoE Compute | 611.317 | 13.3% | `context_moe` (query_moe, compute): MoE tok=1024000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **10.0216 ms** × 61 层 = **611.317 ms** |
| **总计** | **4611.893** | **100%** | |

> 通信合计:1757.07 ms(38.1%)  — 计算合计:2854.82 ms(61.9%)  — 通信/计算 = 0.62×

## ISL=4000, `gb200` (SOL), BS=64, TTFT=4333.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1865.370 | 43.0% | `context_attention` (query_wideep_context_mla, compute): attn b=64 s=2000 n=?/n_kv=? h=?  → 单次 **30.1923 ms** × 61 层 = **1841.729 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 128000×2112×7168 (nvfp4)  → 单次 **0.3876 ms** × 61 层 = **23.641 ms** |
| Logits + Other | 0.229 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 1 层 = **0.229 ms** |
| * Elementwise / Norm | 67.961 | 1.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 7,340,032,000B  → 单次 **0.9175 ms** × 61 层 = **55.968 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 61 层 = **11.993 ms** |
| * GEMM | 92.414 | 2.1% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 128000×4096×7168 (nvfp4)  → 单次 **0.7516 ms** × 61 层 = **45.849 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 128000×2112×7168 (nvfp4)  → 单次 **0.3876 ms** × 61 层 = **23.641 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 128000×7168×2048 (nvfp4)  → 单次 **0.3758 ms** × 61 层 = **22.924 ms** |
| * MoE Communication | 1757.071 | 40.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=7168, D+C=7,340,032,000+14,680,064,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **28.8044 ms** × 61 层 = **1757.071 ms** |
| * MoE Compute | 550.185 | 12.7% | `context_moe` (query_moe, compute): MoE tok=8192000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **9.0194 ms** × 61 层 = **550.185 ms** |
| **总计** | **4333.230** | **100%** | |

> 通信合计:1757.07 ms(40.5%)  — 计算合计:2576.16 ms(59.5%)  — 通信/计算 = 0.68×

## ISL=4000, `h200_sxm` (SOL), BS=25, TTFT=4551.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1865.255 | 41.0% | `context_attention` (query_wideep_context_mla, compute): attn b=25 s=2000 n=?/n_kv=? h=?  → 单次 **29.8126 ms** × 61 层 = **1818.568 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 50000×2112×7168 (fp8)  → 单次 **0.7654 ms** × 61 层 = **46.687 ms** |
| Logits + Other | 0.149 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 716,800,000B  → 单次 **0.1493 ms** × 1 层 = **0.149 ms** |
| * Elementwise / Norm | 44.245 | 1.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,867,200,000B  → 单次 **0.5973 ms** × 61 层 = **36.437 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 614,400,000B  → 单次 **0.1280 ms** × 61 层 = **7.808 ms** |
| * GEMM | 182.504 | 4.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 50000×4096×7168 (fp8)  → 单次 **1.4843 ms** × 61 层 = **90.544 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 50000×2112×7168 (fp8)  → 单次 **0.7654 ms** × 61 层 = **46.687 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 50000×7168×2048 (fp8)  → 单次 **0.7422 ms** × 61 层 = **45.272 ms** |
| * MoE Communication | 1372.978 | 30.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=50000·topk=8, H=7168, D+C=2,867,200,000+5,734,400,000B, intra on bw=450,000,000,000B/s  → 单次 **22.5078 ms** × 61 层 = **1372.978 ms** |
| * MoE Compute | 1086.533 | 23.9% | `context_moe` (query_moe, compute): MoE tok=400000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **17.8120 ms** × 61 层 = **1086.533 ms** |
| **总计** | **4551.664** | **100%** | |

> 通信合计:1372.98 ms(30.2%)  — 计算合计:3178.69 ms(69.8%)  — 通信/计算 = 0.43×

## ISL=4000, `gb300` (SOL), BS=64, TTFT=4111.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1857.489 | 45.2% | `context_attention` (query_wideep_context_mla, compute): attn b=64 s=2000 n=?/n_kv=? h=?  → 单次 **30.1923 ms** × 61 层 = **1841.729 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 128000×2112×7168 (nvfp4)  → 单次 **0.2584 ms** × 61 层 = **15.761 ms** |
| Logits + Other | 0.229 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 1 层 = **0.229 ms** |
| * Elementwise / Norm | 67.961 | 1.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 7,340,032,000B  → 单次 **0.9175 ms** × 61 层 = **55.968 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.1966 ms** × 61 层 = **11.993 ms** |
| * GEMM | 61.609 | 1.5% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 128000×4096×7168 (nvfp4)  → 单次 **0.5011 ms** × 61 层 = **30.566 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 128000×2112×7168 (nvfp4)  → 单次 **0.2584 ms** × 61 层 = **15.761 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 128000×7168×2048 (nvfp4)  → 单次 **0.2505 ms** × 61 层 = **15.283 ms** |
| * MoE Communication | 1757.071 | 42.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=7168, D+C=7,340,032,000+14,680,064,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **28.8044 ms** × 61 层 = **1757.071 ms** |
| * MoE Compute | 366.790 | 8.9% | `context_moe` (query_moe, compute): MoE tok=8192000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **6.0130 ms** × 61 层 = **366.790 ms** |
| **总计** | **4111.150** | **100%** | |

> 通信合计:1757.07 ms(42.7%)  — 计算合计:2354.08 ms(57.3%)  — 通信/计算 = 0.75×

## ISL=32000, `h20_96gb` (SOL), BS=1, TTFT=18503.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15333.433 | 82.9% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **249.7311 ms** × 61 层 = **15233.599 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (fp8)  → 单次 **1.6366 ms** × 61 层 = **99.834 ms** |
| Logits + Other | 0.056 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0559 ms** × 1 层 = **0.056 ms** |
| * Elementwise / Norm | 16.576 | 0.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2238 ms** × 61 层 = **13.651 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0480 ms** × 61 层 = **2.925 ms** |
| * GEMM | 390.262 | 2.1% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×4096×7168 (fp8)  → 单次 **3.1741 ms** × 61 层 = **193.618 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (fp8)  → 单次 **1.6366 ms** × 61 层 = **99.834 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×7168×2048 (fp8)  → 单次 **1.5870 ms** × 61 层 = **96.809 ms** |
| * MoE Communication | 440.183 | 2.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=450,000,000,000B/s  → 单次 **7.2161 ms** × 61 层 = **440.183 ms** |
| * MoE Compute | 2323.418 | 12.6% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **38.0888 ms** × 61 层 = **2323.418 ms** |
| **总计** | **18503.927** | **100%** | |

> 通信合计:440.18 ms(2.4%)  — 计算合计:18063.74 ms(97.6%)  — 通信/计算 = 0.02×

## ISL=32000, `b200_sxm` (SOL), BS=3, TTFT=3968.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3015.947 | 76.0% | `context_attention` (query_wideep_context_mla, compute): attn b=3 s=16000 n=?/n_kv=? h=?  → 单次 **49.2803 ms** × 61 层 = **3006.097 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 48000×2112×7168 (nvfp4)  → 单次 **0.1615 ms** × 61 层 = **9.850 ms** |
| Logits + Other | 0.086 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 688,128,000B  → 单次 **0.0860 ms** × 1 层 = **0.086 ms** |
| * Elementwise / Norm | 25.485 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,752,512,000B  → 单次 **0.3441 ms** × 61 层 = **20.988 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.0737 ms** × 61 层 = **4.497 ms** |
| * GEMM | 38.506 | 1.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 48000×4096×7168 (nvfp4)  → 单次 **0.3132 ms** × 61 层 = **19.104 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 48000×2112×7168 (nvfp4)  → 单次 **0.1615 ms** × 61 层 = **9.850 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 48000×7168×2048 (nvfp4)  → 单次 **0.1566 ms** × 61 层 = **9.552 ms** |
| * MoE Communication | 659.664 | 16.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=48000·topk=8, H=7168, D+C=2,752,512,000+5,505,024,000B, intra on bw=900,000,000,000B/s  → 单次 **10.8142 ms** × 61 层 = **659.664 ms** |
| * MoE Compute | 229.244 | 5.8% | `context_moe` (query_moe, compute): MoE tok=384000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **3.7581 ms** × 61 层 = **229.244 ms** |
| **总计** | **3968.932** | **100%** | |

> 通信合计:659.66 ms(16.6%)  — 计算合计:3309.27 ms(83.4%)  — 通信/计算 = 0.20×

## ISL=32000, `h20` (SOL), BS=1, TTFT=18503.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15333.433 | 82.9% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **249.7311 ms** × 61 层 = **15233.599 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (fp8)  → 单次 **1.6366 ms** × 61 层 = **99.834 ms** |
| Logits + Other | 0.056 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0559 ms** × 1 层 = **0.056 ms** |
| * Elementwise / Norm | 16.576 | 0.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2238 ms** × 61 层 = **13.651 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0480 ms** × 61 层 = **2.925 ms** |
| * GEMM | 390.262 | 2.1% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×4096×7168 (fp8)  → 单次 **3.1741 ms** × 61 层 = **193.618 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (fp8)  → 单次 **1.6366 ms** × 61 层 = **99.834 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×7168×2048 (fp8)  → 单次 **1.5870 ms** × 61 层 = **96.809 ms** |
| * MoE Communication | 440.183 | 2.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=450,000,000,000B/s  → 单次 **7.2161 ms** × 61 层 = **440.183 ms** |
| * MoE Compute | 2323.418 | 12.6% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **38.0888 ms** × 61 层 = **2323.418 ms** |
| **总计** | **18503.927** | **100%** | |

> 通信合计:440.18 ms(2.4%)  — 计算合计:18063.74 ms(97.6%)  — 通信/计算 = 0.02×

## ISL=32000, `h800_sxm` (SOL), BS=1, TTFT=3709.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2294.581 | 61.9% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **37.3713 ms** × 61 层 = **2279.649 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (fp8)  → 单次 **0.2448 ms** × 61 层 = **14.932 ms** |
| Logits + Other | 0.068 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0685 ms** × 1 层 = **0.068 ms** |
| * Elementwise / Norm | 20.287 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2739 ms** × 61 层 = **16.707 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0587 ms** × 61 层 = **3.580 ms** |
| * GEMM | 58.372 | 1.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×4096×7168 (fp8)  → 单次 **0.4747 ms** × 61 层 = **28.960 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (fp8)  → 单次 **0.2448 ms** × 61 层 = **14.932 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×7168×2048 (fp8)  → 单次 **0.2374 ms** × 61 层 = **14.480 ms** |
| * MoE Communication | 988.886 | 26.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=200,000,000,000B/s  → 单次 **16.2112 ms** × 61 层 = **988.886 ms** |
| * MoE Compute | 347.515 | 9.4% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **5.6970 ms** × 61 层 = **347.515 ms** |
| **总计** | **3709.709** | **100%** | |

> 通信合计:988.89 ms(26.7%)  — 计算合计:2720.82 ms(73.3%)  — 通信/计算 = 0.36×

## ISL=32000, `rtx_pro_6000` (SOL), BS=1, TTFT=9393.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4832.238 | 51.4% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **78.9748 ms** × 61 层 = **4817.463 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.2422 ms** × 61 层 = **14.775 ms** |
| Logits + Other | 0.144 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.1436 ms** × 1 层 = **0.144 ms** |
| * Elementwise / Norm | 42.555 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.5745 ms** × 61 层 = **35.046 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1231 ms** × 61 层 = **7.510 ms** |
| * GEMM | 57.759 | 0.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×4096×7168 (nvfp4)  → 单次 **0.4698 ms** × 61 层 = **28.655 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.2422 ms** × 61 层 = **14.775 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×7168×2048 (nvfp4)  → 单次 **0.2349 ms** × 61 层 = **14.328 ms** |
| * MoE Communication | 4116.495 | 43.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=48,000,000,000B/s  → 单次 **67.4835 ms** × 61 层 = **4116.495 ms** |
| * MoE Compute | 343.866 | 3.7% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **5.6371 ms** × 61 层 = **343.866 ms** |
| **总计** | **9393.057** | **100%** | |

> 通信合计:4116.50 ms(43.8%)  — 计算合计:5276.56 ms(56.2%)  — 通信/计算 = 0.78×

## ISL=32000, `gb300` (SOL), BS=4, TTFT=4742.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3615.196 | 76.2% | `context_attention` (query_wideep_context_mla, compute): attn b=4 s=16000 n=?/n_kv=? h=?  → 单次 **59.1363 ms** × 61 层 = **3607.316 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1292 ms** × 61 层 = **7.880 ms** |
| Logits + Other | 0.115 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 33.980 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 30.805 | 0.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.2505 ms** × 61 层 = **15.283 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1292 ms** × 61 层 = **7.880 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1253 ms** × 61 层 = **7.641 ms** |
| * MoE Communication | 879.145 | 18.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 183.395 | 3.9% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **3.0065 ms** × 61 层 = **183.395 ms** |
| **总计** | **4742.637** | **100%** | |

> 通信合计:879.15 ms(18.5%)  — 计算合计:3863.49 ms(81.5%)  — 通信/计算 = 0.23×

## ISL=32000, `mi355x` (SOL), BS=3, TTFT=4301.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2696.448 | 62.7% | `context_attention` (query_wideep_context_mla, compute): attn b=3 s=16000 n=?/n_kv=? h=?  → 单次 **44.0597 ms** × 61 层 = **2687.641 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 48000×2112×7168 (nvfp4)  → 单次 **0.1444 ms** × 61 层 = **8.807 ms** |
| Logits + Other | 0.086 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 688,128,000B  → 单次 **0.0860 ms** × 1 层 = **0.086 ms** |
| * Elementwise / Norm | 25.485 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,752,512,000B  → 单次 **0.3441 ms** × 61 层 = **20.988 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.0737 ms** × 61 层 = **4.497 ms** |
| * GEMM | 34.428 | 0.8% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 48000×4096×7168 (nvfp4)  → 单次 **0.2800 ms** × 61 层 = **17.081 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 48000×2112×7168 (nvfp4)  → 单次 **0.1444 ms** × 61 层 = **8.807 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 48000×7168×2048 (nvfp4)  → 单次 **0.1400 ms** × 61 层 = **8.540 ms** |
| * MoE Communication | 1339.983 | 31.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=48000·topk=8, H=7168, D+C=2,752,512,000+5,505,024,000B, intra on bw=5.375e+11B/s  → 单次 **21.9669 ms** × 61 层 = **1339.983 ms** |
| * MoE Compute | 204.967 | 4.8% | `context_moe` (query_moe, compute): MoE tok=384000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **3.3601 ms** × 61 层 = **204.967 ms** |
| **总计** | **4301.398** | **100%** | |

> 通信合计:1339.98 ms(31.2%)  — 计算合计:2961.41 ms(68.8%)  — 通信/计算 = 0.45×

## ISL=32000, `gb200` (SOL), BS=4, TTFT=4853.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3619.137 | 74.6% | `context_attention` (query_wideep_context_mla, compute): attn b=4 s=16000 n=?/n_kv=? h=?  → 单次 **59.1363 ms** × 61 层 = **3607.316 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1938 ms** × 61 层 = **11.820 ms** |
| Logits + Other | 0.115 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 33.980 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 46.207 | 1.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.3758 ms** × 61 层 = **22.924 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1938 ms** × 61 层 = **11.820 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1879 ms** × 61 层 = **11.462 ms** |
| * MoE Communication | 879.145 | 18.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 275.093 | 5.7% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **4.5097 ms** × 61 层 = **275.093 ms** |
| **总计** | **4853.677** | **100%** | |

> 通信合计:879.15 ms(18.1%)  — 计算合计:3974.53 ms(81.9%)  — 通信/计算 = 0.22×

## ISL=32000, `b300_sxm` (SOL), BS=3, TTFT=3881.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3012.851 | 77.6% | `context_attention` (query_wideep_context_mla, compute): attn b=3 s=16000 n=?/n_kv=? h=?  → 单次 **49.2803 ms** × 61 层 = **3006.097 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 48000×2112×7168 (nvfp4)  → 单次 **0.1107 ms** × 61 层 = **6.755 ms** |
| Logits + Other | 0.086 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 688,128,000B  → 单次 **0.0860 ms** × 1 层 = **0.086 ms** |
| * Elementwise / Norm | 25.485 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,752,512,000B  → 单次 **0.3441 ms** × 61 层 = **20.988 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 589,824,000B  → 单次 **0.0737 ms** × 61 层 = **4.497 ms** |
| * GEMM | 26.404 | 0.7% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 48000×4096×7168 (nvfp4)  → 单次 **0.2147 ms** × 61 层 = **13.100 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 48000×2112×7168 (nvfp4)  → 单次 **0.1107 ms** × 61 层 = **6.755 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 48000×7168×2048 (nvfp4)  → 单次 **0.1074 ms** × 61 层 = **6.550 ms** |
| * MoE Communication | 659.664 | 17.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=48000·topk=8, H=7168, D+C=2,752,512,000+5,505,024,000B, intra on bw=900,000,000,000B/s  → 单次 **10.8142 ms** × 61 层 = **659.664 ms** |
| * MoE Compute | 157.196 | 4.0% | `context_moe` (query_moe, compute): MoE tok=384000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **2.5770 ms** × 61 层 = **157.196 ms** |
| **总计** | **3881.686** | **100%** | |

> 通信合计:659.66 ms(17.0%)  — 计算合计:3222.02 ms(83.0%)  — 通信/计算 = 0.20×

## ISL=32000, `mi308x` (SOL), BS=1, TTFT=13707.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11179.055 | 81.6% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **182.0700 ms** × 61 层 = **11106.269 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (fp8)  → 单次 **1.1932 ms** × 61 层 = **72.786 ms** |
| Logits + Other | 0.043 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0433 ms** × 1 层 = **0.043 ms** |
| * Elementwise / Norm | 12.823 | 0.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1731 ms** × 61 层 = **10.560 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0371 ms** × 61 层 = **2.263 ms** |
| * GEMM | 284.526 | 2.1% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×4096×7168 (fp8)  → 单次 **2.3141 ms** × 61 层 = **141.160 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (fp8)  → 单次 **1.1932 ms** × 61 层 = **72.786 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×7168×2048 (fp8)  → 单次 **1.1570 ms** × 61 层 = **70.580 ms** |
| * MoE Communication | 536.626 | 3.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=4.480e+11B/s  → 单次 **8.7971 ms** × 61 层 = **536.626 ms** |
| * MoE Compute | 1693.920 | 12.4% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **27.7692 ms** × 61 层 = **1693.920 ms** |
| **总计** | **13706.992** | **100%** | |

> 通信合计:536.63 ms(3.9%)  — 计算合计:13170.37 ms(96.1%)  — 通信/计算 = 0.04×

## ISL=32000, `h200_sxm` (SOL), BS=1, TTFT=3155.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2294.589 | 72.7% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **37.3713 ms** × 61 层 = **2279.649 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (fp8)  → 单次 **0.2449 ms** × 61 层 = **14.940 ms** |
| Logits + Other | 0.048 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0478 ms** × 1 层 = **0.048 ms** |
| * Elementwise / Norm | 14.159 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1911 ms** × 61 层 = **11.660 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0410 ms** × 61 层 = **2.499 ms** |
| * GEMM | 58.401 | 1.9% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×4096×7168 (fp8)  → 单次 **0.4750 ms** × 61 层 = **28.974 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (fp8)  → 单次 **0.2449 ms** × 61 层 = **14.940 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×7168×2048 (fp8)  → 单次 **0.2375 ms** × 61 层 = **14.487 ms** |
| * MoE Communication | 440.183 | 14.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=450,000,000,000B/s  → 单次 **7.2161 ms** × 61 层 = **440.183 ms** |
| * MoE Compute | 347.690 | 11.0% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **5.6998 ms** × 61 层 = **347.690 ms** |
| **总计** | **3155.069** | **100%** | |

> 通信合计:440.18 ms(14.0%)  — 计算合计:2714.89 ms(86.0%)  — 通信/计算 = 0.16×

## ISL=32000, `h100_sxm` (SOL), BS=1, TTFT=3161.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2294.589 | 72.6% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **37.3713 ms** × 61 层 = **2279.649 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (fp8)  → 单次 **0.2449 ms** × 61 层 = **14.940 ms** |
| Logits + Other | 0.068 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0685 ms** × 1 层 = **0.068 ms** |
| * Elementwise / Norm | 20.287 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2739 ms** × 61 层 = **16.707 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.0587 ms** × 61 层 = **3.580 ms** |
| * GEMM | 58.401 | 1.8% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×4096×7168 (fp8)  → 单次 **0.4750 ms** × 61 层 = **28.974 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (fp8)  → 单次 **0.2449 ms** × 61 层 = **14.940 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×7168×2048 (fp8)  → 单次 **0.2375 ms** × 61 层 = **14.487 ms** |
| * MoE Communication | 440.183 | 13.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=450,000,000,000B/s  → 单次 **7.2161 ms** × 61 层 = **440.183 ms** |
| * MoE Compute | 347.690 | 11.0% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **5.6998 ms** × 61 层 = **347.690 ms** |
| **总计** | **3161.218** | **100%** | |

> 通信合计:440.18 ms(13.9%)  — 计算合计:2721.04 ms(86.1%)  — 通信/计算 = 0.16×

## ISL=32000, `l20` (SOL), BS=1, TTFT=19157.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9495.180 | 49.6% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **154.6452 ms** × 61 层 = **9433.358 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (fp8)  → 单次 **1.0135 ms** × 61 层 = **61.822 ms** |
| Logits + Other | 0.265 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.2655 ms** × 1 层 = **0.265 ms** |
| * Elementwise / Norm | 78.658 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **1.0619 ms** × 61 层 = **64.777 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.2276 ms** × 61 层 = **13.881 ms** |
| * GEMM | 241.668 | 1.3% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×4096×7168 (fp8)  → 单次 **1.9655 ms** × 61 层 = **119.897 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (fp8)  → 单次 **1.0135 ms** × 61 层 = **61.822 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×7168×2048 (fp8)  → 单次 **0.9828 ms** × 61 层 = **59.949 ms** |
| * MoE Communication | 7902.549 | 41.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=25,000,000,000B/s  → 单次 **129.5500 ms** × 61 层 = **7902.549 ms** |
| * MoE Compute | 1438.769 | 7.5% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **23.5864 ms** × 61 层 = **1438.769 ms** |
| **总计** | **19157.090** | **100%** | |

> 通信合计:7902.55 ms(41.3%)  — 计算合计:11254.54 ms(58.7%)  — 通信/计算 = 0.70×

## ISL=32000, `vera_rubin` (SOL), BS=12, TTFT=4647.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3099.078 | 66.7% | `context_attention` (query_wideep_context_mla, compute): attn b=12 s=16000 n=?/n_kv=? h=?  → 单次 **50.6883 ms** × 61 层 = **3091.985 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 192000×2112×7168 (nvfp4)  → 单次 **0.1163 ms** × 61 层 = **7.092 ms** |
| Logits + Other | 0.125 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 2,752,512,000B  → 单次 **0.1251 ms** × 1 层 = **0.125 ms** |
| * Elementwise / Norm | 37.070 | 0.8% | `context_add_norm_1` (query_mem_op, memory): mem-op 11,010,048,000B  → 单次 **0.5005 ms** × 61 层 = **30.528 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 2,359,296,000B  → 单次 **0.1072 ms** × 61 层 = **6.542 ms** |
| * GEMM | 27.724 | 0.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 192000×4096×7168 (nvfp4)  → 单次 **0.2255 ms** × 61 层 = **13.755 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 192000×2112×7168 (nvfp4)  → 单次 **0.1163 ms** × 61 层 = **7.092 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 192000×7168×2048 (nvfp4)  → 单次 **0.1127 ms** × 61 层 = **6.877 ms** |
| * MoE Communication | 1318.108 | 28.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=192000·topk=8, H=7168, D+C=11,010,048,000+22,020,096,000B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **21.6083 ms** × 61 层 = **1318.108 ms** |
| * MoE Compute | 165.056 | 3.6% | `context_moe` (query_moe, compute): MoE tok=12288000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **2.7058 ms** × 61 层 = **165.056 ms** |
| **总计** | **4647.160** | **100%** | |

> 通信合计:1318.11 ms(28.4%)  — 计算合计:3329.05 ms(71.6%)  — 通信/计算 = 0.40×

## ISL=32000, `rtx_pro_5000` (SOL), BS=1, TTFT=13154.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8255.281 | 62.8% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **134.8913 ms** × 61 层 = **8228.367 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.4412 ms** × 61 层 = **26.913 ms** |
| Logits + Other | 0.171 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.1707 ms** × 1 层 = **0.171 ms** |
| * Elementwise / Norm | 50.566 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.6827 ms** × 61 层 = **41.643 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1463 ms** × 61 层 = **8.923 ms** |
| * GEMM | 105.207 | 0.8% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×4096×7168 (nvfp4)  → 单次 **0.8557 ms** × 61 层 = **52.196 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.4412 ms** × 61 层 = **26.913 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×7168×2048 (nvfp4)  → 单次 **0.4278 ms** × 61 层 = **26.098 ms** |
| * MoE Communication | 4116.495 | 31.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=48,000,000,000B/s  → 单次 **67.4835 ms** × 61 层 = **4116.495 ms** |
| * MoE Compute | 626.349 | 4.8% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **10.2680 ms** × 61 层 = **626.349 ms** |
| **总计** | **13154.069** | **100%** | |

> 通信合计:4116.50 ms(31.3%)  — 计算合计:9037.57 ms(68.7%)  — 通信/计算 = 0.46×

## ISL=32000, `rtx4090_48gb` (SOL), BS=1, TTFT=15215.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6876.745 | 45.2% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **112.0006 ms** × 61 层 = **6832.038 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (fp8)  → 单次 **0.7329 ms** × 61 层 = **44.706 ms** |
| Logits + Other | 0.228 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.2276 ms** × 1 层 = **0.228 ms** |
| * Elementwise / Norm | 67.421 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.9102 ms** × 61 层 = **55.524 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1950 ms** × 61 层 = **11.898 ms** |
| * GEMM | 174.762 | 1.1% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×4096×7168 (fp8)  → 单次 **1.4214 ms** × 61 层 = **86.703 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (fp8)  → 单次 **0.7329 ms** × 61 层 = **44.706 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×7168×2048 (fp8)  → 单次 **0.7107 ms** × 61 层 = **43.352 ms** |
| * MoE Communication | 7055.978 | 46.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=28,000,000,000B/s  → 单次 **115.6718 ms** × 61 层 = **7055.978 ms** |
| * MoE Compute | 1040.441 | 6.8% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **17.0564 ms** × 61 层 = **1040.441 ms** |
| **总计** | **15215.574** | **100%** | |

> 通信合计:7055.98 ms(46.4%)  — 计算合计:8159.60 ms(53.6%)  — 通信/计算 = 0.86×

## ISL=32000, `rtx5090` (SOL), BS=1, TTFT=10031.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5398.452 | 53.8% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **88.2105 ms** × 61 层 = **5380.842 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.2887 ms** × 61 层 = **17.611 ms** |
| Logits + Other | 0.127 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.1274 ms** × 1 层 = **0.127 ms** |
| * Elementwise / Norm | 37.756 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.5097 ms** × 61 层 = **31.093 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1092 ms** × 61 层 = **6.663 ms** |
| * GEMM | 68.842 | 0.7% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×4096×7168 (nvfp4)  → 单次 **0.5599 ms** × 61 层 = **34.154 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.2887 ms** × 61 层 = **17.611 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×7168×2048 (nvfp4)  → 单次 **0.2800 ms** × 61 层 = **17.077 ms** |
| * MoE Communication | 4116.495 | 41.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=48,000,000,000B/s  → 单次 **67.4835 ms** × 61 层 = **4116.495 ms** |
| * MoE Compute | 409.852 | 4.1% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **6.7189 ms** × 61 层 = **409.852 ms** |
| **总计** | **10031.525** | **100%** | |

> 通信合计:4116.50 ms(41.0%)  — 计算合计:5915.03 ms(59.0%)  — 通信/计算 = 0.70×

## ISL=32000, `rtx4090` (SOL), BS=1, TTFT=15215.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6876.745 | 45.2% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **112.0006 ms** × 61 层 = **6832.038 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (fp8)  → 单次 **0.7329 ms** × 61 层 = **44.706 ms** |
| Logits + Other | 0.228 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.2276 ms** × 1 层 = **0.228 ms** |
| * Elementwise / Norm | 67.421 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.9102 ms** × 61 层 = **55.524 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1950 ms** × 61 层 = **11.898 ms** |
| * GEMM | 174.762 | 1.1% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×4096×7168 (fp8)  → 单次 **1.4214 ms** × 61 层 = **86.703 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (fp8)  → 单次 **0.7329 ms** × 61 层 = **44.706 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×7168×2048 (fp8)  → 单次 **0.7107 ms** × 61 层 = **43.352 ms** |
| * MoE Communication | 7055.978 | 46.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=28,000,000,000B/s  → 单次 **115.6718 ms** × 61 层 = **7055.978 ms** |
| * MoE Compute | 1040.441 | 6.8% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **17.0564 ms** × 61 层 = **1040.441 ms** |
| **总计** | **15215.574** | **100%** | |

> 通信合计:7055.98 ms(46.4%)  — 计算合计:8159.60 ms(53.6%)  — 通信/计算 = 0.86×

## ISL=32000, `ascend_950pr` (SOL), BS=1, TTFT=7468.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5323.346 | 71.3% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **86.9652 ms** × 61 层 = **5304.877 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.3028 ms** × 61 层 = **18.469 ms** |
| Logits + Other | 0.143 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.1434 ms** × 1 层 = **0.143 ms** |
| * Elementwise / Norm | 42.476 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.5734 ms** × 61 层 = **34.980 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 196,608,000B  → 单次 **0.1229 ms** × 61 层 = **7.496 ms** |
| * GEMM | 72.198 | 1.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 16000×4096×7168 (nvfp4)  → 单次 **0.5872 ms** × 61 层 = **35.819 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.3028 ms** × 61 层 = **18.469 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 16000×7168×2048 (nvfp4)  → 单次 **0.2936 ms** × 61 层 = **17.910 ms** |
| * MoE Communication | 1600.298 | 21.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=1.500e+11B/s  → 单次 **26.2344 ms** × 61 层 = **1600.298 ms** |
| * MoE Compute | 429.832 | 5.8% | `context_moe` (query_moe, compute): MoE tok=64000·topk=8, H=7168, I=2048, E=256/EP=4  → 单次 **7.0464 ms** × 61 层 = **429.832 ms** |
| **总计** | **7468.294** | **100%** | |

> 通信合计:1600.30 ms(21.4%)  — 计算合计:5868.00 ms(78.6%)  — 通信/计算 = 0.27×

## ISL=64000, `h20` (SOL), BS=1, TTFT=62937.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 56597.867 | 89.9% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **924.5606 ms** × 61 层 = **56398.199 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **3.2733 ms** × 61 层 = **199.669 ms** |
| Logits + Other | 0.112 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1119 ms** × 1 层 = **0.112 ms** |
| * Elementwise / Norm | 33.152 | 0.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.4476 ms** × 61 层 = **27.301 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 61 层 = **5.850 ms** |
| * GEMM | 780.523 | 1.2% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **6.3481 ms** × 61 层 = **387.236 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **3.2733 ms** × 61 层 = **199.669 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **3.1741 ms** × 61 层 = **193.618 ms** |
| * MoE Communication | 879.145 | 1.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=450,000,000,000B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 4646.835 | 7.4% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **76.1776 ms** × 61 层 = **4646.835 ms** |
| **总计** | **62937.635** | **100%** | |

> 通信合计:879.15 ms(1.4%)  — 计算合计:62058.49 ms(98.6%)  — 通信/计算 = 0.01×

## ISL=64000, `b200_sxm` (SOL), BS=1, TTFT=4352.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3716.315 | 85.4% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **60.8155 ms** × 61 层 = **3709.748 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1077 ms** × 61 层 = **6.567 ms** |
| Logits + Other | 0.057 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 16.990 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 61 层 = **2.998 ms** |
| * GEMM | 25.671 | 0.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.2088 ms** × 61 层 = **12.736 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1077 ms** × 61 层 = **6.567 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.1044 ms** × 61 层 = **6.368 ms** |
| * MoE Communication | 440.183 | 10.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=900,000,000,000B/s  → 单次 **7.2161 ms** × 61 层 = **440.183 ms** |
| * MoE Compute | 152.829 | 3.5% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **2.5054 ms** × 61 层 = **152.829 ms** |
| **总计** | **4352.045** | **100%** | |

> 通信合计:440.18 ms(10.1%)  — 计算合计:3911.86 ms(89.9%)  — 通信/计算 = 0.11×

## ISL=64000, `h200_sxm` (SOL), BS=1, TTFT=10189.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8469.651 | 83.1% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **138.3569 ms** × 61 层 = **8439.771 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **0.4898 ms** × 61 层 = **29.880 ms** |
| Logits + Other | 0.096 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0956 ms** × 1 层 = **0.096 ms** |
| * Elementwise / Norm | 28.317 | 0.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.3823 ms** × 61 层 = **23.320 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0819 ms** × 61 层 = **4.997 ms** |
| * GEMM | 116.802 | 1.1% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **0.9500 ms** × 61 层 = **57.948 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **0.4898 ms** × 61 层 = **29.880 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **0.4750 ms** × 61 层 = **28.974 ms** |
| * MoE Communication | 879.145 | 8.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=450,000,000,000B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 695.381 | 6.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **11.3997 ms** × 61 层 = **695.381 ms** |
| **总计** | **10189.392** | **100%** | |

> 通信合计:879.15 ms(8.6%)  — 计算合计:9310.25 ms(91.4%)  — 通信/计算 = 0.09×

## ISL=64000, `ascend_950pr` (SOL), BS=1, TTFT=23965.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19676.782 | 82.1% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **321.9646 ms** × 61 层 = **19639.843 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.6056 ms** × 61 层 = **36.939 ms** |
| Logits + Other | 0.287 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.2867 ms** × 1 层 = **0.287 ms** |
| * Elementwise / Norm | 84.951 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.1469 ms** × 61 层 = **69.960 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2458 ms** × 61 层 = **14.991 ms** |
| * GEMM | 144.397 | 0.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.1744 ms** × 61 层 = **71.639 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.6056 ms** × 61 层 = **36.939 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.5872 ms** × 61 层 = **35.819 ms** |
| * MoE Communication | 3199.377 | 13.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=1.500e+11B/s  → 单次 **52.4488 ms** × 61 层 = **3199.377 ms** |
| * MoE Compute | 859.665 | 3.6% | `context_moe` (query_moe, compute): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=4  → 单次 **14.0929 ms** × 61 层 = **859.665 ms** |
| **总计** | **23965.458** | **100%** | |

> 通信合计:3199.38 ms(13.3%)  — 计算合计:20766.08 ms(86.7%)  — 通信/计算 = 0.15×

## ISL=64000, `h20_96gb` (SOL), BS=1, TTFT=62937.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 56597.867 | 89.9% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **924.5606 ms** × 61 层 = **56398.199 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **3.2733 ms** × 61 层 = **199.669 ms** |
| Logits + Other | 0.112 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1119 ms** × 1 层 = **0.112 ms** |
| * Elementwise / Norm | 33.152 | 0.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.4476 ms** × 61 层 = **27.301 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 61 层 = **5.850 ms** |
| * GEMM | 780.523 | 1.2% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **6.3481 ms** × 61 层 = **387.236 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **3.2733 ms** × 61 层 = **199.669 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **3.1741 ms** × 61 层 = **193.618 ms** |
| * MoE Communication | 879.145 | 1.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=450,000,000,000B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 4646.835 | 7.4% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **76.1776 ms** × 61 层 = **4646.835 ms** |
| **总计** | **62937.635** | **100%** | |

> 通信合计:879.15 ms(1.4%)  — 计算合计:62058.49 ms(98.6%)  — 通信/计算 = 0.01×

## ISL=64000, `mi355x` (SOL), BS=1, TTFT=4393.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3322.622 | 75.6% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **54.3730 ms** × 61 层 = **3316.750 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0963 ms** × 61 层 = **5.871 ms** |
| Logits + Other | 0.057 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 16.990 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 61 层 = **2.998 ms** |
| * GEMM | 22.952 | 0.5% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.1867 ms** × 61 层 = **11.387 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0963 ms** × 61 层 = **5.871 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.0933 ms** × 61 层 = **5.694 ms** |
| * MoE Communication | 893.729 | 20.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=5.375e+11B/s  → 单次 **14.6513 ms** × 61 层 = **893.729 ms** |
| * MoE Compute | 136.644 | 3.1% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **2.2401 ms** × 61 层 = **136.644 ms** |
| **总计** | **4392.994** | **100%** | |

> 通信合计:893.73 ms(20.3%)  — 计算合计:3499.27 ms(79.7%)  — 通信/计算 = 0.26×

## ISL=64000, `b300_sxm` (SOL), BS=1, TTFT=4293.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3714.251 | 86.5% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **60.8155 ms** × 61 层 = **3709.748 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0738 ms** × 61 层 = **4.503 ms** |
| Logits + Other | 0.057 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 16.990 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 61 层 = **2.998 ms** |
| * GEMM | 17.603 | 0.4% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.1432 ms** × 61 层 = **8.733 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0738 ms** × 61 层 = **4.503 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.0716 ms** × 61 层 = **4.367 ms** |
| * MoE Communication | 440.183 | 10.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=900,000,000,000B/s  → 单次 **7.2161 ms** × 61 层 = **440.183 ms** |
| * MoE Compute | 104.797 | 2.4% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **1.7180 ms** × 61 层 = **104.797 ms** |
| **总计** | **4293.881** | **100%** | |

> 通信合计:440.18 ms(10.3%)  — 计算合计:3853.70 ms(89.7%)  — 通信/计算 = 0.11×

## ISL=64000, `rtx5090` (SOL), BS=1, TTFT=29221.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19956.304 | 68.3% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **326.5751 ms** × 61 层 = **19921.082 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.5774 ms** × 61 层 = **35.222 ms** |
| Logits + Other | 0.255 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.2549 ms** × 1 层 = **0.255 ms** |
| * Elementwise / Norm | 75.512 | 0.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.0194 ms** × 61 层 = **62.186 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2185 ms** × 61 层 = **13.326 ms** |
| * GEMM | 137.685 | 0.5% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.1198 ms** × 61 层 = **68.309 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.5774 ms** × 61 层 = **35.222 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.5599 ms** × 61 层 = **34.154 ms** |
| * MoE Communication | 8231.771 | 28.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=48,000,000,000B/s  → 单次 **134.9471 ms** × 61 层 = **8231.771 ms** |
| * MoE Compute | 819.704 | 2.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **13.4378 ms** × 61 层 = **819.704 ms** |
| **总计** | **29221.230** | **100%** | |

> 通信合计:8231.77 ms(28.2%)  — 计算合计:20989.46 ms(71.8%)  — 通信/计算 = 0.39×

## ISL=64000, `l20` (SOL), BS=1, TTFT=54370.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 35048.052 | 64.5% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **572.5313 ms** × 61 层 = **34924.408 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **2.0270 ms** × 61 层 = **123.644 ms** |
| Logits + Other | 0.531 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.5310 ms** × 1 层 = **0.531 ms** |
| * Elementwise / Norm | 157.317 | 0.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **2.1239 ms** × 61 层 = **129.555 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.4551 ms** × 61 层 = **27.762 ms** |
| * GEMM | 483.337 | 0.9% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **3.9311 ms** × 61 层 = **239.795 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **2.0270 ms** × 61 层 = **123.644 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **1.9655 ms** × 61 层 = **119.897 ms** |
| * MoE Communication | 15803.877 | 29.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=25,000,000,000B/s  → 单次 **259.0800 ms** × 61 层 = **15803.877 ms** |
| * MoE Compute | 2877.538 | 5.3% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **47.1728 ms** × 61 层 = **2877.538 ms** |
| **总计** | **54370.651** | **100%** | |

> 通信合计:15803.88 ms(29.1%)  — 计算合计:38566.77 ms(70.9%)  — 通信/计算 = 0.41×

## ISL=64000, `gb300` (SOL), BS=1, TTFT=3907.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3342.713 | 85.6% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **54.7340 ms** × 61 层 = **3338.773 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0646 ms** × 61 层 = **3.940 ms** |
| Logits + Other | 0.057 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 16.990 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 61 层 = **2.998 ms** |
| * GEMM | 15.402 | 0.4% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.1253 ms** × 61 层 = **7.641 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0646 ms** × 61 层 = **3.940 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.0626 ms** × 61 层 = **3.821 ms** |
| * MoE Communication | 440.183 | 11.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **7.2161 ms** × 61 层 = **440.183 ms** |
| * MoE Compute | 91.698 | 2.3% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **1.5032 ms** × 61 层 = **91.698 ms** |
| **总计** | **3907.044** | **100%** | |

> 通信合计:440.18 ms(11.3%)  — 计算合计:3466.86 ms(88.7%)  — 通信/计算 = 0.13×

## ISL=64000, `h800_sxm` (SOL), BS=1, TTFT=11298.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8469.635 | 75.0% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **138.3569 ms** × 61 层 = **8439.771 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **0.4896 ms** × 61 层 = **29.865 ms** |
| Logits + Other | 0.137 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1369 ms** × 1 层 = **0.137 ms** |
| * Elementwise / Norm | 40.574 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5478 ms** × 61 层 = **33.414 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 61 层 = **7.160 ms** |
| * GEMM | 116.743 | 1.0% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **0.9495 ms** × 61 层 = **57.919 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **0.4896 ms** × 61 层 = **29.865 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **0.4747 ms** × 61 层 = **28.960 ms** |
| * MoE Communication | 1976.552 | 17.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=200,000,000,000B/s  → 单次 **32.4025 ms** × 61 层 = **1976.552 ms** |
| * MoE Compute | 695.029 | 6.2% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **11.3939 ms** × 61 层 = **695.029 ms** |
| **总计** | **11298.671** | **100%** | |

> 通信合计:1976.55 ms(17.5%)  — 计算合计:9322.12 ms(82.5%)  — 通信/计算 = 0.21×

## ISL=64000, `gb200` (SOL), BS=1, TTFT=3962.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3344.684 | 84.4% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **54.7340 ms** × 61 层 = **3338.773 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0969 ms** × 61 层 = **5.910 ms** |
| Logits + Other | 0.057 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 16.990 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 61 层 = **2.998 ms** |
| * GEMM | 23.103 | 0.6% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.1879 ms** × 61 层 = **11.462 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0969 ms** × 61 层 = **5.910 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.0940 ms** × 61 层 = **5.731 ms** |
| * MoE Communication | 440.183 | 11.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **7.2161 ms** × 61 层 = **440.183 ms** |
| * MoE Compute | 137.546 | 3.5% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **2.2549 ms** × 61 层 = **137.546 ms** |
| **总计** | **3962.564** | **100%** | |

> 通信合计:440.18 ms(11.1%)  — 计算合计:3522.38 ms(88.9%)  — 通信/计算 = 0.12×

## ISL=64000, `vera_rubin` (SOL), BS=4, TTFT=4852.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3820.469 | 78.7% | `context_attention` (query_wideep_context_mla, compute): attn b=4 s=32000 n=?/n_kv=? h=?  → 单次 **62.5531 ms** × 61 层 = **3815.741 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 128000×2112×7168 (nvfp4)  → 单次 **0.0775 ms** × 61 层 = **4.728 ms** |
| Logits + Other | 0.083 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.0834 ms** × 1 层 = **0.083 ms** |
| * Elementwise / Norm | 24.713 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 7,340,032,000B  → 单次 **0.3336 ms** × 61 层 = **20.352 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 1,572,864,000B  → 单次 **0.0715 ms** × 61 层 = **4.361 ms** |
| * GEMM | 18.483 | 0.4% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 128000×4096×7168 (nvfp4)  → 单次 **0.1503 ms** × 61 层 = **9.170 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 128000×2112×7168 (nvfp4)  → 单次 **0.0775 ms** × 61 层 = **4.728 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 128000×7168×2048 (nvfp4)  → 单次 **0.0752 ms** × 61 层 = **4.585 ms** |
| * MoE Communication | 879.145 | 18.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=7168, D+C=7,340,032,000+14,680,064,000B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 110.037 | 2.3% | `context_moe` (query_moe, compute): MoE tok=8192000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **1.8039 ms** × 61 层 = **110.037 ms** |
| **总计** | **4852.931** | **100%** | |

> 通信合计:879.15 ms(18.1%)  — 计算合计:3973.79 ms(81.9%)  — 通信/计算 = 0.22×

## ISL=64000, `rtx4090` (SOL), BS=1, TTFT=42059.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 25383.150 | 60.4% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **414.6514 ms** × 61 层 = **25293.738 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **1.4658 ms** × 61 层 = **89.413 ms** |
| Logits + Other | 0.455 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.4551 ms** × 1 层 = **0.455 ms** |
| * Elementwise / Norm | 134.843 | 0.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.8204 ms** × 61 层 = **111.047 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 61 层 = **23.796 ms** |
| * GEMM | 349.523 | 0.8% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **2.8427 ms** × 61 层 = **173.407 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **1.4658 ms** × 61 层 = **89.413 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **1.4214 ms** × 61 层 = **86.703 ms** |
| * MoE Communication | 14110.735 | 33.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=28,000,000,000B/s  → 单次 **231.3235 ms** × 61 层 = **14110.735 ms** |
| * MoE Compute | 2080.882 | 4.9% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **34.1128 ms** × 61 层 = **2080.882 ms** |
| **总计** | **42059.589** | **100%** | |

> 通信合计:14110.74 ms(33.5%)  — 计算合计:27948.85 ms(66.5%)  — 通信/计算 = 0.50×

## ISL=64000, `rtx4090_48gb` (SOL), BS=1, TTFT=42059.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 25383.150 | 60.4% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **414.6514 ms** × 61 层 = **25293.738 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **1.4658 ms** × 61 层 = **89.413 ms** |
| Logits + Other | 0.455 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.4551 ms** × 1 层 = **0.455 ms** |
| * Elementwise / Norm | 134.843 | 0.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.8204 ms** × 61 层 = **111.047 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.3901 ms** × 61 层 = **23.796 ms** |
| * GEMM | 349.523 | 0.8% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **2.8427 ms** × 61 层 = **173.407 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **1.4658 ms** × 61 层 = **89.413 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **1.4214 ms** × 61 层 = **86.703 ms** |
| * MoE Communication | 14110.735 | 33.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=28,000,000,000B/s  → 单次 **231.3235 ms** × 61 层 = **14110.735 ms** |
| * MoE Compute | 2080.882 | 4.9% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **34.1128 ms** × 61 层 = **2080.882 ms** |
| **总计** | **42059.589** | **100%** | |

> 通信合计:14110.74 ms(33.5%)  — 计算合计:27948.85 ms(66.5%)  — 通信/计算 = 0.50×

## ISL=64000, `h100_sxm` (SOL), BS=1, TTFT=10201.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8469.651 | 83.0% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **138.3569 ms** × 61 层 = **8439.771 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **0.4898 ms** × 61 层 = **29.880 ms** |
| Logits + Other | 0.137 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1369 ms** × 1 层 = **0.137 ms** |
| * Elementwise / Norm | 40.574 | 0.4% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5478 ms** × 61 层 = **33.414 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1174 ms** × 61 层 = **7.160 ms** |
| * GEMM | 116.802 | 1.1% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **0.9500 ms** × 61 层 = **57.948 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **0.4898 ms** × 61 层 = **29.880 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **0.4750 ms** × 61 层 = **28.974 ms** |
| * MoE Communication | 879.145 | 8.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=450,000,000,000B/s  → 单次 **14.4122 ms** × 61 层 = **879.145 ms** |
| * MoE Compute | 695.381 | 6.8% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **11.3997 ms** × 61 层 = **695.381 ms** |
| **总计** | **10201.690** | **100%** | |

> 通信合计:879.15 ms(8.6%)  — 计算合计:9322.54 ms(91.4%)  — 通信/计算 = 0.09×

## ISL=64000, `mi308x` (SOL), BS=1, TTFT=46318.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 41263.470 | 89.1% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **674.0639 ms** × 61 层 = **41117.898 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **2.3864 ms** × 61 层 = **145.571 ms** |
| Logits + Other | 0.087 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0866 ms** × 1 层 = **0.087 ms** |
| * Elementwise / Norm | 25.646 | 0.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.3462 ms** × 61 层 = **21.120 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0742 ms** × 61 层 = **4.526 ms** |
| * GEMM | 569.051 | 1.2% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **4.6282 ms** × 61 层 = **282.320 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **2.3864 ms** × 61 层 = **145.571 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **2.3141 ms** × 61 层 = **141.160 ms** |
| * MoE Communication | 1072.031 | 2.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=4.480e+11B/s  → 单次 **17.5743 ms** × 61 层 = **1072.031 ms** |
| * MoE Compute | 3387.841 | 7.3% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **55.5384 ms** × 61 层 = **3387.841 ms** |
| **总计** | **46318.125** | **100%** | |

> 通信合计:1072.03 ms(2.3%)  — 计算合计:45246.09 ms(97.7%)  — 通信/计算 = 0.02×

## ISL=64000, `rtx_pro_6000` (SOL), BS=1, TTFT=26985.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17864.879 | 66.2% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **292.3824 ms** × 61 层 = **17835.328 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.4844 ms** × 61 层 = **29.551 ms** |
| Logits + Other | 0.287 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.2873 ms** × 1 层 = **0.287 ms** |
| * Elementwise / Norm | 85.111 | 0.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.1490 ms** × 61 层 = **70.091 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2462 ms** × 61 层 = **15.020 ms** |
| * GEMM | 115.517 | 0.4% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.9395 ms** × 61 层 = **57.311 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.4844 ms** × 61 层 = **29.551 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.4698 ms** × 61 层 = **28.655 ms** |
| * MoE Communication | 8231.771 | 30.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=48,000,000,000B/s  → 单次 **134.9471 ms** × 61 层 = **8231.771 ms** |
| * MoE Compute | 687.732 | 2.5% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **11.2743 ms** × 61 层 = **687.732 ms** |
| **总计** | **26985.296** | **100%** | |

> 通信合计:8231.77 ms(30.5%)  — 计算合计:18753.53 ms(69.5%)  — 通信/计算 = 0.44×

## ISL=64000, `rtx_pro_5000` (SOL), BS=1, TTFT=40313.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30517.087 | 75.7% | `context_attention` (query_wideep_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **499.3977 ms** × 61 层 = **30463.261 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.8824 ms** × 61 层 = **53.827 ms** |
| Logits + Other | 0.341 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.3413 ms** × 1 层 = **0.341 ms** |
| * Elementwise / Norm | 101.132 | 0.3% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **1.3653 ms** × 61 层 = **83.285 ms**<br>`context_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.2926 ms** × 61 层 = **17.847 ms** |
| * GEMM | 210.414 | 0.5% | `context_gate_ffn1_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.7113 ms** × 61 层 = **104.392 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.8824 ms** × 61 层 = **53.827 ms**<br>`context_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.8557 ms** × 61 层 = **52.196 ms** |
| * MoE Communication | 8231.771 | 20.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=48,000,000,000B/s  → 单次 **134.9471 ms** × 61 层 = **8231.771 ms** |
| * MoE Compute | 1252.699 | 3.1% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **20.5360 ms** × 61 层 = **1252.699 ms** |
| **总计** | **40313.445** | **100%** | |

> 通信合计:8231.77 ms(20.4%)  — 计算合计:32081.67 ms(79.6%)  — 通信/计算 = 0.26×

## ISL=4000, `gb200` (EMPIRICAL), BS=42, TTFT=4924.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2033.784 | 41.3% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=42 s=2000 n=?/n_kv=? h=?  → 单次 **33.0228 ms** × 61 层 = **2014.391 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 84000×2112×7168 (nvfp4)  → 单次 **0.3179 ms** × 61 层 = **19.393 ms** |
| Logits + Other | 0.191 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,204,224,000B  → 单次 **0.1912 ms** × 1 层 = **0.191 ms** |
| * Elementwise / Norm | 56.115 | 1.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,816,896,000B  → 单次 **0.7556 ms** × 61 层 = **46.094 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,032,192,000B  → 单次 **0.1643 ms** × 61 层 = **10.021 ms** |
| * GEMM | 75.808 | 1.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 84000×4096×7168 (nvfp4)  → 单次 **0.6166 ms** × 61 层 = **37.610 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 84000×2112×7168 (nvfp4)  → 单次 **0.3179 ms** × 61 层 = **19.393 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 84000×7168×2048 (nvfp4)  → 单次 **0.3083 ms** × 61 层 = **18.805 ms** |
| * MoE Communication | 2306.994 | 46.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=84000·topk=8, H=7168, D+C=4,816,896,000+9,633,792,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **37.8196 ms** × 61 层 = **2306.994 ms** |
| * MoE Compute | 451.324 | 9.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=5376000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **7.3988 ms** × 61 层 = **451.324 ms** |
| **总计** | **4924.217** | **100%** | |

> 通信合计:2306.99 ms(46.8%)  — 计算合计:2617.22 ms(53.2%)  — 通信/计算 = 0.88×

## ISL=4000, `h20_96gb` (EMPIRICAL), BS=2, TTFT=2727.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1651.526 | 60.6% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=2 s=2000 n=?/n_kv=? h=?  → 单次 **26.5627 ms** × 61 层 = **1620.327 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.5114 ms** × 61 层 = **31.198 ms** |
| Logits + Other | 0.020 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.68): mem-op 57,344,000B  → 单次 **0.0205 ms** × 1 层 = **0.020 ms** |
| * Elementwise / Norm | 5.546 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0729 ms** × 61 层 = **4.449 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.67): mem-op 49,152,000B  → 单次 **0.0180 ms** × 61 层 = **1.097 ms** |
| * GEMM | 121.957 | 4.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (fp8)  → 单次 **0.9919 ms** × 61 层 = **60.506 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.5114 ms** × 61 层 = **31.198 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (fp8)  → 单次 **0.4959 ms** × 61 层 = **30.253 ms** |
| * MoE Communication | 221.921 | 8.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=4000·topk=8, H=7168, D+C=229,376,000+458,752,000B, intra on bw=450,000,000,000B/s  → 单次 **3.6381 ms** × 61 层 = **221.921 ms** |
| * MoE Compute | 726.068 | 26.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **11.9028 ms** × 61 层 = **726.068 ms** |
| **总计** | **2727.038** | **100%** | |

> 通信合计:221.92 ms(8.1%)  — 计算合计:2505.12 ms(91.9%)  — 通信/计算 = 0.09×

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=40, TTFT=4960.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2152.152 | 43.4% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=40 s=2000 n=?/n_kv=? h=?  → 单次 **34.9448 ms** × 61 层 = **2131.631 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×2112×7168 (nvfp4)  → 单次 **0.3364 ms** × 61 层 = **20.522 ms** |
| Logits + Other | 0.182 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,146,880,000B  → 单次 **0.1822 ms** × 1 层 = **0.182 ms** |
| * Elementwise / Norm | 53.460 | 1.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,587,520,000B  → 单次 **0.7198 ms** × 61 层 = **43.908 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 983,040,000B  → 单次 **0.1566 ms** × 61 层 = **9.553 ms** |
| * GEMM | 80.220 | 1.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×4096×7168 (nvfp4)  → 单次 **0.6524 ms** × 61 层 = **39.799 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×2112×7168 (nvfp4)  → 单次 **0.3364 ms** × 61 层 = **20.522 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×7168×2048 (nvfp4)  → 单次 **0.3262 ms** × 61 层 = **19.900 ms** |
| * MoE Communication | 2197.253 | 44.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=80000·topk=8, H=7168, D+C=4,587,520,000+9,175,040,000B, intra on bw=900,000,000,000B/s  → 单次 **36.0205 ms** × 61 层 = **2197.253 ms** |
| * MoE Compute | 477.591 | 9.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=640000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **7.8294 ms** × 61 层 = **477.591 ms** |
| **总计** | **4960.860** | **100%** | |

> 通信合计:2197.25 ms(44.3%)  — 计算合计:2763.61 ms(55.7%)  — 通信/计算 = 0.80×

## ISL=4000, `h20` (EMPIRICAL), BS=3, TTFT=4089.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2477.288 | 60.6% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=3 s=2000 n=?/n_kv=? h=?  → 单次 **39.8441 ms** × 61 层 = **2430.491 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 6000×2112×7168 (fp8)  → 单次 **0.7672 ms** × 61 层 = **46.797 ms** |
| Logits + Other | 0.029 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.72): mem-op 86,016,000B  → 单次 **0.0292 ms** × 1 层 = **0.029 ms** |
| * Elementwise / Norm | 8.136 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 344,064,000B  → 单次 **0.1079 ms** × 61 层 = **6.582 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.71): mem-op 73,728,000B  → 单次 **0.0255 ms** × 61 层 = **1.554 ms** |
| * GEMM | 182.935 | 4.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 6000×4096×7168 (fp8)  → 单次 **1.4878 ms** × 61 层 = **90.759 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 6000×2112×7168 (fp8)  → 单次 **0.7672 ms** × 61 层 = **46.797 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 6000×7168×2048 (fp8)  → 单次 **0.7439 ms** × 61 层 = **45.379 ms** |
| * MoE Communication | 331.662 | 8.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=6000·topk=8, H=7168, D+C=344,064,000+688,128,000B, intra on bw=450,000,000,000B/s  → 单次 **5.4371 ms** × 61 层 = **331.662 ms** |
| * MoE Compute | 1089.102 | 26.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=48000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **17.8541 ms** × 61 层 = **1089.102 ms** |
| **总计** | **4089.153** | **100%** | |

> 通信合计:331.66 ms(8.1%)  — 计算合计:3757.49 ms(91.9%)  — 通信/计算 = 0.09×

## ISL=4000, `l20` (EMPIRICAL), BS=1, TTFT=2764.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 511.351 | 18.5% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **8.2244 ms** × 61 层 = **501.691 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×2112×7168 (fp8)  → 单次 **0.1584 ms** × 61 层 = **9.660 ms** |
| Logits + Other | 0.044 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 28,672,000B  → 单次 **0.0445 ms** × 1 层 = **0.044 ms** |
| * Elementwise / Norm | 12.656 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 114,688,000B  → 单次 **0.1689 ms** × 61 层 = **10.304 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.74): mem-op 24,576,000B  → 单次 **0.0386 ms** × 61 层 = **2.352 ms** |
| * GEMM | 37.761 | 1.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×7168 (fp8)  → 单次 **0.3071 ms** × 61 层 = **18.734 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×2112×7168 (fp8)  → 单次 **0.1584 ms** × 61 层 = **9.660 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×7168×2048 (fp8)  → 单次 **0.1536 ms** × 61 层 = **9.367 ms** |
| * MoE Communication | 1977.772 | 71.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=2000·topk=8, H=7168, D+C=114,688,000+229,376,000B, intra on bw=25,000,000,000B/s  → 单次 **32.4225 ms** × 61 层 = **1977.772 ms** |
| * MoE Compute | 224.808 | 8.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **3.6854 ms** × 61 层 = **224.808 ms** |
| **总计** | **2764.392** | **100%** | |

> 通信合计:1977.77 ms(71.5%)  — 计算合计:786.62 ms(28.5%)  — 通信/计算 = 2.51×

## ISL=4000, `ascend_950pr` (EMPIRICAL), BS=6, TTFT=4622.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1710.081 | 37.0% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=6 s=2000 n=?/n_kv=? h=?  → 单次 **27.7503 ms** × 61 层 = **1692.766 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×2112×7168 (nvfp4)  → 单次 **0.2839 ms** × 61 层 = **17.315 ms** |
| Logits + Other | 0.137 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 172,032,000B  → 单次 **0.1374 ms** × 1 层 = **0.137 ms** |
| * Elementwise / Norm | 40.187 | 0.9% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 688,128,000B  → 单次 **0.5406 ms** × 61 层 = **32.977 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 147,456,000B  → 单次 **0.1182 ms** × 61 层 = **7.210 ms** |
| * GEMM | 67.686 | 1.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×4096×7168 (nvfp4)  → 单次 **0.5505 ms** × 61 层 = **33.581 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×2112×7168 (nvfp4)  → 单次 **0.2839 ms** × 61 层 = **17.315 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 12000×7168×2048 (nvfp4)  → 单次 **0.2753 ms** × 61 层 = **16.790 ms** |
| * MoE Communication | 2401.058 | 51.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=12000·topk=8, H=7168, D+C=688,128,000+1,376,256,000B, intra on bw=1.500e+11B/s  → 单次 **39.3616 ms** × 61 层 = **2401.058 ms** |
| * MoE Compute | 402.968 | 8.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=48000·topk=8, H=7168, I=2048, E=256/EP=4  → 单次 **6.6060 ms** × 61 层 = **402.968 ms** |
| **总计** | **4622.116** | **100%** | |

> 通信合计:2401.06 ms(51.9%)  — 计算合计:2221.06 ms(48.1%)  — 通信/计算 = 1.08×

## ISL=4000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=440.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 123.876 | 28.1% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **1.9875 ms** × 61 层 = **121.238 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×2112×7168 (fp8)  → 单次 **0.0432 ms** × 61 层 = **2.638 ms** |
| Logits + Other | 0.014 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.62): mem-op 28,672,000B  → 单次 **0.0137 ms** × 1 层 = **0.014 ms** |
| * Elementwise / Norm | 3.536 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.75): mem-op 114,688,000B  → 单次 **0.0458 ms** × 61 层 = **2.793 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.6): mem-op 24,576,000B  → 单次 **0.0122 ms** × 61 层 = **0.742 ms** |
| * GEMM | 9.731 | 2.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×7168 (fp8)  → 单次 **0.0742 ms** × 61 层 = **4.525 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×2112×7168 (fp8)  → 单次 **0.0432 ms** × 61 层 = **2.638 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×7168×2048 (fp8)  → 单次 **0.0421 ms** × 61 层 = **2.567 ms** |
| * MoE Communication | 249.357 | 56.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=2000·topk=8, H=7168, D+C=114,688,000+229,376,000B, intra on bw=200,000,000,000B/s  → 单次 **4.0878 ms** × 61 层 = **249.357 ms** |
| * MoE Compute | 54.299 | 12.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.8902 ms** × 61 层 = **54.299 ms** |
| **总计** | **440.812** | **100%** | |

> 通信合计:249.36 ms(56.6%)  — 计算合计:191.46 ms(43.4%)  — 通信/计算 = 1.30×

## ISL=4000, `gb300` (EMPIRICAL), BS=44, TTFT=4967.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2123.859 | 42.8% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=44 s=2000 n=?/n_kv=? h=?  → 单次 **34.5953 ms** × 61 层 = **2110.314 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×2112×7168 (nvfp4)  → 单次 **0.2220 ms** × 61 层 = **13.544 ms** |
| Logits + Other | 0.200 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,261,568,000B  → 单次 **0.2001 ms** × 1 层 = **0.200 ms** |
| * Elementwise / Norm | 58.770 | 1.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 5,046,272,000B  → 单次 **0.7915 ms** × 61 层 = **48.280 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,081,344,000B  → 单次 **0.1720 ms** × 61 层 = **10.490 ms** |
| * GEMM | 52.945 | 1.1% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×4096×7168 (nvfp4)  → 单次 **0.4306 ms** × 61 层 = **26.268 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×2112×7168 (nvfp4)  → 单次 **0.2220 ms** × 61 层 = **13.544 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 88000×7168×2048 (nvfp4)  → 单次 **0.2153 ms** × 61 层 = **13.134 ms** |
| * MoE Communication | 2416.735 | 48.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=88000·topk=8, H=7168, D+C=5,046,272,000+10,092,544,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **39.6186 ms** × 61 层 = **2416.735 ms** |
| * MoE Compute | 315.210 | 6.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=5632000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **5.1674 ms** × 61 层 = **315.210 ms** |
| **总计** | **4967.719** | **100%** | |

> 通信合计:2416.73 ms(48.6%)  — 计算合计:2550.98 ms(51.4%)  — 通信/计算 = 0.95×

## ISL=4000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=2337.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 370.332 | 15.8% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **5.9565 ms** × 61 层 = **363.346 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×2112×7168 (fp8)  → 单次 **0.1145 ms** × 61 层 = **6.985 ms** |
| Logits + Other | 0.039 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 28,672,000B  → 单次 **0.0386 ms** × 1 层 = **0.039 ms** |
| * Elementwise / Norm | 10.901 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 114,688,000B  → 单次 **0.1452 ms** × 61 层 = **8.859 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.73): mem-op 24,576,000B  → 单次 **0.0335 ms** × 61 层 = **2.042 ms** |
| * GEMM | 27.307 | 1.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×7168 (fp8)  → 单次 **0.2221 ms** × 61 层 = **13.547 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×2112×7168 (fp8)  → 单次 **0.1145 ms** × 61 层 = **6.985 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×7168×2048 (fp8)  → 单次 **0.1110 ms** × 61 层 = **6.774 ms** |
| * MoE Communication | 1766.129 | 75.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=2000·topk=8, H=7168, D+C=114,688,000+229,376,000B, intra on bw=28,000,000,000B/s  → 单次 **28.9529 ms** × 61 层 = **1766.129 ms** |
| * MoE Compute | 162.569 | 7.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **2.6651 ms** × 61 层 = **162.569 ms** |
| **总计** | **2337.276** | **100%** | |

> 通信合计:1766.13 ms(75.6%)  — 计算合计:571.15 ms(24.4%)  — 通信/计算 = 3.09×

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=41, TTFT=4898.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2199.345 | 44.9% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=41 s=2000 n=?/n_kv=? h=?  → 单次 **35.8184 ms** × 61 层 = **2184.922 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 82000×2112×7168 (nvfp4)  → 单次 **0.2365 ms** × 61 层 = **14.424 ms** |
| Logits + Other | 0.187 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,175,552,000B  → 单次 **0.1867 ms** × 1 层 = **0.187 ms** |
| * Elementwise / Norm | 54.788 | 1.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,702,208,000B  → 单次 **0.7377 ms** × 61 层 = **45.001 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 1,007,616,000B  → 单次 **0.1604 ms** × 61 层 = **9.787 ms** |
| * GEMM | 56.384 | 1.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 82000×4096×7168 (nvfp4)  → 单次 **0.4586 ms** × 61 层 = **27.973 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 82000×2112×7168 (nvfp4)  → 单次 **0.2365 ms** × 61 层 = **14.424 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 82000×7168×2048 (nvfp4)  → 单次 **0.2293 ms** × 61 层 = **13.987 ms** |
| * MoE Communication | 2252.124 | 46.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=82000·topk=8, H=7168, D+C=4,702,208,000+9,404,416,000B, intra on bw=900,000,000,000B/s  → 单次 **36.9201 ms** × 61 层 = **2252.124 ms** |
| * MoE Compute | 335.679 | 6.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=656000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **5.5029 ms** × 61 层 = **335.679 ms** |
| **总计** | **4898.505** | **100%** | |

> 通信合计:2252.12 ms(46.0%)  — 计算合计:2646.38 ms(54.0%)  — 通信/计算 = 0.85×

## ISL=4000, `h200_sxm` (EMPIRICAL), BS=16, TTFT=4786.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1977.155 | 41.3% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=16 s=2000 n=?/n_kv=? h=?  → 单次 **31.8001 ms** × 61 层 = **1939.806 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **0.6123 ms** × 61 层 = **37.350 ms** |
| Logits + Other | 0.122 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1225 ms** × 1 层 = **0.122 ms** |
| * Elementwise / Norm | 35.762 | 0.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.4809 ms** × 61 层 = **29.333 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1054 ms** × 61 层 = **6.429 ms** |
| * GEMM | 146.003 | 3.1% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **1.1875 ms** × 61 层 = **72.436 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **0.6123 ms** × 61 层 = **37.350 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **0.5937 ms** × 61 层 = **36.218 ms** |
| * MoE Communication | 1758.291 | 36.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=450,000,000,000B/s  → 单次 **28.8244 ms** × 61 层 = **1758.291 ms** |
| * MoE Compute | 869.226 | 18.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **14.2496 ms** × 61 层 = **869.226 ms** |
| **总计** | **4786.559** | **100%** | |

> 通信合计:1758.29 ms(36.7%)  — 计算合计:3028.27 ms(63.3%)  — 通信/计算 = 0.58×

## ISL=4000, `mi355x` (EMPIRICAL), BS=28, TTFT=4859.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1346.913 | 27.7% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=28 s=2000 n=?/n_kv=? h=?  → 单次 **21.8700 ms** × 61 层 = **1334.069 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 56000×2112×7168 (nvfp4)  → 单次 **0.2106 ms** × 61 层 = **12.844 ms** |
| Logits + Other | 0.128 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 802,816,000B  → 单次 **0.1284 ms** × 1 层 = **0.128 ms** |
| * Elementwise / Norm | 37.532 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,211,264,000B  → 单次 **0.5048 ms** × 61 层 = **30.790 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 688,128,000B  → 单次 **0.1105 ms** × 61 层 = **6.742 ms** |
| * GEMM | 50.208 | 1.0% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 56000×4096×7168 (nvfp4)  → 单次 **0.4083 ms** × 61 层 = **24.909 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 56000×2112×7168 (nvfp4)  → 单次 **0.2106 ms** × 61 层 = **12.844 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 56000×7168×2048 (nvfp4)  → 单次 **0.2042 ms** × 61 层 = **12.455 ms** |
| * MoE Communication | 3126.221 | 64.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=56000·topk=8, H=7168, D+C=3,211,264,000+6,422,528,000B, intra on bw=5.375e+11B/s  → 单次 **51.2495 ms** × 61 层 = **3126.221 ms** |
| * MoE Compute | 298.910 | 6.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=448000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **4.9002 ms** × 61 层 = **298.910 ms** |
| **总计** | **4859.912** | **100%** | |

> 通信合计:3126.22 ms(64.3%)  — 计算合计:1733.69 ms(35.7%)  — 通信/计算 = 1.80×

## ISL=4000, `mi308x` (EMPIRICAL), BS=4, TTFT=4190.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2408.136 | 57.5% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=4 s=2000 n=?/n_kv=? h=?  → 单次 **38.7319 ms** × 61 层 = **2362.645 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×2112×7168 (fp8)  → 单次 **0.7458 ms** × 61 层 = **45.491 ms** |
| Logits + Other | 0.030 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.72): mem-op 114,688,000B  → 单次 **0.0300 ms** × 1 层 = **0.030 ms** |
| * Elementwise / Norm | 8.380 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1112 ms** × 61 层 = **6.783 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.71): mem-op 98,304,000B  → 单次 **0.0262 ms** × 61 层 = **1.597 ms** |
| * GEMM | 177.829 | 4.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×4096×7168 (fp8)  → 单次 **1.4463 ms** × 61 层 = **88.225 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×2112×7168 (fp8)  → 单次 **0.7458 ms** × 61 层 = **45.491 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 8000×7168×2048 (fp8)  → 单次 **0.7232 ms** × 61 层 = **44.113 ms** |
| * MoE Communication | 537.846 | 12.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=8000·topk=8, H=7168, D+C=458,752,000+917,504,000B, intra on bw=4.480e+11B/s  → 单次 **8.8171 ms** × 61 层 = **537.846 ms** |
| * MoE Compute | 1058.700 | 25.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **17.3557 ms** × 61 层 = **1058.700 ms** |
| **总计** | **4190.921** | **100%** | |

> 通信合计:537.85 ms(12.8%)  — 计算合计:3653.07 ms(87.2%)  — 通信/计算 = 0.15×

## ISL=4000, `rtx5090` (EMPIRICAL), BS=1, TTFT=1402.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 289.224 | 20.6% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **4.6913 ms** × 61 层 = **286.168 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×2112×7168 (nvfp4)  → 单次 **0.0501 ms** × 61 层 = **3.057 ms** |
| Logits + Other | 0.023 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.7): mem-op 28,672,000B  → 单次 **0.0229 ms** × 1 层 = **0.023 ms** |
| * Elementwise / Norm | 6.265 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 114,688,000B  → 单次 **0.0826 ms** × 61 层 = **5.041 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.68): mem-op 24,576,000B  → 单次 **0.0201 ms** × 61 层 = **1.224 ms** |
| * GEMM | 11.367 | 0.8% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×7168 (nvfp4)  → 单次 **0.0875 ms** × 61 层 = **5.337 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×2112×7168 (nvfp4)  → 单次 **0.0501 ms** × 61 层 = **3.057 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×7168×2048 (nvfp4)  → 单次 **0.0487 ms** × 61 层 = **2.973 ms** |
| * MoE Communication | 1031.259 | 73.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=2000·topk=8, H=7168, D+C=114,688,000+229,376,000B, intra on bw=48,000,000,000B/s  → 单次 **16.9059 ms** × 61 层 = **1031.259 ms** |
| * MoE Compute | 64.039 | 4.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **1.0498 ms** × 61 层 = **64.039 ms** |
| **总计** | **1402.177** | **100%** | |

> 通信合计:1031.26 ms(73.5%)  — 计算合计:370.92 ms(26.5%)  — 通信/计算 = 2.78×

## ISL=4000, `rtx_pro_5000` (EMPIRICAL), BS=3, TTFT=4781.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1325.436 | 27.7% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=3 s=2000 n=?/n_kv=? h=?  → 单次 **21.5216 ms** × 61 层 = **1312.820 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 6000×2112×7168 (nvfp4)  → 单次 **0.2068 ms** × 61 层 = **12.616 ms** |
| Logits + Other | 0.083 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 86,016,000B  → 单次 **0.0830 ms** × 1 层 = **0.083 ms** |
| * Elementwise / Norm | 24.069 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 344,064,000B  → 单次 **0.3230 ms** × 61 层 = **19.703 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 73,728,000B  → 单次 **0.0716 ms** × 61 层 = **4.366 ms** |
| * GEMM | 49.316 | 1.0% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 6000×4096×7168 (nvfp4)  → 单次 **0.4011 ms** × 61 层 = **24.467 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 6000×2112×7168 (nvfp4)  → 单次 **0.2068 ms** × 61 层 = **12.616 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 6000×7168×2048 (nvfp4)  → 单次 **0.2005 ms** × 61 层 = **12.233 ms** |
| * MoE Communication | 3088.896 | 64.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=6000·topk=8, H=7168, D+C=344,064,000+688,128,000B, intra on bw=48,000,000,000B/s  → 单次 **50.6376 ms** × 61 层 = **3088.896 ms** |
| * MoE Compute | 293.601 | 6.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=48000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **4.8131 ms** × 61 层 = **293.601 ms** |
| **总计** | **4781.401** | **100%** | |

> 通信合计:3088.90 ms(64.6%)  — 计算合计:1692.50 ms(35.4%)  — 通信/计算 = 1.83×

## ISL=4000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=303.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 123.877 | 40.8% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **1.9875 ms** × 61 层 = **121.238 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×2112×7168 (fp8)  → 单次 **0.0433 ms** × 61 层 = **2.639 ms** |
| Logits + Other | 0.014 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.62): mem-op 28,672,000B  → 单次 **0.0137 ms** × 1 层 = **0.014 ms** |
| * Elementwise / Norm | 3.536 | 1.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.75): mem-op 114,688,000B  → 单次 **0.0458 ms** × 61 层 = **2.793 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.6): mem-op 24,576,000B  → 单次 **0.0122 ms** × 61 层 = **0.742 ms** |
| * GEMM | 9.735 | 3.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×7168 (fp8)  → 单次 **0.0742 ms** × 61 层 = **4.527 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×2112×7168 (fp8)  → 单次 **0.0433 ms** × 61 层 = **2.639 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×7168×2048 (fp8)  → 单次 **0.0421 ms** × 61 层 = **2.569 ms** |
| * MoE Communication | 112.181 | 36.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=2000·topk=8, H=7168, D+C=114,688,000+229,376,000B, intra on bw=450,000,000,000B/s  → 单次 **1.8390 ms** × 61 层 = **112.181 ms** |
| * MoE Compute | 54.327 | 17.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.8906 ms** × 61 层 = **54.327 ms** |
| **总计** | **303.669** | **100%** | |

> 通信合计:112.18 ms(36.9%)  — 计算合计:191.49 ms(63.1%)  — 通信/计算 = 0.59×

## ISL=4000, `vera_rubin` (EMPIRICAL), BS=64, TTFT=2833.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 882.924 | 31.2% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=64 s=2000 n=?/n_kv=? h=?  → 单次 **14.3773 ms** × 61 层 = **877.014 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×2112×7168 (nvfp4)  → 单次 **0.0969 ms** × 61 层 = **5.910 ms** |
| Logits + Other | 0.107 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 1,835,008,000B  → 单次 **0.1073 ms** × 1 层 = **0.107 ms** |
| * Elementwise / Norm | 31.257 | 1.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 7,340,032,000B  → 单次 **0.4200 ms** × 61 层 = **25.623 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 1,572,864,000B  → 单次 **0.0924 ms** × 61 层 = **5.634 ms** |
| * GEMM | 23.103 | 0.8% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×4096×7168 (nvfp4)  → 单次 **0.1879 ms** × 61 层 = **11.462 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×2112×7168 (nvfp4)  → 单次 **0.0969 ms** × 61 层 = **5.910 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×7168×2048 (nvfp4)  → 单次 **0.0940 ms** × 61 层 = **5.731 ms** |
| * MoE Communication | 1758.291 | 62.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=7168, D+C=7,340,032,000+14,680,064,000B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **28.8244 ms** × 61 层 = **1758.291 ms** |
| * MoE Compute | 137.546 | 4.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=8192000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **2.2549 ms** × 61 层 = **137.546 ms** |
| **总计** | **2833.229** | **100%** | |

> 通信合计:1758.29 ms(62.1%)  — 计算合计:1074.94 ms(37.9%)  — 通信/计算 = 1.64×

## ISL=4000, `rtx4090` (EMPIRICAL), BS=1, TTFT=2337.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 370.332 | 15.8% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=2000 n=?/n_kv=? h=?  → 单次 **5.9565 ms** × 61 层 = **363.346 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×2112×7168 (fp8)  → 单次 **0.1145 ms** × 61 层 = **6.985 ms** |
| Logits + Other | 0.039 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 28,672,000B  → 单次 **0.0386 ms** × 1 层 = **0.039 ms** |
| * Elementwise / Norm | 10.901 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 114,688,000B  → 单次 **0.1452 ms** × 61 层 = **8.859 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.73): mem-op 24,576,000B  → 单次 **0.0335 ms** × 61 层 = **2.042 ms** |
| * GEMM | 27.307 | 1.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×4096×7168 (fp8)  → 单次 **0.2221 ms** × 61 层 = **13.547 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×2112×7168 (fp8)  → 单次 **0.1145 ms** × 61 层 = **6.985 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2000×7168×2048 (fp8)  → 单次 **0.1110 ms** × 61 层 = **6.774 ms** |
| * MoE Communication | 1766.129 | 75.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=2000·topk=8, H=7168, D+C=114,688,000+229,376,000B, intra on bw=28,000,000,000B/s  → 单次 **28.9529 ms** × 61 层 = **1766.129 ms** |
| * MoE Compute | 162.569 | 7.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **2.6651 ms** × 61 层 = **162.569 ms** |
| **总计** | **2337.276** | **100%** | |

> 通信合计:1766.13 ms(75.6%)  — 计算合计:571.15 ms(24.4%)  — 通信/计算 = 3.09×

## ISL=4000, `rtx_pro_6000` (EMPIRICAL), BS=3, TTFT=4073.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 775.543 | 19.0% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=3 s=2000 n=?/n_kv=? h=?  → 单次 **12.6003 ms** × 61 层 = **768.617 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 6000×2112×7168 (nvfp4)  → 单次 **0.1135 ms** × 61 层 = **6.926 ms** |
| Logits + Other | 0.070 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 86,016,000B  → 单次 **0.0703 ms** × 1 层 = **0.070 ms** |
| * Elementwise / Norm | 20.314 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 344,064,000B  → 单次 **0.2723 ms** × 61 层 = **16.611 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 73,728,000B  → 单次 **0.0607 ms** × 61 层 = **3.703 ms** |
| * GEMM | 27.074 | 0.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 6000×4096×7168 (nvfp4)  → 单次 **0.2202 ms** × 61 层 = **13.432 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 6000×2112×7168 (nvfp4)  → 单次 **0.1135 ms** × 61 层 = **6.926 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 6000×7168×2048 (nvfp4)  → 单次 **0.1101 ms** × 61 层 = **6.716 ms** |
| * MoE Communication | 3088.896 | 75.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=6000·topk=8, H=7168, D+C=344,064,000+688,128,000B, intra on bw=48,000,000,000B/s  → 单次 **50.6376 ms** × 61 层 = **3088.896 ms** |
| * MoE Compute | 161.187 | 4.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=48000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **2.6424 ms** × 61 层 = **161.187 ms** |
| **总计** | **4073.085** | **100%** | |

> 通信合计:3088.90 ms(75.8%)  — 计算合计:984.19 ms(24.2%)  — 通信/计算 = 3.14×

## ISL=32000, `h20` (EMPIRICAL), BS=1, TTFT=29807.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 25514.124 | 85.6% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **416.2185 ms** × 61 层 = **25389.331 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (fp8)  → 单次 **2.0458 ms** × 61 层 = **124.793 ms** |
| Logits + Other | 0.073 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0729 ms** × 1 层 = **0.073 ms** |
| * Elementwise / Norm | 21.086 | 0.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2827 ms** × 61 层 = **17.246 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0629 ms** × 61 层 = **3.839 ms** |
| * GEMM | 487.827 | 1.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×7168 (fp8)  → 单次 **3.9676 ms** × 61 层 = **242.023 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (fp8)  → 单次 **2.0458 ms** × 61 层 = **124.793 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×7168×2048 (fp8)  → 单次 **1.9838 ms** × 61 层 = **121.011 ms** |
| * MoE Communication | 880.365 | 3.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=450,000,000,000B/s  → 单次 **14.4322 ms** × 61 层 = **880.365 ms** |
| * MoE Compute | 2904.272 | 9.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **47.6110 ms** × 61 层 = **2904.272 ms** |
| **总计** | **29807.747** | **100%** | |

> 通信合计:880.37 ms(3.0%)  — 计算合计:28927.38 ms(97.0%)  — 通信/计算 = 0.03×

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=2, TTFT=4400.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3345.736 | 76.0% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=2 s=16000 n=?/n_kv=? h=?  → 单次 **54.7559 ms** × 61 层 = **3340.108 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0923 ms** × 61 层 = **5.629 ms** |
| Logits + Other | 0.075 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 21.604 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 22.003 | 0.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.1790 ms** × 61 层 = **10.916 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0923 ms** × 61 层 = **5.629 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.0895 ms** × 61 层 = **5.458 ms** |
| * MoE Communication | 880.365 | 20.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=900,000,000,000B/s  → 单次 **14.4322 ms** × 61 层 = **880.365 ms** |
| * MoE Compute | 130.997 | 3.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **2.1475 ms** × 61 层 = **130.997 ms** |
| **总计** | **4400.780** | **100%** | |

> 通信合计:880.37 ms(20.0%)  — 计算合计:3520.41 ms(80.0%)  — 通信/计算 = 0.25×

## ISL=32000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=29807.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 25514.124 | 85.6% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **416.2185 ms** × 61 层 = **25389.331 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (fp8)  → 单次 **2.0458 ms** × 61 层 = **124.793 ms** |
| Logits + Other | 0.073 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0729 ms** × 1 层 = **0.073 ms** |
| * Elementwise / Norm | 21.086 | 0.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2827 ms** × 61 层 = **17.246 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0629 ms** × 61 层 = **3.839 ms** |
| * GEMM | 487.827 | 1.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×7168 (fp8)  → 单次 **3.9676 ms** × 61 层 = **242.023 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (fp8)  → 单次 **2.0458 ms** × 61 层 = **124.793 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×7168×2048 (fp8)  → 单次 **1.9838 ms** × 61 层 = **121.011 ms** |
| * MoE Communication | 880.365 | 3.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=450,000,000,000B/s  → 单次 **14.4322 ms** × 61 层 = **880.365 ms** |
| * MoE Compute | 2904.272 | 9.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **47.6110 ms** × 61 层 = **2904.272 ms** |
| **总计** | **29807.747** | **100%** | |

> 通信合计:880.37 ms(3.0%)  — 计算合计:28927.38 ms(97.0%)  — 通信/计算 = 0.03×

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=2, TTFT=4473.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3348.316 | 74.8% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=2 s=16000 n=?/n_kv=? h=?  → 单次 **54.7559 ms** × 61 层 = **3340.108 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1346 ms** × 61 层 = **8.209 ms** |
| Logits + Other | 0.075 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 21.604 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 32.088 | 0.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.2610 ms** × 61 层 = **15.920 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1346 ms** × 61 层 = **8.209 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.1305 ms** × 61 层 = **7.960 ms** |
| * MoE Communication | 880.365 | 19.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=900,000,000,000B/s  → 单次 **14.4322 ms** × 61 层 = **880.365 ms** |
| * MoE Compute | 191.037 | 4.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **3.1317 ms** × 61 层 = **191.037 ms** |
| **总计** | **4473.485** | **100%** | |

> 通信合计:880.37 ms(19.7%)  — 计算合计:3593.12 ms(80.3%)  — 通信/计算 = 0.25×

## ISL=32000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=6329.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3818.080 | 60.3% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **62.2855 ms** × 61 层 = **3799.415 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (fp8)  → 单次 **0.3060 ms** × 61 层 = **18.665 ms** |
| Logits + Other | 0.089 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0886 ms** × 1 层 = **0.089 ms** |
| * Elementwise / Norm | 25.725 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3454 ms** × 61 层 = **21.066 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0764 ms** × 61 层 = **4.658 ms** |
| * GEMM | 72.965 | 1.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×7168 (fp8)  → 单次 **0.5934 ms** × 61 层 = **36.199 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (fp8)  → 单次 **0.3060 ms** × 61 层 = **18.665 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×7168×2048 (fp8)  → 单次 **0.2967 ms** × 61 层 = **18.100 ms** |
| * MoE Communication | 1977.772 | 31.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=200,000,000,000B/s  → 单次 **32.4225 ms** × 61 层 = **1977.772 ms** |
| * MoE Compute | 434.393 | 6.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **7.1212 ms** × 61 层 = **434.393 ms** |
| **总计** | **6329.023** | **100%** | |

> 通信合计:1977.77 ms(31.2%)  — 计算合计:4351.25 ms(68.8%)  — 通信/计算 = 0.45×

## ISL=32000, `gb300` (EMPIRICAL), BS=2, TTFT=4046.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3011.022 | 74.4% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=2 s=16000 n=?/n_kv=? h=?  → 单次 **49.2803 ms** × 61 层 = **3006.097 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0807 ms** × 61 层 = **4.925 ms** |
| Logits + Other | 0.075 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 21.604 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 19.253 | 0.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.1566 ms** × 61 层 = **9.552 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0807 ms** × 61 层 = **4.925 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.0783 ms** × 61 层 = **4.776 ms** |
| * MoE Communication | 880.365 | 21.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **14.4322 ms** × 61 层 = **880.365 ms** |
| * MoE Compute | 114.622 | 2.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **1.8790 ms** × 61 层 = **114.622 ms** |
| **总计** | **4046.941** | **100%** | |

> 通信合计:880.37 ms(21.8%)  — 计算合计:3166.58 ms(78.2%)  — 通信/计算 = 0.28×

## ISL=32000, `gb200` (EMPIRICAL), BS=2, TTFT=4116.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3013.485 | 73.2% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=2 s=16000 n=?/n_kv=? h=?  → 单次 **49.2803 ms** × 61 层 = **3006.097 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1211 ms** × 61 层 = **7.388 ms** |
| Logits + Other | 0.075 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 21.604 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 28.879 | 0.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.2349 ms** × 61 层 = **14.328 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1211 ms** × 61 层 = **7.388 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.1174 ms** × 61 层 = **7.164 ms** |
| * MoE Communication | 880.365 | 21.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **14.4322 ms** × 61 层 = **880.365 ms** |
| * MoE Compute | 171.933 | 4.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **2.8186 ms** × 61 层 = **171.933 ms** |
| **总计** | **4116.341** | **100%** | |

> 通信合计:880.37 ms(21.4%)  — 计算合计:3235.98 ms(78.6%)  — 通信/计算 = 0.27×

## ISL=32000, `rtx4090` (EMPIRICAL), BS=1, TTFT=27158.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11442.613 | 42.1% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **186.6677 ms** × 61 层 = **11386.730 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (fp8)  → 单次 **0.9161 ms** × 61 层 = **55.883 ms** |
| Logits + Other | 0.287 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.2874 ms** × 1 层 = **0.287 ms** |
| * Elementwise / Norm | 84.643 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **1.1408 ms** × 61 层 = **69.587 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2468 ms** × 61 层 = **15.055 ms** |
| * GEMM | 218.452 | 0.8% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×7168 (fp8)  → 单次 **1.7767 ms** × 61 层 = **108.379 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (fp8)  → 单次 **0.9161 ms** × 61 层 = **55.883 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×7168×2048 (fp8)  → 单次 **0.8884 ms** × 61 层 = **54.190 ms** |
| * MoE Communication | 14111.955 | 52.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=28,000,000,000B/s  → 单次 **231.3435 ms** × 61 层 = **14111.955 ms** |
| * MoE Compute | 1300.552 | 4.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **21.3205 ms** × 61 层 = **1300.552 ms** |
| **总计** | **27158.503** | **100%** | |

> 通信合计:14111.96 ms(52.0%)  — 计算合计:13046.55 ms(48.0%)  — 通信/计算 = 1.08×

## ISL=32000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=5231.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3818.089 | 73.0% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **62.2855 ms** × 61 层 = **3799.415 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (fp8)  → 单次 **0.3061 ms** × 61 层 = **18.675 ms** |
| Logits + Other | 0.089 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0886 ms** × 1 层 = **0.089 ms** |
| * Elementwise / Norm | 25.725 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.3454 ms** × 61 层 = **21.066 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 196,608,000B  → 单次 **0.0764 ms** × 61 层 = **4.658 ms** |
| * GEMM | 73.001 | 1.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×7168 (fp8)  → 单次 **0.5937 ms** × 61 层 = **36.218 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (fp8)  → 单次 **0.3061 ms** × 61 层 = **18.675 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×7168×2048 (fp8)  → 单次 **0.2969 ms** × 61 层 = **18.109 ms** |
| * MoE Communication | 880.365 | 16.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=450,000,000,000B/s  → 单次 **14.4322 ms** × 61 层 = **880.365 ms** |
| * MoE Compute | 434.613 | 8.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **7.1248 ms** × 61 层 = **434.613 ms** |
| **总计** | **5231.882** | **100%** | |

> 通信合计:880.37 ms(16.8%)  — 计算合计:4351.52 ms(83.2%)  — 通信/计算 = 0.20×

## ISL=32000, `mi308x` (EMPIRICAL), BS=1, TTFT=22164.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 18601.430 | 83.9% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **303.4500 ms** × 61 层 = **18510.448 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (fp8)  → 单次 **1.4915 ms** × 61 层 = **90.982 ms** |
| Logits + Other | 0.057 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 229,376,000B  → 单次 **0.0571 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 16.394 | 0.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2194 ms** × 61 层 = **13.383 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.75): mem-op 196,608,000B  → 单次 **0.0494 ms** × 61 层 = **3.012 ms** |
| * GEMM | 355.657 | 1.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×7168 (fp8)  → 单次 **2.8926 ms** × 61 层 = **176.450 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (fp8)  → 单次 **1.4915 ms** × 61 层 = **90.982 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×7168×2048 (fp8)  → 单次 **1.4463 ms** × 61 层 = **88.225 ms** |
| * MoE Communication | 1073.251 | 4.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=4.480e+11B/s  → 单次 **17.5943 ms** × 61 层 = **1073.251 ms** |
| * MoE Compute | 2117.400 | 9.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **34.7115 ms** × 61 层 = **2117.400 ms** |
| **总计** | **22164.191** | **100%** | |

> 通信合计:1073.25 ms(4.8%)  — 计算合计:21090.94 ms(95.2%)  — 通信/计算 = 0.05×

## ISL=32000, `l20` (EMPIRICAL), BS=1, TTFT=33804.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15799.541 | 46.7% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **257.7420 ms** × 61 层 = **15722.264 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (fp8)  → 单次 **1.2668 ms** × 61 层 = **77.278 ms** |
| Logits + Other | 0.335 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.3349 ms** × 1 层 = **0.335 ms** |
| * Elementwise / Norm | 98.689 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **1.3304 ms** × 61 层 = **81.155 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2874 ms** × 61 层 = **17.534 ms** |
| * GEMM | 302.085 | 0.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×7168 (fp8)  → 单次 **2.4569 ms** × 61 层 = **149.872 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (fp8)  → 单次 **1.2668 ms** × 61 层 = **77.278 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×7168×2048 (fp8)  → 单次 **1.2285 ms** × 61 层 = **74.936 ms** |
| * MoE Communication | 15805.097 | 46.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=25,000,000,000B/s  → 单次 **259.1000 ms** × 61 层 = **15805.097 ms** |
| * MoE Compute | 1798.461 | 5.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **29.4830 ms** × 61 层 = **1798.461 ms** |
| **总计** | **33804.209** | **100%** | |

> 通信合计:15805.10 ms(46.8%)  — 计算合计:17999.11 ms(53.2%)  — 通信/计算 = 0.88×

## ISL=32000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=27158.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11442.613 | 42.1% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **186.6677 ms** × 61 层 = **11386.730 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (fp8)  → 单次 **0.9161 ms** × 61 层 = **55.883 ms** |
| Logits + Other | 0.287 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.2874 ms** × 1 层 = **0.287 ms** |
| * Elementwise / Norm | 84.643 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **1.1408 ms** × 61 层 = **69.587 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.2468 ms** × 61 层 = **15.055 ms** |
| * GEMM | 218.452 | 0.8% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×7168 (fp8)  → 单次 **1.7767 ms** × 61 层 = **108.379 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (fp8)  → 单次 **0.9161 ms** × 61 层 = **55.883 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×7168×2048 (fp8)  → 单次 **0.8884 ms** × 61 层 = **54.190 ms** |
| * MoE Communication | 14111.955 | 52.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=28,000,000,000B/s  → 单次 **231.3435 ms** × 61 层 = **14111.955 ms** |
| * MoE Compute | 1300.552 | 4.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **21.3205 ms** × 61 层 = **1300.552 ms** |
| **总计** | **27158.503** | **100%** | |

> 通信合计:14111.96 ms(52.0%)  — 计算合计:13046.55 ms(48.0%)  — 通信/计算 = 1.08×

## ISL=32000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=16836.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8047.574 | 47.8% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **131.6247 ms** × 61 层 = **8029.105 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.3028 ms** × 61 层 = **18.469 ms** |
| Logits + Other | 0.183 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.1825 ms** × 1 层 = **0.183 ms** |
| * Elementwise / Norm | 53.560 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.7211 ms** × 61 层 = **43.990 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1569 ms** × 61 层 = **9.570 ms** |
| * GEMM | 72.198 | 0.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×7168 (nvfp4)  → 单次 **0.5872 ms** × 61 层 = **35.819 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.3028 ms** × 61 层 = **18.469 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×7168×2048 (nvfp4)  → 单次 **0.2936 ms** × 61 层 = **17.910 ms** |
| * MoE Communication | 8232.991 | 48.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=48,000,000,000B/s  → 单次 **134.9671 ms** × 61 层 = **8232.991 ms** |
| * MoE Compute | 429.832 | 2.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **7.0464 ms** × 61 层 = **429.832 ms** |
| **总计** | **16836.338** | **100%** | |

> 通信合计:8232.99 ms(48.9%)  — 计算合计:8603.35 ms(51.1%)  — 通信/计算 = 0.96×

## ISL=32000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=12746.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8864.548 | 69.5% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **144.9420 ms** × 61 层 = **8841.461 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.3785 ms** × 61 层 = **23.087 ms** |
| Logits + Other | 0.182 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.1822 ms** × 1 层 = **0.182 ms** |
| * Elementwise / Norm | 53.460 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.7198 ms** × 61 层 = **43.908 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1566 ms** × 61 层 = **9.553 ms** |
| * GEMM | 90.248 | 0.7% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×7168 (nvfp4)  → 单次 **0.7340 ms** × 61 层 = **44.774 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.3785 ms** × 61 层 = **23.087 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×7168×2048 (nvfp4)  → 单次 **0.3670 ms** × 61 层 = **22.387 ms** |
| * MoE Communication | 3200.597 | 25.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=1.500e+11B/s  → 单次 **52.4688 ms** × 61 层 = **3200.597 ms** |
| * MoE Compute | 537.290 | 4.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=64000·topk=8, H=7168, I=2048, E=256/EP=4  → 单次 **8.8080 ms** × 61 层 = **537.290 ms** |
| **总计** | **12746.326** | **100%** | |

> 通信合计:3200.60 ms(25.1%)  — 计算合计:9545.73 ms(74.9%)  — 通信/计算 = 0.34×

## ISL=32000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=5224.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3818.089 | 73.1% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **62.2855 ms** × 61 层 = **3799.415 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (fp8)  → 单次 **0.3061 ms** × 61 层 = **18.675 ms** |
| Logits + Other | 0.063 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 229,376,000B  → 单次 **0.0627 ms** × 1 层 = **0.063 ms** |
| * Elementwise / Norm | 18.064 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2419 ms** × 61 层 = **14.758 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0542 ms** × 61 层 = **3.306 ms** |
| * GEMM | 73.001 | 1.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×7168 (fp8)  → 单次 **0.5937 ms** × 61 层 = **36.218 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (fp8)  → 单次 **0.3061 ms** × 61 层 = **18.675 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×7168×2048 (fp8)  → 单次 **0.2969 ms** × 61 层 = **18.109 ms** |
| * MoE Communication | 880.365 | 16.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=450,000,000,000B/s  → 单次 **14.4322 ms** × 61 层 = **880.365 ms** |
| * MoE Compute | 434.613 | 8.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **7.1248 ms** × 61 层 = **434.613 ms** |
| **总计** | **5224.196** | **100%** | |

> 通信合计:880.37 ms(16.9%)  — 计算合计:4343.83 ms(83.1%)  — 通信/计算 = 0.20×

## ISL=32000, `rtx5090` (EMPIRICAL), BS=1, TTFT=17869.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8990.083 | 50.3% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **147.0175 ms** × 61 层 = **8968.069 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.3609 ms** × 61 层 = **22.014 ms** |
| Logits + Other | 0.162 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.1623 ms** × 1 层 = **0.162 ms** |
| * Elementwise / Norm | 47.561 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.6402 ms** × 61 层 = **39.049 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 196,608,000B  → 单次 **0.1395 ms** × 61 层 = **8.512 ms** |
| * GEMM | 86.053 | 0.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×7168 (nvfp4)  → 单次 **0.6999 ms** × 61 层 = **42.693 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.3609 ms** × 61 层 = **22.014 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×7168×2048 (nvfp4)  → 单次 **0.3499 ms** × 61 层 = **21.346 ms** |
| * MoE Communication | 8232.991 | 46.1% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=48,000,000,000B/s  → 单次 **134.9671 ms** × 61 层 = **8232.991 ms** |
| * MoE Compute | 512.315 | 2.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **8.3986 ms** × 61 层 = **512.315 ms** |
| **总计** | **17869.165** | **100%** | |

> 通信合计:8232.99 ms(46.1%)  — 计算合计:9636.17 ms(53.9%)  — 通信/计算 = 0.85×

## ISL=32000, `mi355x` (EMPIRICAL), BS=1, TTFT=2502.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1496.804 | 59.8% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **24.4776 ms** × 61 层 = **1493.134 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.0602 ms** × 61 层 = **3.670 ms** |
| Logits + Other | 0.039 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 229,376,000B  → 单次 **0.0388 ms** × 1 层 = **0.039 ms** |
| * Elementwise / Norm | 10.985 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 61 层 = **8.928 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.73): mem-op 196,608,000B  → 单次 **0.0337 ms** × 61 层 = **2.057 ms** |
| * GEMM | 14.345 | 0.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×7168 (nvfp4)  → 单次 **0.1167 ms** × 61 层 = **7.117 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.0602 ms** × 61 层 = **3.670 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×7168×2048 (nvfp4)  → 单次 **0.0583 ms** × 61 层 = **3.558 ms** |
| * MoE Communication | 894.949 | 35.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=5.375e+11B/s  → 单次 **14.6713 ms** × 61 层 = **894.949 ms** |
| * MoE Compute | 85.403 | 3.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **1.4000 ms** × 61 层 = **85.403 ms** |
| **总计** | **2502.524** | **100%** | |

> 通信合计:894.95 ms(35.8%)  — 计算合计:1607.58 ms(64.2%)  — 通信/计算 = 0.56×

## ISL=32000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=22958.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13747.587 | 59.9% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=16000 n=?/n_kv=? h=?  → 单次 **224.8188 ms** × 61 层 = **13713.945 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.5515 ms** × 61 层 = **33.642 ms** |
| Logits + Other | 0.216 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 229,376,000B  → 单次 **0.2163 ms** × 1 层 = **0.216 ms** |
| * Elementwise / Norm | 63.574 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 917,504,000B  → 单次 **0.8563 ms** × 61 层 = **52.236 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 196,608,000B  → 单次 **0.1859 ms** × 61 层 = **11.337 ms** |
| * GEMM | 131.509 | 0.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×4096×7168 (nvfp4)  → 单次 **1.0696 ms** × 61 层 = **65.245 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×2112×7168 (nvfp4)  → 单次 **0.5515 ms** × 61 层 = **33.642 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 16000×7168×2048 (nvfp4)  → 单次 **0.5348 ms** × 61 层 = **32.622 ms** |
| * MoE Communication | 8232.991 | 35.9% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=16000·topk=8, H=7168, D+C=917,504,000+1,835,008,000B, intra on bw=48,000,000,000B/s  → 单次 **134.9671 ms** × 61 层 = **8232.991 ms** |
| * MoE Compute | 782.937 | 3.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **12.8350 ms** × 61 层 = **782.937 ms** |
| **总计** | **22958.813** | **100%** | |

> 通信合计:8232.99 ms(35.9%)  — 计算合计:14725.82 ms(64.1%)  — 通信/计算 = 0.56×

## ISL=32000, `vera_rubin` (EMPIRICAL), BS=7, TTFT=4718.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3011.268 | 63.8% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=7 s=16000 n=?/n_kv=? h=?  → 单次 **49.2803 ms** × 61 层 = **3006.097 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112000×2112×7168 (nvfp4)  → 单次 **0.0848 ms** × 61 层 = **5.171 ms** |
| Logits + Other | 0.094 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 1,605,632,000B  → 单次 **0.0942 ms** × 1 层 = **0.094 ms** |
| * Elementwise / Norm | 27.396 | 0.6% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 6,422,528,000B  → 单次 **0.3679 ms** × 61 层 = **22.443 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 1,376,256,000B  → 单次 **0.0812 ms** × 61 层 = **4.953 ms** |
| * GEMM | 20.216 | 0.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112000×4096×7168 (nvfp4)  → 单次 **0.1644 ms** × 61 层 = **10.029 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112000×2112×7168 (nvfp4)  → 单次 **0.0848 ms** × 61 层 = **5.171 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 112000×7168×2048 (nvfp4)  → 单次 **0.0822 ms** × 61 层 = **5.015 ms** |
| * MoE Communication | 1538.809 | 32.6% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=112000·topk=8, H=7168, D+C=6,422,528,000+12,845,056,000B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **25.2264 ms** × 61 层 = **1538.809 ms** |
| * MoE Compute | 120.353 | 2.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=7168000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **1.9730 ms** × 61 层 = **120.353 ms** |
| **总计** | **4718.136** | **100%** | |

> 通信合计:1538.81 ms(32.6%)  — 计算合计:3179.33 ms(67.4%)  — 通信/计算 = 0.48×

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=1, TTFT=7316.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6191.122 | 84.6% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **101.3592 ms** × 61 层 = **6182.914 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1346 ms** × 61 层 = **8.209 ms** |
| Logits + Other | 0.075 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 21.604 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 32.088 | 0.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.2610 ms** × 61 层 = **15.920 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1346 ms** × 61 层 = **8.209 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.1305 ms** × 61 层 = **7.960 ms** |
| * MoE Communication | 880.365 | 12.0% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=900,000,000,000B/s  → 单次 **14.4322 ms** × 61 层 = **880.365 ms** |
| * MoE Compute | 191.037 | 2.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **3.1317 ms** × 61 层 = **191.037 ms** |
| **总计** | **7316.291** | **100%** | |

> 通信合计:880.37 ms(12.0%)  — 计算合计:6435.93 ms(88.0%)  — 通信/计算 = 0.14×

## ISL=64000, `h20` (EMPIRICAL), BS=1, TTFT=102831.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 94246.584 | 91.7% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **1540.9344 ms** × 61 层 = **93996.998 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **4.0916 ms** × 61 层 = **249.586 ms** |
| Logits + Other | 0.143 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1429 ms** × 1 层 = **0.143 ms** |
| * Elementwise / Norm | 41.806 | 0.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.5625 ms** × 61 层 = **34.310 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 61 层 = **7.496 ms** |
| * GEMM | 975.654 | 0.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **7.9352 ms** × 61 层 = **484.045 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **4.0916 ms** × 61 层 = **249.586 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **3.9676 ms** × 61 层 = **242.023 ms** |
| * MoE Communication | 1758.291 | 1.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=450,000,000,000B/s  → 单次 **28.8244 ms** × 61 层 = **1758.291 ms** |
| * MoE Compute | 5808.544 | 5.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **95.2220 ms** × 61 层 = **5808.544 ms** |
| **总计** | **102831.021** | **100%** | |

> 通信合计:1758.29 ms(1.7%)  — 计算合计:101072.73 ms(98.3%)  — 通信/计算 = 0.02×

## ISL=64000, `h20_96gb` (EMPIRICAL), BS=1, TTFT=102831.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 94246.584 | 91.7% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **1540.9344 ms** × 61 层 = **93996.998 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **4.0916 ms** × 61 层 = **249.586 ms** |
| Logits + Other | 0.143 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1429 ms** × 1 层 = **0.143 ms** |
| * Elementwise / Norm | 41.806 | 0.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.5625 ms** × 61 层 = **34.310 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 61 层 = **7.496 ms** |
| * GEMM | 975.654 | 0.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **7.9352 ms** × 61 层 = **484.045 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **4.0916 ms** × 61 层 = **249.586 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **3.9676 ms** × 61 层 = **242.023 ms** |
| * MoE Communication | 1758.291 | 1.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=450,000,000,000B/s  → 单次 **28.8244 ms** × 61 层 = **1758.291 ms** |
| * MoE Compute | 5808.544 | 5.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **95.2220 ms** × 61 层 = **5808.544 ms** |
| **总计** | **102831.021** | **100%** | |

> 通信合计:1758.29 ms(1.7%)  — 计算合计:101072.73 ms(98.3%)  — 通信/计算 = 0.02×

## ISL=64000, `h200_sxm` (EMPIRICAL), BS=1, TTFT=16913.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14103.634 | 83.4% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **230.5948 ms** × 61 层 = **14066.285 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **0.6123 ms** × 61 层 = **37.350 ms** |
| Logits + Other | 0.122 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1225 ms** × 1 层 = **0.122 ms** |
| * Elementwise / Norm | 35.762 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.4809 ms** × 61 层 = **29.333 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1054 ms** × 61 层 = **6.429 ms** |
| * GEMM | 146.003 | 0.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **1.1875 ms** × 61 层 = **72.436 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **0.6123 ms** × 61 层 = **37.350 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **0.5937 ms** × 61 层 = **36.218 ms** |
| * MoE Communication | 1758.291 | 10.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=450,000,000,000B/s  → 单次 **28.8244 ms** × 61 层 = **1758.291 ms** |
| * MoE Compute | 869.226 | 5.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **14.2496 ms** × 61 层 = **869.226 ms** |
| **总计** | **16913.039** | **100%** | |

> 通信合计:1758.29 ms(10.4%)  — 计算合计:15154.75 ms(89.6%)  — 通信/计算 = 0.12×

## ISL=64000, `h100_sxm` (EMPIRICAL), BS=1, TTFT=16928.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14103.634 | 83.3% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **230.5948 ms** × 61 层 = **14066.285 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **0.6123 ms** × 61 层 = **37.350 ms** |
| Logits + Other | 0.174 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.1742 ms** × 1 层 = **0.174 ms** |
| * Elementwise / Norm | 51.083 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6877 ms** × 61 层 = **41.950 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1497 ms** × 61 层 = **9.133 ms** |
| * GEMM | 146.003 | 0.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **1.1875 ms** × 61 层 = **72.436 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **0.6123 ms** × 61 层 = **37.350 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **0.5937 ms** × 61 层 = **36.218 ms** |
| * MoE Communication | 1758.291 | 10.4% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=450,000,000,000B/s  → 单次 **28.8244 ms** × 61 层 = **1758.291 ms** |
| * MoE Compute | 869.226 | 5.1% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **14.2496 ms** × 61 层 = **869.226 ms** |
| **总计** | **16928.411** | **100%** | |

> 通信合计:1758.29 ms(10.4%)  — 计算合计:15170.12 ms(89.6%)  — 通信/计算 = 0.12×

## ISL=64000, `gb300` (EMPIRICAL), BS=1, TTFT=6605.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5569.547 | 84.3% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **91.2233 ms** × 61 层 = **5564.622 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0807 ms** × 61 层 = **4.925 ms** |
| Logits + Other | 0.075 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 21.604 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 19.253 | 0.3% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.1566 ms** × 61 层 = **9.552 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0807 ms** × 61 层 = **4.925 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.0783 ms** × 61 层 = **4.776 ms** |
| * MoE Communication | 880.365 | 13.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **14.4322 ms** × 61 层 = **880.365 ms** |
| * MoE Compute | 114.622 | 1.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **1.8790 ms** × 61 层 = **114.622 ms** |
| **总计** | **6605.466** | **100%** | |

> 通信合计:880.37 ms(13.3%)  — 计算合计:5725.10 ms(86.7%)  — 通信/计算 = 0.15×

## ISL=64000, `h800_sxm` (EMPIRICAL), BS=1, TTFT=19122.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14103.615 | 73.8% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **230.5948 ms** × 61 层 = **14066.285 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **0.6120 ms** × 61 层 = **37.331 ms** |
| Logits + Other | 0.174 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.1742 ms** × 1 层 = **0.174 ms** |
| * Elementwise / Norm | 51.083 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.6877 ms** × 61 层 = **41.950 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1497 ms** × 61 层 = **9.133 ms** |
| * GEMM | 145.929 | 0.8% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **1.1869 ms** × 61 层 = **72.399 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **0.6120 ms** × 61 层 = **37.331 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **0.5934 ms** × 61 层 = **36.199 ms** |
| * MoE Communication | 3953.104 | 20.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=200,000,000,000B/s  → 单次 **64.8050 ms** × 61 层 = **3953.104 ms** |
| * MoE Compute | 868.787 | 4.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **14.2424 ms** × 61 层 = **868.787 ms** |
| **总计** | **19122.693** | **100%** | |

> 通信合计:3953.10 ms(20.7%)  — 计算合计:15169.59 ms(79.3%)  — 通信/计算 = 0.26×

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=1, TTFT=7243.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6188.542 | 85.4% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **101.3592 ms** × 61 层 = **6182.914 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0923 ms** × 61 层 = **5.629 ms** |
| Logits + Other | 0.075 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 21.604 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 22.003 | 0.3% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.1790 ms** × 61 层 = **10.916 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0923 ms** × 61 层 = **5.629 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.0895 ms** × 61 层 = **5.458 ms** |
| * MoE Communication | 880.365 | 12.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=900,000,000,000B/s  → 单次 **14.4322 ms** × 61 层 = **880.365 ms** |
| * MoE Compute | 130.997 | 1.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **2.1475 ms** × 61 层 = **130.997 ms** |
| **总计** | **7243.586** | **100%** | |

> 通信合计:880.37 ms(12.2%)  — 计算合计:6363.22 ms(87.8%)  — 通信/计算 = 0.14×

## ISL=64000, `rtx4090_48gb` (EMPIRICAL), BS=1, TTFT=73697.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 42267.995 | 57.4% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **691.0857 ms** × 61 层 = **42156.229 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **1.8322 ms** × 61 层 = **111.766 ms** |
| Logits + Other | 0.572 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 458,752,000B  → 单次 **0.5719 ms** × 1 层 = **0.572 ms** |
| * Elementwise / Norm | 168.920 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **2.2786 ms** × 61 层 = **138.992 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 61 层 = **29.928 ms** |
| * GEMM | 436.904 | 0.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **3.5534 ms** × 61 层 = **216.759 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **1.8322 ms** × 61 层 = **111.766 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **1.7767 ms** × 61 层 = **108.379 ms** |
| * MoE Communication | 28221.471 | 38.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=28,000,000,000B/s  → 单次 **462.6471 ms** × 61 层 = **28221.471 ms** |
| * MoE Compute | 2601.103 | 3.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **42.6410 ms** × 61 层 = **2601.103 ms** |
| **总计** | **73696.965** | **100%** | |

> 通信合计:28221.47 ms(38.3%)  — 计算合计:45475.49 ms(61.7%)  — 通信/计算 = 0.62×

## ISL=64000, `ascend_950pr` (EMPIRICAL), BS=1, TTFT=40540.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 32779.246 | 80.9% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **536.6077 ms** × 61 层 = **32733.072 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.7569 ms** × 61 层 = **46.173 ms** |
| Logits + Other | 0.361 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.3614 ms** × 1 层 = **0.361 ms** |
| * Elementwise / Norm | 106.555 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.4366 ms** × 61 层 = **87.633 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3102 ms** × 61 层 = **18.922 ms** |
| * GEMM | 180.496 | 0.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.4680 ms** × 61 层 = **89.548 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.7569 ms** × 61 层 = **46.173 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.7340 ms** × 61 层 = **44.774 ms** |
| * MoE Communication | 6398.754 | 15.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=1.500e+11B/s  → 单次 **104.8976 ms** × 61 层 = **6398.754 ms** |
| * MoE Compute | 1074.581 | 2.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=128000·topk=8, H=7168, I=2048, E=256/EP=4  → 单次 **17.6161 ms** × 61 层 = **1074.581 ms** |
| **总计** | **40539.992** | **100%** | |

> 通信合计:6398.75 ms(15.8%)  — 计算合计:34141.24 ms(84.2%)  — 通信/计算 = 0.19×

## ISL=64000, `rtx4090` (EMPIRICAL), BS=1, TTFT=73697.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 42267.995 | 57.4% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **691.0857 ms** × 61 层 = **42156.229 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **1.8322 ms** × 61 层 = **111.766 ms** |
| Logits + Other | 0.572 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 458,752,000B  → 单次 **0.5719 ms** × 1 层 = **0.572 ms** |
| * Elementwise / Norm | 168.920 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **2.2786 ms** × 61 层 = **138.992 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.4906 ms** × 61 层 = **29.928 ms** |
| * GEMM | 436.904 | 0.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **3.5534 ms** × 61 层 = **216.759 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **1.8322 ms** × 61 层 = **111.766 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **1.7767 ms** × 61 层 = **108.379 ms** |
| * MoE Communication | 28221.471 | 38.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=28,000,000,000B/s  → 单次 **462.6471 ms** × 61 层 = **28221.471 ms** |
| * MoE Compute | 2601.103 | 3.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **42.6410 ms** × 61 层 = **2601.103 ms** |
| **总计** | **73696.965** | **100%** | |

> 通信合计:28221.47 ms(38.3%)  — 计算合计:45475.49 ms(61.7%)  — 通信/计算 = 0.62×

## ISL=64000, `gb200` (EMPIRICAL), BS=1, TTFT=6674.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5572.010 | 83.5% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **91.2233 ms** × 61 层 = **5564.622 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1211 ms** × 61 层 = **7.388 ms** |
| Logits + Other | 0.075 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 21.604 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 28.879 | 0.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.2349 ms** × 61 层 = **14.328 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1211 ms** × 61 层 = **7.388 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.1174 ms** × 61 层 = **7.164 ms** |
| * MoE Communication | 880.365 | 13.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **14.4322 ms** × 61 层 = **880.365 ms** |
| * MoE Compute | 171.933 | 2.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **2.8186 ms** × 61 层 = **171.933 ms** |
| **总计** | **6674.866** | **100%** | |

> 通信合计:880.37 ms(13.2%)  — 计算合计:5794.50 ms(86.8%)  — 通信/计算 = 0.15×

## ISL=64000, `l20` (EMPIRICAL), BS=1, TTFT=94368.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 58361.901 | 61.8% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **954.2188 ms** × 61 层 = **58207.346 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **2.5337 ms** × 61 层 = **154.555 ms** |
| Logits + Other | 0.667 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 458,752,000B  → 单次 **0.6667 ms** × 1 层 = **0.667 ms** |
| * Elementwise / Norm | 197.012 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **2.6578 ms** × 61 层 = **162.127 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 393,216,000B  → 单次 **0.5719 ms** × 61 层 = **34.885 ms** |
| * GEMM | 604.171 | 0.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **4.9138 ms** × 61 层 = **299.744 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **2.5337 ms** × 61 层 = **154.555 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **2.4569 ms** × 61 层 = **149.872 ms** |
| * MoE Communication | 31607.754 | 33.5% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=25,000,000,000B/s  → 单次 **518.1599 ms** × 61 层 = **31607.754 ms** |
| * MoE Compute | 3596.923 | 3.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **58.9659 ms** × 61 层 = **3596.923 ms** |
| **总计** | **94368.427** | **100%** | |

> 通信合计:31607.75 ms(33.5%)  — 计算合计:62760.67 ms(66.5%)  — 通信/计算 = 0.50×

## ISL=64000, `mi308x` (EMPIRICAL), BS=1, TTFT=75834.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 68711.795 | 90.6% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **1123.4398 ms** × 61 层 = **68529.831 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **2.9830 ms** × 61 层 = **181.964 ms** |
| Logits + Other | 0.111 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1112 ms** × 1 层 = **0.111 ms** |
| * Elementwise / Norm | 32.423 | 0.0% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.4358 ms** × 61 层 = **26.583 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 393,216,000B  → 单次 **0.0957 ms** × 61 层 = **5.840 ms** |
| * GEMM | 711.314 | 0.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **5.7852 ms** × 61 层 = **352.900 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **2.9830 ms** × 61 层 = **181.964 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **2.8926 ms** × 61 层 = **176.450 ms** |
| * MoE Communication | 2144.063 | 2.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=4.480e+11B/s  → 单次 **35.1486 ms** × 61 层 = **2144.063 ms** |
| * MoE Compute | 4234.801 | 5.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **69.4230 ms** × 61 层 = **4234.801 ms** |
| **总计** | **75834.507** | **100%** | |

> 通信合计:2144.06 ms(2.8%)  — 计算合计:73690.44 ms(97.2%)  — 通信/计算 = 0.03×

## ISL=64000, `mi355x` (EMPIRICAL), BS=1, TTFT=7543.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5535.256 | 73.4% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **90.6216 ms** × 61 层 = **5527.917 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1203 ms** × 61 层 = **7.339 ms** |
| Logits + Other | 0.075 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 21.604 | 0.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 28.690 | 0.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.2333 ms** × 61 层 = **14.234 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1203 ms** × 61 层 = **7.339 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.1167 ms** × 61 层 = **7.117 ms** |
| * MoE Communication | 1787.458 | 23.7% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=5.375e+11B/s  → 单次 **29.3026 ms** × 61 层 = **1787.458 ms** |
| * MoE Compute | 170.806 | 2.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **2.8001 ms** × 61 层 = **170.806 ms** |
| **总计** | **7543.888** | **100%** | |

> 通信合计:1787.46 ms(23.7%)  — 计算合计:5756.43 ms(76.3%)  — 通信/计算 = 0.31×

## ISL=64000, `rtx_pro_6000` (EMPIRICAL), BS=1, TTFT=47337.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29762.485 | 62.9% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **487.3040 ms** × 61 层 = **29725.546 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.6056 ms** × 61 层 = **36.939 ms** |
| Logits + Other | 0.362 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.3621 ms** × 1 层 = **0.362 ms** |
| * Elementwise / Norm | 106.754 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.4393 ms** × 61 层 = **87.797 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3108 ms** × 61 层 = **18.957 ms** |
| * GEMM | 144.397 | 0.3% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.1744 ms** × 61 层 = **71.639 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.6056 ms** × 61 层 = **36.939 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.5872 ms** × 61 层 = **35.819 ms** |
| * MoE Communication | 16463.541 | 34.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=48,000,000,000B/s  → 单次 **269.8941 ms** × 61 层 = **16463.541 ms** |
| * MoE Compute | 859.665 | 1.8% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **14.0929 ms** × 61 层 = **859.665 ms** |
| **总计** | **47337.204** | **100%** | |

> 通信合计:16463.54 ms(34.8%)  — 计算合计:30873.66 ms(65.2%)  — 通信/计算 = 0.53×

## ISL=64000, `rtx5090` (EMPIRICAL), BS=1, TTFT=51001.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 33245.831 | 65.2% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **544.2919 ms** × 61 层 = **33201.803 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.7218 ms** × 61 层 = **44.027 ms** |
| Logits + Other | 0.322 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.3216 ms** × 1 层 = **0.322 ms** |
| * Elementwise / Norm | 94.756 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.2773 ms** × 61 层 = **77.916 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.2761 ms** × 61 层 = **16.840 ms** |
| * GEMM | 172.106 | 0.3% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **1.3998 ms** × 61 层 = **85.386 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.7218 ms** × 61 层 = **44.027 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.6999 ms** × 61 层 = **42.693 ms** |
| * MoE Communication | 16463.541 | 32.3% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=48,000,000,000B/s  → 单次 **269.8941 ms** × 61 层 = **16463.541 ms** |
| * MoE Compute | 1024.630 | 2.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **16.7972 ms** × 61 层 = **1024.630 ms** |
| **总计** | **51001.185** | **100%** | |

> 通信合计:16463.54 ms(32.3%)  — 计算合计:34537.64 ms(67.7%)  — 通信/计算 = 0.48×

## ISL=64000, `vera_rubin` (EMPIRICAL), BS=2, TTFT=4160.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3183.044 | 76.5% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=2 s=32000 n=?/n_kv=? h=?  → 单次 **52.1276 ms** × 61 层 = **3179.784 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.0534 ms** × 61 层 = **3.260 ms** |
| Logits + Other | 0.055 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 917,504,000B  → 单次 **0.0551 ms** × 1 层 = **0.055 ms** |
| * Elementwise / Norm | 15.812 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 3,670,016,000B  → 单次 **0.2115 ms** × 61 层 = **12.903 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.75): mem-op 786,432,000B  → 单次 **0.0477 ms** × 61 层 = **2.909 ms** |
| * GEMM | 12.162 | 0.3% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.0940 ms** × 61 层 = **5.731 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.0534 ms** × 61 层 = **3.260 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.0520 ms** × 61 层 = **3.171 ms** |
| * MoE Communication | 880.365 | 21.2% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=7168, D+C=3,670,016,000+7,340,032,000B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **14.4322 ms** × 61 层 = **880.365 ms** |
| * MoE Compute | 68.773 | 1.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **1.1274 ms** × 61 层 = **68.773 ms** |
| **总计** | **4160.211** | **100%** | |

> 通信合计:880.37 ms(21.2%)  — 计算合计:3279.85 ms(78.8%)  — 通信/计算 = 0.27×

## ISL=64000, `rtx_pro_5000` (EMPIRICAL), BS=1, TTFT=69259.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 50839.385 | 73.4% | `context_attention` (query_wideep_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **832.3295 ms** × 61 层 = **50772.101 ms**<br>`context_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **1.1030 ms** × 61 层 = **67.284 ms** |
| Logits + Other | 0.430 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 458,752,000B  → 单次 **0.4297 ms** × 1 层 = **0.430 ms** |
| * Elementwise / Norm | 126.781 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **1.7097 ms** × 61 层 = **104.290 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 393,216,000B  → 单次 **0.3687 ms** × 61 层 = **22.492 ms** |
| * GEMM | 263.018 | 0.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **2.1392 ms** × 61 层 = **130.489 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **1.1030 ms** × 61 层 = **67.284 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **1.0696 ms** × 61 层 = **65.245 ms** |
| * MoE Communication | 16463.541 | 23.8% | `context_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=32000·topk=8, H=7168, D+C=1,835,008,000+3,670,016,000B, intra on bw=48,000,000,000B/s  → 单次 **269.8941 ms** × 61 层 = **16463.541 ms** |
| * MoE Compute | 1565.873 | 2.3% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **25.6701 ms** × 61 层 = **1565.873 ms** |
| **总计** | **69259.028** | **100%** | |

> 通信合计:16463.54 ms(23.8%)  — 计算合计:52795.49 ms(76.2%)  — 通信/计算 = 0.31×

## 通信 vs 计算汇总


**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 110.96 | 6.2% | 1679.73 | 93.8% | 0.07× |
| 32000 | 440.18 | 2.4% | 18063.74 | 97.6% | 0.02× |
| 64000 | 879.15 | 1.4% | 62058.49 | 98.6% | 0.01× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 275.57 | 6.2% | 4199.33 | 93.8% | 0.07× |
| 32000 | 440.18 | 2.4% | 18063.74 | 97.6% | 0.02× |
| 64000 | 879.15 | 1.4% | 62058.49 | 98.6% | 0.01× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2901.87 | 58.3% | 2079.71 | 41.7% | 1.40× |
| 32000 | 1339.98 | 31.2% | 2961.41 | 68.8% | 0.45× |
| 64000 | 893.73 | 20.3% | 3499.27 | 79.7% | 0.26× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 883.06 | 69.7% | 383.95 | 30.3% | 2.30× |
| 32000 | 7055.98 | 46.4% | 8159.60 | 53.6% | 0.86× |
| 64000 | 14110.74 | 33.5% | 27948.85 | 66.5% | 0.50× |

**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2199.95 | 45.5% | 2636.33 | 54.5% | 0.83× |
| 32000 | 1600.30 | 21.4% | 5868.00 | 78.6% | 0.27× |
| 64000 | 3199.38 | 13.3% | 20766.08 | 86.7% | 0.15× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 469.70 | 9.9% | 4286.86 | 90.1% | 0.11× |
| 32000 | 536.63 | 3.9% | 13170.37 | 96.1% | 0.04× |
| 64000 | 1072.03 | 2.3% | 45246.09 | 97.7% | 0.02× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 124.68 | 49.4% | 127.89 | 50.6% | 0.97× |
| 32000 | 988.89 | 26.7% | 2720.82 | 73.3% | 0.36× |
| 64000 | 1976.55 | 17.5% | 9322.12 | 82.5% | 0.21× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2573.27 | 58.6% | 1818.57 | 41.4% | 1.41× |
| 32000 | 4116.50 | 31.3% | 9037.57 | 68.7% | 0.46× |
| 64000 | 8231.77 | 20.4% | 32081.67 | 79.6% | 0.26× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 515.63 | 68.4% | 238.47 | 31.6% | 2.16× |
| 32000 | 4116.50 | 41.0% | 5915.03 | 59.0% | 0.70× |
| 64000 | 8231.77 | 28.2% | 20989.46 | 71.8% | 0.39× |

**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1757.07 | 40.1% | 2622.17 | 59.9% | 0.67× |
| 32000 | 659.66 | 17.0% | 3222.02 | 83.0% | 0.20× |
| 64000 | 440.18 | 10.3% | 3853.70 | 89.7% | 0.11× |

**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3087.68 | 70.9% | 1266.66 | 29.1% | 2.44× |
| 32000 | 4116.50 | 43.8% | 5276.56 | 56.2% | 0.78× |
| 64000 | 8231.77 | 30.5% | 18753.53 | 69.5% | 0.44× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 883.06 | 69.7% | 383.95 | 30.3% | 2.30× |
| 32000 | 7055.98 | 46.4% | 8159.60 | 53.6% | 0.86× |
| 64000 | 14110.74 | 33.5% | 27948.85 | 66.5% | 0.50× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 56.09 | 30.5% | 127.92 | 69.5% | 0.44× |
| 32000 | 440.18 | 13.9% | 2721.04 | 86.1% | 0.16× |
| 64000 | 879.15 | 8.6% | 9322.54 | 91.4% | 0.09× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 988.89 | 65.2% | 528.66 | 34.8% | 1.87× |
| 32000 | 7902.55 | 41.3% | 11254.54 | 58.7% | 0.70× |
| 64000 | 15803.88 | 29.1% | 38566.77 | 70.9% | 0.41× |

**`vera_rubin` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 879.15 | 56.2% | 684.25 | 43.8% | 1.28× |
| 32000 | 1318.11 | 28.4% | 3329.05 | 71.6% | 0.40× |
| 64000 | 879.15 | 18.1% | 3973.79 | 81.9% | 0.22× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1757.07 | 38.1% | 2854.82 | 61.9% | 0.62× |
| 32000 | 659.66 | 16.6% | 3309.27 | 83.4% | 0.20× |
| 64000 | 440.18 | 10.1% | 3911.86 | 89.9% | 0.11× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1757.07 | 40.5% | 2576.16 | 59.5% | 0.68× |
| 32000 | 879.15 | 18.1% | 3974.53 | 81.9% | 0.22× |
| 64000 | 440.18 | 11.1% | 3522.38 | 88.9% | 0.12× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1372.98 | 30.2% | 3178.69 | 69.8% | 0.43× |
| 32000 | 440.18 | 14.0% | 2714.89 | 86.0% | 0.16× |
| 64000 | 879.15 | 8.6% | 9310.25 | 91.4% | 0.09× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1757.07 | 42.7% | 2354.08 | 57.3% | 0.75× |
| 32000 | 879.15 | 18.5% | 3863.49 | 81.5% | 0.23× |
| 64000 | 440.18 | 11.3% | 3466.86 | 88.7% | 0.13× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2306.99 | 46.8% | 2617.22 | 53.2% | 0.88× |
| 32000 | 880.37 | 21.4% | 3235.98 | 78.6% | 0.27× |
| 64000 | 880.37 | 13.2% | 5794.50 | 86.8% | 0.15× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 221.92 | 8.1% | 2505.12 | 91.9% | 0.09× |
| 32000 | 880.37 | 3.0% | 28927.38 | 97.0% | 0.03× |
| 64000 | 1758.29 | 1.7% | 101072.73 | 98.3% | 0.02× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2197.25 | 44.3% | 2763.61 | 55.7% | 0.80× |
| 32000 | 880.37 | 19.7% | 3593.12 | 80.3% | 0.25× |
| 64000 | 880.37 | 12.0% | 6435.93 | 88.0% | 0.14× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 331.66 | 8.1% | 3757.49 | 91.9% | 0.09× |
| 32000 | 880.37 | 3.0% | 28927.38 | 97.0% | 0.03× |
| 64000 | 1758.29 | 1.7% | 101072.73 | 98.3% | 0.02× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1977.77 | 71.5% | 786.62 | 28.5% | 2.51× |
| 32000 | 15805.10 | 46.8% | 17999.11 | 53.2% | 0.88× |
| 64000 | 31607.75 | 33.5% | 62760.67 | 66.5% | 0.50× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2401.06 | 51.9% | 2221.06 | 48.1% | 1.08× |
| 32000 | 3200.60 | 25.1% | 9545.73 | 74.9% | 0.34× |
| 64000 | 6398.75 | 15.8% | 34141.24 | 84.2% | 0.19× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 249.36 | 56.6% | 191.46 | 43.4% | 1.30× |
| 32000 | 1977.77 | 31.2% | 4351.25 | 68.8% | 0.45× |
| 64000 | 3953.10 | 20.7% | 15169.59 | 79.3% | 0.26× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2416.73 | 48.6% | 2550.98 | 51.4% | 0.95× |
| 32000 | 880.37 | 21.8% | 3166.58 | 78.2% | 0.28× |
| 64000 | 880.37 | 13.3% | 5725.10 | 86.7% | 0.15× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1766.13 | 75.6% | 571.15 | 24.4% | 3.09× |
| 32000 | 14111.96 | 52.0% | 13046.55 | 48.0% | 1.08× |
| 64000 | 28221.47 | 38.3% | 45475.49 | 61.7% | 0.62× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2252.12 | 46.0% | 2646.38 | 54.0% | 0.85× |
| 32000 | 880.37 | 20.0% | 3520.41 | 80.0% | 0.25× |
| 64000 | 880.37 | 12.2% | 6363.22 | 87.8% | 0.14× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1758.29 | 36.7% | 3028.27 | 63.3% | 0.58× |
| 32000 | 880.37 | 16.9% | 4343.83 | 83.1% | 0.20× |
| 64000 | 1758.29 | 10.4% | 15154.75 | 89.6% | 0.12× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3126.22 | 64.3% | 1733.69 | 35.7% | 1.80× |
| 32000 | 894.95 | 35.8% | 1607.58 | 64.2% | 0.56× |
| 64000 | 1787.46 | 23.7% | 5756.43 | 76.3% | 0.31× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 537.85 | 12.8% | 3653.07 | 87.2% | 0.15× |
| 32000 | 1073.25 | 4.8% | 21090.94 | 95.2% | 0.05× |
| 64000 | 2144.06 | 2.8% | 73690.44 | 97.2% | 0.03× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1031.26 | 73.5% | 370.92 | 26.5% | 2.78× |
| 32000 | 8232.99 | 46.1% | 9636.17 | 53.9% | 0.85× |
| 64000 | 16463.54 | 32.3% | 34537.64 | 67.7% | 0.48× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3088.90 | 64.6% | 1692.50 | 35.4% | 1.83× |
| 32000 | 8232.99 | 35.9% | 14725.82 | 64.1% | 0.56× |
| 64000 | 16463.54 | 23.8% | 52795.49 | 76.2% | 0.31× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 112.18 | 36.9% | 191.49 | 63.1% | 0.59× |
| 32000 | 880.37 | 16.8% | 4351.52 | 83.2% | 0.20× |
| 64000 | 1758.29 | 10.4% | 15170.12 | 89.6% | 0.12× |

**`vera_rubin` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1758.29 | 62.1% | 1074.94 | 37.9% | 1.64× |
| 32000 | 1538.81 | 32.6% | 3179.33 | 67.4% | 0.48× |
| 64000 | 880.37 | 21.2% | 3279.85 | 78.8% | 0.27× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1766.13 | 75.6% | 571.15 | 24.4% | 3.09× |
| 32000 | 14111.96 | 52.0% | 13046.55 | 48.0% | 1.08× |
| 64000 | 28221.47 | 38.3% | 45475.49 | 61.7% | 0.62× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3088.90 | 75.8% | 984.19 | 24.2% | 3.14× |
| 32000 | 8232.99 | 48.9% | 8603.35 | 51.1% | 0.96× |
| 64000 | 16463.54 | 34.8% | 30873.66 | 65.2% | 0.53× |

# 系统对比总览

## 硬件规格对比

| 指标 | h20_96gb | h20 | mi355x | rtx4090_48gb | ascend_950pr | mi308x | h800_sxm | rtx_pro_5000 | rtx5090 | b300_sxm | rtx_pro_6000 | rtx4090 | h100_sxm | l20 | vera_rubin | b200_sxm | gb200 | h200_sxm | gb300 | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 141 GiB | 288 GiB | 48 GiB | 128 GiB | 192 GiB | 80 GiB | 72 GiB | 32 GiB | 288 GiB | 96 GiB | 24 GiB | 80 GiB | 48 GiB | 288 GiB | 180 GiB | 185 GiB | 141 GiB | 278 GiB | h20=1.47×, mi355x=3.00×, rtx4090_48gb=0.50×, ascend_950pr=1.33×, mi308x=2.00×, h800_sxm=0.83×, rtx_pro_5000=0.75×, rtx5090=0.33×, b300_sxm=3.00×, rtx_pro_6000=1.00×, rtx4090=0.25×, h100_sxm=0.83×, l20=0.50×, vera_rubin=3.00×, b200_sxm=1.88×, gb200=1.93×, h200_sxm=1.47×, gb300=2.89× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 1.0 TB/s | 1.6 TB/s | 5.3 TB/s | 3.4 TB/s | 1.3 TB/s | 1.8 TB/s | 8.0 TB/s | 1.6 TB/s | 1.0 TB/s | 3.4 TB/s | 0.9 TB/s | 22.0 TB/s | 8.0 TB/s | 8.0 TB/s | 4.8 TB/s | 8.0 TB/s | h20=1.00×, mi355x=1.95×, rtx4090_48gb=0.25×, ascend_950pr=0.39×, mi308x=1.29×, h800_sxm=0.82×, rtx_pro_5000=0.33×, rtx5090=0.44×, b300_sxm=1.95×, rtx_pro_6000=0.39×, rtx4090=0.25×, h100_sxm=0.82×, l20=0.21×, vera_rubin=5.37×, b200_sxm=1.95×, gb200=1.95×, h200_sxm=1.17×, gb300=1.95× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2517 TFLOPS | 330 TFLOPS | 425 TFLOPS | 203 TFLOPS | 989 TFLOPS | 274 TFLOPS | 419 TFLOPS | 2250 TFLOPS | 468 TFLOPS | 330 TFLOPS | 989 TFLOPS | 239 TFLOPS | 8750 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2500 TFLOPS | h20=1.00×, mi355x=17.00×, rtx4090_48gb=2.23×, ascend_950pr=2.87×, mi308x=1.37×, h800_sxm=6.68×, rtx_pro_5000=1.85×, rtx5090=2.83×, b300_sxm=15.20×, rtx_pro_6000=3.16×, rtx4090=2.23×, h100_sxm=6.68×, l20=1.61×, vera_rubin=59.12×, b200_sxm=15.20×, gb200=16.89×, h200_sxm=6.68×, gb300=16.89× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 5033 TFLOPS | 661 TFLOPS | 800 TFLOPS | 406 TFLOPS | 1979 TFLOPS | 549 TFLOPS | 838 TFLOPS | 4500 TFLOPS | 1000 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 478 TFLOPS | 17500 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | h20=1.00×, mi355x=17.00×, rtx4090_48gb=2.23×, ascend_950pr=2.70×, mi308x=1.37×, h800_sxm=6.69×, rtx_pro_5000=1.85×, rtx5090=2.83×, b300_sxm=15.20×, rtx_pro_6000=3.38×, rtx4090=2.23×, h100_sxm=6.68×, l20=1.61×, vera_rubin=59.12×, b200_sxm=15.20×, gb200=16.89×, h200_sxm=6.68×, gb300=16.89× |
| FP4 TFLOPS | — | — | 10066 TFLOPS | — | 1600 TFLOPS | — | — | 1098 TFLOPS | 1678 TFLOPS | 13125 TFLOPS | 2000 TFLOPS | — | — | — | 50000 TFLOPS | 9000 TFLOPS | 10000 TFLOPS | — | 15000 TFLOPS | h20=—, mi355x=—, rtx4090_48gb=—, ascend_950pr=—, mi308x=—, h800_sxm=—, rtx_pro_5000=—, rtx5090=—, b300_sxm=—, rtx_pro_6000=—, rtx4090=—, h100_sxm=—, l20=—, vera_rubin=—, b200_sxm=—, gb200=—, h200_sxm=—, gb300=— |
| TDP | 500 W | 400 W | 750 W | 450 W | 600 W | 650 W | 700 W | 250 W | 575 W | 1400 W | 600 W | 450 W | 700 W | 275 W | 1600 W | 1000 W | 1200 W | 700 W | 1400 W | h20=0.80×, mi355x=1.50×, rtx4090_48gb=0.90×, ascend_950pr=1.20×, mi308x=1.30×, h800_sxm=1.40×, rtx_pro_5000=0.50×, rtx5090=1.15×, b300_sxm=2.80×, rtx_pro_6000=1.20×, rtx4090=0.90×, h100_sxm=1.40×, l20=0.55×, vera_rubin=3.20×, b200_sxm=2.00×, gb200=2.40×, h200_sxm=1.40×, gb300=2.80× |
| SM 架构版本 | 90 | 90 | 0 | 89 | 0 | 0 | 90 | 100 | 100 | 103 | 100 | 89 | 90 | 89 | 110 | 100 | 100 | 90 | 103 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 538 GB/s | 28 GB/s | 150 GB/s | 448 GB/s | 200 GB/s | 48 GB/s | 48 GB/s | 900 GB/s | 48 GB/s | 28 GB/s | 450 GB/s | 25 GB/s | 1800 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | h20=1.00×, mi355x=1.19×, rtx4090_48gb=0.06×, ascend_950pr=0.33×, mi308x=1.00×, h800_sxm=0.44×, rtx_pro_5000=0.11×, rtx5090=0.11×, b300_sxm=2.00×, rtx_pro_6000=0.11×, rtx4090=0.06×, h100_sxm=1.00×, l20=0.06×, vera_rubin=4.00×, b200_sxm=2.00×, gb200=2.00×, h200_sxm=1.00×, gb300=2.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 900 GB/s | h20=1.00×, mi355x=1.00×, rtx4090_48gb=1.00×, ascend_950pr=1.00×, mi308x=1.00×, h800_sxm=1.00×, rtx_pro_5000=1.00×, rtx5090=1.00×, b300_sxm=2.00×, rtx_pro_6000=1.00×, rtx4090=1.00×, h100_sxm=1.00×, l20=1.00×, vera_rubin=36.00×, b200_sxm=2.00×, gb200=18.00×, h200_sxm=1.00×, gb300=18.00× |
| 互联拓扑 | nvswitch | nvswitch | fullmesh | pcie | fullmesh | fullmesh | nvswitch | pcie | pcie | nvswitch | pcie | pcie | nvswitch | pcie | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | h20=1.00×, mi355x=1.00×, rtx4090_48gb=0.50×, ascend_950pr=1.00×, mi308x=1.00×, h800_sxm=1.00×, rtx_pro_5000=1.00×, rtx5090=1.00×, b300_sxm=2.00×, rtx_pro_6000=1.00×, rtx4090=0.50×, h100_sxm=1.00×, l20=0.50×, vera_rubin=2.00×, b200_sxm=2.00×, gb200=1.00×, h200_sxm=1.00×, gb300=1.00× |

## 端到端对比

| 指标 | h20_96gb | h20 | mi355x | rtx4090_48gb | ascend_950pr | mi308x | h800_sxm | rtx_pro_5000 | rtx5090 | b300_sxm | rtx_pro_6000 | rtx4090 | h100_sxm | l20 | vera_rubin | b200_sxm | gb200 | h200_sxm | gb300 | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **2** | **5** | **52** | **1** | **11** | **7** | **1** | **5** | **1** | **64** | **6** | **1** | **1** | **1** | **64** | **64** | **64** | **25** | **64** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 16 | 40 | 416 | 8 | 44 | 56 | 8 | 40 | 8 | 512 | 48 | 8 | 8 | 8 | 4096 | 512 | 4096 | 200 | 4096 | — |
| TTFT | 1790.693 ms | 4474.904 ms | 4981.583 ms | 1267.017 ms | 4836.283 ms | 4756.563 ms | 252.568 ms | 4391.841 ms | 754.104 ms | 4379.238 ms | 4354.341 ms | 1267.017 ms | 184.006 ms | 1517.549 ms | 1563.398 ms | 4611.893 ms | 4333.230 ms | 4551.664 ms | 4111.150 ms | h20=2.50×, mi355x=2.78×, rtx4090_48gb=0.71×, ascend_950pr=2.70×, mi308x=2.66×, h800_sxm=0.14×, rtx_pro_5000=2.45×, rtx5090=0.42×, b300_sxm=2.45×, rtx_pro_6000=2.43×, rtx4090=0.71×, h100_sxm=0.10×, l20=0.85×, vera_rubin=0.87×, b200_sxm=2.58×, gb200=2.42×, h200_sxm=2.54×, gb300=2.30×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, mi355x=—, rtx4090_48gb=—, ascend_950pr=—, mi308x=—, h800_sxm=—, rtx_pro_5000=—, rtx5090=—, b300_sxm=—, rtx_pro_6000=—, rtx4090=—, h100_sxm=—, l20=—, vera_rubin=—, b200_sxm=—, gb200=—, h200_sxm=—, gb300=—  (越低越好) |
| tokens/s/gpu | 1.117 | 1.117 | 10.438 | 0.789 | 2.274 | 1.472 | 3.959 | 1.138 | 1.326 | 14.614 | 1.378 | 0.789 | 5.435 | 0.659 | 40.936 | 13.877 | 14.770 | 5.492 | 15.567 | h20=1.00×, mi355x=9.34×, rtx4090_48gb=0.71×, ascend_950pr=2.04×, mi308x=1.32×, h800_sxm=3.54×, rtx_pro_5000=1.02×, rtx5090=1.19×, b300_sxm=13.08×, rtx_pro_6000=1.23×, rtx4090=0.71×, h100_sxm=4.87×, l20=0.59×, vera_rubin=36.65×, b200_sxm=12.42×, gb200=13.22×, h200_sxm=4.92×, gb300=13.94×  (越高越好) |
| Σ sol_math(SDK 口径) | 1786.536 ms | 4464.509 ms | 4926.179 ms | 1258.561 ms | 4777.682 ms | 4745.305 ms | 250.023 ms | 4360.131 ms | 749.368 ms | 4311.048 ms | 4322.317 ms | 1258.561 ms | 181.462 ms | 1507.683 ms | 1538.602 ms | 4543.703 ms | 4265.040 ms | 4507.269 ms | 4042.960 ms | h20=2.50×, mi355x=2.76×, rtx4090_48gb=0.70×, ascend_950pr=2.67×, mi308x=2.66×, h800_sxm=0.14×, rtx_pro_5000=2.44×, rtx5090=0.42×, b300_sxm=2.41×, rtx_pro_6000=2.42×, rtx4090=0.70×, h100_sxm=0.10×, l20=0.84×, vera_rubin=0.86×, b200_sxm=2.54×, gb200=2.39×, h200_sxm=2.52×, gb300=2.26×  (越低越好) |
| Σ sol_mem(SDK 口径) | 90.224 ms | 184.775 ms | 778.528 ms | 238.789 ms | 889.090 ms | 191.702 ms | 71.851 ms | 493.930 ms | 105.710 ms | 956.115 ms | 489.814 ms | 238.789 ms | 71.851 ms | 278.587 ms | 345.755 ms | 956.115 ms | 950.826 ms | 696.245 ms | 950.826 ms | h20=2.05×, mi355x=8.63×, rtx4090_48gb=2.65×, ascend_950pr=9.85×, mi308x=2.12×, h800_sxm=0.80×, rtx_pro_5000=5.47×, rtx5090=1.17×, b300_sxm=10.60×, rtx_pro_6000=5.43×, rtx4090=2.65×, h100_sxm=0.80×, l20=3.09×, vera_rubin=3.83×, b200_sxm=10.60×, gb200=10.54×, h200_sxm=7.72×, gb300=10.54×  (越低越好) |
| MFU | 99.77 % | 99.77 % | 98.89 % | 99.33 % | 98.79 % | 99.76 % | 98.99 % | 99.28 % | 99.37 % | 98.44 % | 99.26 % | 99.33 % | 98.62 % | 99.35 % | 98.41 % | 98.52 % | 98.43 % | 99.02 % | 98.34 % | h20=1.00×, mi355x=0.99×, rtx4090_48gb=1.00×, ascend_950pr=0.99×, mi308x=1.00×, h800_sxm=0.99×, rtx_pro_5000=1.00×, rtx5090=1.00×, b300_sxm=0.99×, rtx_pro_6000=0.99×, rtx4090=1.00×, h100_sxm=0.99×, l20=1.00×, vera_rubin=0.99×, b200_sxm=0.99×, gb200=0.99×, h200_sxm=0.99×, gb300=0.99×  (越高越好) |
| MBU | 5.04 % | 4.13 % | 15.63 % | 18.85 % | 18.38 % | 4.03 % | 28.45 % | 11.25 % | 14.02 % | 21.83 % | 11.25 % | 18.85 % | 39.05 % | 18.36 % | 22.12 % | 20.73 % | 21.94 % | 15.30 % | 23.13 % | h20=0.82×, mi355x=3.10×, rtx4090_48gb=3.74×, ascend_950pr=3.65×, mi308x=0.80×, h800_sxm=5.65×, rtx_pro_5000=2.23×, rtx5090=2.78×, b300_sxm=4.33×, rtx_pro_6000=2.23×, rtx4090=3.74×, h100_sxm=7.75×, l20=3.64×, vera_rubin=4.39×, b200_sxm=4.11×, gb200=4.35×, h200_sxm=3.04×, gb300=4.59×  (越高越好) |
| 显存合计 / 容量 | 97.8 / 96 GiB (✅) | 109.3 / 141 GiB (✅) | 251.8 / 288 GiB (✅) | 94.0 / 48 GiB (❌ OOM) | 140.3 / 128 GiB (✅) | 116.9 / 192 GiB (✅) | 94.0 / 80 GiB (❌ OOM) | 72.4 / 72 GiB (✅) | 57.2 / 32 GiB (❌ OOM) | 297.6 / 288 GiB (✅) | 76.2 / 96 GiB (✅) | 94.0 / 24 GiB (❌ OOM) | 94.0 / 80 GiB (❌ OOM) | 94.0 / 48 GiB (❌ OOM) | 258.1 / 288 GiB (✅) | 297.6 / 180 GiB (✅) | 258.1 / 185 GiB (✅) | 185.6 / 141 GiB (✅) | 258.1 / 278 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20_96gb | h20 | mi355x | rtx4090_48gb | ascend_950pr | mi308x | h800_sxm | rtx_pro_5000 | rtx5090 | b300_sxm | rtx_pro_6000 | rtx4090 | h100_sxm | l20 | vera_rubin | b200_sxm | gb200 | h200_sxm | gb300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | max_bs=2  TPOT=1790.69ms  tok/s/gpu=35740.0 | — | max_bs=5  TPOT=4474.90ms  tok/s/gpu=35756.0 | max_bs=52  TPOT=4981.58ms  tok/s/gpu=334032.0 | — | max_bs=11  TPOT=4836.28ms  tok/s/gpu=36392.0 | max_bs=7  TPOT=4756.56ms  tok/s/gpu=47092.0 | — | — | max_bs=5  TPOT=4391.84ms  tok/s/gpu=36432.0 | — | max_bs=64  TPOT=4379.24ms  tok/s/gpu=467660.0 | max_bs=6  TPOT=4354.34ms  tok/s/gpu=44092.0 | — | — | — | — | max_bs=64  TPOT=1563.40ms  tok/s/gpu=10479736.0 | max_bs=64  TPOT=4611.89ms  tok/s/gpu=444068.0 | max_bs=64  TPOT=4333.23ms  tok/s/gpu=3781012.0 | max_bs=25  TPOT=4551.66ms  tok/s/gpu=175760.0 | max_bs=64  TPOT=4111.15ms  tok/s/gpu=3985260.0 |

## 大类耗时对比

| 算子大类 | h20_96gb | h20 | mi355x | rtx4090_48gb | ascend_950pr | mi308x | h800_sxm | rtx_pro_5000 | rtx5090 | b300_sxm | rtx_pro_6000 | rtx4090 | h100_sxm | l20 | vera_rubin | b200_sxm | gb200 | h200_sxm | gb300 | 差值(vs h20_96gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 110.961 ms | 275.572 ms | 2901.874 ms | 883.065 ms | 2199.953 ms | 469.700 ms | 124.678 ms | 2573.267 ms | 515.629 ms | 1757.071 ms | 3087.676 ms | 883.065 ms | 56.090 ms | 988.886 ms | 879.145 ms | 1757.071 ms | 1757.071 ms | 1372.978 ms | 1757.071 ms | +164.611 ms | 2.48× |
| Attention | 972.196 ms | 2430.491 ms | 1486.534 ms | 218.008 ms | 1862.042 ms | 2480.777 ms | 72.743 ms | 1312.820 ms | 171.701 ms | 2046.366 ms | 922.340 ms | 218.008 ms | 72.743 ms | 301.015 ms | 526.208 ms | 2046.366 ms | 1841.729 ms | 1818.568 ms | 1841.729 ms | +1458.295 ms | 2.50× |
| MoE 计算 | 580.854 ms | 1452.136 ms | 444.095 ms | 130.055 ms | 591.019 ms | 1482.180 ms | 43.439 ms | 391.468 ms | 51.231 ms | 419.189 ms | 257.899 ms | 130.055 ms | 43.461 ms | 179.846 ms | 110.037 ms | 611.317 ms | 550.185 ms | 1086.533 ms | 366.790 ms | +871.282 ms | 2.50× |
| GEMM | 122.524 ms | 306.310 ms | 93.676 ms | 27.434 ms | 124.668 ms | 312.647 ms | 9.163 ms | 82.575 ms | 10.807 ms | 88.423 ms | 54.401 ms | 27.434 ms | 9.168 ms | 37.936 ms | 23.211 ms | 128.950 ms | 116.055 ms | 229.190 ms | 77.370 ms | +183.786 ms | 2.50× |
| Elementwise / Norm | 4.158 ms | 10.395 ms | 55.405 ms | 8.456 ms | 58.601 ms | 11.258 ms | 2.544 ms | 31.710 ms | 4.735 ms | 68.190 ms | 32.024 ms | 8.456 ms | 2.544 ms | 9.865 ms | 24.796 ms | 68.190 ms | 68.190 ms | 44.395 ms | 68.190 ms | +6.237 ms | 2.50× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **1.1**,`h20` = **1.1**,后者高 **1.00×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TTFT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 972.196  (54.3%) | 2430.491  (54.3%) |
| MoE 计算 | 580.854  (32.4%) | 1452.136  (32.5%) |
| GEMM | 122.524  (6.8%) | 306.310  (6.8%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 110.961  (6.2%) | 275.572  (6.2%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **972.20 ms**,占 54%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 972.20 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **580.85 ms**,占 32%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 580.85 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20_96gb` 耗 **122.52 ms**,占 7%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`h20` = 2.960e+14(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 122.52 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1790.693 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **35740.0** |
| prefill tokens/s(单 prefill worker) | 35740.0 |
| seq/s(请求速率) | 8.935 |
| seq/s/gpu | 1.1170 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.117 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 0.26 |
| 激活 activations | 7.37 |
| NCCL / 其他       | 4.20 |
| **合计**          | **97.84** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 1790.693 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1786.536 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 90.224 ms |
| MFU(Σ sol_math / 每步实测) | 99.77% |
| MBU(Σ sol_mem / 每步实测)  | 5.04% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.26 |
| 激活 activations  | 7.37 |
| NCCL / 其他        | 4.20 |
| **合计**           | **97.84** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 972.196 | 54.3% | 1 |
| MoE 计算 | 580.854 | 32.4% | 1 |
| GEMM | 122.524 | 6.8% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 110.961 | 6.2% | 1 |
| Elementwise / Norm | 4.158 | 0.2% | 3 |
| **合计** | **1790.693** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4474.904 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **35756.0** |
| prefill tokens/s(单 prefill worker) | 35756.0 |
| seq/s(请求速率) | 8.939 |
| seq/s/gpu | 1.1170 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.117 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 0.65 |
| 激活 activations | 18.42 |
| NCCL / 其他       | 4.20 |
| **合计**          | **109.29** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4474.904 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4464.509 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 184.775 ms |
| MFU(Σ sol_math / 每步实测) | 99.77% |
| MBU(Σ sol_mem / 每步实测)  | 4.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.65 |
| 激活 activations  | 18.42 |
| NCCL / 其他        | 4.20 |
| **合计**           | **109.29** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2430.491 | 54.3% | 1 |
| MoE 计算 | 1452.136 | 32.5% | 1 |
| GEMM | 306.310 | 6.8% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 275.572 | 6.2% | 1 |
| Elementwise / Norm | 10.395 | 0.2% | 3 |
| **合计** | **4474.904** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**52**

### 在 max_bs=52 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4981.583 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **334032.0** |
| prefill tokens/s(单 prefill worker) | 334032.0 |
| seq/s(请求速率) | 83.508 |
| seq/s/gpu | 10.4380 |
| tokens/s/gpu(SDK 口径,仅首 token) | 10.438 |

### 在 max_bs=52 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 6.81 |
| 激活 activations | 191.62 |
| NCCL / 其他       | 4.20 |
| **合计**          | **251.76** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=52 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=52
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
| TTFT(单请求 prefill) | 4981.583 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 10.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4926.179 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 778.528 ms |
| MFU(Σ sol_math / 每步实测) | 98.89% |
| MBU(Σ sol_mem / 每步实测)  | 15.63% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 6.81 |
| 激活 activations  | 191.62 |
| NCCL / 其他        | 4.20 |
| **合计**           | **251.76** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2901.874 | 58.3% | 1 |
| Attention | 1486.534 | 29.8% | 1 |
| MoE 计算 | 444.095 | 8.9% | 1 |
| GEMM | 93.676 | 1.9% | 4 |
| Elementwise / Norm | 55.405 | 1.1% | 3 |
| **合计** | **4981.583** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1267.017 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1258.561 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 238.789 ms |
| MFU(Σ sol_math / 每步实测) | 99.33% |
| MBU(Σ sol_mem / 每步实测)  | 18.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 883.065 | 69.7% | 1 |
| Attention | 218.008 | 17.2% | 1 |
| MoE 计算 | 130.055 | 10.3% | 1 |
| GEMM | 27.434 | 2.2% | 4 |
| Elementwise / Norm | 8.456 | 0.7% | 3 |
| **合计** | **1267.017** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**11**

### 在 max_bs=11 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4836.283 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **36392.0** |
| prefill tokens/s(单 prefill worker) | 36392.0 |
| seq/s(请求速率) | 9.098 |
| seq/s/gpu | 2.2740 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.274 |

### 在 max_bs=11 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 94.17 |
| KV cache         | 1.44 |
| 激活 activations | 40.53 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.35** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=11 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=1, BS=11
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
| TTFT(单请求 prefill) | 4836.283 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4777.682 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 889.090 ms |
| MFU(Σ sol_math / 每步实测) | 98.79% |
| MBU(Σ sol_mem / 每步实测)  | 18.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 94.17 |
| KV cache          | 1.44 |
| 激活 activations  | 40.53 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.35** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2199.953 | 45.5% | 1 |
| Attention | 1862.042 | 38.5% | 1 |
| MoE 计算 | 591.019 | 12.2% | 1 |
| GEMM | 124.668 | 2.6% | 4 |
| Elementwise / Norm | 58.601 | 1.2% | 3 |
| **合计** | **4836.283** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4756.563 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **47092.0** |
| prefill tokens/s(单 prefill worker) | 47092.0 |
| seq/s(请求速率) | 11.773 |
| seq/s/gpu | 1.4720 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.472 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 0.92 |
| 激活 activations | 25.79 |
| NCCL / 其他       | 4.20 |
| **合计**          | **116.92** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=7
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
| TTFT(单请求 prefill) | 4756.563 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4745.305 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 191.702 ms |
| MFU(Σ sol_math / 每步实测) | 99.76% |
| MBU(Σ sol_mem / 每步实测)  | 4.03% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.92 |
| 激活 activations  | 25.79 |
| NCCL / 其他        | 4.20 |
| **合计**           | **116.92** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2480.777 | 52.2% | 1 |
| MoE 计算 | 1482.180 | 31.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 469.700 | 9.9% | 1 |
| GEMM | 312.647 | 6.6% | 4 |
| Elementwise / Norm | 11.258 | 0.2% | 3 |
| **合计** | **4756.563** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 252.568 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 4.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 250.023 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 71.851 ms |
| MFU(Σ sol_math / 每步实测) | 98.99% |
| MBU(Σ sol_mem / 每步实测)  | 28.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 124.678 | 49.4% | 1 |
| Attention | 72.743 | 28.8% | 1 |
| MoE 计算 | 43.439 | 17.2% | 1 |
| GEMM | 9.163 | 3.6% | 4 |
| Elementwise / Norm | 2.544 | 1.0% | 3 |
| **合计** | **252.568** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4391.841 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **36432.0** |
| prefill tokens/s(单 prefill worker) | 36432.0 |
| seq/s(请求速率) | 9.108 |
| seq/s/gpu | 1.1380 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.138 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 0.65 |
| 激活 activations | 18.42 |
| NCCL / 其他       | 4.20 |
| **合计**          | **72.42** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4391.841 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4360.131 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 493.930 ms |
| MFU(Σ sol_math / 每步实测) | 99.28% |
| MBU(Σ sol_mem / 每步实测)  | 11.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 0.65 |
| 激活 activations  | 18.42 |
| NCCL / 其他        | 4.20 |
| **合计**           | **72.42** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2573.267 | 58.6% | 1 |
| Attention | 1312.820 | 29.9% | 1 |
| MoE 计算 | 391.468 | 8.9% | 1 |
| GEMM | 82.575 | 1.9% | 4 |
| Elementwise / Norm | 31.710 | 0.7% | 3 |
| **合计** | **4391.841** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 754.104 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 749.368 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 105.710 ms |
| MFU(Σ sol_math / 每步实测) | 99.37% |
| MBU(Σ sol_mem / 每步实测)  | 14.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **57.15** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 515.629 | 68.4% | 1 |
| Attention | 171.701 | 22.8% | 1 |
| MoE 计算 | 51.231 | 6.8% | 1 |
| GEMM | 10.807 | 1.4% | 4 |
| Elementwise / Norm | 4.735 | 0.6% | 3 |
| **合计** | **754.104** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4379.238 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **467660.0** |
| prefill tokens/s(单 prefill worker) | 467660.0 |
| seq/s(请求速率) | 116.915 |
| seq/s/gpu | 14.6140 |
| tokens/s/gpu(SDK 口径,仅首 token) | 14.614 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 8.38 |
| 激活 activations | 235.84 |
| NCCL / 其他       | 4.20 |
| **合计**          | **297.56** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 4379.238 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 14.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4311.048 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 956.115 ms |
| MFU(Σ sol_math / 每步实测) | 98.44% |
| MBU(Σ sol_mem / 每步实测)  | 21.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 8.38 |
| 激活 activations  | 235.84 |
| NCCL / 其他        | 4.20 |
| **合计**           | **297.56** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2046.366 | 46.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1757.071 | 40.1% | 1 |
| MoE 计算 | 419.189 | 9.6% | 1 |
| GEMM | 88.423 | 2.0% | 4 |
| Elementwise / Norm | 68.190 | 1.6% | 3 |
| **合计** | **4379.238** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4354.341 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **44092.0** |
| prefill tokens/s(单 prefill worker) | 44092.0 |
| seq/s(请求速率) | 11.023 |
| seq/s/gpu | 1.3780 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.378 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 0.79 |
| 激活 activations | 22.11 |
| NCCL / 其他       | 4.20 |
| **合计**          | **76.23** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=6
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
| TTFT(单请求 prefill) | 4354.341 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4322.317 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 489.814 ms |
| MFU(Σ sol_math / 每步实测) | 99.26% |
| MBU(Σ sol_mem / 每步实测)  | 11.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 0.79 |
| 激活 activations  | 22.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **76.23** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3087.676 | 70.9% | 1 |
| Attention | 922.340 | 21.2% | 1 |
| MoE 计算 | 257.899 | 5.9% | 1 |
| GEMM | 54.401 | 1.2% | 4 |
| Elementwise / Norm | 32.024 | 0.7% | 3 |
| **合计** | **4354.341** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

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
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 1267.017 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1258.561 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 238.789 ms |
| MFU(Σ sol_math / 每步实测) | 99.33% |
| MBU(Σ sol_mem / 每步实测)  | 18.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 883.065 | 69.7% | 1 |
| Attention | 218.008 | 17.2% | 1 |
| MoE 计算 | 130.055 | 10.3% | 1 |
| GEMM | 27.434 | 2.2% | 4 |
| Elementwise / Norm | 8.456 | 0.7% | 3 |
| **合计** | **1267.017** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 184.006 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 5.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 181.462 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 71.851 ms |
| MFU(Σ sol_math / 每步实测) | 98.62% |
| MBU(Σ sol_mem / 每步实测)  | 39.05% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 72.743 | 39.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 56.090 | 30.5% | 1 |
| MoE 计算 | 43.461 | 23.6% | 1 |
| GEMM | 9.168 | 5.0% | 4 |
| Elementwise / Norm | 2.544 | 1.4% | 3 |
| **合计** | **184.006** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1517.549 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1507.683 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 278.587 ms |
| MFU(Σ sol_math / 每步实测) | 99.35% |
| MBU(Σ sol_mem / 每步实测)  | 18.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 988.886 | 65.2% | 1 |
| Attention | 301.015 | 19.8% | 1 |
| MoE 计算 | 179.846 | 11.9% | 1 |
| GEMM | 37.936 | 2.5% | 4 |
| Elementwise / Norm | 9.865 | 0.7% | 3 |
| **合计** | **1517.549** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1563.398 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **10479736.0** |
| prefill tokens/s(单 prefill worker) | 10479736.0 |
| seq/s(请求速率) | 2619.934 |
| seq/s/gpu | 40.9360 |
| tokens/s/gpu(SDK 口径,仅首 token) | 40.936 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 8.38 |
| 激活 activations | 235.84 |
| NCCL / 其他       | 4.20 |
| **合计**          | **258.15** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 1563.398 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 40.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1538.602 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 345.755 ms |
| MFU(Σ sol_math / 每步实测) | 98.41% |
| MBU(Σ sol_mem / 每步实测)  | 22.12% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 8.38 |
| 激活 activations  | 235.84 |
| NCCL / 其他        | 4.20 |
| **合计**           | **258.15** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 56.2% | 1 |
| Attention | 526.208 | 33.7% | 1 |
| MoE 计算 | 110.037 | 7.0% | 1 |
| Elementwise / Norm | 24.796 | 1.6% | 3 |
| GEMM | 23.211 | 1.5% | 4 |
| **合计** | **1563.398** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `tc_flops_float16` | `8,750,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `1,800,000,000,000` |
| `inter_bw_Bps` | `1.800e+12` |
| `inter_rack_bw_Bps` | `200000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4611.893 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **444068.0** |
| prefill tokens/s(单 prefill worker) | 444068.0 |
| seq/s(请求速率) | 111.017 |
| seq/s/gpu | 13.8770 |
| tokens/s/gpu(SDK 口径,仅首 token) | 13.877 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 8.38 |
| 激活 activations | 235.84 |
| NCCL / 其他       | 4.20 |
| **合计**          | **297.56** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 4611.893 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 13.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4543.703 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 956.115 ms |
| MFU(Σ sol_math / 每步实测) | 98.52% |
| MBU(Σ sol_mem / 每步实测)  | 20.73% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 8.38 |
| 激活 activations  | 235.84 |
| NCCL / 其他        | 4.20 |
| **合计**           | **297.56** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2046.366 | 44.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1757.071 | 38.1% | 1 |
| MoE 计算 | 611.317 | 13.3% | 1 |
| GEMM | 128.950 | 2.8% | 4 |
| Elementwise / Norm | 68.190 | 1.5% | 3 |
| **合计** | **4611.893** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4333.230 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **3781012.0** |
| prefill tokens/s(单 prefill worker) | 3781012.0 |
| seq/s(请求速率) | 945.253 |
| seq/s/gpu | 14.7700 |
| tokens/s/gpu(SDK 口径,仅首 token) | 14.770 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 8.38 |
| 激活 activations | 235.84 |
| NCCL / 其他       | 4.20 |
| **合计**          | **258.15** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 4333.230 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 14.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4265.040 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 950.826 ms |
| MFU(Σ sol_math / 每步实测) | 98.43% |
| MBU(Σ sol_mem / 每步实测)  | 21.94% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 8.38 |
| 激活 activations  | 235.84 |
| NCCL / 其他        | 4.20 |
| **合计**           | **258.15** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1841.729 | 42.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1757.071 | 40.5% | 1 |
| MoE 计算 | 550.185 | 12.7% | 1 |
| GEMM | 116.055 | 2.7% | 4 |
| Elementwise / Norm | 68.190 | 1.6% | 3 |
| **合计** | **4333.230** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**25**

### 在 max_bs=25 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4551.664 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **175760.0** |
| prefill tokens/s(单 prefill worker) | 175760.0 |
| seq/s(请求速率) | 43.940 |
| seq/s/gpu | 5.4920 |
| tokens/s/gpu(SDK 口径,仅首 token) | 5.492 |

### 在 max_bs=25 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 3.27 |
| 激活 activations | 92.12 |
| NCCL / 其他       | 4.20 |
| **合计**          | **185.61** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=25 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=25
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
| TTFT(单请求 prefill) | 4551.664 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 5.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4507.269 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 696.245 ms |
| MFU(Σ sol_math / 每步实测) | 99.02% |
| MBU(Σ sol_mem / 每步实测)  | 15.30% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 3.27 |
| 激活 activations  | 92.12 |
| NCCL / 其他        | 4.20 |
| **合计**           | **185.61** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1818.568 | 40.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1372.978 | 30.2% | 1 |
| MoE 计算 | 1086.533 | 23.9% | 1 |
| GEMM | 229.190 | 5.0% | 4 |
| Elementwise / Norm | 44.395 | 1.0% | 3 |
| **合计** | **4551.664** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4111.150 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **3985260.0** |
| prefill tokens/s(单 prefill worker) | 3985260.0 |
| seq/s(请求速率) | 996.315 |
| seq/s/gpu | 15.5670 |
| tokens/s/gpu(SDK 口径,仅首 token) | 15.567 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 8.38 |
| 激活 activations | 235.84 |
| NCCL / 其他       | 4.20 |
| **合计**          | **258.15** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 4111.150 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 15.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4042.960 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 950.826 ms |
| MFU(Σ sol_math / 每步实测) | 98.34% |
| MBU(Σ sol_mem / 每步实测)  | 23.13% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 8.38 |
| 激活 activations  | 235.84 |
| NCCL / 其他        | 4.20 |
| **合计**           | **258.15** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1841.729 | 44.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1757.071 | 42.7% | 1 |
| MoE 计算 | 366.790 | 8.9% | 1 |
| GEMM | 77.370 | 1.9% | 4 |
| Elementwise / Norm | 68.190 | 1.7% | 3 |
| **合计** | **4111.150** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20_96gb | b200_sxm | h20 | h800_sxm | rtx_pro_6000 | gb300 | mi355x | gb200 | b300_sxm | mi308x | h200_sxm | h100_sxm | l20 | vera_rubin | rtx_pro_5000 | rtx4090_48gb | rtx5090 | rtx4090 | ascend_950pr | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 180 GiB | 141 GiB | 80 GiB | 96 GiB | 278 GiB | 288 GiB | 185 GiB | 288 GiB | 192 GiB | 141 GiB | 80 GiB | 48 GiB | 288 GiB | 72 GiB | 48 GiB | 32 GiB | 24 GiB | 128 GiB | b200_sxm=1.88×, h20=1.47×, h800_sxm=0.83×, rtx_pro_6000=1.00×, gb300=2.89×, mi355x=3.00×, gb200=1.93×, b300_sxm=3.00×, mi308x=2.00×, h200_sxm=1.47×, h100_sxm=0.83×, l20=0.50×, vera_rubin=3.00×, rtx_pro_5000=0.75×, rtx4090_48gb=0.50×, rtx5090=0.33×, rtx4090=0.25×, ascend_950pr=1.33× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 4.1 TB/s | 3.4 TB/s | 1.6 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 5.3 TB/s | 4.8 TB/s | 3.4 TB/s | 0.9 TB/s | 22.0 TB/s | 1.3 TB/s | 1.0 TB/s | 1.8 TB/s | 1.0 TB/s | 1.6 TB/s | b200_sxm=1.95×, h20=1.00×, h800_sxm=0.82×, rtx_pro_6000=0.39×, gb300=1.95×, mi355x=1.95×, gb200=1.95×, b300_sxm=1.95×, mi308x=1.29×, h200_sxm=1.17×, h100_sxm=0.82×, l20=0.21×, vera_rubin=5.37×, rtx_pro_5000=0.33×, rtx4090_48gb=0.25×, rtx5090=0.44×, rtx4090=0.25×, ascend_950pr=0.39× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 989 TFLOPS | 468 TFLOPS | 2500 TFLOPS | 2517 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 203 TFLOPS | 989 TFLOPS | 989 TFLOPS | 239 TFLOPS | 8750 TFLOPS | 274 TFLOPS | 330 TFLOPS | 419 TFLOPS | 330 TFLOPS | 425 TFLOPS | b200_sxm=15.20×, h20=1.00×, h800_sxm=6.68×, rtx_pro_6000=3.16×, gb300=16.89×, mi355x=17.00×, gb200=16.89×, b300_sxm=15.20×, mi308x=1.37×, h200_sxm=6.68×, h100_sxm=6.68×, l20=1.61×, vera_rubin=59.12×, rtx_pro_5000=1.85×, rtx4090_48gb=2.23×, rtx5090=2.83×, rtx4090=2.23×, ascend_950pr=2.87× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 1979 TFLOPS | 1000 TFLOPS | 5000 TFLOPS | 5033 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 406 TFLOPS | 1978 TFLOPS | 1978 TFLOPS | 478 TFLOPS | 17500 TFLOPS | 549 TFLOPS | 661 TFLOPS | 838 TFLOPS | 661 TFLOPS | 800 TFLOPS | b200_sxm=15.20×, h20=1.00×, h800_sxm=6.69×, rtx_pro_6000=3.38×, gb300=16.89×, mi355x=17.00×, gb200=16.89×, b300_sxm=15.20×, mi308x=1.37×, h200_sxm=6.68×, h100_sxm=6.68×, l20=1.61×, vera_rubin=59.12×, rtx_pro_5000=1.85×, rtx4090_48gb=2.23×, rtx5090=2.83×, rtx4090=2.23×, ascend_950pr=2.70× |
| FP4 TFLOPS | — | 9000 TFLOPS | — | — | 2000 TFLOPS | 15000 TFLOPS | 10066 TFLOPS | 10000 TFLOPS | 13125 TFLOPS | — | — | — | — | 50000 TFLOPS | 1098 TFLOPS | — | 1678 TFLOPS | — | 1600 TFLOPS | b200_sxm=—, h20=—, h800_sxm=—, rtx_pro_6000=—, gb300=—, mi355x=—, gb200=—, b300_sxm=—, mi308x=—, h200_sxm=—, h100_sxm=—, l20=—, vera_rubin=—, rtx_pro_5000=—, rtx4090_48gb=—, rtx5090=—, rtx4090=—, ascend_950pr=— |
| TDP | 500 W | 1000 W | 400 W | 700 W | 600 W | 1400 W | 750 W | 1200 W | 1400 W | 650 W | 700 W | 700 W | 275 W | 1600 W | 250 W | 450 W | 575 W | 450 W | 600 W | b200_sxm=2.00×, h20=0.80×, h800_sxm=1.40×, rtx_pro_6000=1.20×, gb300=2.80×, mi355x=1.50×, gb200=2.40×, b300_sxm=2.80×, mi308x=1.30×, h200_sxm=1.40×, h100_sxm=1.40×, l20=0.55×, vera_rubin=3.20×, rtx_pro_5000=0.50×, rtx4090_48gb=0.90×, rtx5090=1.15×, rtx4090=0.90×, ascend_950pr=1.20× |
| SM 架构版本 | 90 | 100 | 90 | 90 | 100 | 103 | 0 | 100 | 103 | 0 | 90 | 90 | 89 | 110 | 100 | 89 | 100 | 89 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 450 GB/s | 200 GB/s | 48 GB/s | 900 GB/s | 538 GB/s | 900 GB/s | 900 GB/s | 448 GB/s | 450 GB/s | 450 GB/s | 25 GB/s | 1800 GB/s | 48 GB/s | 28 GB/s | 48 GB/s | 28 GB/s | 150 GB/s | b200_sxm=2.00×, h20=1.00×, h800_sxm=0.44×, rtx_pro_6000=0.11×, gb300=2.00×, mi355x=1.19×, gb200=2.00×, b300_sxm=2.00×, mi308x=1.00×, h200_sxm=1.00×, h100_sxm=1.00×, l20=0.06×, vera_rubin=4.00×, rtx_pro_5000=0.11×, rtx4090_48gb=0.06×, rtx5090=0.11×, rtx4090=0.06×, ascend_950pr=0.33× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | b200_sxm=2.00×, h20=1.00×, h800_sxm=1.00×, rtx_pro_6000=1.00×, gb300=18.00×, mi355x=1.00×, gb200=18.00×, b300_sxm=2.00×, mi308x=1.00×, h200_sxm=1.00×, h100_sxm=1.00×, l20=1.00×, vera_rubin=36.00×, rtx_pro_5000=1.00×, rtx4090_48gb=1.00×, rtx5090=1.00×, rtx4090=1.00×, ascend_950pr=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | pcie | nvswitch | fullmesh | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | pcie | nvswitch | pcie | pcie | pcie | pcie | fullmesh | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | b200_sxm=2.00×, h20=1.00×, h800_sxm=1.00×, rtx_pro_6000=1.00×, gb300=1.00×, mi355x=1.00×, gb200=1.00×, b300_sxm=2.00×, mi308x=1.00×, h200_sxm=1.00×, h100_sxm=1.00×, l20=0.50×, vera_rubin=2.00×, rtx_pro_5000=1.00×, rtx4090_48gb=0.50×, rtx5090=1.00×, rtx4090=0.50×, ascend_950pr=1.00× |

## 端到端对比

| 指标 | h20_96gb | b200_sxm | h20 | h800_sxm | rtx_pro_6000 | gb300 | mi355x | gb200 | b300_sxm | mi308x | h200_sxm | h100_sxm | l20 | vera_rubin | rtx_pro_5000 | rtx4090_48gb | rtx5090 | rtx4090 | ascend_950pr | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **3** | **1** | **1** | **1** | **4** | **3** | **4** | **3** | **1** | **1** | **1** | **1** | **12** | **1** | **1** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 24 | 8 | 8 | 8 | 256 | 24 | 256 | 24 | 8 | 8 | 8 | 8 | 768 | 8 | 8 | 8 | 8 | 4 | — |
| TTFT | 18503.927 ms | 3968.932 ms | 18503.927 ms | 3709.709 ms | 9393.057 ms | 4742.637 ms | 4301.398 ms | 4853.677 ms | 3881.686 ms | 13706.992 ms | 3155.069 ms | 3161.218 ms | 19157.090 ms | 4647.160 ms | 13154.069 ms | 15215.574 ms | 10031.525 ms | 15215.574 ms | 7468.294 ms | b200_sxm=0.21×, h20=1.00×, h800_sxm=0.20×, rtx_pro_6000=0.51×, gb300=0.26×, mi355x=0.23×, gb200=0.26×, b300_sxm=0.21×, mi308x=0.74×, h200_sxm=0.17×, h100_sxm=0.17×, l20=1.04×, vera_rubin=0.25×, rtx_pro_5000=0.71×, rtx4090_48gb=0.82×, rtx5090=0.54×, rtx4090=0.82×, ascend_950pr=0.40×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b200_sxm=—, h20=—, h800_sxm=—, rtx_pro_6000=—, gb300=—, mi355x=—, gb200=—, b300_sxm=—, mi308x=—, h200_sxm=—, h100_sxm=—, l20=—, vera_rubin=—, rtx_pro_5000=—, rtx4090_48gb=—, rtx5090=—, rtx4090=—, ascend_950pr=—  (越低越好) |
| tokens/s/gpu | 0.054 | 0.756 | 0.054 | 0.270 | 0.106 | 0.843 | 0.697 | 0.824 | 0.773 | 0.073 | 0.317 | 0.316 | 0.052 | 2.582 | 0.076 | 0.066 | 0.100 | 0.066 | 0.134 | b200_sxm=14.00×, h20=1.00×, h800_sxm=5.00×, rtx_pro_6000=1.96×, gb300=15.61×, mi355x=12.91×, gb200=15.26×, b300_sxm=14.31×, mi308x=1.35×, h200_sxm=5.87×, h100_sxm=5.85×, l20=0.96×, vera_rubin=47.81×, rtx_pro_5000=1.41×, rtx4090_48gb=1.22×, rtx5090=1.85×, rtx4090=1.22×, ascend_950pr=2.48×  (越高越好) |
| Σ sol_math(SDK 口径) | 18487.295 ms | 3943.361 ms | 18487.295 ms | 3689.353 ms | 9350.358 ms | 4708.542 ms | 4275.826 ms | 4819.582 ms | 3856.115 ms | 13694.126 ms | 3140.863 ms | 3140.863 ms | 19078.166 ms | 4609.965 ms | 13103.332 ms | 15147.925 ms | 9993.642 ms | 15147.925 ms | 7425.675 ms | b200_sxm=0.21×, h20=1.00×, h800_sxm=0.20×, rtx_pro_6000=0.51×, gb300=0.25×, mi355x=0.23×, gb200=0.26×, b300_sxm=0.21×, mi308x=0.74×, h200_sxm=0.17×, h100_sxm=0.17×, l20=1.03×, vera_rubin=0.25×, rtx_pro_5000=0.71×, rtx4090_48gb=0.82×, rtx5090=0.54×, rtx4090=0.82×, ascend_950pr=0.40×  (越低越好) |
| Σ sol_mem(SDK 口径) | 279.326 ms | 364.159 ms | 279.326 ms | 341.862 ms | 638.081 ms | 477.261 ms | 364.159 ms | 477.261 ms | 364.159 ms | 216.083 ms | 238.591 ms | 341.862 ms | 1325.507 ms | 517.960 ms | 758.196 ms | 1136.149 ms | 566.119 ms | 1136.149 ms | 667.107 ms | b200_sxm=1.30×, h20=1.00×, h800_sxm=1.22×, rtx_pro_6000=2.28×, gb300=1.71×, mi355x=1.30×, gb200=1.71×, b300_sxm=1.30×, mi308x=0.77×, h200_sxm=0.85×, h100_sxm=1.22×, l20=4.75×, vera_rubin=1.85×, rtx_pro_5000=2.71×, rtx4090_48gb=4.07×, rtx5090=2.03×, rtx4090=4.07×, ascend_950pr=2.39×  (越低越好) |
| MFU | 99.91 % | 99.36 % | 99.91 % | 99.45 % | 99.55 % | 99.28 % | 99.41 % | 99.30 % | 99.34 % | 99.91 % | 99.55 % | 99.36 % | 99.59 % | 99.20 % | 99.61 % | 99.56 % | 99.62 % | 99.56 % | 99.43 % | b200_sxm=0.99×, h20=1.00×, h800_sxm=1.00×, rtx_pro_6000=1.00×, gb300=0.99×, mi355x=0.99×, gb200=0.99×, b300_sxm=0.99×, mi308x=1.00×, h200_sxm=1.00×, h100_sxm=0.99×, l20=1.00×, vera_rubin=0.99×, rtx_pro_5000=1.00×, rtx4090_48gb=1.00×, rtx5090=1.00×, rtx4090=1.00×, ascend_950pr=1.00×  (越高越好) |
| MBU | 1.51 % | 9.18 % | 1.51 % | 9.22 % | 6.79 % | 10.06 % | 8.47 % | 9.83 % | 9.38 % | 1.58 % | 7.56 % | 10.81 % | 6.92 % | 11.15 % | 5.76 % | 7.47 % | 5.64 % | 7.47 % | 8.93 % | b200_sxm=6.08×, h20=1.00×, h800_sxm=6.10×, rtx_pro_6000=4.50×, gb300=6.67×, mi355x=5.61×, gb200=6.51×, b300_sxm=6.21×, mi308x=1.04×, h200_sxm=5.01×, h100_sxm=7.16×, l20=4.58×, vera_rubin=7.38×, rtx_pro_5000=3.82×, rtx4090_48gb=4.95×, rtx5090=3.74×, rtx4090=4.95×, ascend_950pr=5.92×  (越高越好) |
| 显存合计 / 容量 | 120.7 / 96 GiB (❌ OOM) | 144.9 / 180 GiB (✅) | 120.7 / 141 GiB (✅) | 120.7 / 80 GiB (❌ OOM) | 83.9 / 96 GiB (✅) | 136.0 / 278 GiB (✅) | 144.9 / 288 GiB (✅) | 136.0 / 185 GiB (✅) | 144.9 / 288 GiB (✅) | 120.7 / 192 GiB (✅) | 120.7 / 141 GiB (✅) | 120.7 / 80 GiB (❌ OOM) | 120.7 / 48 GiB (❌ OOM) | 380.3 / 288 GiB (✅) | 83.9 / 72 GiB (✅) | 120.7 / 48 GiB (❌ OOM) | 83.9 / 32 GiB (❌ OOM) | 120.7 / 24 GiB (❌ OOM) | 128.9 / 128 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20_96gb | b200_sxm | h20 | h800_sxm | rtx_pro_6000 | gb300 | mi355x | gb200 | b300_sxm | mi308x | h200_sxm | h100_sxm | l20 | vera_rubin | rtx_pro_5000 | rtx4090_48gb | rtx5090 | rtx4090 | ascend_950pr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | — | max_bs=3  TPOT=3968.93ms  tok/s/gpu=193504.0 | — | — | — | max_bs=4  TPOT=4742.64ms  tok/s/gpu=1727296.0 | max_bs=3  TPOT=4301.40ms  tok/s/gpu=178560.0 | max_bs=4  TPOT=4853.68ms  tok/s/gpu=1687808.0 | max_bs=3  TPOT=3881.69ms  tok/s/gpu=197856.0 | — | max_bs=1  TPOT=3155.07ms  tok/s/gpu=81152.0 | — | — | max_bs=12  TPOT=4647.16ms  tok/s/gpu=5288384.0 | — | — | — | — | — |

## 大类耗时对比

| 算子大类 | h20_96gb | b200_sxm | h20 | h800_sxm | rtx_pro_6000 | gb300 | mi355x | gb200 | b300_sxm | mi308x | h200_sxm | h100_sxm | l20 | vera_rubin | rtx_pro_5000 | rtx4090_48gb | rtx5090 | rtx4090 | ascend_950pr | 差值(vs h20_96gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 15233.599 ms | 3006.097 ms | 15233.599 ms | 2279.649 ms | 4817.463 ms | 3607.316 ms | 2687.641 ms | 3607.316 ms | 3006.097 ms | 11106.269 ms | 2279.649 ms | 2279.649 ms | 9433.358 ms | 3091.985 ms | 8228.367 ms | 6832.038 ms | 5380.842 ms | 6832.038 ms | 5304.877 ms | -12227.502 ms | 0.20× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 440.183 ms | 659.664 ms | 440.183 ms | 988.886 ms | 4116.495 ms | 879.145 ms | 1339.983 ms | 879.145 ms | 659.664 ms | 536.626 ms | 440.183 ms | 440.183 ms | 7902.549 ms | 1318.108 ms | 4116.495 ms | 7055.978 ms | 4116.495 ms | 7055.978 ms | 1600.298 ms | +219.481 ms | 1.50× |
| MoE 计算 | 2323.418 ms | 229.244 ms | 2323.418 ms | 347.515 ms | 343.866 ms | 183.395 ms | 204.967 ms | 275.093 ms | 157.196 ms | 1693.920 ms | 347.690 ms | 347.690 ms | 1438.769 ms | 165.056 ms | 626.349 ms | 1040.441 ms | 409.852 ms | 1040.441 ms | 429.832 ms | -2094.174 ms | 0.10× |
| GEMM | 490.096 ms | 48.356 ms | 490.096 ms | 73.304 ms | 72.534 ms | 38.685 ms | 43.235 ms | 58.027 ms | 33.158 ms | 357.311 ms | 73.341 ms | 73.341 ms | 303.490 ms | 34.816 ms | 132.121 ms | 219.468 ms | 86.453 ms | 219.468 ms | 90.668 ms | -441.740 ms | 0.10× |
| Elementwise / Norm | 16.632 ms | 25.571 ms | 16.632 ms | 20.355 ms | 42.699 ms | 34.095 ms | 25.571 ms | 34.095 ms | 25.571 ms | 12.866 ms | 14.206 ms | 20.355 ms | 78.924 ms | 37.195 ms | 50.737 ms | 67.649 ms | 37.883 ms | 67.649 ms | 42.619 ms | +8.940 ms | 1.54× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **0.1**,`b200_sxm` = **0.8**,后者高 **14.00×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TTFT?

| 算子大类 | `h20_96gb` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| Attention | 15233.599  (82.3%) | 3006.097  (75.7%) |
| MoE 计算 | 2323.418  (12.6%) | 229.244  (5.8%) |
| GEMM | 490.096  (2.6%) | 48.356  (1.2%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 440.183  (2.4%) | 659.664  (16.6%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **15233.60 ms**,占 82%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20_96gb` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 1002.03 ms(省 14231.57 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **2323.42 ms**,占 13%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20_96gb` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 152.83 ms(省 2170.59 ms),TTFT 放松后 max batch 才能拉大。

> ⚠️ **`h20_96gb` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 18503.927 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 18487.295 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 279.326 ms |
| MFU(Σ sol_math / 每步实测) | 99.91% |
| MBU(Σ sol_mem / 每步实测)  | 1.51% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 15233.599 | 82.3% | 1 |
| MoE 计算 | 2323.418 | 12.6% | 1 |
| GEMM | 490.096 | 2.6% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 440.183 | 2.4% | 1 |
| Elementwise / Norm | 16.632 | 0.1% | 3 |
| **合计** | **18503.927** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3968.932 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **193504.0** |
| prefill tokens/s(单 prefill worker) | 193504.0 |
| seq/s(请求速率) | 6.047 |
| seq/s/gpu | 0.7560 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.756 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 3.14 |
| 激活 activations | 88.44 |
| NCCL / 其他       | 4.20 |
| **合计**          | **144.92** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 3968.932 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3943.361 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 364.159 ms |
| MFU(Σ sol_math / 每步实测) | 99.36% |
| MBU(Σ sol_mem / 每步实测)  | 9.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 3.14 |
| 激活 activations  | 88.44 |
| NCCL / 其他        | 4.20 |
| **合计**           | **144.92** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3006.097 | 75.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 659.664 | 16.6% | 1 |
| MoE 计算 | 229.244 | 5.8% | 1 |
| GEMM | 48.356 | 1.2% | 4 |
| Elementwise / Norm | 25.571 | 0.6% | 3 |
| **合计** | **3968.932** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 18503.927 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 18487.295 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 279.326 ms |
| MFU(Σ sol_math / 每步实测) | 99.91% |
| MBU(Σ sol_mem / 每步实测)  | 1.51% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 15233.599 | 82.3% | 1 |
| MoE 计算 | 2323.418 | 12.6% | 1 |
| GEMM | 490.096 | 2.6% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 440.183 | 2.4% | 1 |
| Elementwise / Norm | 16.632 | 0.1% | 3 |
| **合计** | **18503.927** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 3709.709 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3689.353 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 341.862 ms |
| MFU(Σ sol_math / 每步实测) | 99.45% |
| MBU(Σ sol_mem / 每步实测)  | 9.22% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2279.649 | 61.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 988.886 | 26.7% | 1 |
| MoE 计算 | 347.515 | 9.4% | 1 |
| GEMM | 73.304 | 2.0% | 4 |
| Elementwise / Norm | 20.355 | 0.5% | 3 |
| **合计** | **3709.709** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 9393.057 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9350.358 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 638.081 ms |
| MFU(Σ sol_math / 每步实测) | 99.55% |
| MBU(Σ sol_mem / 每步实测)  | 6.79% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.86** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4817.463 | 51.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4116.495 | 43.8% | 1 |
| MoE 计算 | 343.866 | 3.7% | 1 |
| GEMM | 72.534 | 0.8% | 4 |
| Elementwise / Norm | 42.699 | 0.5% | 3 |
| **合计** | **9393.057** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4742.637 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1727296.0** |
| prefill tokens/s(单 prefill worker) | 1727296.0 |
| seq/s(请求速率) | 53.978 |
| seq/s/gpu | 0.8430 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.843 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 4.19 |
| 激活 activations | 117.92 |
| NCCL / 其他       | 4.20 |
| **合计**          | **136.04** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 4742.637 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4708.542 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 477.261 ms |
| MFU(Σ sol_math / 每步实测) | 99.28% |
| MBU(Σ sol_mem / 每步实测)  | 10.06% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 4.19 |
| 激活 activations  | 117.92 |
| NCCL / 其他        | 4.20 |
| **合计**           | **136.04** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3607.316 | 76.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 18.5% | 1 |
| MoE 计算 | 183.395 | 3.9% | 1 |
| GEMM | 38.685 | 0.8% | 4 |
| Elementwise / Norm | 34.095 | 0.7% | 3 |
| **合计** | **4742.637** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4301.398 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **178560.0** |
| prefill tokens/s(单 prefill worker) | 178560.0 |
| seq/s(请求速率) | 5.580 |
| seq/s/gpu | 0.6970 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.697 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 3.14 |
| 激活 activations | 88.44 |
| NCCL / 其他       | 4.20 |
| **合计**          | **144.92** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4301.398 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4275.826 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 364.159 ms |
| MFU(Σ sol_math / 每步实测) | 99.41% |
| MBU(Σ sol_mem / 每步实测)  | 8.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 3.14 |
| 激活 activations  | 88.44 |
| NCCL / 其他        | 4.20 |
| **合计**           | **144.92** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2687.641 | 62.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1339.983 | 31.2% | 1 |
| MoE 计算 | 204.967 | 4.8% | 1 |
| GEMM | 43.235 | 1.0% | 4 |
| Elementwise / Norm | 25.571 | 0.6% | 3 |
| **合计** | **4301.398** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4853.677 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1687808.0** |
| prefill tokens/s(单 prefill worker) | 1687808.0 |
| seq/s(请求速率) | 52.744 |
| seq/s/gpu | 0.8240 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.824 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 4.19 |
| 激活 activations | 117.92 |
| NCCL / 其他       | 4.20 |
| **合计**          | **136.04** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 4853.677 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4819.582 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 477.261 ms |
| MFU(Σ sol_math / 每步实测) | 99.30% |
| MBU(Σ sol_mem / 每步实测)  | 9.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 4.19 |
| 激活 activations  | 117.92 |
| NCCL / 其他        | 4.20 |
| **合计**           | **136.04** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3607.316 | 74.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 18.1% | 1 |
| MoE 计算 | 275.093 | 5.7% | 1 |
| GEMM | 58.027 | 1.2% | 4 |
| Elementwise / Norm | 34.095 | 0.7% | 3 |
| **合计** | **4853.677** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3881.686 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **197856.0** |
| prefill tokens/s(单 prefill worker) | 197856.0 |
| seq/s(请求速率) | 6.183 |
| seq/s/gpu | 0.7730 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.773 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 3.14 |
| 激活 activations | 88.44 |
| NCCL / 其他       | 4.20 |
| **合计**          | **144.92** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 3881.686 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3856.115 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 364.159 ms |
| MFU(Σ sol_math / 每步实测) | 99.34% |
| MBU(Σ sol_mem / 每步实测)  | 9.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 3.14 |
| 激活 activations  | 88.44 |
| NCCL / 其他        | 4.20 |
| **合计**           | **144.92** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3006.097 | 77.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 659.664 | 17.0% | 1 |
| MoE 计算 | 157.196 | 4.0% | 1 |
| GEMM | 33.158 | 0.9% | 4 |
| Elementwise / Norm | 25.571 | 0.7% | 3 |
| **合计** | **3881.686** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 13706.992 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13694.126 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 216.083 ms |
| MFU(Σ sol_math / 每步实测) | 99.91% |
| MBU(Σ sol_mem / 每步实测)  | 1.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 11106.269 | 81.0% | 1 |
| MoE 计算 | 1693.920 | 12.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 536.626 | 3.9% | 1 |
| GEMM | 357.311 | 2.6% | 4 |
| Elementwise / Norm | 12.866 | 0.1% | 3 |
| **合计** | **13706.992** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3155.069 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **81152.0** |
| prefill tokens/s(单 prefill worker) | 81152.0 |
| seq/s(请求速率) | 2.536 |
| seq/s/gpu | 0.3170 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.317 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 1.05 |
| 激活 activations | 29.48 |
| NCCL / 其他       | 4.20 |
| **合计**          | **120.74** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 3155.069 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3140.863 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 238.591 ms |
| MFU(Σ sol_math / 每步实测) | 99.55% |
| MBU(Σ sol_mem / 每步实测)  | 7.56% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2279.649 | 72.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 440.183 | 14.0% | 1 |
| MoE 计算 | 347.690 | 11.0% | 1 |
| GEMM | 73.341 | 2.3% | 4 |
| Elementwise / Norm | 14.206 | 0.5% | 3 |
| **合计** | **3155.069** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 3161.218 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3140.863 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 341.862 ms |
| MFU(Σ sol_math / 每步实测) | 99.36% |
| MBU(Σ sol_mem / 每步实测)  | 10.81% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2279.649 | 72.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 440.183 | 13.9% | 1 |
| MoE 计算 | 347.690 | 11.0% | 1 |
| GEMM | 73.341 | 2.3% | 4 |
| Elementwise / Norm | 20.355 | 0.6% | 3 |
| **合计** | **3161.218** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 19157.090 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 19078.166 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1325.507 ms |
| MFU(Σ sol_math / 每步实测) | 99.59% |
| MBU(Σ sol_mem / 每步实测)  | 6.92% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 9433.358 | 49.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7902.549 | 41.3% | 1 |
| MoE 计算 | 1438.769 | 7.5% | 1 |
| GEMM | 303.490 | 1.6% | 4 |
| Elementwise / Norm | 78.924 | 0.4% | 3 |
| **合计** | **19157.090** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**12**

### 在 max_bs=12 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4647.160 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **5288384.0** |
| prefill tokens/s(单 prefill worker) | 5288384.0 |
| seq/s(请求速率) | 165.262 |
| seq/s/gpu | 2.5820 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.582 |

### 在 max_bs=12 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 12.57 |
| 激活 activations | 353.76 |
| NCCL / 其他       | 4.20 |
| **合计**          | **380.26** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=12 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=12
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
| TTFT(单请求 prefill) | 4647.160 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4609.965 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 517.960 ms |
| MFU(Σ sol_math / 每步实测) | 99.20% |
| MBU(Σ sol_mem / 每步实测)  | 11.15% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 12.57 |
| 激活 activations  | 353.76 |
| NCCL / 其他        | 4.20 |
| **合计**           | **380.26** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3091.985 | 66.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1318.108 | 28.4% | 1 |
| MoE 计算 | 165.056 | 3.6% | 1 |
| Elementwise / Norm | 37.195 | 0.8% | 3 |
| GEMM | 34.816 | 0.7% | 4 |
| **合计** | **4647.160** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `tc_flops_float16` | `8,750,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `1,800,000,000,000` |
| `inter_bw_Bps` | `1.800e+12` |
| `inter_rack_bw_Bps` | `200000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 13154.069 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13103.332 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 758.196 ms |
| MFU(Σ sol_math / 每步实测) | 99.61% |
| MBU(Σ sol_mem / 每步实测)  | 5.76% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.86** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8228.367 | 62.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4116.495 | 31.3% | 1 |
| MoE 计算 | 626.349 | 4.8% | 1 |
| GEMM | 132.121 | 1.0% | 4 |
| Elementwise / Norm | 50.737 | 0.4% | 3 |
| **合计** | **13154.069** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 15215.574 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15147.925 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1136.149 ms |
| MFU(Σ sol_math / 每步实测) | 99.56% |
| MBU(Σ sol_mem / 每步实测)  | 7.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7055.978 | 46.4% | 1 |
| Attention | 6832.038 | 44.9% | 1 |
| MoE 计算 | 1040.441 | 6.8% | 1 |
| GEMM | 219.468 | 1.4% | 4 |
| Elementwise / Norm | 67.649 | 0.4% | 3 |
| **合计** | **15215.574** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 10031.525 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9993.642 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 566.119 ms |
| MFU(Σ sol_math / 每步实测) | 99.62% |
| MBU(Σ sol_mem / 每步实测)  | 5.64% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.86** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 5380.842 | 53.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4116.495 | 41.0% | 1 |
| MoE 计算 | 409.852 | 4.1% | 1 |
| GEMM | 86.453 | 0.9% | 4 |
| Elementwise / Norm | 37.883 | 0.4% | 3 |
| **合计** | **10031.525** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 15215.574 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15147.925 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1136.149 ms |
| MFU(Σ sol_math / 每步实测) | 99.56% |
| MBU(Σ sol_mem / 每步实测)  | 7.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7055.978 | 46.4% | 1 |
| Attention | 6832.038 | 44.9% | 1 |
| MoE 计算 | 1040.441 | 6.8% | 1 |
| GEMM | 219.468 | 1.4% | 4 |
| Elementwise / Norm | 67.649 | 0.4% | 3 |
| **合计** | **15215.574** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 7468.294 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7425.675 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 667.107 ms |
| MFU(Σ sol_math / 每步实测) | 99.43% |
| MBU(Σ sol_mem / 每步实测)  | 8.93% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 94.17 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **128.90** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 5304.877 | 71.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1600.298 | 21.4% | 1 |
| MoE 计算 | 429.832 | 5.8% | 1 |
| GEMM | 90.668 | 1.2% | 4 |
| Elementwise / Norm | 42.619 | 0.6% | 3 |
| **合计** | **7468.294** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b200_sxm | h200_sxm | ascend_950pr | h20_96gb | mi355x | b300_sxm | rtx5090 | l20 | gb300 | h800_sxm | gb200 | vera_rubin | rtx4090 | rtx4090_48gb | h100_sxm | mi308x | rtx_pro_6000 | rtx_pro_5000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 180 GiB | 141 GiB | 128 GiB | 96 GiB | 288 GiB | 288 GiB | 32 GiB | 48 GiB | 278 GiB | 80 GiB | 185 GiB | 288 GiB | 24 GiB | 48 GiB | 80 GiB | 192 GiB | 96 GiB | 72 GiB | b200_sxm=1.28×, h200_sxm=1.00×, ascend_950pr=0.91×, h20_96gb=0.68×, mi355x=2.04×, b300_sxm=2.04×, rtx5090=0.23×, l20=0.34×, gb300=1.97×, h800_sxm=0.57×, gb200=1.31×, vera_rubin=2.04×, rtx4090=0.17×, rtx4090_48gb=0.34×, h100_sxm=0.57×, mi308x=1.36×, rtx_pro_6000=0.68×, rtx_pro_5000=0.51× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 4.8 TB/s | 1.6 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 1.8 TB/s | 0.9 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 22.0 TB/s | 1.0 TB/s | 1.0 TB/s | 3.4 TB/s | 5.3 TB/s | 1.6 TB/s | 1.3 TB/s | b200_sxm=1.95×, h200_sxm=1.17×, ascend_950pr=0.39×, h20_96gb=1.00×, mi355x=1.95×, b300_sxm=1.95×, rtx5090=0.44×, l20=0.21×, gb300=1.95×, h800_sxm=0.82×, gb200=1.95×, vera_rubin=5.37×, rtx4090=0.25×, rtx4090_48gb=0.25×, h100_sxm=0.82×, mi308x=1.29×, rtx_pro_6000=0.39×, rtx_pro_5000=0.33× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 425 TFLOPS | 148 TFLOPS | 2517 TFLOPS | 2250 TFLOPS | 419 TFLOPS | 239 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 8750 TFLOPS | 330 TFLOPS | 330 TFLOPS | 989 TFLOPS | 203 TFLOPS | 468 TFLOPS | 274 TFLOPS | b200_sxm=15.20×, h200_sxm=6.68×, ascend_950pr=2.87×, h20_96gb=1.00×, mi355x=17.00×, b300_sxm=15.20×, rtx5090=2.83×, l20=1.61×, gb300=16.89×, h800_sxm=6.68×, gb200=16.89×, vera_rubin=59.12×, rtx4090=2.23×, rtx4090_48gb=2.23×, h100_sxm=6.68×, mi308x=1.37×, rtx_pro_6000=3.16×, rtx_pro_5000=1.85× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 296 TFLOPS | 5033 TFLOPS | 4500 TFLOPS | 838 TFLOPS | 478 TFLOPS | 5000 TFLOPS | 1979 TFLOPS | 5000 TFLOPS | 17500 TFLOPS | 661 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 406 TFLOPS | 1000 TFLOPS | 549 TFLOPS | b200_sxm=15.20×, h200_sxm=6.68×, ascend_950pr=2.70×, h20_96gb=1.00×, mi355x=17.00×, b300_sxm=15.20×, rtx5090=2.83×, l20=1.61×, gb300=16.89×, h800_sxm=6.69×, gb200=16.89×, vera_rubin=59.12×, rtx4090=2.23×, rtx4090_48gb=2.23×, h100_sxm=6.68×, mi308x=1.37×, rtx_pro_6000=3.38×, rtx_pro_5000=1.85× |
| FP4 TFLOPS | — | 9000 TFLOPS | — | 1600 TFLOPS | — | 10066 TFLOPS | 13125 TFLOPS | 1678 TFLOPS | — | 15000 TFLOPS | — | 10000 TFLOPS | 50000 TFLOPS | — | — | — | — | 2000 TFLOPS | 1098 TFLOPS | b200_sxm=—, h200_sxm=—, ascend_950pr=—, h20_96gb=—, mi355x=—, b300_sxm=—, rtx5090=—, l20=—, gb300=—, h800_sxm=—, gb200=—, vera_rubin=—, rtx4090=—, rtx4090_48gb=—, h100_sxm=—, mi308x=—, rtx_pro_6000=—, rtx_pro_5000=— |
| TDP | 400 W | 1000 W | 700 W | 600 W | 500 W | 750 W | 1400 W | 575 W | 275 W | 1400 W | 700 W | 1200 W | 1600 W | 450 W | 450 W | 700 W | 650 W | 600 W | 250 W | b200_sxm=2.50×, h200_sxm=1.75×, ascend_950pr=1.50×, h20_96gb=1.25×, mi355x=1.88×, b300_sxm=3.50×, rtx5090=1.44×, l20=0.69×, gb300=3.50×, h800_sxm=1.75×, gb200=3.00×, vera_rubin=4.00×, rtx4090=1.12×, rtx4090_48gb=1.12×, h100_sxm=1.75×, mi308x=1.62×, rtx_pro_6000=1.50×, rtx_pro_5000=0.62× |
| SM 架构版本 | 90 | 100 | 90 | 0 | 90 | 0 | 103 | 100 | 89 | 103 | 90 | 100 | 110 | 89 | 89 | 90 | 0 | 100 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 450 GB/s | 150 GB/s | 450 GB/s | 538 GB/s | 900 GB/s | 48 GB/s | 25 GB/s | 900 GB/s | 200 GB/s | 900 GB/s | 1800 GB/s | 28 GB/s | 28 GB/s | 450 GB/s | 448 GB/s | 48 GB/s | 48 GB/s | b200_sxm=2.00×, h200_sxm=1.00×, ascend_950pr=0.33×, h20_96gb=1.00×, mi355x=1.19×, b300_sxm=2.00×, rtx5090=0.11×, l20=0.06×, gb300=2.00×, h800_sxm=0.44×, gb200=2.00×, vera_rubin=4.00×, rtx4090=0.06×, rtx4090_48gb=0.06×, h100_sxm=1.00×, mi308x=1.00×, rtx_pro_6000=0.11×, rtx_pro_5000=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 900 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | b200_sxm=2.00×, h200_sxm=1.00×, ascend_950pr=1.00×, h20_96gb=1.00×, mi355x=1.00×, b300_sxm=2.00×, rtx5090=1.00×, l20=1.00×, gb300=18.00×, h800_sxm=1.00×, gb200=18.00×, vera_rubin=36.00×, rtx4090=1.00×, rtx4090_48gb=1.00×, h100_sxm=1.00×, mi308x=1.00×, rtx_pro_6000=1.00×, rtx_pro_5000=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | fullmesh | nvswitch | pcie | pcie | nvswitch | nvswitch | nvswitch | nvswitch | pcie | pcie | nvswitch | fullmesh | pcie | pcie | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | b200_sxm=2.00×, h200_sxm=1.00×, ascend_950pr=1.00×, h20_96gb=1.00×, mi355x=1.00×, b300_sxm=2.00×, rtx5090=1.00×, l20=0.50×, gb300=1.00×, h800_sxm=1.00×, gb200=1.00×, vera_rubin=2.00×, rtx4090=0.50×, rtx4090_48gb=0.50×, h100_sxm=1.00×, mi308x=1.00×, rtx_pro_6000=1.00×, rtx_pro_5000=1.00× |

## 端到端对比

| 指标 | h20 | b200_sxm | h200_sxm | ascend_950pr | h20_96gb | mi355x | b300_sxm | rtx5090 | l20 | gb300 | h800_sxm | gb200 | vera_rubin | rtx4090 | rtx4090_48gb | h100_sxm | mi308x | rtx_pro_6000 | rtx_pro_5000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **4** | **1** | **1** | **1** | **1** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 64 | 256 | 8 | 8 | 8 | 8 | 8 | 8 | — |
| TTFT | 62937.635 ms | 4352.045 ms | 10189.392 ms | 23965.458 ms | 62937.635 ms | 4392.994 ms | 4293.881 ms | 29221.230 ms | 54370.651 ms | 3907.044 ms | 11298.671 ms | 3962.564 ms | 4852.931 ms | 42059.589 ms | 42059.589 ms | 10201.690 ms | 46318.125 ms | 26985.296 ms | 40313.445 ms | b200_sxm=0.07×, h200_sxm=0.16×, ascend_950pr=0.38×, h20_96gb=1.00×, mi355x=0.07×, b300_sxm=0.07×, rtx5090=0.46×, l20=0.86×, gb300=0.06×, h800_sxm=0.18×, gb200=0.06×, vera_rubin=0.08×, rtx4090=0.67×, rtx4090_48gb=0.67×, h100_sxm=0.16×, mi308x=0.74×, rtx_pro_6000=0.43×, rtx_pro_5000=0.64×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b200_sxm=—, h200_sxm=—, ascend_950pr=—, h20_96gb=—, mi355x=—, b300_sxm=—, rtx5090=—, l20=—, gb300=—, h800_sxm=—, gb200=—, vera_rubin=—, rtx4090=—, rtx4090_48gb=—, h100_sxm=—, mi308x=—, rtx_pro_6000=—, rtx_pro_5000=—  (越低越好) |
| tokens/s/gpu | 0.016 | 0.230 | 0.098 | 0.042 | 0.016 | 0.228 | 0.233 | 0.034 | 0.018 | 0.256 | 0.089 | 0.252 | 0.824 | 0.024 | 0.024 | 0.098 | 0.022 | 0.037 | 0.025 | b200_sxm=14.38×, h200_sxm=6.12×, ascend_950pr=2.62×, h20_96gb=1.00×, mi355x=14.25×, b300_sxm=14.56×, rtx5090=2.12×, l20=1.12×, gb300=16.00×, h800_sxm=5.56×, gb200=15.75×, vera_rubin=51.50×, rtx4090=1.50×, rtx4090_48gb=1.50×, h100_sxm=6.12×, mi308x=1.38×, rtx_pro_6000=2.31×, rtx_pro_5000=1.56×  (越高越好) |
| Σ sol_math(SDK 口径) | 62904.371 ms | 4334.998 ms | 10160.979 ms | 23880.220 ms | 62904.371 ms | 4375.947 ms | 4276.834 ms | 29145.463 ms | 54212.804 ms | 3889.996 ms | 11257.960 ms | 3945.516 ms | 4828.134 ms | 41924.291 ms | 41924.291 ms | 10160.979 ms | 46292.393 ms | 26899.898 ms | 40211.971 ms | b200_sxm=0.07×, h200_sxm=0.16×, ascend_950pr=0.38×, h20_96gb=1.00×, mi355x=0.07×, b300_sxm=0.07×, rtx5090=0.46×, l20=0.86×, gb300=0.06×, h800_sxm=0.18×, gb200=0.06×, vera_rubin=0.08×, rtx4090=0.67×, rtx4090_48gb=0.67×, h100_sxm=0.16×, mi308x=0.74×, rtx_pro_6000=0.43×, rtx_pro_5000=0.64×  (越低越好) |
| Σ sol_mem(SDK 口径) | 531.463 ms | 245.768 ms | 453.958 ms | 1259.063 ms | 531.463 ms | 245.768 ms | 245.768 ms | 1092.302 ms | 2521.987 ms | 240.479 ms | 650.447 ms | 240.479 ms | 345.755 ms | 2161.704 ms | 2161.704 ms | 650.447 ms | 411.132 ms | 1231.148 ms | 1462.905 ms | b200_sxm=0.46×, h200_sxm=0.85×, ascend_950pr=2.37×, h20_96gb=1.00×, mi355x=0.46×, b300_sxm=0.46×, rtx5090=2.06×, l20=4.75×, gb300=0.45×, h800_sxm=1.22×, gb200=0.45×, vera_rubin=0.65×, rtx4090=4.07×, rtx4090_48gb=4.07×, h100_sxm=1.22×, mi308x=0.77×, rtx_pro_6000=2.32×, rtx_pro_5000=2.75×  (越低越好) |
| MFU | 99.95 % | 99.61 % | 99.72 % | 99.64 % | 99.95 % | 99.61 % | 99.60 % | 99.74 % | 99.71 % | 99.56 % | 99.64 % | 99.57 % | 99.49 % | 99.68 % | 99.68 % | 99.60 % | 99.94 % | 99.68 % | 99.75 % | b200_sxm=1.00×, h200_sxm=1.00×, ascend_950pr=1.00×, h20_96gb=1.00×, mi355x=1.00×, b300_sxm=1.00×, rtx5090=1.00×, l20=1.00×, gb300=1.00×, h800_sxm=1.00×, gb200=1.00×, vera_rubin=1.00×, rtx4090=1.00×, rtx4090_48gb=1.00×, h100_sxm=1.00×, mi308x=1.00×, rtx_pro_6000=1.00×, rtx_pro_5000=1.00×  (越高越好) |
| MBU | 0.84 % | 5.65 % | 4.46 % | 5.25 % | 0.84 % | 5.59 % | 5.72 % | 3.74 % | 4.64 % | 6.16 % | 5.76 % | 6.07 % | 7.12 % | 5.14 % | 5.14 % | 6.38 % | 0.89 % | 4.56 % | 3.63 % | b200_sxm=6.69×, h200_sxm=5.28×, ascend_950pr=6.22×, h20_96gb=1.00×, mi355x=6.63×, b300_sxm=6.78×, rtx5090=4.43×, l20=5.49×, gb300=7.29×, h800_sxm=6.82×, gb200=7.19×, vera_rubin=8.44×, rtx4090=6.09×, rtx4090_48gb=6.09×, h100_sxm=7.55×, mi308x=1.05×, rtx_pro_6000=5.40×, rtx_pro_5000=4.30×  (越高越好) |
| 显存合计 / 容量 | 151.3 / 141 GiB (✅) | 114.4 / 180 GiB (✅) | 151.3 / 141 GiB (✅) | 159.4 / 128 GiB (❌ OOM) | 151.3 / 96 GiB (❌ OOM) | 114.4 / 288 GiB (✅) | 114.4 / 288 GiB (✅) | 114.4 / 32 GiB (❌ OOM) | 151.3 / 48 GiB (❌ OOM) | 75.0 / 278 GiB (✅) | 151.3 / 80 GiB (❌ OOM) | 75.0 / 185 GiB (✅) | 258.1 / 288 GiB (✅) | 151.3 / 24 GiB (❌ OOM) | 151.3 / 48 GiB (❌ OOM) | 151.3 / 80 GiB (❌ OOM) | 151.3 / 192 GiB (✅) | 114.4 / 96 GiB (✅) | 114.4 / 72 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | h20 | b200_sxm | h200_sxm | ascend_950pr | h20_96gb | mi355x | b300_sxm | rtx5090 | l20 | gb300 | h800_sxm | gb200 | vera_rubin | rtx4090 | rtx4090_48gb | h100_sxm | mi308x | rtx_pro_6000 | rtx_pro_5000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | max_bs=1  TPOT=4352.05ms  tok/s/gpu=117632.0 | — | — | — | — | — | max_bs=1  TPOT=4392.99ms  tok/s/gpu=116544.0 | max_bs=1  TPOT=4293.88ms  tok/s/gpu=119232.0 | — | — | max_bs=1  TPOT=3907.04ms  tok/s/gpu=1048384.0 | — | max_bs=1  TPOT=3962.56ms  tok/s/gpu=1033664.0 | max_bs=4  TPOT=4852.93ms  tok/s/gpu=3376128.0 | — | — | — | — | — | — |

## 大类耗时对比

| 算子大类 | h20 | b200_sxm | h200_sxm | ascend_950pr | h20_96gb | mi355x | b300_sxm | rtx5090 | l20 | gb300 | h800_sxm | gb200 | vera_rubin | rtx4090 | rtx4090_48gb | h100_sxm | mi308x | rtx_pro_6000 | rtx_pro_5000 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 56398.199 ms | 3709.748 ms | 8439.771 ms | 19639.843 ms | 56398.199 ms | 3316.750 ms | 3709.748 ms | 19921.082 ms | 34924.408 ms | 3338.773 ms | 8439.771 ms | 3338.773 ms | 3815.741 ms | 25293.738 ms | 25293.738 ms | 8439.771 ms | 41117.898 ms | 17835.328 ms | 30463.261 ms | -52688.450 ms | 0.07× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 ms | 440.183 ms | 879.145 ms | 3199.377 ms | 879.145 ms | 893.729 ms | 440.183 ms | 8231.771 ms | 15803.877 ms | 440.183 ms | 1976.552 ms | 440.183 ms | 879.145 ms | 14110.735 ms | 14110.735 ms | 879.145 ms | 1072.031 ms | 8231.771 ms | 8231.771 ms | -438.963 ms | 0.50× |
| MoE 计算 | 4646.835 ms | 152.829 ms | 695.381 ms | 859.665 ms | 4646.835 ms | 136.644 ms | 104.797 ms | 819.704 ms | 2877.538 ms | 91.698 ms | 695.029 ms | 137.546 ms | 110.037 ms | 2080.882 ms | 2080.882 ms | 695.381 ms | 3387.841 ms | 687.732 ms | 1252.699 ms | -4494.006 ms | 0.03× |
| GEMM | 980.192 ms | 32.237 ms | 146.682 ms | 181.335 ms | 980.192 ms | 28.823 ms | 22.106 ms | 172.906 ms | 606.981 ms | 19.342 ms | 146.608 ms | 29.014 ms | 23.211 ms | 438.936 ms | 438.936 ms | 146.682 ms | 714.623 ms | 145.068 ms | 264.241 ms | -947.954 ms | 0.03× |
| Elementwise / Norm | 33.264 ms | 17.048 ms | 28.413 ms | 85.238 ms | 33.264 ms | 17.048 ms | 17.048 ms | 75.767 ms | 157.848 ms | 17.048 ms | 40.711 ms | 17.048 ms | 24.796 ms | 135.298 ms | 135.298 ms | 40.711 ms | 25.732 ms | 85.398 ms | 101.474 ms | -16.216 ms | 0.51× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`b200_sxm` = **0.2**,后者高 **14.38×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| Attention | 56398.199  (89.6%) | 3709.748  (85.2%) |
| MoE 计算 | 4646.835  (7.4%) | 152.829  (3.5%) |
| GEMM | 980.192  (1.6%) | 32.237  (0.7%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145  (1.4%) | 440.183  (10.1%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **56398.20 ms**,占 90%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 3709.75 ms(省 52688.45 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **4646.84 ms**,占 7%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 305.66 ms(省 4341.18 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 62937.635 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 62904.371 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 531.463 ms |
| MFU(Σ sol_math / 每步实测) | 99.95% |
| MBU(Σ sol_mem / 每步实测)  | 0.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 56398.199 | 89.6% | 1 |
| MoE 计算 | 4646.835 | 7.4% | 1 |
| GEMM | 980.192 | 1.6% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 1.4% | 1 |
| Elementwise / Norm | 33.264 | 0.1% | 3 |
| **合计** | **62937.635** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4352.045 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **117632.0** |
| prefill tokens/s(单 prefill worker) | 117632.0 |
| seq/s(请求速率) | 1.838 |
| seq/s/gpu | 0.2300 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.230 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 2.09 |
| 激活 activations | 58.96 |
| NCCL / 其他       | 4.20 |
| **合计**          | **114.39** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 4352.045 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4334.998 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 245.768 ms |
| MFU(Σ sol_math / 每步实测) | 99.61% |
| MBU(Σ sol_mem / 每步实测)  | 5.65% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3709.748 | 85.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 440.183 | 10.1% | 1 |
| MoE 计算 | 152.829 | 3.5% | 1 |
| GEMM | 32.237 | 0.7% | 4 |
| Elementwise / Norm | 17.048 | 0.4% | 3 |
| **合计** | **4352.045** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 10189.392 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 10160.979 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 453.958 ms |
| MFU(Σ sol_math / 每步实测) | 99.72% |
| MBU(Σ sol_mem / 每步实测)  | 4.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8439.771 | 82.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 8.6% | 1 |
| MoE 计算 | 695.381 | 6.8% | 1 |
| GEMM | 146.682 | 1.4% | 4 |
| Elementwise / Norm | 28.413 | 0.3% | 3 |
| **合计** | **10189.392** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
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
| TTFT(单请求 prefill) | 23965.458 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 23880.220 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1259.063 ms |
| MFU(Σ sol_math / 每步实测) | 99.64% |
| MBU(Σ sol_mem / 每步实测)  | 5.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 94.17 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **159.43** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19639.843 | 82.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3199.377 | 13.3% | 1 |
| MoE 计算 | 859.665 | 3.6% | 1 |
| GEMM | 181.335 | 0.8% | 4 |
| Elementwise / Norm | 85.238 | 0.4% | 3 |
| **合计** | **23965.458** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 62937.635 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 62904.371 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 531.463 ms |
| MFU(Σ sol_math / 每步实测) | 99.95% |
| MBU(Σ sol_mem / 每步实测)  | 0.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 56398.199 | 89.6% | 1 |
| MoE 计算 | 4646.835 | 7.4% | 1 |
| GEMM | 980.192 | 1.6% | 4 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 1.4% | 1 |
| Elementwise / Norm | 33.264 | 0.1% | 3 |
| **合计** | **62937.635** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4392.994 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **116544.0** |
| prefill tokens/s(单 prefill worker) | 116544.0 |
| seq/s(请求速率) | 1.821 |
| seq/s/gpu | 0.2280 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.228 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 2.09 |
| 激活 activations | 58.96 |
| NCCL / 其他       | 4.20 |
| **合计**          | **114.39** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 4392.994 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4375.947 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 245.768 ms |
| MFU(Σ sol_math / 每步实测) | 99.61% |
| MBU(Σ sol_mem / 每步实测)  | 5.59% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3316.750 | 75.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 893.729 | 20.3% | 1 |
| MoE 计算 | 136.644 | 3.1% | 1 |
| GEMM | 28.823 | 0.7% | 4 |
| Elementwise / Norm | 17.048 | 0.4% | 3 |
| **合计** | **4392.994** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4293.881 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **119232.0** |
| prefill tokens/s(单 prefill worker) | 119232.0 |
| seq/s(请求速率) | 1.863 |
| seq/s/gpu | 0.2330 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.233 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 2.09 |
| 激活 activations | 58.96 |
| NCCL / 其他       | 4.20 |
| **合计**          | **114.39** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 4293.881 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4276.834 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 245.768 ms |
| MFU(Σ sol_math / 每步实测) | 99.60% |
| MBU(Σ sol_mem / 每步实测)  | 5.72% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3709.748 | 86.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 440.183 | 10.3% | 1 |
| MoE 计算 | 104.797 | 2.4% | 1 |
| GEMM | 22.106 | 0.5% | 4 |
| Elementwise / Norm | 17.048 | 0.4% | 3 |
| **合计** | **4293.881** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 29221.230 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 29145.463 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1092.302 ms |
| MFU(Σ sol_math / 每步实测) | 99.74% |
| MBU(Σ sol_mem / 每步实测)  | 3.74% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19921.082 | 68.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8231.771 | 28.2% | 1 |
| MoE 计算 | 819.704 | 2.8% | 1 |
| GEMM | 172.906 | 0.6% | 4 |
| Elementwise / Norm | 75.767 | 0.3% | 3 |
| **合计** | **29221.230** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 54370.651 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 54212.804 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2521.987 ms |
| MFU(Σ sol_math / 每步实测) | 99.71% |
| MBU(Σ sol_mem / 每步实测)  | 4.64% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 34924.408 | 64.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 15803.877 | 29.1% | 1 |
| MoE 计算 | 2877.538 | 5.3% | 1 |
| GEMM | 606.981 | 1.1% | 4 |
| Elementwise / Norm | 157.848 | 0.3% | 3 |
| **合计** | **54370.651** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3907.044 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1048384.0** |
| prefill tokens/s(单 prefill worker) | 1048384.0 |
| seq/s(请求速率) | 16.381 |
| seq/s/gpu | 0.2560 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.256 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 2.09 |
| 激活 activations | 58.96 |
| NCCL / 其他       | 4.20 |
| **合计**          | **74.98** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 3907.044 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3889.996 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 240.479 ms |
| MFU(Σ sol_math / 每步实测) | 99.56% |
| MBU(Σ sol_mem / 每步实测)  | 6.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.98** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3338.773 | 85.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 440.183 | 11.3% | 1 |
| MoE 计算 | 91.698 | 2.3% | 1 |
| GEMM | 19.342 | 0.5% | 4 |
| Elementwise / Norm | 17.048 | 0.4% | 3 |
| **合计** | **3907.044** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 11298.671 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11257.960 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 650.447 ms |
| MFU(Σ sol_math / 每步实测) | 99.64% |
| MBU(Σ sol_mem / 每步实测)  | 5.76% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8439.771 | 74.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1976.552 | 17.5% | 1 |
| MoE 计算 | 695.029 | 6.2% | 1 |
| GEMM | 146.608 | 1.3% | 4 |
| Elementwise / Norm | 40.711 | 0.4% | 3 |
| **合计** | **11298.671** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3962.564 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1033664.0** |
| prefill tokens/s(单 prefill worker) | 1033664.0 |
| seq/s(请求速率) | 16.151 |
| seq/s/gpu | 0.2520 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.252 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 2.09 |
| 激活 activations | 58.96 |
| NCCL / 其他       | 4.20 |
| **合计**          | **74.98** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 3962.564 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3945.516 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 240.479 ms |
| MFU(Σ sol_math / 每步实测) | 99.57% |
| MBU(Σ sol_mem / 每步实测)  | 6.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.98** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3338.773 | 84.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 440.183 | 11.1% | 1 |
| MoE 计算 | 137.546 | 3.5% | 1 |
| GEMM | 29.014 | 0.7% | 4 |
| Elementwise / Norm | 17.048 | 0.4% | 3 |
| **合计** | **3962.564** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4852.931 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **3376128.0** |
| prefill tokens/s(单 prefill worker) | 3376128.0 |
| seq/s(请求速率) | 52.752 |
| seq/s/gpu | 0.8240 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.824 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 8.38 |
| 激活 activations | 235.84 |
| NCCL / 其他       | 4.20 |
| **合计**          | **258.15** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 4852.931 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4828.134 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 345.755 ms |
| MFU(Σ sol_math / 每步实测) | 99.49% |
| MBU(Σ sol_mem / 每步实测)  | 7.12% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 8.38 |
| 激活 activations  | 235.84 |
| NCCL / 其他        | 4.20 |
| **合计**           | **258.15** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3815.741 | 78.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 18.1% | 1 |
| MoE 计算 | 110.037 | 2.3% | 1 |
| Elementwise / Norm | 24.796 | 0.5% | 3 |
| GEMM | 23.211 | 0.5% | 4 |
| **合计** | **4852.931** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `tc_flops_float16` | `8,750,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `1,800,000,000,000` |
| `inter_bw_Bps` | `1.800e+12` |
| `inter_rack_bw_Bps` | `200000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 42059.589 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 41924.291 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2161.704 ms |
| MFU(Σ sol_math / 每步实测) | 99.68% |
| MBU(Σ sol_mem / 每步实测)  | 5.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25293.738 | 60.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14110.735 | 33.5% | 1 |
| MoE 计算 | 2080.882 | 4.9% | 1 |
| GEMM | 438.936 | 1.0% | 4 |
| Elementwise / Norm | 135.298 | 0.3% | 3 |
| **合计** | **42059.589** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 42059.589 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 41924.291 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2161.704 ms |
| MFU(Σ sol_math / 每步实测) | 99.68% |
| MBU(Σ sol_mem / 每步实测)  | 5.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25293.738 | 60.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14110.735 | 33.5% | 1 |
| MoE 计算 | 2080.882 | 4.9% | 1 |
| GEMM | 438.936 | 1.0% | 4 |
| Elementwise / Norm | 135.298 | 0.3% | 3 |
| **合计** | **42059.589** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 10201.690 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 10160.979 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 650.447 ms |
| MFU(Σ sol_math / 每步实测) | 99.60% |
| MBU(Σ sol_mem / 每步实测)  | 6.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8439.771 | 82.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 879.145 | 8.6% | 1 |
| MoE 计算 | 695.381 | 6.8% | 1 |
| GEMM | 146.682 | 1.4% | 4 |
| Elementwise / Norm | 40.711 | 0.4% | 3 |
| **合计** | **10201.690** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 46318.125 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 46292.393 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 411.132 ms |
| MFU(Σ sol_math / 每步实测) | 99.94% |
| MBU(Σ sol_mem / 每步实测)  | 0.89% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 41117.898 | 88.8% | 1 |
| MoE 计算 | 3387.841 | 7.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1072.031 | 2.3% | 1 |
| GEMM | 714.623 | 1.5% | 4 |
| Elementwise / Norm | 25.732 | 0.1% | 3 |
| **合计** | **46318.125** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 26985.296 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 26899.898 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1231.148 ms |
| MFU(Σ sol_math / 每步实测) | 99.68% |
| MBU(Σ sol_mem / 每步实测)  | 4.56% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17835.328 | 66.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8231.771 | 30.5% | 1 |
| MoE 计算 | 687.732 | 2.5% | 1 |
| GEMM | 145.068 | 0.5% | 4 |
| Elementwise / Norm | 85.398 | 0.3% | 3 |
| **合计** | **26985.296** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 40313.445 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 40211.971 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1462.905 ms |
| MFU(Σ sol_math / 每步实测) | 99.75% |
| MBU(Σ sol_mem / 每步实测)  | 3.63% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30463.261 | 75.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8231.771 | 20.4% | 1 |
| MoE 计算 | 1252.699 | 3.1% | 1 |
| GEMM | 264.241 | 0.7% | 4 |
| Elementwise / Norm | 101.474 | 0.3% | 3 |
| **合计** | **40313.445** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | gb200 | h20_96gb | b200_sxm | h20 | l20 | ascend_950pr | h800_sxm | gb300 | rtx4090_48gb | b300_sxm | h200_sxm | mi355x | mi308x | rtx5090 | rtx_pro_5000 | h100_sxm | vera_rubin | rtx4090 | rtx_pro_6000 | 对比(vs gb200) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 185 GiB | 96 GiB | 180 GiB | 141 GiB | 48 GiB | 128 GiB | 80 GiB | 278 GiB | 48 GiB | 288 GiB | 141 GiB | 288 GiB | 192 GiB | 32 GiB | 72 GiB | 80 GiB | 288 GiB | 24 GiB | 96 GiB | h20_96gb=0.52×, b200_sxm=0.97×, h20=0.76×, l20=0.26×, ascend_950pr=0.69×, h800_sxm=0.43×, gb300=1.50×, rtx4090_48gb=0.26×, b300_sxm=1.56×, h200_sxm=0.76×, mi355x=1.56×, mi308x=1.04×, rtx5090=0.17×, rtx_pro_5000=0.39×, h100_sxm=0.43×, vera_rubin=1.56×, rtx4090=0.13×, rtx_pro_6000=0.52× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 4.1 TB/s | 0.9 TB/s | 1.6 TB/s | 3.4 TB/s | 8.0 TB/s | 1.0 TB/s | 8.0 TB/s | 4.8 TB/s | 8.0 TB/s | 5.3 TB/s | 1.8 TB/s | 1.3 TB/s | 3.4 TB/s | 22.0 TB/s | 1.0 TB/s | 1.6 TB/s | h20_96gb=0.51×, b200_sxm=1.00×, h20=0.51×, l20=0.11×, ascend_950pr=0.20×, h800_sxm=0.42×, gb300=1.00×, rtx4090_48gb=0.13×, b300_sxm=1.00×, h200_sxm=0.60×, mi355x=1.00×, mi308x=0.66×, rtx5090=0.23×, rtx_pro_5000=0.17×, h100_sxm=0.42×, vera_rubin=2.75×, rtx4090=0.13×, rtx_pro_6000=0.20× |
| BF16/FP16 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 239 TFLOPS | 425 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 330 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 203 TFLOPS | 419 TFLOPS | 274 TFLOPS | 989 TFLOPS | 8750 TFLOPS | 330 TFLOPS | 468 TFLOPS | h20_96gb=0.06×, b200_sxm=0.90×, h20=0.06×, l20=0.10×, ascend_950pr=0.17×, h800_sxm=0.40×, gb300=1.00×, rtx4090_48gb=0.13×, b300_sxm=0.90×, h200_sxm=0.40×, mi355x=1.01×, mi308x=0.08×, rtx5090=0.17×, rtx_pro_5000=0.11×, h100_sxm=0.40×, vera_rubin=3.50×, rtx4090=0.13×, rtx_pro_6000=0.19× |
| FP8 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 478 TFLOPS | 800 TFLOPS | 1979 TFLOPS | 5000 TFLOPS | 661 TFLOPS | 4500 TFLOPS | 1978 TFLOPS | 5033 TFLOPS | 406 TFLOPS | 838 TFLOPS | 549 TFLOPS | 1978 TFLOPS | 17500 TFLOPS | 661 TFLOPS | 1000 TFLOPS | h20_96gb=0.06×, b200_sxm=0.90×, h20=0.06×, l20=0.10×, ascend_950pr=0.16×, h800_sxm=0.40×, gb300=1.00×, rtx4090_48gb=0.13×, b300_sxm=0.90×, h200_sxm=0.40×, mi355x=1.01×, mi308x=0.08×, rtx5090=0.17×, rtx_pro_5000=0.11×, h100_sxm=0.40×, vera_rubin=3.50×, rtx4090=0.13×, rtx_pro_6000=0.20× |
| FP4 TFLOPS | 10000 TFLOPS | — | 9000 TFLOPS | — | — | 1600 TFLOPS | — | 15000 TFLOPS | — | 13125 TFLOPS | — | 10066 TFLOPS | — | 1678 TFLOPS | 1098 TFLOPS | — | 50000 TFLOPS | — | 2000 TFLOPS | h20_96gb=—, b200_sxm=0.90×, h20=—, l20=—, ascend_950pr=0.16×, h800_sxm=—, gb300=1.50×, rtx4090_48gb=—, b300_sxm=1.31×, h200_sxm=—, mi355x=1.01×, mi308x=—, rtx5090=0.17×, rtx_pro_5000=0.11×, h100_sxm=—, vera_rubin=5.00×, rtx4090=—, rtx_pro_6000=0.20× |
| TDP | 1200 W | 500 W | 1000 W | 400 W | 275 W | 600 W | 700 W | 1400 W | 450 W | 1400 W | 700 W | 750 W | 650 W | 575 W | 250 W | 700 W | 1600 W | 450 W | 600 W | h20_96gb=0.42×, b200_sxm=0.83×, h20=0.33×, l20=0.23×, ascend_950pr=0.50×, h800_sxm=0.58×, gb300=1.17×, rtx4090_48gb=0.38×, b300_sxm=1.17×, h200_sxm=0.58×, mi355x=0.62×, mi308x=0.54×, rtx5090=0.48×, rtx_pro_5000=0.21×, h100_sxm=0.58×, vera_rubin=1.33×, rtx4090=0.38×, rtx_pro_6000=0.50× |
| SM 架构版本 | 100 | 90 | 100 | 90 | 89 | 0 | 90 | 103 | 89 | 103 | 90 | 0 | 0 | 100 | 100 | 90 | 110 | 89 | 100 | — |
| 每节点 GPU 数 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 25 GB/s | 150 GB/s | 200 GB/s | 900 GB/s | 28 GB/s | 900 GB/s | 450 GB/s | 538 GB/s | 448 GB/s | 48 GB/s | 48 GB/s | 450 GB/s | 1800 GB/s | 28 GB/s | 48 GB/s | h20_96gb=0.50×, b200_sxm=1.00×, h20=0.50×, l20=0.03×, ascend_950pr=0.17×, h800_sxm=0.22×, gb300=1.00×, rtx4090_48gb=0.03×, b300_sxm=1.00×, h200_sxm=0.50×, mi355x=0.60×, mi308x=0.50×, rtx5090=0.05×, rtx_pro_5000=0.05×, h100_sxm=0.50×, vera_rubin=2.00×, rtx4090=0.03×, rtx_pro_6000=0.05× |
| 节点间单 GPU 带宽 | 900 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | h20_96gb=0.06×, b200_sxm=0.11×, h20=0.06×, l20=0.06×, ascend_950pr=0.06×, h800_sxm=0.06×, gb300=1.00×, rtx4090_48gb=0.06×, b300_sxm=0.11×, h200_sxm=0.06×, mi355x=0.06×, mi308x=0.06×, rtx5090=0.06×, rtx_pro_5000=0.06×, h100_sxm=0.06×, vera_rubin=2.00×, rtx4090=0.06×, rtx_pro_6000=0.06× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | pcie | fullmesh | nvswitch | nvswitch | pcie | nvswitch | nvswitch | fullmesh | fullmesh | pcie | pcie | nvswitch | nvswitch | pcie | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, h20=1.00×, l20=0.50×, ascend_950pr=1.00×, h800_sxm=1.00×, gb300=1.00×, rtx4090_48gb=0.50×, b300_sxm=2.00×, h200_sxm=1.00×, mi355x=1.00×, mi308x=1.00×, rtx5090=1.00×, rtx_pro_5000=1.00×, h100_sxm=1.00×, vera_rubin=2.00×, rtx4090=0.50×, rtx_pro_6000=1.00× |

## 端到端对比

| 指标 | gb200 | h20_96gb | b200_sxm | h20 | l20 | ascend_950pr | h800_sxm | gb300 | rtx4090_48gb | b300_sxm | h200_sxm | mi355x | mi308x | rtx5090 | rtx_pro_5000 | h100_sxm | vera_rubin | rtx4090 | rtx_pro_6000 | 对比(vs gb200) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **42** | **2** | **40** | **3** | **1** | **6** | **1** | **44** | **1** | **41** | **16** | **28** | **4** | **1** | **3** | **1** | **64** | **1** | **3** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 2688 | 16 | 320 | 24 | 8 | 24 | 8 | 2816 | 8 | 328 | 128 | 224 | 32 | 8 | 24 | 8 | 4096 | 8 | 24 | — |
| TTFT | 4924.217 ms | 2727.038 ms | 4960.860 ms | 4089.153 ms | 2764.392 ms | 4622.116 ms | 440.812 ms | 4967.719 ms | 2337.276 ms | 4898.505 ms | 4786.559 ms | 4859.912 ms | 4190.921 ms | 1402.177 ms | 4781.401 ms | 303.669 ms | 2833.229 ms | 2337.276 ms | 4073.085 ms | h20_96gb=0.55×, b200_sxm=1.01×, h20=0.83×, l20=0.56×, ascend_950pr=0.94×, h800_sxm=0.09×, gb300=1.01×, rtx4090_48gb=0.47×, b300_sxm=0.99×, h200_sxm=0.97×, mi355x=0.99×, mi308x=0.85×, rtx5090=0.28×, rtx_pro_5000=0.97×, h100_sxm=0.06×, vera_rubin=0.58×, rtx4090=0.47×, rtx_pro_6000=0.83×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20_96gb=—, b200_sxm=—, h20=—, l20=—, ascend_950pr=—, h800_sxm=—, gb300=—, rtx4090_48gb=—, b300_sxm=—, h200_sxm=—, mi355x=—, mi308x=—, rtx5090=—, rtx_pro_5000=—, h100_sxm=—, vera_rubin=—, rtx4090=—, rtx_pro_6000=—  (越低越好) |
| tokens/s/gpu | 8.529 | 0.733 | 8.063 | 0.734 | 0.362 | 1.298 | 2.269 | 8.857 | 0.428 | 8.370 | 3.343 | 5.761 | 0.954 | 0.713 | 0.627 | 3.293 | 22.589 | 0.428 | 0.737 | h20_96gb=0.09×, b200_sxm=0.95×, h20=0.09×, l20=0.04×, ascend_950pr=0.15×, h800_sxm=0.27×, gb300=1.04×, rtx4090_48gb=0.05×, b300_sxm=0.98×, h200_sxm=0.39×, mi355x=0.68×, mi308x=0.11×, rtx5090=0.08×, rtx_pro_5000=0.07×, h100_sxm=0.39×, vera_rubin=2.65×, rtx4090=0.05×, rtx_pro_6000=0.09×  (越高越好) |
| Σ sol_math(SDK 口径) | 2799.352 ms | 1786.536 ms | 2840.272 ms | 2679.193 ms | 1507.683 ms | 2606.563 ms | 250.023 ms | 2779.916 ms | 1258.561 ms | 2762.203 ms | 2885.091 ms | 2653.121 ms | 2712.126 ms | 749.368 ms | 2616.566 ms | 181.462 ms | 1538.602 ms | 1258.561 ms | 2161.768 ms | h20_96gb=0.64×, b200_sxm=1.01×, h20=0.96×, l20=0.54×, ascend_950pr=0.93×, h800_sxm=0.09×, gb300=0.99×, rtx4090_48gb=0.45×, b300_sxm=0.99×, h200_sxm=1.03×, mi355x=0.95×, mi308x=0.97×, rtx5090=0.27×, rtx_pro_5000=0.93×, h100_sxm=0.06×, vera_rubin=0.55×, rtx4090=0.45×, rtx_pro_6000=0.77×  (越低越好) |
| Σ sol_mem(SDK 口径) | 625.250 ms | 90.224 ms | 600.941 ms | 121.741 ms | 278.587 ms | 519.118 ms | 71.851 ms | 654.848 ms | 238.789 ms | 615.740 ms | 453.958 ms | 423.355 ms | 118.558 ms | 105.710 ms | 317.753 ms | 71.851 ms | 345.755 ms | 238.789 ms | 267.414 ms | h20_96gb=0.14×, b200_sxm=0.96×, h20=0.19×, l20=0.45×, ascend_950pr=0.83×, h800_sxm=0.11×, gb300=1.05×, rtx4090_48gb=0.38×, b300_sxm=0.98×, h200_sxm=0.73×, mi355x=0.68×, mi308x=0.19×, rtx5090=0.17×, rtx_pro_5000=0.51×, h100_sxm=0.11×, vera_rubin=0.55×, rtx4090=0.38×, rtx_pro_6000=0.43×  (越低越好) |
| MFU | 56.85 % | 65.51 % | 57.25 % | 65.52 % | 54.54 % | 56.39 % | 56.72 % | 55.96 % | 53.85 % | 56.39 % | 60.27 % | 54.59 % | 64.71 % | 53.44 % | 54.72 % | 59.76 % | 54.31 % | 53.85 % | 53.07 % | h20_96gb=1.15×, b200_sxm=1.01×, h20=1.15×, l20=0.96×, ascend_950pr=0.99×, h800_sxm=1.00×, gb300=0.98×, rtx4090_48gb=0.95×, b300_sxm=0.99×, h200_sxm=1.06×, mi355x=0.96×, mi308x=1.14×, rtx5090=0.94×, rtx_pro_5000=0.96×, h100_sxm=1.05×, vera_rubin=0.96×, rtx4090=0.95×, rtx_pro_6000=0.93×  (越高越好) |
| MBU | 12.70 % | 3.31 % | 12.11 % | 2.98 % | 10.08 % | 11.23 % | 16.30 % | 13.18 % | 10.22 % | 12.57 % | 9.48 % | 8.71 % | 2.83 % | 7.54 % | 6.65 % | 23.66 % | 12.20 % | 10.22 % | 6.57 % | h20_96gb=0.26×, b200_sxm=0.95×, h20=0.23×, l20=0.79×, ascend_950pr=0.88×, h800_sxm=1.28×, gb300=1.04×, rtx4090_48gb=0.80×, b300_sxm=0.99×, h200_sxm=0.75×, mi355x=0.69×, mi308x=0.22×, rtx5090=0.59×, rtx_pro_5000=0.52×, h100_sxm=1.86×, vera_rubin=0.96×, rtx4090=0.80×, rtx_pro_6000=0.52×  (越高越好) |
| 显存合计 / 容量 | 174.2 / 185 GiB (✅) | 97.8 / 96 GiB (✅) | 206.0 / 180 GiB (✅) | 101.7 / 141 GiB (✅) | 94.0 / 48 GiB (❌ OOM) | 121.3 / 128 GiB (✅) | 94.0 / 80 GiB (❌ OOM) | 181.8 / 278 GiB (✅) | 94.0 / 48 GiB (❌ OOM) | 209.8 / 288 GiB (✅) | 151.3 / 141 GiB (✅) | 160.2 / 288 GiB (✅) | 105.5 / 192 GiB (✅) | 57.2 / 32 GiB (❌ OOM) | 64.8 / 72 GiB (✅) | 94.0 / 80 GiB (❌ OOM) | 258.1 / 288 GiB (✅) | 94.0 / 24 GiB (❌ OOM) | 64.8 / 96 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | gb200 | h20_96gb | b200_sxm | h20 | l20 | ascend_950pr | h800_sxm | gb300 | rtx4090_48gb | b300_sxm | h200_sxm | mi355x | mi308x | rtx5090 | rtx_pro_5000 | h100_sxm | vera_rubin | rtx4090 | rtx_pro_6000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=42  TPOT=4924.22ms  tok/s/gpu=2183496.0 | — | — | max_bs=2  TPOT=2727.04ms  tok/s/gpu=23468.0 | max_bs=40  TPOT=4960.86ms  tok/s/gpu=258020.0 | — | max_bs=3  TPOT=4089.15ms  tok/s/gpu=23476.0 | — | — | max_bs=6  TPOT=4622.12ms  tok/s/gpu=20768.0 | — | max_bs=44  TPOT=4967.72ms  tok/s/gpu=2267440.0 | — | max_bs=41  TPOT=4898.51ms  tok/s/gpu=267836.0 | max_bs=16  TPOT=4786.56ms  tok/s/gpu=106968.0 | max_bs=28  TPOT=4859.91ms  tok/s/gpu=184364.0 | max_bs=4  TPOT=4190.92ms  tok/s/gpu=30544.0 | — | max_bs=3  TPOT=4781.40ms  tok/s/gpu=20076.0 | — | max_bs=64  TPOT=2833.23ms  tok/s/gpu=5782800.0 | — | max_bs=3  TPOT=4073.09ms  tok/s/gpu=23568.0 |

## 大类耗时对比

| 算子大类 | gb200 | h20_96gb | b200_sxm | h20 | l20 | ascend_950pr | h800_sxm | gb300 | rtx4090_48gb | b300_sxm | h200_sxm | mi355x | mi308x | rtx5090 | rtx_pro_5000 | h100_sxm | vera_rubin | rtx4090 | rtx_pro_6000 | 差值(vs gb200) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2306.994 ms | 221.921 ms | 2197.253 ms | 331.662 ms | 1977.772 ms | 2401.058 ms | 249.357 ms | 2416.735 ms | 1766.129 ms | 2252.124 ms | 1758.291 ms | 3126.221 ms | 537.846 ms | 1031.259 ms | 3088.896 ms | 112.181 ms | 1758.291 ms | 1766.129 ms | 3088.896 ms | -2085.073 ms | 0.10× |
| Attention | 2014.391 ms | 1620.327 ms | 2131.631 ms | 2430.491 ms | 501.691 ms | 1692.766 ms | 121.238 ms | 2110.314 ms | 363.346 ms | 2184.922 ms | 1939.806 ms | 1334.069 ms | 2362.645 ms | 286.168 ms | 1312.820 ms | 121.238 ms | 877.014 ms | 363.346 ms | 768.617 ms | -394.064 ms | 0.80× |
| MoE 计算 | 451.324 ms | 726.068 ms | 477.591 ms | 1089.102 ms | 224.808 ms | 402.968 ms | 54.299 ms | 315.210 ms | 162.569 ms | 335.679 ms | 869.226 ms | 298.910 ms | 1058.700 ms | 64.039 ms | 293.601 ms | 54.327 ms | 137.546 ms | 162.569 ms | 161.187 ms | +274.744 ms | 1.61× |
| GEMM | 95.201 ms | 153.155 ms | 100.742 ms | 229.732 ms | 47.420 ms | 85.001 ms | 12.369 ms | 66.490 ms | 34.292 ms | 70.807 ms | 183.352 ms | 63.051 ms | 223.320 ms | 14.423 ms | 61.932 ms | 12.375 ms | 29.014 ms | 34.292 ms | 34.000 ms | +57.954 ms | 1.61× |
| Elementwise / Norm | 56.306 ms | 5.566 ms | 53.643 ms | 8.165 ms | 12.701 ms | 40.324 ms | 3.550 ms | 58.970 ms | 10.939 ms | 54.974 ms | 35.885 ms | 37.661 ms | 8.410 ms | 6.288 ms | 24.152 ms | 3.550 ms | 31.365 ms | 10.939 ms | 20.384 ms | -50.740 ms | 0.10× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **0.7**,`gb200` = **8.5**,后者高 **11.64×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TTFT?

| 算子大类 | `h20_96gb` ms(占比) | `gb200` ms(占比) |
|---|---|---|
| Attention | 1620.327  (59.4%) | 2014.391  (40.9%) |
| MoE 计算 | 726.068  (26.6%) | 451.324  (9.2%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 221.921  (8.1%) | 2306.994  (46.8%) |
| GEMM | 153.155  (5.6%) | 95.201  (1.9%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **Attention**(`h20_96gb` 耗 **1620.33 ms**,占 59%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 5.000e+15,`gb200` = 2.960e+14(差 **0.06×**)。  若 `h20_96gb` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 27370.40 ms(省 -25750.07 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20_96gb` 耗 **726.07 ms**,占 27%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 5.000e+15,`gb200` = 2.960e+14(差 **0.06×**)。  若 `h20_96gb` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 12264.66 ms(省 -11538.59 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20_96gb` 耗 **221.92 ms**,占 8%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20_96gb` 此轴 = 5.000e+15,`gb200` = 2.960e+14(差 **0.06×**)。  若 `h20_96gb` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 3748.67 ms(省 -3526.75 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**42**

### 在 max_bs=42 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4924.217 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2183496.0** |
| prefill tokens/s(单 prefill worker) | 2183496.0 |
| seq/s(请求速率) | 545.874 |
| seq/s/gpu | 8.5290 |
| tokens/s/gpu(SDK 口径,仅首 token) | 8.529 |

### 在 max_bs=42 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 5.50 |
| 激活 activations | 154.77 |
| NCCL / 其他       | 4.20 |
| **合计**          | **174.20** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=42 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=42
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
| TTFT(单请求 prefill) | 4924.217 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 8.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2799.352 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 625.250 ms |
| MFU(Σ sol_math / 每步实测) | 56.85% |
| MBU(Σ sol_mem / 每步实测)  | 12.70% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 5.50 |
| 激活 activations  | 154.77 |
| NCCL / 其他        | 4.20 |
| **合计**           | **174.20** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2306.994 | 46.8% | 1 |
| Attention | 2014.391 | 40.9% | 1 |
| MoE 计算 | 451.324 | 9.2% | 1 |
| GEMM | 95.201 | 1.9% | 4 |
| Elementwise / Norm | 56.306 | 1.1% | 3 |
| **合计** | **4924.217** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.787445` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796824` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.785391` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2727.038 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **23468.0** |
| prefill tokens/s(单 prefill worker) | 23468.0 |
| seq/s(请求速率) | 5.867 |
| seq/s/gpu | 0.7330 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.733 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 0.26 |
| 激活 activations | 7.37 |
| NCCL / 其他       | 4.20 |
| **合计**          | **97.84** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 2727.038 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1786.536 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 90.224 ms |
| MFU(Σ sol_math / 每步实测) | 65.51% |
| MBU(Σ sol_mem / 每步实测)  | 3.31% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.26 |
| 激活 activations  | 7.37 |
| NCCL / 其他        | 4.20 |
| **合计**           | **97.84** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1620.327 | 59.4% | 1 |
| MoE 计算 | 726.068 | 26.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 221.921 | 8.1% | 1 |
| GEMM | 153.155 | 5.6% | 4 |
| Elementwise / Norm | 5.566 | 0.2% | 3 |
| **合计** | **2727.038** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.682829` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.767093` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.666558` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**40**

### 在 max_bs=40 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4960.860 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **258020.0** |
| prefill tokens/s(单 prefill worker) | 258020.0 |
| seq/s(请求速率) | 64.505 |
| seq/s/gpu | 8.0630 |
| tokens/s/gpu(SDK 口径,仅首 token) | 8.063 |

### 在 max_bs=40 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 5.24 |
| 激活 activations | 147.40 |
| NCCL / 其他       | 4.20 |
| **合计**          | **205.97** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=40 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=40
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
| TTFT(单请求 prefill) | 4960.860 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 8.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2840.272 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 600.941 ms |
| MFU(Σ sol_math / 每步实测) | 57.25% |
| MBU(Σ sol_mem / 每步实测)  | 12.11% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 5.24 |
| 激活 activations  | 147.40 |
| NCCL / 其他        | 4.20 |
| **合计**           | **205.97** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2197.253 | 44.3% | 1 |
| Attention | 2131.631 | 43.0% | 1 |
| MoE 计算 | 477.591 | 9.6% | 1 |
| GEMM | 100.742 | 2.0% | 4 |
| Elementwise / Norm | 53.643 | 1.1% | 3 |
| **合计** | **4960.860** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786828` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796666` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.784674` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4089.153 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **23476.0** |
| prefill tokens/s(单 prefill worker) | 23476.0 |
| seq/s(请求速率) | 5.869 |
| seq/s/gpu | 0.7340 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.734 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 0.39 |
| 激活 activations | 11.05 |
| NCCL / 其他       | 4.20 |
| **合计**          | **101.66** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4089.153 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2679.193 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 121.741 ms |
| MFU(Σ sol_math / 每步实测) | 65.52% |
| MBU(Σ sol_mem / 每步实测)  | 2.98% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.39 |
| 激活 activations  | 11.05 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.66** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2430.491 | 59.4% | 1 |
| MoE 计算 | 1089.102 | 26.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 331.662 | 8.1% | 1 |
| GEMM | 229.732 | 5.6% | 4 |
| Elementwise / Norm | 8.165 | 0.2% | 3 |
| **合计** | **4089.153** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.717877` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.777757` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.705801` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 2764.392 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1507.683 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 278.587 ms |
| MFU(Σ sol_math / 每步实测) | 54.54% |
| MBU(Σ sol_mem / 每步实测)  | 10.08% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1977.772 | 71.5% | 1 |
| Attention | 501.691 | 18.1% | 1 |
| MoE 计算 | 224.808 | 8.1% | 1 |
| GEMM | 47.420 | 1.7% | 4 |
| Elementwise / Norm | 12.701 | 0.5% | 3 |
| **合计** | **2764.392** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.746045` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.785793` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.737752` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4622.116 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **20768.0** |
| prefill tokens/s(单 prefill worker) | 20768.0 |
| seq/s(请求速率) | 5.192 |
| seq/s/gpu | 1.2980 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.298 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 94.17 |
| KV cache         | 0.79 |
| 激活 activations | 22.11 |
| NCCL / 其他       | 4.20 |
| **合计**          | **121.27** / 128.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=4000, OSL=1, BS=6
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
| TTFT(单请求 prefill) | 4622.116 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2606.563 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 519.118 ms |
| MFU(Σ sol_math / 每步实测) | 56.39% |
| MBU(Σ sol_mem / 每步实测)  | 11.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 94.17 |
| KV cache          | 0.79 |
| 激活 activations  | 22.11 |
| NCCL / 其他        | 4.20 |
| **合计**           | **121.27** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2401.058 | 51.9% | 1 |
| Attention | 1692.766 | 36.6% | 1 |
| MoE 计算 | 402.968 | 8.7% | 1 |
| GEMM | 85.001 | 1.8% | 4 |
| Elementwise / Norm | 40.324 | 0.9% | 3 |
| **合计** | **4622.116** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.782533` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79556` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.779695` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 440.812 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 250.023 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 71.851 ms |
| MFU(Σ sol_math / 每步实测) | 56.72% |
| MBU(Σ sol_mem / 每步实测)  | 16.30% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 249.357 | 56.6% | 1 |
| Attention | 121.238 | 27.5% | 1 |
| MoE 计算 | 54.299 | 12.3% | 1 |
| GEMM | 12.369 | 2.8% | 4 |
| Elementwise / Norm | 3.550 | 0.8% | 3 |
| **合计** | **440.812** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.624798` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.747591` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.602796` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**44**

### 在 max_bs=44 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4967.719 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2267440.0** |
| prefill tokens/s(单 prefill worker) | 2267440.0 |
| seq/s(请求速率) | 566.860 |
| seq/s/gpu | 8.8570 |
| tokens/s/gpu(SDK 口径,仅首 token) | 8.857 |

### 在 max_bs=44 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 5.76 |
| 激活 activations | 162.14 |
| NCCL / 其他       | 4.20 |
| **合计**          | **181.83** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=44 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=44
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
| TTFT(单请求 prefill) | 4967.719 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 8.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2779.916 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 654.848 ms |
| MFU(Σ sol_math / 每步实测) | 55.96% |
| MBU(Σ sol_mem / 每步实测)  | 13.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 5.76 |
| 激活 activations  | 162.14 |
| NCCL / 其他        | 4.20 |
| **合计**           | **181.83** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2416.735 | 48.6% | 1 |
| Attention | 2110.314 | 42.5% | 1 |
| MoE 计算 | 315.210 | 6.3% | 1 |
| GEMM | 66.490 | 1.3% | 4 |
| Elementwise / Norm | 58.970 | 1.2% | 3 |
| **合计** | **4967.719** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.788007` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796968` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.786043` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 2337.276 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1258.561 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 238.789 ms |
| MFU(Σ sol_math / 每步实测) | 53.85% |
| MBU(Σ sol_mem / 每步实测)  | 10.22% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1766.129 | 75.6% | 1 |
| Attention | 363.346 | 15.5% | 1 |
| MoE 计算 | 162.569 | 7.0% | 1 |
| GEMM | 34.292 | 1.5% | 4 |
| Elementwise / Norm | 10.939 | 0.5% | 3 |
| **合计** | **2337.276** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.737752` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.783474` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.728307` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**41**

### 在 max_bs=41 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4898.505 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **267836.0** |
| prefill tokens/s(单 prefill worker) | 267836.0 |
| seq/s(请求速率) | 66.959 |
| seq/s/gpu | 8.3700 |
| tokens/s/gpu(SDK 口径,仅首 token) | 8.370 |

### 在 max_bs=41 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 5.37 |
| 激活 activations | 151.08 |
| NCCL / 其他       | 4.20 |
| **合计**          | **209.79** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=41 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=41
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
| TTFT(单请求 prefill) | 4898.505 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 8.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2762.203 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 615.740 ms |
| MFU(Σ sol_math / 每步实测) | 56.39% |
| MBU(Σ sol_mem / 每步实测)  | 12.57% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 5.37 |
| 激活 activations  | 151.08 |
| NCCL / 其他        | 4.20 |
| **合计**           | **209.79** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2252.124 | 46.0% | 1 |
| Attention | 2184.922 | 44.6% | 1 |
| MoE 计算 | 335.679 | 6.9% | 1 |
| GEMM | 70.807 | 1.4% | 4 |
| Elementwise / Norm | 54.974 | 1.1% | 3 |
| **合计** | **4898.505** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.787144` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796747` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.785041` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**16**

### 在 max_bs=16 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4786.559 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **106968.0** |
| prefill tokens/s(单 prefill worker) | 106968.0 |
| seq/s(请求速率) | 26.742 |
| seq/s/gpu | 3.3430 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.343 |

### 在 max_bs=16 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 2.09 |
| 激活 activations | 58.96 |
| NCCL / 其他       | 4.20 |
| **合计**          | **151.27** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=16 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=16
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
| TTFT(单请求 prefill) | 4786.559 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2885.091 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 453.958 ms |
| MFU(Σ sol_math / 每步实测) | 60.27% |
| MBU(Σ sol_mem / 每步实测)  | 9.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.27** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1939.806 | 40.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1758.291 | 36.7% | 1 |
| MoE 计算 | 869.226 | 18.2% | 1 |
| GEMM | 183.352 | 3.8% | 4 |
| Elementwise / Norm | 35.885 | 0.7% | 3 |
| **合计** | **4786.559** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780403` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795009` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.77723` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**28**

### 在 max_bs=28 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4859.912 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **184364.0** |
| prefill tokens/s(单 prefill worker) | 184364.0 |
| seq/s(请求速率) | 46.091 |
| seq/s/gpu | 5.7610 |
| tokens/s/gpu(SDK 口径,仅首 token) | 5.761 |

### 在 max_bs=28 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 3.67 |
| 激活 activations | 103.18 |
| NCCL / 其他       | 4.20 |
| **合计**          | **160.18** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=28 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=28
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
| TTFT(单请求 prefill) | 4859.912 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 5.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2653.121 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 423.355 ms |
| MFU(Σ sol_math / 每步实测) | 54.59% |
| MBU(Σ sol_mem / 每步实测)  | 8.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 3.67 |
| 激活 activations  | 103.18 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.18** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3126.221 | 64.3% | 1 |
| Attention | 1334.069 | 27.5% | 1 |
| MoE 计算 | 298.910 | 6.2% | 1 |
| GEMM | 63.051 | 1.3% | 4 |
| Elementwise / Norm | 37.661 | 0.8% | 3 |
| **合计** | **4859.912** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.781314` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795245` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.778284` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4190.921 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **30544.0** |
| prefill tokens/s(单 prefill worker) | 30544.0 |
| seq/s(请求速率) | 7.636 |
| seq/s/gpu | 0.9540 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.954 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 0.52 |
| 激活 activations | 14.74 |
| NCCL / 其他       | 4.20 |
| **合计**          | **105.47** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 4190.921 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2712.126 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 118.558 ms |
| MFU(Σ sol_math / 每步实测) | 64.71% |
| MBU(Σ sol_mem / 每步实测)  | 2.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.52 |
| 激活 activations  | 14.74 |
| NCCL / 其他        | 4.20 |
| **合计**           | **105.47** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2362.645 | 56.4% | 1 |
| MoE 计算 | 1058.700 | 25.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 537.846 | 12.8% | 1 |
| GEMM | 223.320 | 5.3% | 4 |
| Elementwise / Norm | 8.410 | 0.2% | 3 |
| **合计** | **4190.921** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.720131` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.778417` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.708344` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 1402.177 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 749.368 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 105.710 ms |
| MFU(Σ sol_math / 每步实测) | 53.44% |
| MBU(Σ sol_mem / 每步实测)  | 7.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **57.15** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1031.259 | 73.5% | 1 |
| Attention | 286.168 | 20.4% | 1 |
| MoE 计算 | 64.039 | 4.6% | 1 |
| GEMM | 14.423 | 1.0% | 4 |
| Elementwise / Norm | 6.288 | 0.4% | 3 |
| **合计** | **1402.177** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.695247` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.77096` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.680399` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4781.401 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **20076.0** |
| prefill tokens/s(单 prefill worker) | 20076.0 |
| seq/s(请求速率) | 5.019 |
| seq/s/gpu | 0.6270 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.627 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 0.39 |
| 激活 activations | 11.05 |
| NCCL / 其他       | 4.20 |
| **合计**          | **64.78** / 72.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4781.401 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2616.566 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 317.753 ms |
| MFU(Σ sol_math / 每步实测) | 54.72% |
| MBU(Σ sol_mem / 每步实测)  | 6.65% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 0.39 |
| 激活 activations  | 11.05 |
| NCCL / 其他        | 4.20 |
| **合计**           | **64.78** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3088.896 | 64.6% | 1 |
| Attention | 1312.820 | 27.5% | 1 |
| MoE 计算 | 293.601 | 6.1% | 1 |
| GEMM | 61.932 | 1.3% | 4 |
| Elementwise / Norm | 24.152 | 0.5% | 3 |
| **合计** | **4781.401** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.771084` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79257` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.766467` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 303.669 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 181.462 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 71.851 ms |
| MFU(Σ sol_math / 每步实测) | 59.76% |
| MBU(Σ sol_mem / 每步实测)  | 23.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 121.238 | 39.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 112.181 | 36.9% | 1 |
| MoE 计算 | 54.327 | 17.9% | 1 |
| GEMM | 12.375 | 4.1% | 4 |
| Elementwise / Norm | 3.550 | 1.2% | 3 |
| **合计** | **303.669** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.624798` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.747591` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.602796` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2833.229 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **5782800.0** |
| prefill tokens/s(单 prefill worker) | 5782800.0 |
| seq/s(请求速率) | 1445.700 |
| seq/s/gpu | 22.5890 |
| tokens/s/gpu(SDK 口径,仅首 token) | 22.589 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 8.38 |
| 激活 activations | 235.84 |
| NCCL / 其他       | 4.20 |
| **合计**          | **258.15** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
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
| TTFT(单请求 prefill) | 2833.229 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 22.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1538.602 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 345.755 ms |
| MFU(Σ sol_math / 每步实测) | 54.31% |
| MBU(Σ sol_mem / 每步实测)  | 12.20% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 8.38 |
| 激活 activations  | 235.84 |
| NCCL / 其他        | 4.20 |
| **合计**           | **258.15** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1758.291 | 62.1% | 1 |
| Attention | 877.014 | 31.0% | 1 |
| MoE 计算 | 137.546 | 4.9% | 1 |
| Elementwise / Norm | 31.365 | 1.1% | 3 |
| GEMM | 29.014 | 1.0% | 4 |
| **合计** | **2833.229** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `tc_flops_float16` | `8,750,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `1,800,000,000,000` |
| `inter_bw_Bps` | `1.800e+12` |
| `inter_rack_bw_Bps` | `200000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.777625` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794286` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.774017` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 2337.276 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1258.561 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 238.789 ms |
| MFU(Σ sol_math / 每步实测) | 53.85% |
| MBU(Σ sol_mem / 每步实测)  | 10.22% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.13 |
| 激活 activations  | 3.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.03** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1766.129 | 75.6% | 1 |
| Attention | 363.346 | 15.5% | 1 |
| MoE 计算 | 162.569 | 7.0% | 1 |
| GEMM | 34.292 | 1.5% | 4 |
| Elementwise / Norm | 10.939 | 0.5% | 3 |
| **合计** | **2337.276** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.737752` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.783474` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.728307` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4073.085 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **23568.0** |
| prefill tokens/s(单 prefill worker) | 23568.0 |
| seq/s(请求速率) | 5.892 |
| seq/s/gpu | 0.7370 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.737 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 0.39 |
| 激活 activations | 11.05 |
| NCCL / 其他       | 4.20 |
| **合计**          | **64.78** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4073.085 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2161.768 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 267.414 ms |
| MFU(Σ sol_math / 每步实测) | 53.07% |
| MBU(Σ sol_mem / 每步实测)  | 6.57% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 0.39 |
| 激活 activations  | 11.05 |
| NCCL / 其他        | 4.20 |
| **合计**           | **64.78** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3088.896 | 75.8% | 1 |
| Attention | 768.617 | 18.9% | 1 |
| MoE 计算 | 161.187 | 4.0% | 1 |
| GEMM | 34.000 | 0.8% | 4 |
| Elementwise / Norm | 20.384 | 0.5% | 3 |
| **合计** | **4073.085** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.765873` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791186` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.760467` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b300_sxm | h20_96gb | b200_sxm | h800_sxm | gb300 | gb200 | rtx4090 | h100_sxm | mi308x | l20 | rtx4090_48gb | rtx_pro_6000 | ascend_950pr | h200_sxm | rtx5090 | mi355x | rtx_pro_5000 | vera_rubin | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 288 GiB | 96 GiB | 180 GiB | 80 GiB | 278 GiB | 185 GiB | 24 GiB | 80 GiB | 192 GiB | 48 GiB | 48 GiB | 96 GiB | 128 GiB | 141 GiB | 32 GiB | 288 GiB | 72 GiB | 288 GiB | b300_sxm=2.04×, h20_96gb=0.68×, b200_sxm=1.28×, h800_sxm=0.57×, gb300=1.97×, gb200=1.31×, rtx4090=0.17×, h100_sxm=0.57×, mi308x=1.36×, l20=0.34×, rtx4090_48gb=0.34×, rtx_pro_6000=0.68×, ascend_950pr=0.91×, h200_sxm=1.00×, rtx5090=0.23×, mi355x=2.04×, rtx_pro_5000=0.51×, vera_rubin=2.04× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 1.0 TB/s | 3.4 TB/s | 5.3 TB/s | 0.9 TB/s | 1.0 TB/s | 1.6 TB/s | 1.6 TB/s | 4.8 TB/s | 1.8 TB/s | 8.0 TB/s | 1.3 TB/s | 22.0 TB/s | b300_sxm=1.95×, h20_96gb=1.00×, b200_sxm=1.95×, h800_sxm=0.82×, gb300=1.95×, gb200=1.95×, rtx4090=0.25×, h100_sxm=0.82×, mi308x=1.29×, l20=0.21×, rtx4090_48gb=0.25×, rtx_pro_6000=0.39×, ascend_950pr=0.39×, h200_sxm=1.17×, rtx5090=0.44×, mi355x=1.95×, rtx_pro_5000=0.33×, vera_rubin=5.37× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 330 TFLOPS | 989 TFLOPS | 203 TFLOPS | 239 TFLOPS | 330 TFLOPS | 468 TFLOPS | 425 TFLOPS | 989 TFLOPS | 419 TFLOPS | 2517 TFLOPS | 274 TFLOPS | 8750 TFLOPS | b300_sxm=15.20×, h20_96gb=1.00×, b200_sxm=15.20×, h800_sxm=6.68×, gb300=16.89×, gb200=16.89×, rtx4090=2.23×, h100_sxm=6.68×, mi308x=1.37×, l20=1.61×, rtx4090_48gb=2.23×, rtx_pro_6000=3.16×, ascend_950pr=2.87×, h200_sxm=6.68×, rtx5090=2.83×, mi355x=17.00×, rtx_pro_5000=1.85×, vera_rubin=59.12× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 1979 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 406 TFLOPS | 478 TFLOPS | 661 TFLOPS | 1000 TFLOPS | 800 TFLOPS | 1978 TFLOPS | 838 TFLOPS | 5033 TFLOPS | 549 TFLOPS | 17500 TFLOPS | b300_sxm=15.20×, h20_96gb=1.00×, b200_sxm=15.20×, h800_sxm=6.69×, gb300=16.89×, gb200=16.89×, rtx4090=2.23×, h100_sxm=6.68×, mi308x=1.37×, l20=1.61×, rtx4090_48gb=2.23×, rtx_pro_6000=3.38×, ascend_950pr=2.70×, h200_sxm=6.68×, rtx5090=2.83×, mi355x=17.00×, rtx_pro_5000=1.85×, vera_rubin=59.12× |
| FP4 TFLOPS | — | 13125 TFLOPS | — | 9000 TFLOPS | — | 15000 TFLOPS | 10000 TFLOPS | — | — | — | — | — | 2000 TFLOPS | 1600 TFLOPS | — | 1678 TFLOPS | 10066 TFLOPS | 1098 TFLOPS | 50000 TFLOPS | b300_sxm=—, h20_96gb=—, b200_sxm=—, h800_sxm=—, gb300=—, gb200=—, rtx4090=—, h100_sxm=—, mi308x=—, l20=—, rtx4090_48gb=—, rtx_pro_6000=—, ascend_950pr=—, h200_sxm=—, rtx5090=—, mi355x=—, rtx_pro_5000=—, vera_rubin=— |
| TDP | 400 W | 1400 W | 500 W | 1000 W | 700 W | 1400 W | 1200 W | 450 W | 700 W | 650 W | 275 W | 450 W | 600 W | 600 W | 700 W | 575 W | 750 W | 250 W | 1600 W | b300_sxm=3.50×, h20_96gb=1.25×, b200_sxm=2.50×, h800_sxm=1.75×, gb300=3.50×, gb200=3.00×, rtx4090=1.12×, h100_sxm=1.75×, mi308x=1.62×, l20=0.69×, rtx4090_48gb=1.12×, rtx_pro_6000=1.50×, ascend_950pr=1.50×, h200_sxm=1.75×, rtx5090=1.44×, mi355x=1.88×, rtx_pro_5000=0.62×, vera_rubin=4.00× |
| SM 架构版本 | 90 | 103 | 90 | 100 | 90 | 103 | 100 | 89 | 90 | 0 | 89 | 89 | 100 | 0 | 90 | 100 | 0 | 100 | 110 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 200 GB/s | 900 GB/s | 900 GB/s | 28 GB/s | 450 GB/s | 448 GB/s | 25 GB/s | 28 GB/s | 48 GB/s | 150 GB/s | 450 GB/s | 48 GB/s | 538 GB/s | 48 GB/s | 1800 GB/s | b300_sxm=2.00×, h20_96gb=1.00×, b200_sxm=2.00×, h800_sxm=0.44×, gb300=2.00×, gb200=2.00×, rtx4090=0.06×, h100_sxm=1.00×, mi308x=1.00×, l20=0.06×, rtx4090_48gb=0.06×, rtx_pro_6000=0.11×, ascend_950pr=0.33×, h200_sxm=1.00×, rtx5090=0.11×, mi355x=1.19×, rtx_pro_5000=0.11×, vera_rubin=4.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | b300_sxm=2.00×, h20_96gb=1.00×, b200_sxm=2.00×, h800_sxm=1.00×, gb300=18.00×, gb200=18.00×, rtx4090=1.00×, h100_sxm=1.00×, mi308x=1.00×, l20=1.00×, rtx4090_48gb=1.00×, rtx_pro_6000=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, rtx5090=1.00×, mi355x=1.00×, rtx_pro_5000=1.00×, vera_rubin=36.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | nvswitch | fullmesh | pcie | pcie | pcie | fullmesh | nvswitch | pcie | fullmesh | pcie | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | b300_sxm=2.00×, h20_96gb=1.00×, b200_sxm=2.00×, h800_sxm=1.00×, gb300=1.00×, gb200=1.00×, rtx4090=0.50×, h100_sxm=1.00×, mi308x=1.00×, l20=0.50×, rtx4090_48gb=0.50×, rtx_pro_6000=1.00×, ascend_950pr=1.00×, h200_sxm=1.00×, rtx5090=1.00×, mi355x=1.00×, rtx_pro_5000=1.00×, vera_rubin=2.00× |

## 端到端对比

| 指标 | h20 | b300_sxm | h20_96gb | b200_sxm | h800_sxm | gb300 | gb200 | rtx4090 | h100_sxm | mi308x | l20 | rtx4090_48gb | rtx_pro_6000 | ascend_950pr | h200_sxm | rtx5090 | mi355x | rtx_pro_5000 | vera_rubin | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **2** | **1** | **2** | **1** | **2** | **2** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **7** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 16 | 8 | 16 | 8 | 128 | 128 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 448 | — |
| TTFT | 29807.747 ms | 4400.780 ms | 29807.747 ms | 4473.485 ms | 6329.023 ms | 4046.941 ms | 4116.341 ms | 27158.503 ms | 5231.882 ms | 22164.191 ms | 33804.209 ms | 27158.503 ms | 16836.338 ms | 12746.326 ms | 5224.196 ms | 17869.165 ms | 2502.524 ms | 22958.813 ms | 4718.136 ms | b300_sxm=0.15×, h20_96gb=1.00×, b200_sxm=0.15×, h800_sxm=0.21×, gb300=0.14×, gb200=0.14×, rtx4090=0.91×, h100_sxm=0.18×, mi308x=0.74×, l20=1.13×, rtx4090_48gb=0.91×, rtx_pro_6000=0.56×, ascend_950pr=0.43×, h200_sxm=0.18×, rtx5090=0.60×, mi355x=0.08×, rtx_pro_5000=0.77×, vera_rubin=0.16×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b300_sxm=—, h20_96gb=—, b200_sxm=—, h800_sxm=—, gb300=—, gb200=—, rtx4090=—, h100_sxm=—, mi308x=—, l20=—, rtx4090_48gb=—, rtx_pro_6000=—, ascend_950pr=—, h200_sxm=—, rtx5090=—, mi355x=—, rtx_pro_5000=—, vera_rubin=—  (越低越好) |
| tokens/s/gpu | 0.034 | 0.454 | 0.034 | 0.447 | 0.158 | 0.494 | 0.486 | 0.037 | 0.191 | 0.045 | 0.030 | 0.037 | 0.059 | 0.078 | 0.191 | 0.056 | 0.400 | 0.044 | 1.484 | b300_sxm=13.35×, h20_96gb=1.00×, b200_sxm=13.15×, h800_sxm=4.65×, gb300=14.53×, gb200=14.29×, rtx4090=1.09×, h100_sxm=5.62×, mi308x=1.32×, l20=0.88×, rtx4090_48gb=1.09×, rtx_pro_6000=1.74×, ascend_950pr=2.29×, h200_sxm=5.62×, rtx5090=1.65×, mi355x=11.76×, rtx_pro_5000=1.29×, vera_rubin=43.65×  (越高越好) |
| Σ sol_math(SDK 口径) | 18487.295 ms | 2571.150 ms | 18487.295 ms | 2629.314 ms | 3689.353 ms | 2354.881 ms | 2410.401 ms | 15147.925 ms | 3140.863 ms | 13694.126 ms | 19078.166 ms | 15147.925 ms | 9350.358 ms | 7425.675 ms | 3140.863 ms | 9993.642 ms | 1426.089 ms | 13103.332 ms | 2689.655 ms | b300_sxm=0.14×, h20_96gb=1.00×, b200_sxm=0.14×, h800_sxm=0.20×, gb300=0.13×, gb200=0.13×, rtx4090=0.82×, h100_sxm=0.17×, mi308x=0.74×, l20=1.03×, rtx4090_48gb=0.82×, rtx_pro_6000=0.51×, ascend_950pr=0.40×, h200_sxm=0.17×, rtx5090=0.54×, mi355x=0.08×, rtx_pro_5000=0.71×, vera_rubin=0.15×  (越低越好) |
| Σ sol_mem(SDK 口径) | 279.326 ms | 245.768 ms | 279.326 ms | 245.768 ms | 341.862 ms | 240.479 ms | 240.479 ms | 1136.149 ms | 341.862 ms | 216.083 ms | 1325.507 ms | 1136.149 ms | 638.081 ms | 667.107 ms | 238.591 ms | 566.119 ms | 127.377 ms | 758.196 ms | 302.704 ms | b300_sxm=0.88×, h20_96gb=1.00×, b200_sxm=0.88×, h800_sxm=1.22×, gb300=0.86×, gb200=0.86×, rtx4090=4.07×, h100_sxm=1.22×, mi308x=0.77×, l20=4.75×, rtx4090_48gb=4.07×, rtx_pro_6000=2.28×, ascend_950pr=2.39×, h200_sxm=0.85×, rtx5090=2.03×, mi355x=0.46×, rtx_pro_5000=2.71×, vera_rubin=1.08×  (越低越好) |
| MFU | 62.02 % | 58.42 % | 62.02 % | 58.78 % | 58.29 % | 58.19 % | 58.56 % | 55.78 % | 60.03 % | 61.78 % | 56.44 % | 55.78 % | 55.54 % | 58.26 % | 60.12 % | 55.93 % | 56.99 % | 57.07 % | 57.01 % | b300_sxm=0.94×, h20_96gb=1.00×, b200_sxm=0.95×, h800_sxm=0.94×, gb300=0.94×, gb200=0.94×, rtx4090=0.90×, h100_sxm=0.97×, mi308x=1.00×, l20=0.91×, rtx4090_48gb=0.90×, rtx_pro_6000=0.90×, ascend_950pr=0.94×, h200_sxm=0.97×, rtx5090=0.90×, mi355x=0.92×, rtx_pro_5000=0.92×, vera_rubin=0.92×  (越高越好) |
| MBU | 0.94 % | 5.58 % | 0.94 % | 5.49 % | 5.40 % | 5.94 % | 5.84 % | 4.18 % | 6.53 % | 0.97 % | 3.92 % | 4.18 % | 3.79 % | 5.23 % | 4.57 % | 3.17 % | 5.09 % | 3.30 % | 6.42 % | b300_sxm=5.96×, h20_96gb=1.00×, b200_sxm=5.86×, h800_sxm=5.76×, gb300=6.34×, gb200=6.23×, rtx4090=4.46×, h100_sxm=6.97×, mi308x=1.04×, l20=4.18×, rtx4090_48gb=4.46×, rtx_pro_6000=4.04×, ascend_950pr=5.59×, h200_sxm=4.87×, rtx5090=3.38×, mi355x=5.43×, rtx_pro_5000=3.52×, vera_rubin=6.85×  (越高越好) |
| 显存合计 / 容量 | 120.7 / 141 GiB (✅) | 114.4 / 288 GiB (✅) | 120.7 / 96 GiB (❌ OOM) | 114.4 / 180 GiB (✅) | 120.7 / 80 GiB (❌ OOM) | 75.0 / 278 GiB (✅) | 75.0 / 185 GiB (✅) | 120.7 / 24 GiB (❌ OOM) | 120.7 / 80 GiB (❌ OOM) | 120.7 / 192 GiB (✅) | 120.7 / 48 GiB (❌ OOM) | 120.7 / 48 GiB (❌ OOM) | 83.9 / 96 GiB (✅) | 128.9 / 128 GiB (✅) | 120.7 / 141 GiB (✅) | 83.9 / 32 GiB (❌ OOM) | 83.9 / 288 GiB (✅) | 83.9 / 72 GiB (✅) | 227.6 / 288 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | b300_sxm | h20_96gb | b200_sxm | h800_sxm | gb300 | gb200 | rtx4090 | h100_sxm | mi308x | l20 | rtx4090_48gb | rtx_pro_6000 | ascend_950pr | h200_sxm | rtx5090 | mi355x | rtx_pro_5000 | vera_rubin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | max_bs=2  TPOT=4400.78ms  tok/s/gpu=116352.0 | — | — | max_bs=2  TPOT=4473.48ms  tok/s/gpu=114464.0 | — | — | max_bs=2  TPOT=4046.94ms  tok/s/gpu=1012128.0 | — | max_bs=2  TPOT=4116.34ms  tok/s/gpu=995072.0 | — | — | — | — | — | — | — | — | — | max_bs=1  TPOT=2502.52ms  tok/s/gpu=102304.0 | — | max_bs=7  TPOT=4718.14ms  tok/s/gpu=3038496.0 |

## 大类耗时对比

| 算子大类 | h20 | b300_sxm | h20_96gb | b200_sxm | h800_sxm | gb300 | gb200 | rtx4090 | h100_sxm | mi308x | l20 | rtx4090_48gb | rtx_pro_6000 | ascend_950pr | h200_sxm | rtx5090 | mi355x | rtx_pro_5000 | vera_rubin | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 25389.331 ms | 3340.108 ms | 25389.331 ms | 3340.108 ms | 3799.415 ms | 3006.097 ms | 3006.097 ms | 11386.730 ms | 3799.415 ms | 18510.448 ms | 15722.264 ms | 11386.730 ms | 8029.105 ms | 8841.461 ms | 3799.415 ms | 8968.069 ms | 1493.134 ms | 13713.945 ms | 3006.097 ms | -22049.224 ms | 0.13× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365 ms | 880.365 ms | 880.365 ms | 880.365 ms | 1977.772 ms | 880.365 ms | 880.365 ms | 14111.955 ms | 880.365 ms | 1073.251 ms | 15805.097 ms | 14111.955 ms | 8232.991 ms | 3200.597 ms | 880.365 ms | 8232.991 ms | 894.949 ms | 8232.991 ms | 1538.809 ms | 0.000 ms | 1.00× |
| MoE 计算 | 2904.272 ms | 130.997 ms | 2904.272 ms | 191.037 ms | 434.393 ms | 114.622 ms | 171.933 ms | 1300.552 ms | 434.613 ms | 2117.400 ms | 1798.461 ms | 1300.552 ms | 429.832 ms | 537.290 ms | 434.613 ms | 512.315 ms | 85.403 ms | 782.937 ms | 120.353 ms | -2773.276 ms | 0.05× |
| GEMM | 612.620 ms | 27.632 ms | 612.620 ms | 40.297 ms | 91.630 ms | 24.178 ms | 36.267 ms | 274.335 ms | 91.676 ms | 446.639 ms | 379.363 ms | 274.335 ms | 90.668 ms | 113.335 ms | 91.676 ms | 108.066 ms | 18.015 ms | 165.151 ms | 25.387 ms | -584.988 ms | 0.05× |
| Elementwise / Norm | 21.159 ms | 21.678 ms | 21.159 ms | 21.678 ms | 25.813 ms | 21.678 ms | 21.678 ms | 84.930 ms | 25.813 ms | 16.452 ms | 99.024 ms | 84.930 ms | 53.743 ms | 53.643 ms | 18.127 ms | 47.723 ms | 11.024 ms | 63.790 ms | 27.490 ms | +0.520 ms | 1.02× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`b300_sxm` = **0.5**,后者高 **13.35×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| Attention | 25389.331  (85.2%) | 3340.108  (75.9%) |
| MoE 计算 | 2904.272  (9.7%) | 130.997  (3.0%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365  (3.0%) | 880.365  (20.0%) |
| GEMM | 612.620  (2.1%) | 27.632  (0.6%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **25389.33 ms**,占 85%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 1670.05 ms(省 23719.28 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **2904.27 ms**,占 10%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 191.04 ms(省 2713.24 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 29807.747 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 18487.295 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 279.326 ms |
| MFU(Σ sol_math / 每步实测) | 62.02% |
| MBU(Σ sol_mem / 每步实测)  | 0.94% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25389.331 | 85.2% | 1 |
| MoE 计算 | 2904.272 | 9.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365 | 3.0% | 1 |
| GEMM | 612.620 | 2.1% | 4 |
| Elementwise / Norm | 21.159 | 0.1% | 3 |
| **合计** | **29807.747** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767093` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791511` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.761869` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4400.780 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **116352.0** |
| prefill tokens/s(单 prefill worker) | 116352.0 |
| seq/s(请求速率) | 3.636 |
| seq/s/gpu | 0.4540 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.454 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 2.09 |
| 激活 activations | 58.96 |
| NCCL / 其他       | 4.20 |
| **合计**          | **114.39** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4400.780 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2571.150 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 245.768 ms |
| MFU(Σ sol_math / 每步实测) | 58.42% |
| MBU(Σ sol_mem / 每步实测)  | 5.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3340.108 | 75.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365 | 20.0% | 1 |
| MoE 计算 | 130.997 | 3.0% | 1 |
| GEMM | 27.632 | 0.6% | 4 |
| Elementwise / Norm | 21.678 | 0.5% | 3 |
| **合计** | **4400.780** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 29807.747 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 18487.295 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 279.326 ms |
| MFU(Σ sol_math / 每步实测) | 62.02% |
| MBU(Σ sol_mem / 每步实测)  | 0.94% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25389.331 | 85.2% | 1 |
| MoE 计算 | 2904.272 | 9.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365 | 3.0% | 1 |
| GEMM | 612.620 | 2.1% | 4 |
| Elementwise / Norm | 21.159 | 0.1% | 3 |
| **合计** | **29807.747** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767093` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791511` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.761869` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4473.485 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **114464.0** |
| prefill tokens/s(单 prefill worker) | 114464.0 |
| seq/s(请求速率) | 3.577 |
| seq/s/gpu | 0.4470 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.447 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 2.09 |
| 激活 activations | 58.96 |
| NCCL / 其他       | 4.20 |
| **合计**          | **114.39** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4473.485 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2629.314 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 245.768 ms |
| MFU(Σ sol_math / 每步实测) | 58.78% |
| MBU(Σ sol_mem / 每步实测)  | 5.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3340.108 | 74.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365 | 19.7% | 1 |
| MoE 计算 | 191.037 | 4.3% | 1 |
| GEMM | 40.297 | 0.9% | 4 |
| Elementwise / Norm | 21.678 | 0.5% | 3 |
| **合计** | **4473.485** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 6329.023 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3689.353 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 341.862 ms |
| MFU(Σ sol_math / 每步实测) | 58.29% |
| MBU(Σ sol_mem / 每步实测)  | 5.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3799.415 | 60.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1977.772 | 31.2% | 1 |
| MoE 计算 | 434.393 | 6.9% | 1 |
| GEMM | 91.630 | 1.4% | 4 |
| Elementwise / Norm | 25.813 | 0.4% | 3 |
| **合计** | **6329.023** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.772908` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.793051` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.76857` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4046.941 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1012128.0** |
| prefill tokens/s(单 prefill worker) | 1012128.0 |
| seq/s(请求速率) | 31.629 |
| seq/s/gpu | 0.4940 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.494 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 2.09 |
| 激活 activations | 58.96 |
| NCCL / 其他       | 4.20 |
| **合计**          | **74.98** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4046.941 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2354.881 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 240.479 ms |
| MFU(Σ sol_math / 每步实测) | 58.19% |
| MBU(Σ sol_mem / 每步实测)  | 5.94% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.98** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3006.097 | 74.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365 | 21.8% | 1 |
| MoE 计算 | 114.622 | 2.8% | 1 |
| GEMM | 24.178 | 0.6% | 4 |
| Elementwise / Norm | 21.678 | 0.5% | 3 |
| **合计** | **4046.941** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4116.341 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **995072.0** |
| prefill tokens/s(单 prefill worker) | 995072.0 |
| seq/s(请求速率) | 31.096 |
| seq/s/gpu | 0.4860 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.486 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 2.09 |
| 激活 activations | 58.96 |
| NCCL / 其他       | 4.20 |
| **合计**          | **74.98** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4116.341 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2410.401 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 240.479 ms |
| MFU(Σ sol_math / 每步实测) | 58.56% |
| MBU(Σ sol_mem / 每步实测)  | 5.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.98** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3006.097 | 73.0% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365 | 21.4% | 1 |
| MoE 计算 | 171.933 | 4.2% | 1 |
| GEMM | 36.267 | 0.9% | 4 |
| Elementwise / Norm | 21.678 | 0.5% | 3 |
| **合计** | **4116.341** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 27158.503 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15147.925 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1136.149 ms |
| MFU(Σ sol_math / 每步实测) | 55.78% |
| MBU(Σ sol_mem / 每步实测)  | 4.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14111.955 | 52.0% | 1 |
| Attention | 11386.730 | 41.9% | 1 |
| MoE 计算 | 1300.552 | 4.8% | 1 |
| GEMM | 274.335 | 1.0% | 4 |
| Elementwise / Norm | 84.930 | 0.3% | 3 |
| **合计** | **27158.503** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791651` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.790276` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 5231.882 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3140.863 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 341.862 ms |
| MFU(Σ sol_math / 每步实测) | 60.03% |
| MBU(Σ sol_mem / 每步实测)  | 6.53% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3799.415 | 72.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365 | 16.8% | 1 |
| MoE 计算 | 434.613 | 8.3% | 1 |
| GEMM | 91.676 | 1.8% | 4 |
| Elementwise / Norm | 25.813 | 0.5% | 3 |
| **合计** | **5231.882** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.772908` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.793051` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.76857` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 22164.191 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13694.126 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 216.083 ms |
| MFU(Σ sol_math / 每步实测) | 61.78% |
| MBU(Σ sol_mem / 每步实测)  | 0.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 18510.448 | 83.5% | 1 |
| MoE 计算 | 2117.400 | 9.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1073.251 | 4.8% | 1 |
| GEMM | 446.639 | 2.0% | 4 |
| Elementwise / Norm | 16.452 | 0.1% | 3 |
| **合计** | **22164.191** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.757967` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.789061` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.751387` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 33804.209 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 19078.166 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1325.507 ms |
| MFU(Σ sol_math / 每步实测) | 56.44% |
| MBU(Σ sol_mem / 每步实测)  | 3.92% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 15805.097 | 46.8% | 1 |
| Attention | 15722.264 | 46.5% | 1 |
| MoE 计算 | 1798.461 | 5.3% | 1 |
| GEMM | 379.363 | 1.1% | 4 |
| Elementwise / Norm | 99.024 | 0.3% | 3 |
| **合计** | **33804.209** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792833` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798196` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.791651` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 27158.503 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 15147.925 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1136.149 ms |
| MFU(Σ sol_math / 每步实测) | 55.78% |
| MBU(Σ sol_mem / 每步实测)  | 4.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 14111.955 | 52.0% | 1 |
| Attention | 11386.730 | 41.9% | 1 |
| MoE 计算 | 1300.552 | 4.8% | 1 |
| GEMM | 274.335 | 1.0% | 4 |
| Elementwise / Norm | 84.930 | 0.3% | 3 |
| **合计** | **27158.503** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791651` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797896` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.790276` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 16836.338 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9350.358 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 638.081 ms |
| MFU(Σ sol_math / 每步实测) | 55.54% |
| MBU(Σ sol_mem / 每步实测)  | 3.79% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.86** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8232.991 | 48.9% | 1 |
| Attention | 8029.105 | 47.7% | 1 |
| MoE 计算 | 429.832 | 2.6% | 1 |
| GEMM | 90.668 | 0.5% | 4 |
| Elementwise / Norm | 53.743 | 0.3% | 3 |
| **合计** | **16836.338** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786852` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796672` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.784703` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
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
| TTFT(单请求 prefill) | 12746.326 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7425.675 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 667.107 ms |
| MFU(Σ sol_math / 每步实测) | 58.26% |
| MBU(Σ sol_mem / 每步实测)  | 5.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 94.17 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **128.90** / 128.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8841.461 | 69.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3200.597 | 25.1% | 1 |
| MoE 计算 | 537.290 | 4.2% | 1 |
| GEMM | 113.335 | 0.9% | 4 |
| Elementwise / Norm | 53.643 | 0.4% | 3 |
| **合计** | **12746.326** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786828` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796666` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.784674` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 5224.196 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3140.863 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 238.591 ms |
| MFU(Σ sol_math / 每步实测) | 60.12% |
| MBU(Σ sol_mem / 每步实测)  | 4.57% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **120.74** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3799.415 | 72.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365 | 16.9% | 1 |
| MoE 计算 | 434.613 | 8.3% | 1 |
| GEMM | 91.676 | 1.8% | 4 |
| Elementwise / Norm | 18.127 | 0.3% | 3 |
| **合计** | **5224.196** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.761743` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79008` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.75572` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 17869.165 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9993.642 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 566.119 ms |
| MFU(Σ sol_math / 每步实测) | 55.93% |
| MBU(Σ sol_mem / 每步实测)  | 3.17% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.86** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8968.069 | 50.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8232.991 | 46.1% | 1 |
| MoE 计算 | 512.315 | 2.9% | 1 |
| GEMM | 108.066 | 0.6% | 4 |
| Elementwise / Norm | 47.723 | 0.3% | 3 |
| **合计** | **17869.165** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.785212` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796251` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.7828` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2502.524 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **102304.0** |
| prefill tokens/s(单 prefill worker) | 102304.0 |
| seq/s(请求速率) | 3.197 |
| seq/s/gpu | 0.4000 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.400 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 49.14 |
| KV cache         | 1.05 |
| 激活 activations | 29.48 |
| NCCL / 其他       | 4.20 |
| **合计**          | **83.86** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 2502.524 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1426.089 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 127.377 ms |
| MFU(Σ sol_math / 每步实测) | 56.99% |
| MBU(Σ sol_mem / 每步实测)  | 5.09% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.86** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1493.134 | 59.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 894.949 | 35.8% | 1 |
| MoE 计算 | 85.403 | 3.4% | 1 |
| GEMM | 18.015 | 0.7% | 4 |
| Elementwise / Norm | 11.024 | 0.4% | 3 |
| **合计** | **2502.524** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.738208` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.783602` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.728826` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 22958.813 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 13103.332 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 758.196 ms |
| MFU(Σ sol_math / 每步实测) | 57.07% |
| MBU(Σ sol_mem / 每步实测)  | 3.30% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 1.05 |
| 激活 activations  | 29.48 |
| NCCL / 其他        | 4.20 |
| **合计**           | **83.86** / 72.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13713.945 | 59.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8232.991 | 35.9% | 1 |
| MoE 计算 | 782.937 | 3.4% | 1 |
| GEMM | 165.151 | 0.7% | 4 |
| Elementwise / Norm | 63.790 | 0.3% | 3 |
| **合计** | **22958.813** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.788906` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797197` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.787087` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**7**

### 在 max_bs=7 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4718.136 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **3038496.0** |
| prefill tokens/s(单 prefill worker) | 3038496.0 |
| seq/s(请求速率) | 94.953 |
| seq/s/gpu | 1.4840 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.484 |

### 在 max_bs=7 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 7.33 |
| 激活 activations | 206.36 |
| NCCL / 其他       | 4.20 |
| **合计**          | **227.62** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=7 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=7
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
| TTFT(单请求 prefill) | 4718.136 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2689.655 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 302.704 ms |
| MFU(Σ sol_math / 每步实测) | 57.01% |
| MBU(Σ sol_mem / 每步实测)  | 6.42% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 7.33 |
| 激活 activations  | 206.36 |
| NCCL / 其他        | 4.20 |
| **合计**           | **227.62** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3006.097 | 63.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1538.809 | 32.6% | 1 |
| MoE 计算 | 120.353 | 2.6% | 1 |
| Elementwise / Norm | 27.490 | 0.6% | 3 |
| GEMM | 25.387 | 0.5% | 4 |
| **合计** | **4718.136** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `tc_flops_float16` | `8,750,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `1,800,000,000,000` |
| `inter_bw_Bps` | `1.800e+12` |
| `inter_rack_bw_Bps` | `200000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.77453` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.793477` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.770442` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | b200_sxm | h20 | h20_96gb | h200_sxm | h100_sxm | gb300 | h800_sxm | b300_sxm | rtx4090_48gb | ascend_950pr | rtx4090 | gb200 | l20 | mi308x | mi355x | rtx_pro_6000 | rtx5090 | vera_rubin | rtx_pro_5000 | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 180 GiB | 141 GiB | 96 GiB | 141 GiB | 80 GiB | 278 GiB | 80 GiB | 288 GiB | 48 GiB | 128 GiB | 24 GiB | 185 GiB | 48 GiB | 192 GiB | 288 GiB | 96 GiB | 32 GiB | 288 GiB | 72 GiB | h20=0.78×, h20_96gb=0.53×, h200_sxm=0.78×, h100_sxm=0.44×, gb300=1.54×, h800_sxm=0.44×, b300_sxm=1.60×, rtx4090_48gb=0.27×, ascend_950pr=0.71×, rtx4090=0.13×, gb200=1.03×, l20=0.27×, mi308x=1.07×, mi355x=1.60×, rtx_pro_6000=0.53×, rtx5090=0.18×, vera_rubin=1.60×, rtx_pro_5000=0.40× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 4.1 TB/s | 4.8 TB/s | 3.4 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 1.0 TB/s | 1.6 TB/s | 1.0 TB/s | 8.0 TB/s | 0.9 TB/s | 5.3 TB/s | 8.0 TB/s | 1.6 TB/s | 1.8 TB/s | 22.0 TB/s | 1.3 TB/s | h20=0.51×, h20_96gb=0.51×, h200_sxm=0.60×, h100_sxm=0.42×, gb300=1.00×, h800_sxm=0.42×, b300_sxm=1.00×, rtx4090_48gb=0.13×, ascend_950pr=0.20×, rtx4090=0.13×, gb200=1.00×, l20=0.11×, mi308x=0.66×, mi355x=1.00×, rtx_pro_6000=0.20×, rtx5090=0.23×, vera_rubin=2.75×, rtx_pro_5000=0.17× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 148 TFLOPS | 989 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 330 TFLOPS | 425 TFLOPS | 330 TFLOPS | 2500 TFLOPS | 239 TFLOPS | 203 TFLOPS | 2517 TFLOPS | 468 TFLOPS | 419 TFLOPS | 8750 TFLOPS | 274 TFLOPS | h20=0.07×, h20_96gb=0.07×, h200_sxm=0.44×, h100_sxm=0.44×, gb300=1.11×, h800_sxm=0.44×, b300_sxm=1.00×, rtx4090_48gb=0.15×, ascend_950pr=0.19×, rtx4090=0.15×, gb200=1.11×, l20=0.11×, mi308x=0.09×, mi355x=1.12×, rtx_pro_6000=0.21×, rtx5090=0.19×, vera_rubin=3.89×, rtx_pro_5000=0.12× |
| FP8 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 1979 TFLOPS | 4500 TFLOPS | 661 TFLOPS | 800 TFLOPS | 661 TFLOPS | 5000 TFLOPS | 478 TFLOPS | 406 TFLOPS | 5033 TFLOPS | 1000 TFLOPS | 838 TFLOPS | 17500 TFLOPS | 549 TFLOPS | h20=0.07×, h20_96gb=0.07×, h200_sxm=0.44×, h100_sxm=0.44×, gb300=1.11×, h800_sxm=0.44×, b300_sxm=1.00×, rtx4090_48gb=0.15×, ascend_950pr=0.18×, rtx4090=0.15×, gb200=1.11×, l20=0.11×, mi308x=0.09×, mi355x=1.12×, rtx_pro_6000=0.22×, rtx5090=0.19×, vera_rubin=3.89×, rtx_pro_5000=0.12× |
| FP4 TFLOPS | 9000 TFLOPS | — | — | — | — | 15000 TFLOPS | — | 13125 TFLOPS | — | 1600 TFLOPS | — | 10000 TFLOPS | — | — | 10066 TFLOPS | 2000 TFLOPS | 1678 TFLOPS | 50000 TFLOPS | 1098 TFLOPS | h20=—, h20_96gb=—, h200_sxm=—, h100_sxm=—, gb300=1.67×, h800_sxm=—, b300_sxm=1.46×, rtx4090_48gb=—, ascend_950pr=0.18×, rtx4090=—, gb200=1.11×, l20=—, mi308x=—, mi355x=1.12×, rtx_pro_6000=0.22×, rtx5090=0.19×, vera_rubin=5.56×, rtx_pro_5000=0.12× |
| TDP | 1000 W | 400 W | 500 W | 700 W | 700 W | 1400 W | 700 W | 1400 W | 450 W | 600 W | 450 W | 1200 W | 275 W | 650 W | 750 W | 600 W | 575 W | 1600 W | 250 W | h20=0.40×, h20_96gb=0.50×, h200_sxm=0.70×, h100_sxm=0.70×, gb300=1.40×, h800_sxm=0.70×, b300_sxm=1.40×, rtx4090_48gb=0.45×, ascend_950pr=0.60×, rtx4090=0.45×, gb200=1.20×, l20=0.28×, mi308x=0.65×, mi355x=0.75×, rtx_pro_6000=0.60×, rtx5090=0.57×, vera_rubin=1.60×, rtx_pro_5000=0.25× |
| SM 架构版本 | 100 | 90 | 90 | 90 | 90 | 103 | 90 | 103 | 89 | 0 | 89 | 100 | 89 | 0 | 0 | 100 | 100 | 110 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 450 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 200 GB/s | 900 GB/s | 28 GB/s | 150 GB/s | 28 GB/s | 900 GB/s | 25 GB/s | 448 GB/s | 538 GB/s | 48 GB/s | 48 GB/s | 1800 GB/s | 48 GB/s | h20=0.50×, h20_96gb=0.50×, h200_sxm=0.50×, h100_sxm=0.50×, gb300=1.00×, h800_sxm=0.22×, b300_sxm=1.00×, rtx4090_48gb=0.03×, ascend_950pr=0.17×, rtx4090=0.03×, gb200=1.00×, l20=0.03×, mi308x=0.50×, mi355x=0.60×, rtx_pro_6000=0.05×, rtx5090=0.05×, vera_rubin=2.00×, rtx_pro_5000=0.05× |
| 节点间单 GPU 带宽 | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | h20=0.50×, h20_96gb=0.50×, h200_sxm=0.50×, h100_sxm=0.50×, gb300=9.00×, h800_sxm=0.50×, b300_sxm=1.00×, rtx4090_48gb=0.50×, ascend_950pr=0.50×, rtx4090=0.50×, gb200=9.00×, l20=0.50×, mi308x=0.50×, mi355x=0.50×, rtx_pro_6000=0.50×, rtx5090=0.50×, vera_rubin=18.00×, rtx_pro_5000=0.50× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | fullmesh | pcie | nvswitch | pcie | fullmesh | fullmesh | pcie | pcie | nvswitch | pcie | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | h20=0.50×, h20_96gb=0.50×, h200_sxm=0.50×, h100_sxm=0.50×, gb300=0.50×, h800_sxm=0.50×, b300_sxm=1.00×, rtx4090_48gb=0.25×, ascend_950pr=0.50×, rtx4090=0.25×, gb200=0.50×, l20=0.25×, mi308x=0.50×, mi355x=0.50×, rtx_pro_6000=0.50×, rtx5090=0.50×, vera_rubin=1.00×, rtx_pro_5000=0.50× |

## 端到端对比

| 指标 | b200_sxm | h20 | h20_96gb | h200_sxm | h100_sxm | gb300 | h800_sxm | b300_sxm | rtx4090_48gb | ascend_950pr | rtx4090 | gb200 | l20 | mi308x | mi355x | rtx_pro_6000 | rtx5090 | vera_rubin | rtx_pro_5000 | 对比(vs b200_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **2** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 8 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 4 | 8 | 64 | 8 | 8 | 8 | 8 | 8 | 128 | 8 | — |
| TTFT | 7316.291 ms | 102831.021 ms | 102831.021 ms | 16913.039 ms | 16928.411 ms | 6605.466 ms | 19122.693 ms | 7243.586 ms | 73696.965 ms | 40539.992 ms | 73696.965 ms | 6674.866 ms | 94368.427 ms | 75834.507 ms | 7543.888 ms | 47337.204 ms | 51001.185 ms | 4160.211 ms | 69259.028 ms | h20=14.06×, h20_96gb=14.06×, h200_sxm=2.31×, h100_sxm=2.31×, gb300=0.90×, h800_sxm=2.61×, b300_sxm=0.99×, rtx4090_48gb=10.07×, ascend_950pr=5.54×, rtx4090=10.07×, gb200=0.91×, l20=12.90×, mi308x=10.37×, mi355x=1.03×, rtx_pro_6000=6.47×, rtx5090=6.97×, vera_rubin=0.57×, rtx_pro_5000=9.47×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, h20_96gb=—, h200_sxm=—, h100_sxm=—, gb300=—, h800_sxm=—, b300_sxm=—, rtx4090_48gb=—, ascend_950pr=—, rtx4090=—, gb200=—, l20=—, mi308x=—, mi355x=—, rtx_pro_6000=—, rtx5090=—, vera_rubin=—, rtx_pro_5000=—  (越低越好) |
| tokens/s/gpu | 0.137 | 0.010 | 0.010 | 0.059 | 0.059 | 0.151 | 0.052 | 0.138 | 0.014 | 0.025 | 0.014 | 0.150 | 0.011 | 0.013 | 0.133 | 0.021 | 0.020 | 0.481 | 0.014 | h20=0.07×, h20_96gb=0.07×, h200_sxm=0.43×, h100_sxm=0.43×, gb300=1.10×, h800_sxm=0.38×, b300_sxm=1.01×, rtx4090_48gb=0.10×, ascend_950pr=0.18×, rtx4090=0.10×, gb200=1.09×, l20=0.08×, mi308x=0.09×, mi355x=0.97×, rtx_pro_6000=0.15×, rtx5090=0.15×, vera_rubin=3.51×, rtx_pro_5000=0.10×  (越高越好) |
| Σ sol_math(SDK 口径) | 4334.998 ms | 62904.371 ms | 62904.371 ms | 10160.979 ms | 10160.979 ms | 3889.996 ms | 11257.960 ms | 4276.834 ms | 41924.291 ms | 23880.220 ms | 41924.291 ms | 3945.516 ms | 54212.804 ms | 46292.393 ms | 4375.947 ms | 26899.898 ms | 29145.463 ms | 2414.677 ms | 40211.971 ms | h20=14.51×, h20_96gb=14.51×, h200_sxm=2.34×, h100_sxm=2.34×, gb300=0.90×, h800_sxm=2.60×, b300_sxm=0.99×, rtx4090_48gb=9.67×, ascend_950pr=5.51×, rtx4090=9.67×, gb200=0.91×, l20=12.51×, mi308x=10.68×, mi355x=1.01×, rtx_pro_6000=6.21×, rtx5090=6.72×, vera_rubin=0.56×, rtx_pro_5000=9.28×  (越低越好) |
| Σ sol_mem(SDK 口径) | 245.768 ms | 531.463 ms | 531.463 ms | 453.958 ms | 650.447 ms | 240.479 ms | 650.447 ms | 245.768 ms | 2161.704 ms | 1259.063 ms | 2161.704 ms | 240.479 ms | 2521.987 ms | 411.132 ms | 245.768 ms | 1231.148 ms | 1092.302 ms | 173.550 ms | 1462.905 ms | h20=2.16×, h20_96gb=2.16×, h200_sxm=1.85×, h100_sxm=2.65×, gb300=0.98×, h800_sxm=2.65×, b300_sxm=1.00×, rtx4090_48gb=8.80×, ascend_950pr=5.12×, rtx4090=8.80×, gb200=0.98×, l20=10.26×, mi308x=1.67×, mi355x=1.00×, rtx_pro_6000=5.01×, rtx5090=4.44×, vera_rubin=0.71×, rtx_pro_5000=5.95×  (越低越好) |
| MFU | 59.25 % | 61.17 % | 61.17 % | 60.08 % | 60.02 % | 58.89 % | 58.87 % | 59.04 % | 56.89 % | 58.91 % | 56.89 % | 59.11 % | 57.45 % | 61.04 % | 58.01 % | 56.83 % | 57.15 % | 58.04 % | 58.06 % | h20=1.03×, h20_96gb=1.03×, h200_sxm=1.01×, h100_sxm=1.01×, gb300=0.99×, h800_sxm=0.99×, b300_sxm=1.00×, rtx4090_48gb=0.96×, ascend_950pr=0.99×, rtx4090=0.96×, gb200=1.00×, l20=0.97×, mi308x=1.03×, mi355x=0.98×, rtx_pro_6000=0.96×, rtx5090=0.96×, vera_rubin=0.98×, rtx_pro_5000=0.98×  (越高越好) |
| MBU | 3.36 % | 0.52 % | 0.52 % | 2.68 % | 3.84 % | 3.64 % | 3.40 % | 3.39 % | 2.93 % | 3.11 % | 2.93 % | 3.60 % | 2.67 % | 0.54 % | 3.26 % | 2.60 % | 2.14 % | 4.17 % | 2.11 % | h20=0.15×, h20_96gb=0.15×, h200_sxm=0.80×, h100_sxm=1.14×, gb300=1.08×, h800_sxm=1.01×, b300_sxm=1.01×, rtx4090_48gb=0.87×, ascend_950pr=0.92×, rtx4090=0.87×, gb200=1.07×, l20=0.80×, mi308x=0.16×, mi355x=0.97×, rtx_pro_6000=0.77×, rtx5090=0.64×, vera_rubin=1.24×, rtx_pro_5000=0.63×  (越高越好) |
| 显存合计 / 容量 | 114.4 / 180 GiB (✅) | 151.3 / 141 GiB (✅) | 151.3 / 96 GiB (❌ OOM) | 151.3 / 141 GiB (✅) | 151.3 / 80 GiB (❌ OOM) | 75.0 / 278 GiB (✅) | 151.3 / 80 GiB (❌ OOM) | 114.4 / 288 GiB (✅) | 151.3 / 48 GiB (❌ OOM) | 159.4 / 128 GiB (❌ OOM) | 151.3 / 24 GiB (❌ OOM) | 75.0 / 185 GiB (✅) | 151.3 / 48 GiB (❌ OOM) | 151.3 / 192 GiB (✅) | 114.4 / 288 GiB (✅) | 114.4 / 96 GiB (✅) | 114.4 / 32 GiB (❌ OOM) | 136.0 / 288 GiB (✅) | 114.4 / 72 GiB (❌ OOM) | — |

## SLO / max-batch 对比

| 指标 | b200_sxm | h20 | h20_96gb | h200_sxm | h100_sxm | gb300 | h800_sxm | b300_sxm | rtx4090_48gb | ascend_950pr | rtx4090 | gb200 | l20 | mi308x | mi355x | rtx_pro_6000 | rtx5090 | vera_rubin | rtx_pro_5000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | — | max_bs=2  TPOT=4160.21ms  tok/s/gpu=1969152.0 | — |

## 大类耗时对比

| 算子大类 | b200_sxm | h20 | h20_96gb | h200_sxm | h100_sxm | gb300 | h800_sxm | b300_sxm | rtx4090_48gb | ascend_950pr | rtx4090 | gb200 | l20 | mi308x | mi355x | rtx_pro_6000 | rtx5090 | vera_rubin | rtx_pro_5000 | 差值(vs b200_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attention | 6182.914 ms | 93996.998 ms | 93996.998 ms | 14066.285 ms | 14066.285 ms | 5564.622 ms | 14066.285 ms | 6182.914 ms | 42156.229 ms | 32733.072 ms | 42156.229 ms | 5564.622 ms | 58207.346 ms | 68529.831 ms | 5527.917 ms | 29725.546 ms | 33201.803 ms | 3179.784 ms | 50772.101 ms | +87814.084 ms | 15.20× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365 ms | 1758.291 ms | 1758.291 ms | 1758.291 ms | 1758.291 ms | 880.365 ms | 3953.104 ms | 880.365 ms | 28221.471 ms | 6398.754 ms | 28221.471 ms | 880.365 ms | 31607.754 ms | 2144.063 ms | 1787.458 ms | 16463.541 ms | 16463.541 ms | 880.365 ms | 16463.541 ms | +877.925 ms | 2.00× |
| MoE 计算 | 191.037 ms | 5808.544 ms | 5808.544 ms | 869.226 ms | 869.226 ms | 114.622 ms | 868.787 ms | 130.997 ms | 2601.103 ms | 1074.581 ms | 2601.103 ms | 171.933 ms | 3596.923 ms | 4234.801 ms | 170.806 ms | 859.665 ms | 1024.630 ms | 68.773 ms | 1565.873 ms | +5617.508 ms | 30.41× |
| GEMM | 40.297 ms | 1225.240 ms | 1225.240 ms | 183.352 ms | 183.352 ms | 24.178 ms | 183.260 ms | 27.632 ms | 548.670 ms | 226.669 ms | 548.670 ms | 36.267 ms | 758.726 ms | 893.278 ms | 36.029 ms | 181.335 ms | 216.133 ms | 15.422 ms | 330.301 ms | +1184.943 ms | 30.41× |
| Elementwise / Norm | 21.678 ms | 41.948 ms | 41.948 ms | 35.885 ms | 51.257 ms | 21.678 ms | 51.257 ms | 21.678 ms | 169.492 ms | 106.916 ms | 169.492 ms | 21.678 ms | 197.679 ms | 32.534 ms | 21.678 ms | 107.116 ms | 95.078 ms | 15.867 ms | 127.211 ms | +20.270 ms | 1.94× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`b200_sxm` = **0.1**,后者高 **13.70×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| Attention | 93996.998  (91.4%) | 6182.914  (84.5%) |
| MoE 计算 | 5808.544  (5.6%) | 191.037  (2.6%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1758.291  (1.7%) | 880.365  (12.0%) |
| GEMM | 1225.240  (1.2%) | 40.297  (0.6%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **93997.00 ms**,占 91%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 1429008.41 ms(省 -1335011.41 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **5808.54 ms**,占 6%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 88305.57 ms(省 -82497.03 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 7316.291 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4334.998 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 245.768 ms |
| MFU(Σ sol_math / 每步实测) | 59.25% |
| MBU(Σ sol_mem / 每步实测)  | 3.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 6182.914 | 84.5% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365 | 12.0% | 1 |
| MoE 计算 | 191.037 | 2.6% | 1 |
| GEMM | 40.297 | 0.6% | 4 |
| Elementwise / Norm | 21.678 | 0.3% | 3 |
| **合计** | **7316.291** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 102831.021 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 62904.371 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 531.463 ms |
| MFU(Σ sol_math / 每步实测) | 61.17% |
| MBU(Σ sol_mem / 每步实测)  | 0.52% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 93996.998 | 91.4% | 1 |
| MoE 计算 | 5808.544 | 5.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1758.291 | 1.7% | 1 |
| GEMM | 1225.240 | 1.2% | 4 |
| Elementwise / Norm | 41.948 | 0.0% | 3 |
| **合计** | **102831.021** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783201` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795733` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.780469` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## TTFT SLO 扫描:`h20_96gb` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 102831.021 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 62904.371 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 531.463 ms |
| MFU(Σ sol_math / 每步实测) | 61.17% |
| MBU(Σ sol_mem / 每步实测)  | 0.52% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 93996.998 | 91.4% | 1 |
| MoE 计算 | 5808.544 | 5.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1758.291 | 1.7% | 1 |
| GEMM | 1225.240 | 1.2% | 4 |
| Elementwise / Norm | 41.948 | 0.0% | 3 |
| **合计** | **102831.021** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.783201` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795733` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.780469` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h200_sxm` 详细拆解

## TTFT SLO 扫描:`h200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 16913.039 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 10160.979 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 453.958 ms |
| MFU(Σ sol_math / 每步实测) | 60.08% |
| MBU(Σ sol_mem / 每步实测)  | 2.68% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 14066.285 | 83.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1758.291 | 10.4% | 1 |
| MoE 计算 | 869.226 | 5.1% | 1 |
| GEMM | 183.352 | 1.1% | 4 |
| Elementwise / Norm | 35.885 | 0.2% | 3 |
| **合计** | **16913.039** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780403` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795009` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.77723` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## TTFT SLO 扫描:`h100_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 16928.411 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 10160.979 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 650.447 ms |
| MFU(Σ sol_math / 每步实测) | 60.02% |
| MBU(Σ sol_mem / 每步实测)  | 3.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 14066.285 | 83.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1758.291 | 10.4% | 1 |
| MoE 计算 | 869.226 | 5.1% | 1 |
| GEMM | 183.352 | 1.1% | 4 |
| Elementwise / Norm | 51.257 | 0.3% | 3 |
| **合计** | **16928.411** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786221` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79651` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.78397` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## TTFT SLO 扫描:`gb300` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 6605.466 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3889.996 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 240.479 ms |
| MFU(Σ sol_math / 每步实测) | 58.89% |
| MBU(Σ sol_mem / 每步实测)  | 3.64% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.98** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 5564.622 | 84.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365 | 13.3% | 1 |
| MoE 计算 | 114.622 | 1.7% | 1 |
| GEMM | 24.178 | 0.4% | 4 |
| Elementwise / Norm | 21.678 | 0.3% | 3 |
| **合计** | **6605.466** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## TTFT SLO 扫描:`h800_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 19122.693 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 11257.960 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 650.447 ms |
| MFU(Σ sol_math / 每步实测) | 58.87% |
| MBU(Σ sol_mem / 每步实测)  | 3.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 14066.285 | 73.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3953.104 | 20.7% | 1 |
| MoE 计算 | 868.787 | 4.5% | 1 |
| GEMM | 183.260 | 1.0% | 4 |
| Elementwise / Norm | 51.257 | 0.3% | 3 |
| **合计** | **19122.693** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786221` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.79651` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.78397` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 7243.586 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4276.834 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 245.768 ms |
| MFU(Σ sol_math / 每步实测) | 59.04% |
| MBU(Σ sol_mem / 每步实测)  | 3.39% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 6182.914 | 85.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365 | 12.2% | 1 |
| MoE 计算 | 130.997 | 1.8% | 1 |
| GEMM | 27.632 | 0.4% | 4 |
| Elementwise / Norm | 21.678 | 0.3% | 3 |
| **合计** | **7243.586** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## TTFT SLO 扫描:`rtx4090_48gb` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 73696.965 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 41924.291 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2161.704 ms |
| MFU(Σ sol_math / 每步实测) | 56.89% |
| MBU(Σ sol_mem / 每步实测)  | 2.93% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 42156.229 | 57.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 28221.471 | 38.3% | 1 |
| MoE 计算 | 2601.103 | 3.5% | 1 |
| GEMM | 548.670 | 0.7% | 4 |
| Elementwise / Norm | 169.492 | 0.2% | 3 |
| **合计** | **73696.965** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.795803` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798947` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.795108` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## TTFT SLO 扫描:`ascend_950pr` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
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
| TTFT(单请求 prefill) | 40539.992 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 23880.220 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1259.063 ms |
| MFU(Σ sol_math / 每步实测) | 58.91% |
| MBU(Σ sol_mem / 每步实测)  | 3.11% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 94.17 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **159.43** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 32733.072 | 80.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6398.754 | 15.8% | 1 |
| MoE 计算 | 1074.581 | 2.7% | 1 |
| GEMM | 226.669 | 0.6% | 4 |
| Elementwise / Norm | 106.916 | 0.3% | 3 |
| **合计** | **40539.992** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `4` |
| `domain_size` | `4` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793359` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798329` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.792263` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## TTFT SLO 扫描:`rtx4090` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 73696.965 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 41924.291 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2161.704 ms |
| MFU(Σ sol_math / 每步实测) | 56.89% |
| MBU(Σ sol_mem / 每步实测)  | 2.93% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 42156.229 | 57.2% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 28221.471 | 38.3% | 1 |
| MoE 计算 | 2601.103 | 3.5% | 1 |
| GEMM | 548.670 | 0.7% | 4 |
| Elementwise / Norm | 169.492 | 0.2% | 3 |
| **合计** | **73696.965** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.795803` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798947` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.795108` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 6674.866 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3945.516 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 240.479 ms |
| MFU(Σ sol_math / 每步实测) | 59.11% |
| MBU(Σ sol_mem / 每步实测)  | 3.60% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **74.98** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 5564.622 | 83.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365 | 13.2% | 1 |
| MoE 计算 | 171.933 | 2.6% | 1 |
| GEMM | 36.267 | 0.5% | 4 |
| Elementwise / Norm | 21.678 | 0.3% | 3 |
| **合计** | **6674.866** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## TTFT SLO 扫描:`l20` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 94368.427 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 54212.804 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2521.987 ms |
| MFU(Σ sol_math / 每步实测) | 57.45% |
| MBU(Σ sol_mem / 每步实测)  | 2.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 58207.346 | 61.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 31607.754 | 33.5% | 1 |
| MoE 计算 | 3596.923 | 3.8% | 1 |
| GEMM | 758.726 | 0.8% | 4 |
| Elementwise / Norm | 197.679 | 0.2% | 3 |
| **合计** | **94368.427** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.7964` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.799097` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.795803` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## TTFT SLO 扫描:`mi308x` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 75834.507 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 46292.393 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 411.132 ms |
| MFU(Σ sol_math / 每步实测) | 61.04% |
| MBU(Σ sol_mem / 每步实测)  | 0.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **151.26** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 68529.831 | 90.4% | 1 |
| MoE 计算 | 4234.801 | 5.6% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2144.063 | 2.8% | 1 |
| GEMM | 893.278 | 1.2% | 4 |
| Elementwise / Norm | 32.534 | 0.0% | 3 |
| **合计** | **75834.507** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.778417` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.794493` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.774932` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## TTFT SLO 扫描:`mi355x` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=1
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
| TTFT(单请求 prefill) | 7543.888 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4375.947 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 245.768 ms |
| MFU(Σ sol_math / 每步实测) | 58.01% |
| MBU(Σ sol_mem / 每步实测)  | 3.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 5527.917 | 73.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1787.458 | 23.7% | 1 |
| MoE 计算 | 170.806 | 2.3% | 1 |
| GEMM | 36.029 | 0.5% | 4 |
| Elementwise / Norm | 21.678 | 0.3% | 3 |
| **合计** | **7543.888** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.767863` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_6000` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 47337.204 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 26899.898 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1231.148 ms |
| MFU(Σ sol_math / 每步实测) | 56.83% |
| MBU(Σ sol_mem / 每步实测)  | 2.60% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29725.546 | 62.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 16463.541 | 34.8% | 1 |
| MoE 计算 | 859.665 | 1.8% | 1 |
| GEMM | 181.335 | 0.4% | 4 |
| Elementwise / Norm | 107.116 | 0.2% | 3 |
| **合计** | **47337.204** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793372` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798333` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.792277` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## TTFT SLO 扫描:`rtx5090` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 51001.185 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 29145.463 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1092.302 ms |
| MFU(Σ sol_math / 每步实测) | 57.15% |
| MBU(Σ sol_mem / 每步实测)  | 2.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 33201.803 | 65.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 16463.541 | 32.3% | 1 |
| MoE 计算 | 1024.630 | 2.0% | 1 |
| GEMM | 216.133 | 0.4% | 4 |
| Elementwise / Norm | 95.078 | 0.2% | 3 |
| **合计** | **51001.185** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.792537` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798121` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.791306` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `vera_rubin` 详细拆解

## TTFT SLO 扫描:`vera_rubin` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4160.211 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1969152.0** |
| prefill tokens/s(单 prefill worker) | 1969152.0 |
| seq/s(请求速率) | 30.768 |
| seq/s/gpu | 0.4810 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.481 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 9.73 |
| KV cache         | 4.19 |
| 激活 activations | 117.92 |
| NCCL / 其他       | 4.20 |
| **合计**          | **136.04** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4160.211 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2414.677 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 173.550 ms |
| MFU(Σ sol_math / 每步实测) | 58.04% |
| MBU(Σ sol_mem / 每步实测)  | 4.17% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 9.73 |
| KV cache          | 4.19 |
| 激活 activations  | 117.92 |
| NCCL / 其他        | 4.20 |
| **合计**           | **136.04** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 3179.784 | 76.4% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 880.365 | 21.2% | 1 |
| MoE 计算 | 68.773 | 1.7% | 1 |
| Elementwise / Norm | 15.867 | 0.4% | 3 |
| GEMM | 15.422 | 0.4% | 4 |
| **合计** | **4160.211** | 100.0% | 10 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `tc_flops_float16` | `8,750,000,000,000,000` |
| `interconnect_topology` | `nvswitch` |
| `alltoall_bw_intra_Bps` | `1,800,000,000,000` |
| `inter_bw_Bps` | `1.800e+12` |
| `inter_rack_bw_Bps` | `200000.00M` |
| `eff_intra` | `0.85` |
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `4` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.756467` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.788654` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.749668` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## TTFT SLO 扫描:`rtx_pro_5000` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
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
| TTFT(单请求 prefill) | 69259.028 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 40211.971 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1462.905 ms |
| MFU(Σ sol_math / 每步实测) | 58.06% |
| MBU(Σ sol_mem / 每步实测)  | 2.11% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 49.14 |
| KV cache          | 2.09 |
| 激活 activations  | 58.96 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.39** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 50772.101 | 73.3% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 16463.541 | 23.8% | 1 |
| MoE 计算 | 1565.873 | 2.3% | 1 |
| GEMM | 330.301 | 0.5% | 4 |
| Elementwise / Norm | 127.211 | 0.2% | 3 |
| **合计** | **69259.028** | 100.0% | 10 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_gemm/context_qkv_a_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_embedding/EMPIRICAL` | `0.794414` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.798596` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_act_gate/EMPIRICAL` | `0.793491` | `final = sol_time / scale` |
| `query_gemm/context_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

