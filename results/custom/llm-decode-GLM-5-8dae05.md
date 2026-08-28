# Decode 拆解分析 (KV cache hit=50%)

```bash
python -m tools.decode_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e vera_rubin --model zai-org/GLM-5 --best-parallel --quant best --db-mode sol empirical --tpot-slo 50 --osl 200 --isl 4000 32000 64000 --kv-cache-hit-ratio 0.5 --wordy --report results/custom/llm-decode-GLM-5-8dae05.md
```

> **KV cache hit ratio = 0.50** → prefix = floor(ISL × 0.50) tokens(每个 ISL 单独折算);仅减少 prefill 计算量,decode KV 长度仍按完整序列计。

# 紧凑汇总

> **模型**:zai-org/GLM-5  **量化**:`fp8`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `rtx4090_48gb` | `SOL` | 1/1/1 | 1 | **26** | 0.5% | 0.25x | 1 | **26** | 0.6% | 0.25x | 1 | **26** | 0.6% | 0.25x |
| `mi355x` | `SOL` | 1/1/1 | 1 | **355** | 0.6% | 3.31x | 1 | **350** | 0.7% | 3.30x | 1 | **345** | 0.9% | 3.28x |
| `h20_96gb` | `SOL` | 1/1/1 | 1 | **107** | 4.5% | 1.00x | 1 | **106** | 5.2% | 1.00x | 1 | **105** | 5.8% | 1.00x |
| `l20` | `SOL` | 1/1/1 | 1 | **23** | 0.6% | 0.21x | 1 | **22** | 0.7% | 0.21x | 1 | **22** | 0.8% | 0.21x |
| `mi308x` | `SOL` | 1/1/1 | 1 | **138** | 4.3% | 1.29x | 1 | **137** | 4.9% | 1.29x | 1 | **136** | 5.5% | 1.29x |
| `rtx_pro_5000` | `SOL` | 1/1/1 | 1 | **60** | 1.0% | 0.56x | 1 | **59** | 1.1% | 0.55x | 1 | **58** | 1.3% | 0.55x |
| `h20` | `SOL` | 1/1/1 | 1 | **107** | 4.5% | 1.00x | 1 | **106** | 5.2% | 1.00x | 1 | **105** | 5.8% | 1.00x |
| `b300_sxm` | `SOL` | 1/1/1 | 1 | **355** | 0.6% | 3.31x | 1 | **350** | 0.7% | 3.30x | 1 | **345** | 0.9% | 3.28x |
| `ascend_950pr` | `SOL` | 1/1/1 | 1 | **71** | 0.8% | 0.66x | 1 | **70** | 0.9% | 0.66x | 1 | **69** | 1.1% | 0.66x |
| `h100_sxm` | `SOL` | 1/1/1 | 1 | **87** | 0.6% | 0.82x | 1 | **87** | 0.6% | 0.82x | 1 | **86** | 0.7% | 0.82x |
| `rtx4090` | `SOL` | 1/1/1 | 1 | **26** | 0.5% | 0.25x | 1 | **26** | 0.6% | 0.25x | 1 | **26** | 0.6% | 0.25x |
| `rtx5090` | `SOL` | 1/1/1 | 1 | **80** | 0.8% | 0.75x | 1 | **79** | 1.0% | 0.74x | 1 | **78** | 1.2% | 0.74x |
| `vera_rubin` | `SOL` | 1/1/1 | 1 | **975** | 0.4% | 9.12x | 1 | **963** | 0.5% | 9.07x | 1 | **949** | 0.6% | 9.02x |
| `h800_sxm` | `SOL` | 1/1/1 | 1 | **87** | 0.6% | 0.82x | 1 | **87** | 0.6% | 0.82x | 1 | **86** | 0.7% | 0.82x |
| `rtx_pro_6000` | `SOL` | 1/1/1 | 1 | **71** | 0.7% | 0.66x | 1 | **70** | 0.8% | 0.66x | 1 | **69** | 0.9% | 0.65x |
| `h200_sxm` | `SOL` | 1/1/1 | 1 | **125** | 0.8% | 1.17x | 1 | **124** | 0.9% | 1.17x | 1 | **123** | 1.0% | 1.17x |
| `b200_sxm` | `SOL` | 1/1/1 | 1 | **355** | 0.7% | 3.31x | 1 | **350** | 0.8% | 3.30x | 1 | **345** | 1.0% | 3.28x |
| `gb200` | `SOL` | 1/1/1 | 1 | **355** | 0.6% | 3.31x | 1 | **350** | 0.7% | 3.30x | 1 | **345** | 0.9% | 3.28x |
| `gb300` | `SOL` | 1/1/1 | 1 | **355** | 0.5% | 3.31x | 1 | **350** | 0.7% | 3.30x | 1 | **345** | 0.8% | 3.28x |
| `h20_96gb` | `EMPIRICAL` | 1/1/1 | 1 | **67** | 2.9% | 1.00x | 1 | **67** | 3.2% | 1.00x | 1 | **66** | 3.7% | 1.00x |
| `h20` | `EMPIRICAL` | 1/1/1 | 1 | **67** | 2.9% | 1.00x | 1 | **67** | 3.2% | 1.00x | 1 | **66** | 3.7% | 1.00x |
| `gb300` | `EMPIRICAL` | 1/1/1 | 1 | **171** | 0.3% | 2.54x | 1 | **169** | 0.3% | 2.54x | 1 | **167** | 0.4% | 2.53x |
| `b300_sxm` | `EMPIRICAL` | 1/1/1 | 1 | **171** | 0.3% | 2.54x | 1 | **169** | 0.4% | 2.54x | 1 | **167** | 0.4% | 2.53x |
| `l20` | `EMPIRICAL` | 1/1/1 | 1 | **15** | 0.4% | 0.22x | 1 | **15** | 0.4% | 0.22x | 1 | **15** | 0.5% | 0.22x |
| `mi308x` | `EMPIRICAL` | 1/1/1 | 1 | **86** | 2.7% | 1.27x | 1 | **85** | 3.0% | 1.27x | 1 | **84** | 3.4% | 1.27x |
| `h100_sxm` | `EMPIRICAL` | 1/1/1 | 1 | **56** | 0.4% | 0.83x | 1 | **55** | 0.4% | 0.83x | 1 | **55** | 0.5% | 0.83x |
| `gb200` | `EMPIRICAL` | 1/1/1 | 1 | **171** | 0.3% | 2.54x | 1 | **169** | 0.4% | 2.54x | 1 | **167** | 0.4% | 2.53x |
| `h200_sxm` | `EMPIRICAL` | 1/1/1 | 1 | **78** | 0.5% | 1.16x | 1 | **77** | 0.6% | 1.16x | 1 | **77** | 0.6% | 1.16x |
| `ascend_950pr` | `EMPIRICAL` | 1/1/1 | 1 | **46** | 0.5% | 0.68x | 1 | **45** | 0.6% | 0.68x | 1 | **44** | 0.7% | 0.67x |
| `mi355x` | `EMPIRICAL` | 1/1/1 | 1 | **171** | 0.3% | 2.54x | 1 | **169** | 0.4% | 2.54x | 1 | **167** | 0.4% | 2.53x |
| `rtx5090` | `EMPIRICAL` | 1/1/1 | 1 | **51** | 0.5% | 0.76x | 1 | **50** | 0.6% | 0.76x | 1 | **50** | 0.7% | 0.75x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/1/1 | 1 | **17** | 0.3% | 0.26x | 1 | **17** | 0.4% | 0.26x | 1 | **17** | 0.4% | 0.26x |
| `h800_sxm` | `EMPIRICAL` | 1/1/1 | 1 | **56** | 0.4% | 0.83x | 1 | **55** | 0.4% | 0.83x | 1 | **55** | 0.5% | 0.83x |
| `rtx4090` | `EMPIRICAL` | 1/1/1 | 1 | **17** | 0.3% | 0.26x | 1 | **17** | 0.4% | 0.26x | 1 | **17** | 0.4% | 0.26x |
| `b200_sxm` | `EMPIRICAL` | 1/1/1 | 1 | **171** | 0.3% | 2.54x | 1 | **169** | 0.4% | 2.54x | 1 | **167** | 0.5% | 2.53x |
| `vera_rubin` | `EMPIRICAL` | 1/1/1 | 1 | **316** | 0.1% | 4.69x | 1 | **313** | 0.2% | 4.69x | 1 | **310** | 0.2% | 4.70x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/1/1 | 1 | **46** | 0.4% | 0.68x | 1 | **45** | 0.5% | 0.67x | 1 | **44** | 0.6% | 0.67x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/1/1 | 1 | **39** | 0.6% | 0.57x | 1 | **38** | 0.7% | 0.57x | 1 | **37** | 0.9% | 0.57x |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (decode)

> **模型**:zai-org/GLM-5  **并行**:TP=1 DP=1 EP=1 MoE-TP=1  **量化 baseline**:`fp8` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TPOT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TPOT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TPOT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `rtx4090_48gb` | `SOL` | 1 | 38.0 ms | **26** | 1 | 38.3 ms | **26** | 1 | 38.6 ms | **26** |
| `mi355x` | `SOL` | 1 | 2.8 ms | **355** | 1 | 2.9 ms | **350** | 1 | 2.9 ms | **345** |
| `h20_96gb` | `SOL` | 1 | 9.3 ms | **107** | 1 | 9.4 ms | **106** | 1 | 9.5 ms | **105** |
| `l20` | `SOL` | 1 | 44.3 ms | **23** | 1 | 44.7 ms | **22** | 1 | 45.1 ms | **22** |
| `mi308x` | `SOL` | 1 | 7.2 ms | **138** | 1 | 7.3 ms | **137** | 1 | 7.3 ms | **136** |
| `rtx_pro_5000` | `SOL` | 1 | 16.8 ms | **60** | 1 | 17.0 ms | **59** | 1 | 17.2 ms | **58** |
| `h20` | `SOL` | 1 | 9.3 ms | **107** | 1 | 9.4 ms | **106** | 1 | 9.5 ms | **105** |
| `b300_sxm` | `SOL` | 1 | 2.8 ms | **355** | 1 | 2.9 ms | **350** | 1 | 2.9 ms | **345** |
| `ascend_950pr` | `SOL` | 1 | 14.1 ms | **71** | 1 | 14.3 ms | **70** | 1 | 14.5 ms | **69** |
| `h100_sxm` | `SOL` | 1 | 11.4 ms | **87** | 1 | 11.5 ms | **87** | 1 | 11.6 ms | **86** |
| `rtx4090` | `SOL` | 1 | 38.0 ms | **26** | 1 | 38.3 ms | **26** | 1 | 38.6 ms | **26** |
| `rtx5090` | `SOL` | 1 | 12.5 ms | **80** | 1 | 12.7 ms | **79** | 1 | 12.9 ms | **78** |
| `vera_rubin` | `SOL` | 1 | 1.0 ms | **975** | 1 | 1.0 ms | **963** | 1 | 1.1 ms | **949** |
| `h800_sxm` | `SOL` | 1 | 11.4 ms | **87** | 1 | 11.5 ms | **87** | 1 | 11.6 ms | **86** |
| `rtx_pro_6000` | `SOL` | 1 | 14.1 ms | **71** | 1 | 14.3 ms | **70** | 1 | 14.5 ms | **69** |
| `h200_sxm` | `SOL` | 1 | 8.0 ms | **125** | 1 | 8.0 ms | **124** | 1 | 8.1 ms | **123** |
| `b200_sxm` | `SOL` | 1 | 2.8 ms | **355** | 1 | 2.9 ms | **350** | 1 | 2.9 ms | **345** |
| `gb200` | `SOL` | 1 | 2.8 ms | **355** | 1 | 2.9 ms | **350** | 1 | 2.9 ms | **345** |
| `gb300` | `SOL` | 1 | 2.8 ms | **355** | 1 | 2.9 ms | **350** | 1 | 2.9 ms | **345** |
| `h20_96gb` | `EMPIRICAL` | 1 | 14.8 ms | **67** | 1 | 15.0 ms | **67** | 1 | 15.1 ms | **66** |
| `h20` | `EMPIRICAL` | 1 | 14.8 ms | **67** | 1 | 15.0 ms | **67** | 1 | 15.1 ms | **66** |
| `gb300` | `EMPIRICAL` | 1 | 5.8 ms | **171** | 1 | 5.9 ms | **169** | 1 | 6.0 ms | **167** |
| `b300_sxm` | `EMPIRICAL` | 1 | 5.8 ms | **171** | 1 | 5.9 ms | **169** | 1 | 6.0 ms | **167** |
| `l20` | `EMPIRICAL` | 1 | 67.2 ms | **15** | 1 | 67.9 ms | **15** | 1 | 68.7 ms | **15** |
| `mi308x` | `EMPIRICAL` | 1 | 11.7 ms | **86** | 1 | 11.8 ms | **85** | 1 | 11.9 ms | **84** |
| `h100_sxm` | `EMPIRICAL` | 1 | 18.0 ms | **56** | 1 | 18.1 ms | **55** | 1 | 18.3 ms | **55** |
| `gb200` | `EMPIRICAL` | 1 | 5.8 ms | **171** | 1 | 5.9 ms | **169** | 1 | 6.0 ms | **167** |
| `h200_sxm` | `EMPIRICAL` | 1 | 12.8 ms | **78** | 1 | 12.9 ms | **77** | 1 | 13.1 ms | **77** |
| `ascend_950pr` | `EMPIRICAL` | 1 | 21.8 ms | **46** | 1 | 22.2 ms | **45** | 1 | 22.6 ms | **44** |
| `mi355x` | `EMPIRICAL` | 1 | 5.8 ms | **171** | 1 | 5.9 ms | **169** | 1 | 6.0 ms | **167** |
| `rtx5090` | `EMPIRICAL` | 1 | 19.5 ms | **51** | 1 | 19.8 ms | **50** | 1 | 20.2 ms | **50** |
| `rtx4090_48gb` | `EMPIRICAL` | 1 | 57.7 ms | **17** | 1 | 58.3 ms | **17** | 1 | 59.0 ms | **17** |
| `h800_sxm` | `EMPIRICAL` | 1 | 18.0 ms | **56** | 1 | 18.1 ms | **55** | 1 | 18.3 ms | **55** |
| `rtx4090` | `EMPIRICAL` | 1 | 57.7 ms | **17** | 1 | 58.3 ms | **17** | 1 | 59.0 ms | **17** |
| `b200_sxm` | `EMPIRICAL` | 1 | 5.8 ms | **171** | 1 | 5.9 ms | **169** | 1 | 6.0 ms | **167** |
| `vera_rubin` | `EMPIRICAL` | 1 | 3.2 ms | **316** | 1 | 3.2 ms | **313** | 1 | 3.2 ms | **310** |
| `rtx_pro_6000` | `EMPIRICAL` | 1 | 21.9 ms | **46** | 1 | 22.2 ms | **45** | 1 | 22.6 ms | **44** |
| `rtx_pro_5000` | `EMPIRICAL` | 1 | 25.8 ms | **39** | 1 | 26.3 ms | **38** | 1 | 26.7 ms | **37** |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `rtx4090_48gb` | `SOL` | 0.5% | 100.0% | 0% | 0.6% | 100.0% | 0% | 0.6% | 100.0% | 0% |
| `mi355x` | `SOL` | 0.6% | 100.0% | 0% | 0.7% | 100.0% | 0% | 0.9% | 100.0% | 0% |
| `h20_96gb` | `SOL` | 4.5% | 100.0% | 0% | 5.2% | 100.0% | 0% | 5.8% | 100.0% | 0% |
| `l20` | `SOL` | 0.6% | 100.0% | 0% | 0.7% | 100.0% | 0% | 0.8% | 100.0% | 0% |
| `mi308x` | `SOL` | 4.3% | 100.0% | 0% | 4.9% | 100.0% | 0% | 5.5% | 100.0% | 0% |
| `rtx_pro_5000` | `SOL` | 1.0% | 100.0% | 0% | 1.1% | 100.0% | 0% | 1.3% | 100.0% | 0% |
| `h20` | `SOL` | 4.5% | 100.0% | 0% | 5.2% | 100.0% | 0% | 5.8% | 100.0% | 0% |
| `b300_sxm` | `SOL` | 0.6% | 100.0% | 0% | 0.7% | 100.0% | 0% | 0.9% | 100.0% | 0% |
| `ascend_950pr` | `SOL` | 0.8% | 100.0% | 0% | 0.9% | 100.0% | 0% | 1.1% | 100.0% | 0% |
| `h100_sxm` | `SOL` | 0.6% | 100.0% | 0% | 0.6% | 100.0% | 0% | 0.7% | 100.0% | 0% |
| `rtx4090` | `SOL` | 0.5% | 100.0% | 0% | 0.6% | 100.0% | 0% | 0.6% | 100.0% | 0% |
| `rtx5090` | `SOL` | 0.8% | 100.0% | 0% | 1.0% | 100.0% | 0% | 1.2% | 100.0% | 0% |
| `vera_rubin` | `SOL` | 0.4% | 100.0% | 0% | 0.5% | 100.0% | 0% | 0.6% | 100.0% | 0% |
| `h800_sxm` | `SOL` | 0.6% | 100.0% | 0% | 0.6% | 100.0% | 0% | 0.7% | 100.0% | 0% |
| `rtx_pro_6000` | `SOL` | 0.7% | 100.0% | 0% | 0.8% | 100.0% | 0% | 0.9% | 100.0% | 0% |
| `h200_sxm` | `SOL` | 0.8% | 100.0% | 0% | 0.9% | 100.0% | 0% | 1.0% | 100.0% | 0% |
| `b200_sxm` | `SOL` | 0.7% | 100.0% | 0% | 0.8% | 100.0% | 0% | 1.0% | 100.0% | 0% |
| `gb200` | `SOL` | 0.6% | 100.0% | 0% | 0.7% | 100.0% | 0% | 0.9% | 100.0% | 0% |
| `gb300` | `SOL` | 0.5% | 100.0% | 0% | 0.7% | 100.0% | 0% | 0.8% | 100.0% | 0% |
| `h20_96gb` | `EMPIRICAL` | 2.9% | 62.9% | 0% | 3.2% | 62.8% | 0% | 3.7% | 62.7% | 0% |
| `h20` | `EMPIRICAL` | 2.9% | 62.9% | 0% | 3.2% | 62.8% | 0% | 3.7% | 62.7% | 0% |
| `gb300` | `EMPIRICAL` | 0.3% | 48.3% | 0% | 0.3% | 48.3% | 0% | 0.4% | 48.4% | 0% |
| `b300_sxm` | `EMPIRICAL` | 0.3% | 48.3% | 0% | 0.4% | 48.3% | 0% | 0.4% | 48.4% | 0% |
| `l20` | `EMPIRICAL` | 0.4% | 66.0% | 0% | 0.4% | 65.8% | 0% | 0.5% | 65.6% | 0% |
| `mi308x` | `EMPIRICAL` | 2.7% | 61.9% | 0% | 3.0% | 61.8% | 0% | 3.4% | 61.7% | 0% |
| `h100_sxm` | `EMPIRICAL` | 0.4% | 63.6% | 0% | 0.4% | 63.5% | 0% | 0.5% | 63.3% | 0% |
| `gb200` | `EMPIRICAL` | 0.3% | 48.3% | 0% | 0.4% | 48.3% | 0% | 0.4% | 48.4% | 0% |
| `h200_sxm` | `EMPIRICAL` | 0.5% | 62.3% | 0% | 0.6% | 62.2% | 0% | 0.6% | 62.1% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 0.5% | 64.6% | 0% | 0.6% | 64.3% | 0% | 0.7% | 64.1% | 0% |
| `mi355x` | `EMPIRICAL` | 0.3% | 48.3% | 0% | 0.4% | 48.3% | 0% | 0.4% | 48.4% | 0% |
| `rtx5090` | `EMPIRICAL` | 0.5% | 64.3% | 0% | 0.6% | 64.0% | 0% | 0.7% | 63.8% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 0.3% | 65.8% | 0% | 0.4% | 65.7% | 0% | 0.4% | 65.5% | 0% |
| `h800_sxm` | `EMPIRICAL` | 0.4% | 63.6% | 0% | 0.4% | 63.5% | 0% | 0.5% | 63.3% | 0% |
| `rtx4090` | `EMPIRICAL` | 0.3% | 65.8% | 0% | 0.4% | 65.7% | 0% | 0.4% | 65.5% | 0% |
| `b200_sxm` | `EMPIRICAL` | 0.3% | 48.3% | 0% | 0.4% | 48.3% | 0% | 0.5% | 48.4% | 0% |
| `vera_rubin` | `EMPIRICAL` | 0.1% | 32.4% | 0% | 0.2% | 32.5% | 0% | 0.2% | 32.7% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 0.4% | 64.6% | 0% | 0.5% | 64.3% | 0% | 0.6% | 64.1% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 0.6% | 65.0% | 0% | 0.7% | 64.7% | 0% | 0.9% | 64.5% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TPOT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TPOT ms | `mi355x` (SOL) tok/s/gpu | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TPOT ms | `h20_96gb` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TPOT ms | `l20` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TPOT ms | `mi308x` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TPOT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TPOT ms | `h20` (SOL) tok/s/gpu | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TPOT ms | `b300_sxm` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TPOT ms | `ascend_950pr` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TPOT ms | `h100_sxm` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TPOT ms | `rtx4090` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TPOT ms | `rtx5090` (SOL) tok/s/gpu | `vera_rubin` (SOL) BS | `vera_rubin` (SOL) TPOT ms | `vera_rubin` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TPOT ms | `h800_sxm` (SOL) tok/s/gpu | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TPOT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TPOT ms | `h200_sxm` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TPOT ms | `b200_sxm` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TPOT ms | `gb200` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TPOT ms | `gb300` (SOL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TPOT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TPOT ms | `h20` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TPOT ms | `gb300` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TPOT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TPOT ms | `l20` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TPOT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TPOT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TPOT ms | `gb200` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TPOT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TPOT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TPOT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TPOT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TPOT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TPOT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TPOT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TPOT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `vera_rubin` (EMPIRICAL) BS | `vera_rubin` (EMPIRICAL) TPOT ms | `vera_rubin` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TPOT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TPOT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 1 | 38.0 | **26** | 1 | 2.8 | **355** | 1 | 9.3 | **107** | 1 | 44.3 | **23** | 1 | 7.2 | **138** | 1 | 16.8 | **60** | 1 | 9.3 | **107** | 1 | 2.8 | **355** | 1 | 14.1 | **71** | 1 | 11.4 | **87** | 1 | 38.0 | **26** | 1 | 12.5 | **80** | 1 | 1.0 | **975** | 1 | 11.4 | **87** | 1 | 14.1 | **71** | 1 | 8.0 | **125** | 1 | 2.8 | **355** | 1 | 2.8 | **355** | 1 | 2.8 | **355** | 1 | 14.8 | **67** | 1 | 14.8 | **67** | 1 | 5.8 | **171** | 1 | 5.8 | **171** | 1 | 67.2 | **15** | 1 | 11.7 | **86** | 1 | 18.0 | **56** | 1 | 5.8 | **171** | 1 | 12.8 | **78** | 1 | 21.8 | **46** | 1 | 5.8 | **171** | 1 | 19.5 | **51** | 1 | 57.7 | **17** | 1 | 18.0 | **56** | 1 | 57.7 | **17** | 1 | 5.8 | **171** | 1 | 3.2 | **316** | 1 | 21.9 | **46** | 1 | 25.8 | **39** |
| 32000 | 1 | 38.3 | **26** | 1 | 2.9 | **350** | 1 | 9.4 | **106** | 1 | 44.7 | **22** | 1 | 7.3 | **137** | 1 | 17.0 | **59** | 1 | 9.4 | **106** | 1 | 2.9 | **350** | 1 | 14.3 | **70** | 1 | 11.5 | **87** | 1 | 38.3 | **26** | 1 | 12.7 | **79** | 1 | 1.0 | **963** | 1 | 11.5 | **87** | 1 | 14.3 | **70** | 1 | 8.0 | **124** | 1 | 2.9 | **350** | 1 | 2.9 | **350** | 1 | 2.9 | **350** | 1 | 15.0 | **67** | 1 | 15.0 | **67** | 1 | 5.9 | **169** | 1 | 5.9 | **169** | 1 | 67.9 | **15** | 1 | 11.8 | **85** | 1 | 18.1 | **55** | 1 | 5.9 | **169** | 1 | 12.9 | **77** | 1 | 22.2 | **45** | 1 | 5.9 | **169** | 1 | 19.8 | **50** | 1 | 58.3 | **17** | 1 | 18.1 | **55** | 1 | 58.3 | **17** | 1 | 5.9 | **169** | 1 | 3.2 | **313** | 1 | 22.2 | **45** | 1 | 26.3 | **38** |
| 64000 | 1 | 38.6 | **26** | 1 | 2.9 | **345** | 1 | 9.5 | **105** | 1 | 45.1 | **22** | 1 | 7.3 | **136** | 1 | 17.2 | **58** | 1 | 9.5 | **105** | 1 | 2.9 | **345** | 1 | 14.5 | **69** | 1 | 11.6 | **86** | 1 | 38.6 | **26** | 1 | 12.9 | **78** | 1 | 1.1 | **949** | 1 | 11.6 | **86** | 1 | 14.5 | **69** | 1 | 8.1 | **123** | 1 | 2.9 | **345** | 1 | 2.9 | **345** | 1 | 2.9 | **345** | 1 | 15.1 | **66** | 1 | 15.1 | **66** | 1 | 6.0 | **167** | 1 | 6.0 | **167** | 1 | 68.7 | **15** | 1 | 11.9 | **84** | 1 | 18.3 | **55** | 1 | 6.0 | **167** | 1 | 13.1 | **77** | 1 | 22.6 | **44** | 1 | 6.0 | **167** | 1 | 20.2 | **50** | 1 | 59.0 | **17** | 1 | 18.3 | **55** | 1 | 59.0 | **17** | 1 | 6.0 | **167** | 1 | 3.2 | **310** | 1 | 22.6 | **44** | 1 | 26.7 | **37** |
# 各 ISL 详细拆解

## ISL=4000, `rtx4090_48gb` (SOL), BS=1, TPOT=38.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 12.492 | 32.9% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.1602 ms** × 78 层 = **12.492 ms** |
| Logits + Other | 1.888 | 5.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.8884 ms** × 1 层 = **1.888 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.008 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.004 ms** |
| * GEMM | 0.244 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0031 ms** × 78 层 = **0.244 ms** |
| * MoE Compute | 23.380 | 61.5% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.2997 ms** × 78 层 = **23.380 ms** |
| **总计** | **38.012** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:38.01 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=23.624 ms, group_b=2.923 ms → 计入 max = 23.624 ms;被遮蔽的 group_b(2.923 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `mi355x` (SOL), BS=1, TPOT=2.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.893 | 31.7% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0114 ms** × 78 层 = **0.893 ms** |
| Logits + Other | 0.238 | 8.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms** |
| * GEMM | 0.031 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0004 ms** × 78 层 = **0.031 ms** |
| * MoE Compute | 1.657 | 58.8% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0212 ms** × 78 层 = **1.657 ms** |
| **总计** | **2.819** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2.82 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=1.688 ms, group_b=0.207 ms → 计入 max = 1.688 ms;被遮蔽的 group_b(0.207 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h20_96gb` (SOL), BS=1, TPOT=9.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.071 | 32.9% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0394 ms** × 78 层 = **3.071 ms** |
| Logits + Other | 0.464 | 5.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.4643 ms** × 1 层 = **0.464 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.060 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0008 ms** × 78 层 = **0.060 ms** |
| * MoE Compute | 5.748 | 61.5% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0737 ms** × 78 层 = **5.748 ms** |
| **总计** | **9.345** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:9.35 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.808 ms, group_b=0.719 ms → 计入 max = 5.808 ms;被遮蔽的 group_b(0.719 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `l20` (SOL), BS=1, TPOT=44.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.574 | 32.9% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.1868 ms** × 78 层 = **14.574 ms** |
| Logits + Other | 2.203 | 5.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **2.2031 ms** × 1 层 = **2.203 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.009 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0001 ms** × 78 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0001 ms** × 78 层 = **0.004 ms** |
| * GEMM | 0.285 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0037 ms** × 78 层 = **0.285 ms** |
| * MoE Compute | 27.276 | 61.5% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.3497 ms** × 78 层 = **27.276 ms** |
| **总计** | **44.347** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:44.35 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=27.561 ms, group_b=3.411 ms → 计入 max = 27.561 ms;被遮蔽的 group_b(3.411 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `mi308x` (SOL), BS=1, TPOT=7.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.376 | 32.9% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0305 ms** × 78 层 = **2.376 ms** |
| Logits + Other | 0.359 | 5.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.3591 ms** × 1 层 = **0.359 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.046 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0006 ms** × 78 层 = **0.046 ms** |
| * MoE Compute | 4.447 | 61.5% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0570 ms** × 78 层 = **4.447 ms** |
| **总计** | **7.229** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:7.23 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=4.493 ms, group_b=0.556 ms → 计入 max = 4.493 ms;被遮蔽的 group_b(0.556 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx_pro_5000` (SOL), BS=1, TPOT=16.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.314 | 31.7% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0681 ms** × 78 层 = **5.314 ms** |
| Logits + Other | 1.416 | 8.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.4163 ms** × 1 层 = **1.416 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.006 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.003 ms** |
| * GEMM | 0.183 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0024 ms** × 78 层 = **0.183 ms** |
| * MoE Compute | 9.863 | 58.8% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1265 ms** × 78 层 = **9.863 ms** |
| **总计** | **16.782** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:16.78 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.047 ms, group_b=1.234 ms → 计入 max = 10.047 ms;被遮蔽的 group_b(1.234 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h20` (SOL), BS=1, TPOT=9.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.071 | 32.9% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0394 ms** × 78 层 = **3.071 ms** |
| Logits + Other | 0.464 | 5.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.4643 ms** × 1 层 = **0.464 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.060 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0008 ms** × 78 层 = **0.060 ms** |
| * MoE Compute | 5.748 | 61.5% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0737 ms** × 78 层 = **5.748 ms** |
| **总计** | **9.345** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:9.35 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.808 ms, group_b=0.719 ms → 计入 max = 5.808 ms;被遮蔽的 group_b(0.719 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `b300_sxm` (SOL), BS=1, TPOT=2.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.893 | 31.7% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0114 ms** × 78 层 = **0.893 ms** |
| Logits + Other | 0.238 | 8.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms** |
| * GEMM | 0.031 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0004 ms** × 78 层 = **0.031 ms** |
| * MoE Compute | 1.657 | 58.8% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0212 ms** × 78 层 = **1.657 ms** |
| **总计** | **2.819** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2.82 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=1.688 ms, group_b=0.207 ms → 计入 max = 1.688 ms;被遮蔽的 group_b(0.207 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `ascend_950pr` (SOL), BS=1, TPOT=14.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.463 | 31.7% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0572 ms** × 78 层 = **4.463 ms** |
| Logits + Other | 1.190 | 8.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.1897 ms** × 1 层 = **1.190 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms** |
| * GEMM | 0.154 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0020 ms** × 78 层 = **0.154 ms** |
| * MoE Compute | 8.285 | 58.8% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1062 ms** × 78 层 = **8.285 ms** |
| **总计** | **14.097** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:14.10 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.439 ms, group_b=1.036 ms → 计入 max = 8.439 ms;被遮蔽的 group_b(1.036 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h100_sxm` (SOL), BS=1, TPOT=11.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.759 | 32.9% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0482 ms** × 78 层 = **3.759 ms** |
| Logits + Other | 0.568 | 5.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5682 ms** × 1 层 = **0.568 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.074 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0009 ms** × 78 层 = **0.074 ms** |
| * MoE Compute | 7.035 | 61.5% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0902 ms** × 78 层 = **7.035 ms** |
| **总计** | **11.438** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:11.44 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.108 ms, group_b=0.880 ms → 计入 max = 7.108 ms;被遮蔽的 group_b(0.880 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx4090` (SOL), BS=1, TPOT=38.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 12.492 | 32.9% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.1602 ms** × 78 层 = **12.492 ms** |
| Logits + Other | 1.888 | 5.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.8884 ms** × 1 层 = **1.888 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.008 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.004 ms** |
| * GEMM | 0.244 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0031 ms** × 78 层 = **0.244 ms** |
| * MoE Compute | 23.380 | 61.5% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.2997 ms** × 78 层 = **23.380 ms** |
| **总计** | **38.012** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:38.01 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=23.624 ms, group_b=2.923 ms → 计入 max = 23.624 ms;被遮蔽的 group_b(2.923 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx5090` (SOL), BS=1, TPOT=12.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.968 | 31.7% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0509 ms** × 78 层 = **3.968 ms** |
| Logits + Other | 1.057 | 8.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.0575 ms** × 1 层 = **1.057 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.004 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms** |
| * GEMM | 0.137 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0018 ms** × 78 层 = **0.137 ms** |
| * MoE Compute | 7.365 | 58.8% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0944 ms** × 78 层 = **7.365 ms** |
| **总计** | **12.531** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:12.53 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.501 ms, group_b=0.921 ms → 计入 max = 7.501 ms;被遮蔽的 group_b(0.921 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `vera_rubin` (SOL), BS=1, TPOT=1.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.325 | 31.7% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0042 ms** × 78 层 = **0.325 ms** |
| Logits + Other | 0.087 | 8.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.0865 ms** × 1 层 = **0.087 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.000 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms** |
| * GEMM | 0.011 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0001 ms** × 78 层 = **0.011 ms** |
| * MoE Compute | 0.603 | 58.8% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0077 ms** × 78 层 = **0.603 ms** |
| **总计** | **1.025** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1.03 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=0.614 ms, group_b=0.075 ms → 计入 max = 0.614 ms;被遮蔽的 group_b(0.075 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h800_sxm` (SOL), BS=1, TPOT=11.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.759 | 32.9% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0482 ms** × 78 层 = **3.759 ms** |
| Logits + Other | 0.568 | 5.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5682 ms** × 1 层 = **0.568 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.074 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0009 ms** × 78 层 = **0.074 ms** |
| * MoE Compute | 7.035 | 61.5% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0902 ms** × 78 层 = **7.035 ms** |
| **总计** | **11.438** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:11.44 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.108 ms, group_b=0.880 ms → 计入 max = 7.108 ms;被遮蔽的 group_b(0.880 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx_pro_6000` (SOL), BS=1, TPOT=14.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.472 | 31.7% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0573 ms** × 78 层 = **4.472 ms** |
| Logits + Other | 1.192 | 8.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.1919 ms** × 1 层 = **1.192 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms** |
| * GEMM | 0.154 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0020 ms** × 78 层 = **0.154 ms** |
| * MoE Compute | 8.301 | 58.8% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1064 ms** × 78 层 = **8.301 ms** |
| **总计** | **14.124** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:14.12 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.455 ms, group_b=1.038 ms → 计入 max = 8.455 ms;被遮蔽的 group_b(1.038 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h200_sxm` (SOL), BS=1, TPOT=8.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.623 | 32.9% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0336 ms** × 78 层 = **2.623 ms** |
| Logits + Other | 0.397 | 5.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.3966 ms** × 1 层 = **0.397 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.051 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0007 ms** × 78 层 = **0.051 ms** |
| * MoE Compute | 4.910 | 61.5% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0629 ms** × 78 层 = **4.910 ms** |
| **总计** | **7.982** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:7.98 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=4.961 ms, group_b=0.614 ms → 计入 max = 4.961 ms;被遮蔽的 group_b(0.614 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `b200_sxm` (SOL), BS=1, TPOT=2.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.893 | 31.7% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0114 ms** × 78 层 = **0.893 ms** |
| Logits + Other | 0.238 | 8.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms** |
| * GEMM | 0.031 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0004 ms** × 78 层 = **0.031 ms** |
| * MoE Compute | 1.657 | 58.8% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0212 ms** × 78 层 = **1.657 ms** |
| **总计** | **2.819** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2.82 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=1.688 ms, group_b=0.207 ms → 计入 max = 1.688 ms;被遮蔽的 group_b(0.207 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `gb200` (SOL), BS=1, TPOT=2.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.893 | 31.7% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0114 ms** × 78 层 = **0.893 ms** |
| Logits + Other | 0.238 | 8.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms** |
| * GEMM | 0.031 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0004 ms** × 78 层 = **0.031 ms** |
| * MoE Compute | 1.657 | 58.8% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0212 ms** × 78 层 = **1.657 ms** |
| **总计** | **2.819** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2.82 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=1.688 ms, group_b=0.207 ms → 计入 max = 1.688 ms;被遮蔽的 group_b(0.207 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `gb300` (SOL), BS=1, TPOT=2.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.893 | 31.7% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0114 ms** × 78 层 = **0.893 ms** |
| Logits + Other | 0.238 | 8.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms** |
| * GEMM | 0.031 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0004 ms** × 78 层 = **0.031 ms** |
| * MoE Compute | 1.657 | 58.8% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0212 ms** × 78 层 = **1.657 ms** |
| **总计** | **2.819** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2.82 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=1.688 ms, group_b=0.207 ms → 计入 max = 1.688 ms;被遮蔽的 group_b(0.207 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h20` (SOL), BS=1, TPOT=9.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.141 | 33.4% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0403 ms** × 78 层 = **3.141 ms** |
| Logits + Other | 0.464 | 4.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.4643 ms** × 1 层 = **0.464 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.060 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0008 ms** × 78 层 = **0.060 ms** |
| * MoE Compute | 5.748 | 61.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0737 ms** × 78 层 = **5.748 ms** |
| **总计** | **9.416** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:9.42 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.808 ms, group_b=0.719 ms → 计入 max = 5.808 ms;被遮蔽的 group_b(0.719 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx4090` (SOL), BS=1, TPOT=38.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 12.778 | 33.4% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.1638 ms** × 78 层 = **12.778 ms** |
| Logits + Other | 1.888 | 4.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.8884 ms** × 1 层 = **1.888 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.008 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.004 ms** |
| * GEMM | 0.244 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0031 ms** × 78 层 = **0.244 ms** |
| * MoE Compute | 23.380 | 61.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.2997 ms** × 78 层 = **23.380 ms** |
| **总计** | **38.298** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:38.30 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=23.624 ms, group_b=2.923 ms → 计入 max = 23.624 ms;被遮蔽的 group_b(2.923 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h20_96gb` (SOL), BS=1, TPOT=9.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.141 | 33.4% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0403 ms** × 78 层 = **3.141 ms** |
| Logits + Other | 0.464 | 4.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.4643 ms** × 1 层 = **0.464 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.060 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0008 ms** × 78 层 = **0.060 ms** |
| * MoE Compute | 5.748 | 61.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0737 ms** × 78 层 = **5.748 ms** |
| **总计** | **9.416** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:9.42 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.808 ms, group_b=0.719 ms → 计入 max = 5.808 ms;被遮蔽的 group_b(0.719 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `b300_sxm` (SOL), BS=1, TPOT=2.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.929 | 32.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0119 ms** × 78 层 = **0.929 ms** |
| Logits + Other | 0.238 | 8.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms** |
| * GEMM | 0.031 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0004 ms** × 78 层 = **0.031 ms** |
| * MoE Compute | 1.657 | 58.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0212 ms** × 78 层 = **1.657 ms** |
| **总计** | **2.855** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2.86 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=1.688 ms, group_b=0.207 ms → 计入 max = 1.688 ms;被遮蔽的 group_b(0.207 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `b200_sxm` (SOL), BS=1, TPOT=2.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.929 | 32.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0119 ms** × 78 层 = **0.929 ms** |
| Logits + Other | 0.238 | 8.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms** |
| * GEMM | 0.031 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0004 ms** × 78 层 = **0.031 ms** |
| * MoE Compute | 1.657 | 58.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0212 ms** × 78 层 = **1.657 ms** |
| **总计** | **2.855** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2.86 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=1.688 ms, group_b=0.207 ms → 计入 max = 1.688 ms;被遮蔽的 group_b(0.207 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx4090_48gb` (SOL), BS=1, TPOT=38.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 12.778 | 33.4% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.1638 ms** × 78 层 = **12.778 ms** |
| Logits + Other | 1.888 | 4.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.8884 ms** × 1 层 = **1.888 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.008 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.004 ms** |
| * GEMM | 0.244 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0031 ms** × 78 层 = **0.244 ms** |
| * MoE Compute | 23.380 | 61.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.2997 ms** × 78 层 = **23.380 ms** |
| **总计** | **38.298** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:38.30 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=23.624 ms, group_b=2.923 ms → 计入 max = 23.624 ms;被遮蔽的 group_b(2.923 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h800_sxm` (SOL), BS=1, TPOT=11.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.845 | 33.4% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0493 ms** × 78 层 = **3.845 ms** |
| Logits + Other | 0.568 | 4.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5682 ms** × 1 层 = **0.568 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.074 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0009 ms** × 78 层 = **0.074 ms** |
| * MoE Compute | 7.035 | 61.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0902 ms** × 78 层 = **7.035 ms** |
| **总计** | **11.524** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:11.52 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.108 ms, group_b=0.880 ms → 计入 max = 7.108 ms;被遮蔽的 group_b(0.880 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `l20` (SOL), BS=1, TPOT=44.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 14.907 | 33.4% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.1911 ms** × 78 层 = **14.907 ms** |
| Logits + Other | 2.203 | 4.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **2.2031 ms** × 1 层 = **2.203 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.009 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0001 ms** × 78 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0001 ms** × 78 层 = **0.004 ms** |
| * GEMM | 0.285 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0037 ms** × 78 层 = **0.285 ms** |
| * MoE Compute | 27.276 | 61.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.3497 ms** × 78 层 = **27.276 ms** |
| **总计** | **44.681** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:44.68 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=27.561 ms, group_b=3.411 ms → 计入 max = 27.561 ms;被遮蔽的 group_b(3.411 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h200_sxm` (SOL), BS=1, TPOT=8.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.683 | 33.4% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0344 ms** × 78 层 = **2.683 ms** |
| Logits + Other | 0.397 | 4.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.3966 ms** × 1 层 = **0.397 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.051 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0007 ms** × 78 层 = **0.051 ms** |
| * MoE Compute | 4.910 | 61.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0629 ms** × 78 层 = **4.910 ms** |
| **总计** | **8.043** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:8.04 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=4.961 ms, group_b=0.614 ms → 计入 max = 4.961 ms;被遮蔽的 group_b(0.614 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `ascend_950pr` (SOL), BS=1, TPOT=14.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.644 | 32.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0595 ms** × 78 层 = **4.644 ms** |
| Logits + Other | 1.190 | 8.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.1897 ms** × 1 层 = **1.190 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms** |
| * GEMM | 0.154 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0020 ms** × 78 层 = **0.154 ms** |
| * MoE Compute | 8.285 | 58.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1062 ms** × 78 层 = **8.285 ms** |
| **总计** | **14.277** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:14.28 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.439 ms, group_b=1.036 ms → 计入 max = 8.439 ms;被遮蔽的 group_b(1.036 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `mi308x` (SOL), BS=1, TPOT=7.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.430 | 33.4% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0312 ms** × 78 层 = **2.430 ms** |
| Logits + Other | 0.359 | 4.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.3591 ms** × 1 层 = **0.359 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.046 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0006 ms** × 78 层 = **0.046 ms** |
| * MoE Compute | 4.447 | 61.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0570 ms** × 78 层 = **4.447 ms** |
| **总计** | **7.284** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:7.28 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=4.493 ms, group_b=0.556 ms → 计入 max = 4.493 ms;被遮蔽的 group_b(0.556 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx_pro_6000` (SOL), BS=1, TPOT=14.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.652 | 32.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0596 ms** × 78 层 = **4.652 ms** |
| Logits + Other | 1.192 | 8.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.1919 ms** × 1 层 = **1.192 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms** |
| * GEMM | 0.154 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0020 ms** × 78 层 = **0.154 ms** |
| * MoE Compute | 8.301 | 58.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1064 ms** × 78 层 = **8.301 ms** |
| **总计** | **14.304** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:14.30 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.455 ms, group_b=1.038 ms → 计入 max = 8.455 ms;被遮蔽的 group_b(1.038 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `mi355x` (SOL), BS=1, TPOT=2.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.929 | 32.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0119 ms** × 78 层 = **0.929 ms** |
| Logits + Other | 0.238 | 8.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms** |
| * GEMM | 0.031 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0004 ms** × 78 层 = **0.031 ms** |
| * MoE Compute | 1.657 | 58.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0212 ms** × 78 层 = **1.657 ms** |
| **总计** | **2.855** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2.86 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=1.688 ms, group_b=0.207 ms → 计入 max = 1.688 ms;被遮蔽的 group_b(0.207 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h100_sxm` (SOL), BS=1, TPOT=11.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.845 | 33.4% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0493 ms** × 78 层 = **3.845 ms** |
| Logits + Other | 0.568 | 4.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5682 ms** × 1 层 = **0.568 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.074 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0009 ms** × 78 层 = **0.074 ms** |
| * MoE Compute | 7.035 | 61.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0902 ms** × 78 层 = **7.035 ms** |
| **总计** | **11.524** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:11.52 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.108 ms, group_b=0.880 ms → 计入 max = 7.108 ms;被遮蔽的 group_b(0.880 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `gb300` (SOL), BS=1, TPOT=2.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.929 | 32.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0119 ms** × 78 层 = **0.929 ms** |
| Logits + Other | 0.238 | 8.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms** |
| * GEMM | 0.031 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0004 ms** × 78 层 = **0.031 ms** |
| * MoE Compute | 1.657 | 58.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0212 ms** × 78 层 = **1.657 ms** |
| **总计** | **2.855** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2.86 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=1.688 ms, group_b=0.207 ms → 计入 max = 1.688 ms;被遮蔽的 group_b(0.207 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx5090` (SOL), BS=1, TPOT=12.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.128 | 32.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0529 ms** × 78 层 = **4.128 ms** |
| Logits + Other | 1.057 | 8.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.0575 ms** × 1 层 = **1.057 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.004 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms** |
| * GEMM | 0.137 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0018 ms** × 78 层 = **0.137 ms** |
| * MoE Compute | 7.365 | 58.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0944 ms** × 78 层 = **7.365 ms** |
| **总计** | **12.691** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:12.69 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.501 ms, group_b=0.921 ms → 计入 max = 7.501 ms;被遮蔽的 group_b(0.921 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `gb200` (SOL), BS=1, TPOT=2.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.929 | 32.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0119 ms** × 78 层 = **0.929 ms** |
| Logits + Other | 0.238 | 8.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms** |
| * GEMM | 0.031 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0004 ms** × 78 层 = **0.031 ms** |
| * MoE Compute | 1.657 | 58.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0212 ms** × 78 层 = **1.657 ms** |
| **总计** | **2.855** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2.86 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=1.688 ms, group_b=0.207 ms → 计入 max = 1.688 ms;被遮蔽的 group_b(0.207 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx_pro_5000` (SOL), BS=1, TPOT=17.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.528 | 32.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0709 ms** × 78 层 = **5.528 ms** |
| Logits + Other | 1.416 | 8.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.4163 ms** × 1 层 = **1.416 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.006 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.003 ms** |
| * GEMM | 0.183 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0024 ms** × 78 层 = **0.183 ms** |
| * MoE Compute | 9.863 | 58.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1265 ms** × 78 层 = **9.863 ms** |
| **总计** | **16.997** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:17.00 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.047 ms, group_b=1.234 ms → 计入 max = 10.047 ms;被遮蔽的 group_b(1.234 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `vera_rubin` (SOL), BS=1, TPOT=1.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.338 | 32.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0043 ms** × 78 层 = **0.338 ms** |
| Logits + Other | 0.087 | 8.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.0865 ms** × 1 层 = **0.087 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.000 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms** |
| * GEMM | 0.011 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0001 ms** × 78 层 = **0.011 ms** |
| * MoE Compute | 0.603 | 58.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0077 ms** × 78 层 = **0.603 ms** |
| **总计** | **1.038** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1.04 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=0.614 ms, group_b=0.075 ms → 计入 max = 0.614 ms;被遮蔽的 group_b(0.075 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h20` (SOL), BS=1, TPOT=9.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.222 | 33.9% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0413 ms** × 78 层 = **3.222 ms** |
| Logits + Other | 0.464 | 4.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.4643 ms** × 1 层 = **0.464 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.060 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0008 ms** × 78 层 = **0.060 ms** |
| * MoE Compute | 5.748 | 60.5% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0737 ms** × 78 层 = **5.748 ms** |
| **总计** | **9.496** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:9.50 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.808 ms, group_b=0.719 ms → 计入 max = 5.808 ms;被遮蔽的 group_b(0.719 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `mi308x` (SOL), BS=1, TPOT=7.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.492 | 33.9% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0320 ms** × 78 层 = **2.492 ms** |
| Logits + Other | 0.359 | 4.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.3591 ms** × 1 层 = **0.359 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.046 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0006 ms** × 78 层 = **0.046 ms** |
| * MoE Compute | 4.447 | 60.5% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0570 ms** × 78 层 = **4.447 ms** |
| **总计** | **7.346** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:7.35 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=4.493 ms, group_b=0.556 ms → 计入 max = 4.493 ms;被遮蔽的 group_b(0.556 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h800_sxm` (SOL), BS=1, TPOT=11.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.943 | 33.9% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0506 ms** × 78 层 = **3.943 ms** |
| Logits + Other | 0.568 | 4.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5682 ms** × 1 层 = **0.568 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.074 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0009 ms** × 78 层 = **0.074 ms** |
| * MoE Compute | 7.035 | 60.5% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0902 ms** × 78 层 = **7.035 ms** |
| **总计** | **11.622** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:11.62 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.108 ms, group_b=0.880 ms → 计入 max = 7.108 ms;被遮蔽的 group_b(0.880 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `b200_sxm` (SOL), BS=1, TPOT=2.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.970 | 33.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0124 ms** × 78 层 = **0.970 ms** |
| Logits + Other | 0.238 | 8.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms** |
| * GEMM | 0.031 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0004 ms** × 78 层 = **0.031 ms** |
| * MoE Compute | 1.657 | 57.2% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0212 ms** × 78 层 = **1.657 ms** |
| **总计** | **2.897** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2.90 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=1.688 ms, group_b=0.207 ms → 计入 max = 1.688 ms;被遮蔽的 group_b(0.207 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `gb200` (SOL), BS=1, TPOT=2.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.970 | 33.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0124 ms** × 78 层 = **0.970 ms** |
| Logits + Other | 0.238 | 8.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms** |
| * GEMM | 0.031 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0004 ms** × 78 层 = **0.031 ms** |
| * MoE Compute | 1.657 | 57.2% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0212 ms** × 78 层 = **1.657 ms** |
| **总计** | **2.897** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2.90 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=1.688 ms, group_b=0.207 ms → 计入 max = 1.688 ms;被遮蔽的 group_b(0.207 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `b300_sxm` (SOL), BS=1, TPOT=2.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.970 | 33.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0124 ms** × 78 层 = **0.970 ms** |
| Logits + Other | 0.238 | 8.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms** |
| * GEMM | 0.031 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0004 ms** × 78 层 = **0.031 ms** |
| * MoE Compute | 1.657 | 57.2% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0212 ms** × 78 层 = **1.657 ms** |
| **总计** | **2.897** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2.90 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=1.688 ms, group_b=0.207 ms → 计入 max = 1.688 ms;被遮蔽的 group_b(0.207 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `gb300` (SOL), BS=1, TPOT=2.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.970 | 33.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0124 ms** × 78 层 = **0.970 ms** |
| Logits + Other | 0.238 | 8.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms** |
| * GEMM | 0.031 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0004 ms** × 78 层 = **0.031 ms** |
| * MoE Compute | 1.657 | 57.2% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0212 ms** × 78 层 = **1.657 ms** |
| **总计** | **2.897** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2.90 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=1.688 ms, group_b=0.207 ms → 计入 max = 1.688 ms;被遮蔽的 group_b(0.207 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx4090_48gb` (SOL), BS=1, TPOT=38.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.105 | 33.9% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.1680 ms** × 78 层 = **13.105 ms** |
| Logits + Other | 1.888 | 4.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.8884 ms** × 1 层 = **1.888 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.008 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.004 ms** |
| * GEMM | 0.244 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0031 ms** × 78 层 = **0.244 ms** |
| * MoE Compute | 23.380 | 60.5% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.2997 ms** × 78 层 = **23.380 ms** |
| **总计** | **38.625** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:38.62 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=23.624 ms, group_b=2.923 ms → 计入 max = 23.624 ms;被遮蔽的 group_b(2.923 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ascend_950pr` (SOL), BS=1, TPOT=14.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.850 | 33.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0622 ms** × 78 层 = **4.850 ms** |
| Logits + Other | 1.190 | 8.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.1897 ms** × 1 层 = **1.190 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms** |
| * GEMM | 0.154 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0020 ms** × 78 层 = **0.154 ms** |
| * MoE Compute | 8.285 | 57.2% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1062 ms** × 78 层 = **8.285 ms** |
| **总计** | **14.483** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:14.48 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.439 ms, group_b=1.036 ms → 计入 max = 8.439 ms;被遮蔽的 group_b(1.036 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `l20` (SOL), BS=1, TPOT=45.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 15.289 | 33.9% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.1960 ms** × 78 层 = **15.289 ms** |
| Logits + Other | 2.203 | 4.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **2.2031 ms** × 1 层 = **2.203 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.009 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0001 ms** × 78 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0001 ms** × 78 层 = **0.004 ms** |
| * GEMM | 0.285 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0037 ms** × 78 层 = **0.285 ms** |
| * MoE Compute | 27.276 | 60.5% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.3497 ms** × 78 层 = **27.276 ms** |
| **总计** | **45.062** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:45.06 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=27.561 ms, group_b=3.411 ms → 计入 max = 27.561 ms;被遮蔽的 group_b(3.411 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h20_96gb` (SOL), BS=1, TPOT=9.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.222 | 33.9% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0413 ms** × 78 层 = **3.222 ms** |
| Logits + Other | 0.464 | 4.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.4643 ms** × 1 层 = **0.464 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.060 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0008 ms** × 78 层 = **0.060 ms** |
| * MoE Compute | 5.748 | 60.5% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0737 ms** × 78 层 = **5.748 ms** |
| **总计** | **9.496** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:9.50 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.808 ms, group_b=0.719 ms → 计入 max = 5.808 ms;被遮蔽的 group_b(0.719 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `mi355x` (SOL), BS=1, TPOT=2.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.970 | 33.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0124 ms** × 78 层 = **0.970 ms** |
| Logits + Other | 0.238 | 8.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.2379 ms** × 1 层 = **0.238 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms** |
| * GEMM | 0.031 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0004 ms** × 78 层 = **0.031 ms** |
| * MoE Compute | 1.657 | 57.2% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0212 ms** × 78 层 = **1.657 ms** |
| **总计** | **2.897** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:2.90 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=1.688 ms, group_b=0.207 ms → 计入 max = 1.688 ms;被遮蔽的 group_b(0.207 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx_pro_6000` (SOL), BS=1, TPOT=14.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.859 | 33.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0623 ms** × 78 层 = **4.859 ms** |
| Logits + Other | 1.192 | 8.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.1919 ms** × 1 层 = **1.192 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms** |
| * GEMM | 0.154 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0020 ms** × 78 层 = **0.154 ms** |
| * MoE Compute | 8.301 | 57.2% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1064 ms** × 78 层 = **8.301 ms** |
| **总计** | **14.510** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:14.51 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=8.455 ms, group_b=1.038 ms → 计入 max = 8.455 ms;被遮蔽的 group_b(1.038 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h100_sxm` (SOL), BS=1, TPOT=11.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.943 | 33.9% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0506 ms** × 78 层 = **3.943 ms** |
| Logits + Other | 0.568 | 4.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5682 ms** × 1 层 = **0.568 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.074 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0009 ms** × 78 层 = **0.074 ms** |
| * MoE Compute | 7.035 | 60.5% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0902 ms** × 78 层 = **7.035 ms** |
| **总计** | **11.622** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:11.62 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.108 ms, group_b=0.880 ms → 计入 max = 7.108 ms;被遮蔽的 group_b(0.880 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h200_sxm` (SOL), BS=1, TPOT=8.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.752 | 33.9% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0353 ms** × 78 层 = **2.752 ms** |
| Logits + Other | 0.397 | 4.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.3966 ms** × 1 层 = **0.397 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.051 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0007 ms** × 78 层 = **0.051 ms** |
| * MoE Compute | 4.910 | 60.5% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0629 ms** × 78 层 = **4.910 ms** |
| **总计** | **8.111** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:8.11 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=4.961 ms, group_b=0.614 ms → 计入 max = 4.961 ms;被遮蔽的 group_b(0.614 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `vera_rubin` (SOL), BS=1, TPOT=1.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 0.353 | 33.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0045 ms** × 78 层 = **0.353 ms** |
| Logits + Other | 0.087 | 8.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.0865 ms** × 1 层 = **0.087 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.000 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.000 ms** |
| * GEMM | 0.011 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0001 ms** × 78 层 = **0.011 ms** |
| * MoE Compute | 0.603 | 57.2% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0077 ms** × 78 层 = **0.603 ms** |
| **总计** | **1.053** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:1.05 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=0.614 ms, group_b=0.075 ms → 计入 max = 0.614 ms;被遮蔽的 group_b(0.075 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx5090` (SOL), BS=1, TPOT=12.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.311 | 33.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0553 ms** × 78 层 = **4.311 ms** |
| Logits + Other | 1.057 | 8.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.0575 ms** × 1 层 = **1.057 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.004 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms** |
| * GEMM | 0.137 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0018 ms** × 78 层 = **0.137 ms** |
| * MoE Compute | 7.365 | 57.2% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0944 ms** × 78 层 = **7.365 ms** |
| **总计** | **12.874** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:12.87 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.501 ms, group_b=0.921 ms → 计入 max = 7.501 ms;被遮蔽的 group_b(0.921 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx4090` (SOL), BS=1, TPOT=38.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.105 | 33.9% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.1680 ms** × 78 层 = **13.105 ms** |
| Logits + Other | 1.888 | 4.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.8884 ms** × 1 层 = **1.888 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.008 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.004 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.004 ms** |
| * GEMM | 0.244 | 0.6% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0031 ms** × 78 层 = **0.244 ms** |
| * MoE Compute | 23.380 | 60.5% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.2997 ms** × 78 层 = **23.380 ms** |
| **总计** | **38.625** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:38.62 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=23.624 ms, group_b=2.923 ms → 计入 max = 23.624 ms;被遮蔽的 group_b(2.923 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx_pro_5000` (SOL), BS=1, TPOT=17.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.773 | 33.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0740 ms** × 78 层 = **5.773 ms** |
| Logits + Other | 1.416 | 8.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **1.4163 ms** × 1 层 = **1.416 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.006 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.003 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.003 ms** |
| * GEMM | 0.183 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0024 ms** × 78 层 = **0.183 ms** |
| * MoE Compute | 9.863 | 57.2% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1265 ms** × 78 层 = **9.863 ms** |
| **总计** | **17.242** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:17.24 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.047 ms, group_b=1.234 ms → 计入 max = 10.047 ms;被遮蔽的 group_b(1.234 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h20_96gb` (EMPIRICAL), BS=1, TPOT=14.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.142 | 41.4% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0787 ms** × 78 层 = **6.142 ms** |
| Logits + Other | 0.583 | 3.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.5803 ms** × 1 层 = **0.580 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.001): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.470 | 3.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.004): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.004): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.465 | 3.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0060 ms** × 78 层 = **0.465 ms** |
| * MoE Compute | 7.185 | 48.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0921 ms** × 78 层 = **7.185 ms** |
| **总计** | **14.846** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:14.85 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.650 ms, group_b=1.912 ms → 计入 max = 7.650 ms;被遮蔽的 group_b(1.912 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h20` (EMPIRICAL), BS=1, TPOT=14.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.142 | 41.4% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0787 ms** × 78 层 = **6.142 ms** |
| Logits + Other | 0.583 | 3.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.5803 ms** × 1 层 = **0.580 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.001): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.470 | 3.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.004): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.004): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.465 | 3.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0060 ms** × 78 层 = **0.465 ms** |
| * MoE Compute | 7.185 | 48.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0921 ms** × 78 层 = **7.185 ms** |
| **总计** | **14.846** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:14.85 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.650 ms, group_b=1.912 ms → 计入 max = 7.650 ms;被遮蔽的 group_b(1.912 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `gb300` (EMPIRICAL), BS=1, TPOT=5.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.175 | 37.3% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0279 ms** × 78 层 = **2.175 ms** |
| Logits + Other | 0.300 | 5.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00051): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.469 | 8.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.428 | 7.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0055 ms** × 78 层 = **0.428 ms** |
| * MoE Compute | 2.461 | 42.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0316 ms** × 78 层 = **2.461 ms** |
| **总计** | **5.835** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5.83 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=2.890 ms, group_b=1.273 ms → 计入 max = 2.890 ms;被遮蔽的 group_b(1.273 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=1, TPOT=5.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.175 | 37.3% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0279 ms** × 78 层 = **2.175 ms** |
| Logits + Other | 0.300 | 5.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00051): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.469 | 8.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.428 | 7.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0055 ms** × 78 层 = **0.428 ms** |
| * MoE Compute | 2.461 | 42.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0316 ms** × 78 层 = **2.461 ms** |
| **总计** | **5.835** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5.83 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=2.890 ms, group_b=1.273 ms → 计入 max = 2.890 ms;被遮蔽的 group_b(1.273 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `l20` (EMPIRICAL), BS=1, TPOT=67.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.147 | 43.4% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.3737 ms** × 78 层 = **29.147 ms** |
| Logits + Other | 2.757 | 4.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.7539 ms** × 1 层 = **2.754 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.479 | 0.7% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.019): mem-op 49,152B  → 单次 **0.0031 ms** × 78 层 = **0.240 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.019): mem-op 49,152B  → 单次 **0.0031 ms** × 78 层 = **0.240 ms** |
| * GEMM | 0.746 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0096 ms** × 78 层 = **0.746 ms** |
| * MoE Compute | 34.095 | 50.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.4371 ms** × 78 层 = **34.095 ms** |
| **总计** | **67.225** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:67.23 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=34.842 ms, group_b=5.277 ms → 计入 max = 34.842 ms;被遮蔽的 group_b(5.277 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `mi308x` (EMPIRICAL), BS=1, TPOT=11.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.752 | 40.7% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0609 ms** × 78 层 = **4.752 ms** |
| Logits + Other | 0.452 | 3.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.4489 ms** × 1 层 = **0.449 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00077): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.470 | 4.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0031): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0031): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.448 | 3.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0057 ms** × 78 层 = **0.448 ms** |
| * MoE Compute | 5.558 | 47.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0713 ms** × 78 层 = **5.558 ms** |
| **总计** | **11.680** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:11.68 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.006 ms, group_b=1.709 ms → 计入 max = 6.006 ms;被遮蔽的 group_b(1.709 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h100_sxm` (EMPIRICAL), BS=1, TPOT=18.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.517 | 41.8% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0964 ms** × 78 层 = **7.517 ms** |
| Logits + Other | 0.713 | 4.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.7103 ms** × 1 层 = **0.710 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.471 | 2.6% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0049): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0049): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.482 | 2.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0062 ms** × 78 层 = **0.482 ms** |
| * MoE Compute | 8.794 | 48.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1127 ms** × 78 层 = **8.794 ms** |
| **总计** | **17.977** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:17.98 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=9.275 ms, group_b=2.114 ms → 计入 max = 9.275 ms;被遮蔽的 group_b(2.114 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `gb200` (EMPIRICAL), BS=1, TPOT=5.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.175 | 37.3% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0279 ms** × 78 层 = **2.175 ms** |
| Logits + Other | 0.300 | 5.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00051): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.469 | 8.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.428 | 7.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0055 ms** × 78 层 = **0.428 ms** |
| * MoE Compute | 2.461 | 42.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0316 ms** × 78 层 = **2.461 ms** |
| **总计** | **5.835** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5.83 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=2.890 ms, group_b=1.273 ms → 计入 max = 2.890 ms;被遮蔽的 group_b(1.273 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h200_sxm` (EMPIRICAL), BS=1, TPOT=12.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.247 | 41.0% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0673 ms** × 78 层 = **5.247 ms** |
| Logits + Other | 0.499 | 3.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.4957 ms** × 1 层 = **0.496 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00085): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.470 | 3.7% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0034): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0034): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.454 | 3.5% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0058 ms** × 78 层 = **0.454 ms** |
| * MoE Compute | 6.137 | 47.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0787 ms** × 78 层 = **6.137 ms** |
| **总计** | **12.807** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:12.81 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.591 ms, group_b=1.781 ms → 计入 max = 6.591 ms;被遮蔽的 group_b(1.781 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `ascend_950pr` (EMPIRICAL), BS=1, TPOT=21.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.927 | 40.9% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.1144 ms** × 78 层 = **8.927 ms** |
| Logits + Other | 1.490 | 6.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.4871 ms** × 1 层 = **1.487 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0026): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.474 | 2.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.01): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.237 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.01): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.237 ms** |
| * GEMM | 0.582 | 2.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0075 ms** × 78 层 = **0.582 ms** |
| * MoE Compute | 10.356 | 47.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1328 ms** × 78 层 = **10.356 ms** |
| **总计** | **21.830** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:21.83 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.939 ms, group_b=2.309 ms → 计入 max = 10.939 ms;被遮蔽的 group_b(2.309 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `mi355x` (EMPIRICAL), BS=1, TPOT=5.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.175 | 37.3% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0279 ms** × 78 层 = **2.175 ms** |
| Logits + Other | 0.300 | 5.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00051): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.469 | 8.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.428 | 7.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0055 ms** × 78 层 = **0.428 ms** |
| * MoE Compute | 2.461 | 42.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0316 ms** × 78 层 = **2.461 ms** |
| **总计** | **5.835** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5.83 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=2.890 ms, group_b=1.273 ms → 计入 max = 2.890 ms;被遮蔽的 group_b(1.273 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx5090` (EMPIRICAL), BS=1, TPOT=19.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.935 | 40.7% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.1017 ms** × 78 层 = **7.935 ms** |
| Logits + Other | 1.325 | 6.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.3219 ms** × 1 层 = **1.322 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0023): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.473 | 2.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.009): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.237 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.009): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.237 ms** |
| * GEMM | 0.561 | 2.9% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0072 ms** × 78 层 = **0.561 ms** |
| * MoE Compute | 9.206 | 47.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1180 ms** × 78 层 = **9.206 ms** |
| **总计** | **19.500** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:19.50 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=9.767 ms, group_b=2.165 ms → 计入 max = 9.767 ms;被遮蔽的 group_b(2.165 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx4090_48gb` (EMPIRICAL), BS=1, TPOT=57.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.983 | 43.3% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.3203 ms** × 78 层 = **24.983 ms** |
| Logits + Other | 2.363 | 4.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.3605 ms** × 1 层 = **2.360 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.004): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.478 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.016): mem-op 49,152B  → 单次 **0.0031 ms** × 78 层 = **0.239 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.016): mem-op 49,152B  → 单次 **0.0031 ms** × 78 层 = **0.239 ms** |
| * GEMM | 0.696 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0089 ms** × 78 层 = **0.696 ms** |
| * MoE Compute | 29.225 | 50.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.3747 ms** × 78 层 = **29.225 ms** |
| **总计** | **57.745** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:57.74 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=29.920 ms, group_b=4.668 ms → 计入 max = 29.920 ms;被遮蔽的 group_b(4.668 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `h800_sxm` (EMPIRICAL), BS=1, TPOT=18.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.517 | 41.8% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0964 ms** × 78 层 = **7.517 ms** |
| Logits + Other | 0.713 | 4.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.7103 ms** × 1 层 = **0.710 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.471 | 2.6% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0049): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0049): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.482 | 2.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0062 ms** × 78 层 = **0.482 ms** |
| * MoE Compute | 8.794 | 48.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1127 ms** × 78 层 = **8.794 ms** |
| **总计** | **17.977** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:17.98 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=9.275 ms, group_b=2.114 ms → 计入 max = 9.275 ms;被遮蔽的 group_b(2.114 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx4090` (EMPIRICAL), BS=1, TPOT=57.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.983 | 43.3% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.3203 ms** × 78 层 = **24.983 ms** |
| Logits + Other | 2.363 | 4.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.3605 ms** × 1 层 = **2.360 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.004): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.478 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.016): mem-op 49,152B  → 单次 **0.0031 ms** × 78 层 = **0.239 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.016): mem-op 49,152B  → 单次 **0.0031 ms** × 78 层 = **0.239 ms** |
| * GEMM | 0.696 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0089 ms** × 78 层 = **0.696 ms** |
| * MoE Compute | 29.225 | 50.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.3747 ms** × 78 层 = **29.225 ms** |
| **总计** | **57.745** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:57.74 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=29.920 ms, group_b=4.668 ms → 计入 max = 29.920 ms;被遮蔽的 group_b(4.668 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=1, TPOT=5.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.175 | 37.3% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0279 ms** × 78 层 = **2.175 ms** |
| Logits + Other | 0.300 | 5.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00051): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.469 | 8.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.428 | 7.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0055 ms** × 78 层 = **0.428 ms** |
| * MoE Compute | 2.461 | 42.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0316 ms** × 78 层 = **2.461 ms** |
| **总计** | **5.835** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5.83 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=2.890 ms, group_b=1.273 ms → 计入 max = 2.890 ms;被遮蔽的 group_b(1.273 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `vera_rubin` (EMPIRICAL), BS=1, TPOT=3.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1.039 | 32.8% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0133 ms** × 78 层 = **1.039 ms** |
| Logits + Other | 0.111 | 3.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.1082 ms** × 1 层 = **0.108 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00019): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.468 | 14.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.00074): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.234 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.00074): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.234 ms** |
| * GEMM | 0.404 | 12.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0052 ms** × 78 层 = **0.404 ms** |
| * MoE Compute | 1.143 | 36.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0147 ms** × 78 层 = **1.143 ms** |
| **总计** | **3.166** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3.17 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=1.547 ms, group_b=1.108 ms → 计入 max = 1.547 ms;被遮蔽的 group_b(1.108 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx_pro_6000` (EMPIRICAL), BS=1, TPOT=21.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.944 | 40.9% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.1147 ms** × 78 层 = **8.944 ms** |
| Logits + Other | 1.493 | 6.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.4899 ms** × 1 层 = **1.490 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0026): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.474 | 2.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.01): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.237 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.01): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.237 ms** |
| * GEMM | 0.583 | 2.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0075 ms** × 78 层 = **0.583 ms** |
| * MoE Compute | 10.376 | 47.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1330 ms** × 78 层 = **10.376 ms** |
| **总计** | **21.869** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:21.87 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.959 ms, group_b=2.312 ms → 计入 max = 10.959 ms;被遮蔽的 group_b(2.312 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `rtx_pro_5000` (EMPIRICAL), BS=1, TPOT=25.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 10.627 | 41.2% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.1362 ms** × 78 层 = **10.627 ms** |
| Logits + Other | 1.773 | 6.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.7704 ms** × 1 层 = **1.770 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.003): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.475 | 1.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.012): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.238 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.012): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.238 ms** |
| * GEMM | 0.619 | 2.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0079 ms** × 78 层 = **0.619 ms** |
| * MoE Compute | 12.329 | 47.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1581 ms** × 78 层 = **12.329 ms** |
| **总计** | **25.824** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:25.82 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=12.948 ms, group_b=2.556 ms → 计入 max = 12.948 ms;被遮蔽的 group_b(2.556 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h20` (EMPIRICAL), BS=1, TPOT=15.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.283 | 41.9% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0806 ms** × 78 层 = **6.283 ms** |
| Logits + Other | 0.583 | 3.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.5803 ms** × 1 层 = **0.580 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.001): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.470 | 3.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.004): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.004): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.465 | 3.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0060 ms** × 78 层 = **0.465 ms** |
| * MoE Compute | 7.185 | 47.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0921 ms** × 78 层 = **7.185 ms** |
| **总计** | **14.987** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:14.99 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.650 ms, group_b=1.912 ms → 计入 max = 7.650 ms;被遮蔽的 group_b(1.912 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=1, TPOT=5.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.247 | 38.0% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0288 ms** × 78 层 = **2.247 ms** |
| Logits + Other | 0.300 | 5.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00051): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.469 | 7.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.428 | 7.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0055 ms** × 78 层 = **0.428 ms** |
| * MoE Compute | 2.461 | 41.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0316 ms** × 78 层 = **2.461 ms** |
| **总计** | **5.907** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5.91 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=2.890 ms, group_b=1.273 ms → 计入 max = 2.890 ms;被遮蔽的 group_b(1.273 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h20_96gb` (EMPIRICAL), BS=1, TPOT=15.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.283 | 41.9% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0806 ms** × 78 层 = **6.283 ms** |
| Logits + Other | 0.583 | 3.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.5803 ms** × 1 层 = **0.580 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.001): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.470 | 3.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.004): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.004): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.465 | 3.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0060 ms** × 78 层 = **0.465 ms** |
| * MoE Compute | 7.185 | 47.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0921 ms** × 78 层 = **7.185 ms** |
| **总计** | **14.987** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:14.99 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.650 ms, group_b=1.912 ms → 计入 max = 7.650 ms;被遮蔽的 group_b(1.912 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h100_sxm` (EMPIRICAL), BS=1, TPOT=18.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.690 | 42.4% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0986 ms** × 78 层 = **7.690 ms** |
| Logits + Other | 0.713 | 3.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.7103 ms** × 1 层 = **0.710 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.471 | 2.6% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0049): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0049): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.482 | 2.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0062 ms** × 78 层 = **0.482 ms** |
| * MoE Compute | 8.794 | 48.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1127 ms** × 78 层 = **8.794 ms** |
| **总计** | **18.149** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:18.15 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=9.275 ms, group_b=2.114 ms → 计入 max = 9.275 ms;被遮蔽的 group_b(2.114 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `gb200` (EMPIRICAL), BS=1, TPOT=5.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.247 | 38.0% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0288 ms** × 78 层 = **2.247 ms** |
| Logits + Other | 0.300 | 5.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00051): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.469 | 7.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.428 | 7.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0055 ms** × 78 层 = **0.428 ms** |
| * MoE Compute | 2.461 | 41.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0316 ms** × 78 层 = **2.461 ms** |
| **总计** | **5.907** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5.91 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=2.890 ms, group_b=1.273 ms → 计入 max = 2.890 ms;被遮蔽的 group_b(1.273 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=1, TPOT=5.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.247 | 38.0% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0288 ms** × 78 层 = **2.247 ms** |
| Logits + Other | 0.300 | 5.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00051): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.469 | 7.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.428 | 7.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0055 ms** × 78 层 = **0.428 ms** |
| * MoE Compute | 2.461 | 41.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0316 ms** × 78 层 = **2.461 ms** |
| **总计** | **5.907** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5.91 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=2.890 ms, group_b=1.273 ms → 计入 max = 2.890 ms;被遮蔽的 group_b(1.273 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `gb300` (EMPIRICAL), BS=1, TPOT=5.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.247 | 38.0% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0288 ms** × 78 层 = **2.247 ms** |
| Logits + Other | 0.300 | 5.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00051): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.469 | 7.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.428 | 7.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0055 ms** × 78 层 = **0.428 ms** |
| * MoE Compute | 2.461 | 41.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0316 ms** × 78 层 = **2.461 ms** |
| **总计** | **5.907** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5.91 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=2.890 ms, group_b=1.273 ms → 计入 max = 2.890 ms;被遮蔽的 group_b(1.273 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `ascend_950pr` (EMPIRICAL), BS=1, TPOT=22.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9.287 | 41.9% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.1191 ms** × 78 层 = **9.287 ms** |
| Logits + Other | 1.490 | 6.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.4871 ms** × 1 层 = **1.487 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0026): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.474 | 2.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.01): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.237 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.01): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.237 ms** |
| * GEMM | 0.582 | 2.6% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0075 ms** × 78 层 = **0.582 ms** |
| * MoE Compute | 10.356 | 46.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1328 ms** × 78 层 = **10.356 ms** |
| **总计** | **22.190** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:22.19 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.939 ms, group_b=2.309 ms → 计入 max = 10.939 ms;被遮蔽的 group_b(2.309 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `mi308x` (EMPIRICAL), BS=1, TPOT=11.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.860 | 41.2% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0623 ms** × 78 层 = **4.860 ms** |
| Logits + Other | 0.452 | 3.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.4489 ms** × 1 层 = **0.449 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00077): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.470 | 4.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0031): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0031): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.448 | 3.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0057 ms** × 78 层 = **0.448 ms** |
| * MoE Compute | 5.558 | 47.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0713 ms** × 78 层 = **5.558 ms** |
| **总计** | **11.788** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:11.79 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.006 ms, group_b=1.709 ms → 计入 max = 6.006 ms;被遮蔽的 group_b(1.709 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx4090_48gb` (EMPIRICAL), BS=1, TPOT=58.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 25.555 | 43.8% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.3276 ms** × 78 层 = **25.555 ms** |
| Logits + Other | 2.363 | 4.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.3605 ms** × 1 层 = **2.360 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.004): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.478 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.016): mem-op 49,152B  → 单次 **0.0031 ms** × 78 层 = **0.239 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.016): mem-op 49,152B  → 单次 **0.0031 ms** × 78 层 = **0.239 ms** |
| * GEMM | 0.696 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0089 ms** × 78 层 = **0.696 ms** |
| * MoE Compute | 29.225 | 50.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.3747 ms** × 78 层 = **29.225 ms** |
| **总计** | **58.317** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:58.32 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=29.920 ms, group_b=4.668 ms → 计入 max = 29.920 ms;被遮蔽的 group_b(4.668 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h200_sxm` (EMPIRICAL), BS=1, TPOT=12.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.367 | 41.5% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0688 ms** × 78 层 = **5.367 ms** |
| Logits + Other | 0.499 | 3.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.4957 ms** × 1 层 = **0.496 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00085): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.470 | 3.6% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0034): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0034): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.454 | 3.5% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0058 ms** × 78 层 = **0.454 ms** |
| * MoE Compute | 6.137 | 47.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0787 ms** × 78 层 = **6.137 ms** |
| **总计** | **12.927** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:12.93 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.591 ms, group_b=1.781 ms → 计入 max = 6.591 ms;被遮蔽的 group_b(1.781 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `mi355x` (EMPIRICAL), BS=1, TPOT=5.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.247 | 38.0% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0288 ms** × 78 层 = **2.247 ms** |
| Logits + Other | 0.300 | 5.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00051): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.469 | 7.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.428 | 7.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0055 ms** × 78 层 = **0.428 ms** |
| * MoE Compute | 2.461 | 41.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0316 ms** × 78 层 = **2.461 ms** |
| **总计** | **5.907** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5.91 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=2.890 ms, group_b=1.273 ms → 计入 max = 2.890 ms;被遮蔽的 group_b(1.273 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx5090` (EMPIRICAL), BS=1, TPOT=19.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.255 | 41.7% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.1058 ms** × 78 层 = **8.255 ms** |
| Logits + Other | 1.325 | 6.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.3219 ms** × 1 层 = **1.322 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0023): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.473 | 2.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.009): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.237 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.009): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.237 ms** |
| * GEMM | 0.561 | 2.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0072 ms** × 78 层 = **0.561 ms** |
| * MoE Compute | 9.206 | 46.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1180 ms** × 78 层 = **9.206 ms** |
| **总计** | **19.820** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:19.82 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=9.767 ms, group_b=2.165 ms → 计入 max = 9.767 ms;被遮蔽的 group_b(2.165 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx4090` (EMPIRICAL), BS=1, TPOT=58.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 25.555 | 43.8% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.3276 ms** × 78 层 = **25.555 ms** |
| Logits + Other | 2.363 | 4.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.3605 ms** × 1 层 = **2.360 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.004): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.478 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.016): mem-op 49,152B  → 单次 **0.0031 ms** × 78 层 = **0.239 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.016): mem-op 49,152B  → 单次 **0.0031 ms** × 78 层 = **0.239 ms** |
| * GEMM | 0.696 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0089 ms** × 78 层 = **0.696 ms** |
| * MoE Compute | 29.225 | 50.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.3747 ms** × 78 层 = **29.225 ms** |
| **总计** | **58.317** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:58.32 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=29.920 ms, group_b=4.668 ms → 计入 max = 29.920 ms;被遮蔽的 group_b(4.668 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `h800_sxm` (EMPIRICAL), BS=1, TPOT=18.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.690 | 42.4% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0986 ms** × 78 层 = **7.690 ms** |
| Logits + Other | 0.713 | 3.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.7103 ms** × 1 层 = **0.710 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.471 | 2.6% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0049): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0049): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.482 | 2.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0062 ms** × 78 层 = **0.482 ms** |
| * MoE Compute | 8.794 | 48.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1127 ms** × 78 层 = **8.794 ms** |
| **总计** | **18.149** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:18.15 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=9.275 ms, group_b=2.114 ms → 计入 max = 9.275 ms;被遮蔽的 group_b(2.114 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `l20` (EMPIRICAL), BS=1, TPOT=67.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.815 | 43.9% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.3822 ms** × 78 层 = **29.815 ms** |
| Logits + Other | 2.757 | 4.1% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.7539 ms** × 1 层 = **2.754 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.479 | 0.7% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.019): mem-op 49,152B  → 单次 **0.0031 ms** × 78 层 = **0.240 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.019): mem-op 49,152B  → 单次 **0.0031 ms** × 78 层 = **0.240 ms** |
| * GEMM | 0.746 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0096 ms** × 78 层 = **0.746 ms** |
| * MoE Compute | 34.095 | 50.2% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.4371 ms** × 78 层 = **34.095 ms** |
| **总计** | **67.893** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:67.89 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=34.842 ms, group_b=5.277 ms → 计入 max = 34.842 ms;被遮蔽的 group_b(5.277 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `vera_rubin` (EMPIRICAL), BS=1, TPOT=3.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1.065 | 33.4% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0137 ms** × 78 层 = **1.065 ms** |
| Logits + Other | 0.111 | 3.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.1082 ms** × 1 层 = **0.108 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00019): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.468 | 14.7% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.00074): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.234 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.00074): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.234 ms** |
| * GEMM | 0.404 | 12.7% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0052 ms** × 78 层 = **0.404 ms** |
| * MoE Compute | 1.143 | 35.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0147 ms** × 78 层 = **1.143 ms** |
| **总计** | **3.192** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3.19 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=1.547 ms, group_b=1.108 ms → 计入 max = 1.547 ms;被遮蔽的 group_b(1.108 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx_pro_6000` (EMPIRICAL), BS=1, TPOT=22.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9.305 | 41.9% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.1193 ms** × 78 层 = **9.305 ms** |
| Logits + Other | 1.493 | 6.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.4899 ms** × 1 层 = **1.490 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0026): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.474 | 2.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.01): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.237 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.01): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.237 ms** |
| * GEMM | 0.583 | 2.6% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0075 ms** × 78 层 = **0.583 ms** |
| * MoE Compute | 10.376 | 46.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1330 ms** × 78 层 = **10.376 ms** |
| **总计** | **22.230** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:22.23 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.959 ms, group_b=2.312 ms → 计入 max = 10.959 ms;被遮蔽的 group_b(2.312 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `rtx_pro_5000` (EMPIRICAL), BS=1, TPOT=26.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11.056 | 42.1% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.1417 ms** × 78 层 = **11.056 ms** |
| Logits + Other | 1.773 | 6.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.7704 ms** × 1 层 = **1.770 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.003): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.475 | 1.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.012): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.238 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.012): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.238 ms** |
| * GEMM | 0.619 | 2.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0079 ms** × 78 层 = **0.619 ms** |
| * MoE Compute | 12.329 | 47.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1581 ms** × 78 层 = **12.329 ms** |
| **总计** | **26.253** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:26.25 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=12.948 ms, group_b=2.556 ms → 计入 max = 12.948 ms;被遮蔽的 group_b(2.556 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=1, TPOT=6.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.330 | 38.9% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0299 ms** × 78 层 = **2.330 ms** |
| Logits + Other | 0.300 | 5.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00051): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.469 | 7.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.428 | 7.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0055 ms** × 78 层 = **0.428 ms** |
| * MoE Compute | 2.461 | 41.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0316 ms** × 78 层 = **2.461 ms** |
| **总计** | **5.989** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5.99 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=2.890 ms, group_b=1.273 ms → 计入 max = 2.890 ms;被遮蔽的 group_b(1.273 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `l20` (EMPIRICAL), BS=1, TPOT=68.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.577 | 44.5% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.3920 ms** × 78 层 = **30.577 ms** |
| Logits + Other | 2.757 | 4.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.7539 ms** × 1 层 = **2.754 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.479 | 0.7% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.019): mem-op 49,152B  → 单次 **0.0031 ms** × 78 层 = **0.240 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.019): mem-op 49,152B  → 单次 **0.0031 ms** × 78 层 = **0.240 ms** |
| * GEMM | 0.746 | 1.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0096 ms** × 78 层 = **0.746 ms** |
| * MoE Compute | 34.095 | 49.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.4371 ms** × 78 层 = **34.095 ms** |
| **总计** | **68.655** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:68.66 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=34.842 ms, group_b=5.277 ms → 计入 max = 34.842 ms;被遮蔽的 group_b(5.277 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h20` (EMPIRICAL), BS=1, TPOT=15.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.444 | 42.5% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0826 ms** × 78 层 = **6.444 ms** |
| Logits + Other | 0.583 | 3.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.5803 ms** × 1 层 = **0.580 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.001): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.470 | 3.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.004): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.004): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.465 | 3.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0060 ms** × 78 层 = **0.465 ms** |
| * MoE Compute | 7.185 | 47.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0921 ms** × 78 层 = **7.185 ms** |
| **总计** | **15.147** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:15.15 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.650 ms, group_b=1.912 ms → 计入 max = 7.650 ms;被遮蔽的 group_b(1.912 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx_pro_5000` (EMPIRICAL), BS=1, TPOT=26.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 11.547 | 43.2% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.1480 ms** × 78 层 = **11.547 ms** |
| Logits + Other | 1.773 | 6.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.7704 ms** × 1 层 = **1.770 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.003): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.475 | 1.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.012): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.238 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.012): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.238 ms** |
| * GEMM | 0.619 | 2.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0079 ms** × 78 层 = **0.619 ms** |
| * MoE Compute | 12.329 | 46.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1581 ms** × 78 层 = **12.329 ms** |
| **总计** | **26.743** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:26.74 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=12.948 ms, group_b=2.556 ms → 计入 max = 12.948 ms;被遮蔽的 group_b(2.556 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h20_96gb` (EMPIRICAL), BS=1, TPOT=15.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.444 | 42.5% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0826 ms** × 78 层 = **6.444 ms** |
| Logits + Other | 0.583 | 3.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.5803 ms** × 1 层 = **0.580 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.001): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.470 | 3.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.004): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.004): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.465 | 3.1% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0060 ms** × 78 层 = **0.465 ms** |
| * MoE Compute | 7.185 | 47.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0921 ms** × 78 层 = **7.185 ms** |
| **总计** | **15.147** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:15.15 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.650 ms, group_b=1.912 ms → 计入 max = 7.650 ms;被遮蔽的 group_b(1.912 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `gb200` (EMPIRICAL), BS=1, TPOT=6.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.330 | 38.9% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0299 ms** × 78 层 = **2.330 ms** |
| Logits + Other | 0.300 | 5.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00051): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.469 | 7.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.428 | 7.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0055 ms** × 78 层 = **0.428 ms** |
| * MoE Compute | 2.461 | 41.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0316 ms** × 78 层 = **2.461 ms** |
| **总计** | **5.989** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5.99 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=2.890 ms, group_b=1.273 ms → 计入 max = 2.890 ms;被遮蔽的 group_b(1.273 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `gb300` (EMPIRICAL), BS=1, TPOT=6.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.330 | 38.9% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0299 ms** × 78 层 = **2.330 ms** |
| Logits + Other | 0.300 | 5.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00051): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.469 | 7.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.428 | 7.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0055 ms** × 78 层 = **0.428 ms** |
| * MoE Compute | 2.461 | 41.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0316 ms** × 78 层 = **2.461 ms** |
| **总计** | **5.989** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5.99 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=2.890 ms, group_b=1.273 ms → 计入 max = 2.890 ms;被遮蔽的 group_b(1.273 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h100_sxm` (EMPIRICAL), BS=1, TPOT=18.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.886 | 43.0% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.1011 ms** × 78 层 = **7.886 ms** |
| Logits + Other | 0.713 | 3.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.7103 ms** × 1 层 = **0.710 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.471 | 2.6% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0049): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0049): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.482 | 2.6% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0062 ms** × 78 层 = **0.482 ms** |
| * MoE Compute | 8.794 | 47.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1127 ms** × 78 层 = **8.794 ms** |
| **总计** | **18.346** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:18.35 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=9.275 ms, group_b=2.114 ms → 计入 max = 9.275 ms;被遮蔽的 group_b(2.114 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ascend_950pr` (EMPIRICAL), BS=1, TPOT=22.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9.699 | 42.9% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.1243 ms** × 78 层 = **9.699 ms** |
| Logits + Other | 1.490 | 6.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.4871 ms** × 1 层 = **1.487 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0026): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.474 | 2.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.01): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.237 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.01): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.237 ms** |
| * GEMM | 0.582 | 2.6% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0075 ms** × 78 层 = **0.582 ms** |
| * MoE Compute | 10.356 | 45.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1328 ms** × 78 层 = **10.356 ms** |
| **总计** | **22.602** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:22.60 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.939 ms, group_b=2.309 ms → 计入 max = 10.939 ms;被遮蔽的 group_b(2.309 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h800_sxm` (EMPIRICAL), BS=1, TPOT=18.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.886 | 43.0% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.1011 ms** × 78 层 = **7.886 ms** |
| Logits + Other | 0.713 | 3.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.7103 ms** × 1 层 = **0.710 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.471 | 2.6% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0049): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0049): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.482 | 2.6% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0062 ms** × 78 层 = **0.482 ms** |
| * MoE Compute | 8.794 | 47.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1127 ms** × 78 层 = **8.794 ms** |
| **总计** | **18.346** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:18.35 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=9.275 ms, group_b=2.114 ms → 计入 max = 9.275 ms;被遮蔽的 group_b(2.114 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx_pro_6000` (EMPIRICAL), BS=1, TPOT=22.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9.717 | 42.9% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.1246 ms** × 78 层 = **9.717 ms** |
| Logits + Other | 1.493 | 6.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.4899 ms** × 1 层 = **1.490 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0026): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.474 | 2.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.01): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.237 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.01): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.237 ms** |
| * GEMM | 0.583 | 2.6% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0075 ms** × 78 层 = **0.583 ms** |
| * MoE Compute | 10.376 | 45.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1330 ms** × 78 层 = **10.376 ms** |
| **总计** | **22.643** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:22.64 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=10.959 ms, group_b=2.312 ms → 计入 max = 10.959 ms;被遮蔽的 group_b(2.312 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=1, TPOT=6.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.330 | 38.9% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0299 ms** × 78 层 = **2.330 ms** |
| Logits + Other | 0.300 | 5.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00051): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.469 | 7.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.428 | 7.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0055 ms** × 78 层 = **0.428 ms** |
| * MoE Compute | 2.461 | 41.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0316 ms** × 78 层 = **2.461 ms** |
| **总计** | **5.989** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5.99 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=2.890 ms, group_b=1.273 ms → 计入 max = 2.890 ms;被遮蔽的 group_b(1.273 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `mi308x` (EMPIRICAL), BS=1, TPOT=11.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.985 | 41.8% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0639 ms** × 78 层 = **4.985 ms** |
| Logits + Other | 0.452 | 3.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.4489 ms** × 1 层 = **0.449 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00077): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.470 | 3.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0031): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0031): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.448 | 3.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0057 ms** × 78 层 = **0.448 ms** |
| * MoE Compute | 5.558 | 46.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0713 ms** × 78 层 = **5.558 ms** |
| **总计** | **11.913** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:11.91 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.006 ms, group_b=1.709 ms → 计入 max = 6.006 ms;被遮蔽的 group_b(1.709 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx4090` (EMPIRICAL), BS=1, TPOT=59.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.209 | 44.4% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.3360 ms** × 78 层 = **26.209 ms** |
| Logits + Other | 2.363 | 4.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.3605 ms** × 1 层 = **2.360 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.004): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.478 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.016): mem-op 49,152B  → 单次 **0.0031 ms** × 78 层 = **0.239 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.016): mem-op 49,152B  → 单次 **0.0031 ms** × 78 层 = **0.239 ms** |
| * GEMM | 0.696 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0089 ms** × 78 层 = **0.696 ms** |
| * MoE Compute | 29.225 | 49.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.3747 ms** × 78 层 = **29.225 ms** |
| **总计** | **58.970** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:58.97 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=29.920 ms, group_b=4.668 ms → 计入 max = 29.920 ms;被遮蔽的 group_b(4.668 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `h200_sxm` (EMPIRICAL), BS=1, TPOT=13.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.504 | 42.1% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0706 ms** × 78 层 = **5.504 ms** |
| Logits + Other | 0.499 | 3.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.4957 ms** × 1 层 = **0.496 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00085): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.470 | 3.6% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0034): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0034): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.454 | 3.5% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0058 ms** × 78 层 = **0.454 ms** |
| * MoE Compute | 6.137 | 47.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0787 ms** × 78 层 = **6.137 ms** |
| **总计** | **13.064** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:13.06 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=6.591 ms, group_b=1.781 ms → 计入 max = 6.591 ms;被遮蔽的 group_b(1.781 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `mi355x` (EMPIRICAL), BS=1, TPOT=6.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.330 | 38.9% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0299 ms** × 78 层 = **2.330 ms** |
| Logits + Other | 0.300 | 5.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.2974 ms** × 1 层 = **0.297 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00051): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.469 | 7.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.002): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.428 | 7.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0055 ms** × 78 层 = **0.428 ms** |
| * MoE Compute | 2.461 | 41.1% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0316 ms** × 78 层 = **2.461 ms** |
| **总计** | **5.989** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5.99 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=2.890 ms, group_b=1.273 ms → 计入 max = 2.890 ms;被遮蔽的 group_b(1.273 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx5090` (EMPIRICAL), BS=1, TPOT=20.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.621 | 42.7% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.1105 ms** × 78 层 = **8.621 ms** |
| Logits + Other | 1.325 | 6.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **1.3219 ms** × 1 层 = **1.322 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0023): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.473 | 2.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.009): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.237 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.009): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.237 ms** |
| * GEMM | 0.561 | 2.8% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0072 ms** × 78 层 = **0.561 ms** |
| * MoE Compute | 9.206 | 45.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.1180 ms** × 78 层 = **9.206 ms** |
| **总计** | **20.186** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:20.19 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=9.767 ms, group_b=2.165 ms → 计入 max = 9.767 ms;被遮蔽的 group_b(2.165 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `rtx4090_48gb` (EMPIRICAL), BS=1, TPOT=59.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.209 | 44.4% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.3360 ms** × 78 层 = **26.209 ms** |
| Logits + Other | 2.363 | 4.0% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **2.3605 ms** × 1 层 = **2.360 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.004): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.478 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.016): mem-op 49,152B  → 单次 **0.0031 ms** × 78 层 = **0.239 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.016): mem-op 49,152B  → 单次 **0.0031 ms** × 78 层 = **0.239 ms** |
| * GEMM | 0.696 | 1.2% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0089 ms** × 78 层 = **0.696 ms** |
| * MoE Compute | 29.225 | 49.6% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.3747 ms** × 78 层 = **29.225 ms** |
| **总计** | **58.970** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:58.97 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=29.920 ms, group_b=4.668 ms → 计入 max = 29.920 ms;被遮蔽的 group_b(4.668 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `vera_rubin` (EMPIRICAL), BS=1, TPOT=3.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1.095 | 34.0% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0140 ms** × 78 层 = **1.095 ms** |
| Logits + Other | 0.111 | 3.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.1082 ms** × 1 层 = **0.108 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.00019): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.468 | 14.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.00074): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.234 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.00074): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.234 ms** |
| * GEMM | 0.404 | 12.5% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0052 ms** × 78 层 = **0.404 ms** |
| * MoE Compute | 1.143 | 35.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0147 ms** × 78 层 = **1.143 ms** |
| **总计** | **3.222** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:3.22 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=1.547 ms, group_b=1.108 ms → 计入 max = 1.547 ms;被遮蔽的 group_b(1.108 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## 通信 vs 计算汇总


**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 38.01 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 38.30 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 38.62 | 100.0% | 0.00× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 2.82 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2.86 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2.90 | 100.0% | 0.00× |

**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 9.35 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 9.42 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 9.50 | 100.0% | 0.00× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 44.35 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 44.68 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 45.06 | 100.0% | 0.00× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 7.23 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 7.28 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 7.35 | 100.0% | 0.00× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 16.78 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 17.00 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 17.24 | 100.0% | 0.00× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 9.35 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 9.42 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 9.50 | 100.0% | 0.00× |

**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 2.82 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2.86 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2.90 | 100.0% | 0.00× |

**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 14.10 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 14.28 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 14.48 | 100.0% | 0.00× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 11.44 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 11.52 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 11.62 | 100.0% | 0.00× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 38.01 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 38.30 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 38.62 | 100.0% | 0.00× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 12.53 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 12.69 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 12.87 | 100.0% | 0.00× |

**`vera_rubin` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 1.03 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 1.04 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 1.05 | 100.0% | 0.00× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 11.44 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 11.52 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 11.62 | 100.0% | 0.00× |

**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 14.12 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 14.30 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 14.51 | 100.0% | 0.00× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 7.98 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 8.04 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 8.11 | 100.0% | 0.00× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 2.82 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2.86 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2.90 | 100.0% | 0.00× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 2.82 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2.86 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2.90 | 100.0% | 0.00× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 2.82 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2.86 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2.90 | 100.0% | 0.00× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 14.85 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 14.99 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 15.15 | 100.0% | 0.00× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 14.85 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 14.99 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 15.15 | 100.0% | 0.00× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 5.83 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 5.91 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 5.99 | 100.0% | 0.00× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 5.83 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 5.91 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 5.99 | 100.0% | 0.00× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 67.23 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 67.89 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 68.66 | 100.0% | 0.00× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 11.68 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 11.79 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 11.91 | 100.0% | 0.00× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 17.98 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 18.15 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 18.35 | 100.0% | 0.00× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 5.83 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 5.91 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 5.99 | 100.0% | 0.00× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 12.81 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 12.93 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 13.06 | 100.0% | 0.00× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 21.83 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 22.19 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 22.60 | 100.0% | 0.00× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 5.83 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 5.91 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 5.99 | 100.0% | 0.00× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 19.50 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 19.82 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 20.19 | 100.0% | 0.00× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 57.74 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 58.32 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 58.97 | 100.0% | 0.00× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 17.98 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 18.15 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 18.35 | 100.0% | 0.00× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 57.74 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 58.32 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 58.97 | 100.0% | 0.00× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 5.83 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 5.91 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 5.99 | 100.0% | 0.00× |

**`vera_rubin` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 3.17 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 3.19 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 3.22 | 100.0% | 0.00× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 21.87 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 22.23 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 22.64 | 100.0% | 0.00× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 25.82 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 26.25 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 26.74 | 100.0% | 0.00× |

# 系统对比总览

## 硬件规格对比

| 指标 | rtx4090_48gb | mi355x | h20_96gb | l20 | mi308x | rtx_pro_5000 | h20 | b300_sxm | ascend_950pr | h100_sxm | rtx4090 | rtx5090 | vera_rubin | h800_sxm | rtx_pro_6000 | h200_sxm | b200_sxm | gb200 | gb300 | 对比(vs rtx4090_48gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 48 GiB | 288 GiB | 96 GiB | 48 GiB | 192 GiB | 72 GiB | 141 GiB | 288 GiB | 128 GiB | 80 GiB | 24 GiB | 32 GiB | 288 GiB | 80 GiB | 96 GiB | 141 GiB | 180 GiB | 185 GiB | 278 GiB | mi355x=6.00×, h20_96gb=2.00×, l20=1.00×, mi308x=4.00×, rtx_pro_5000=1.50×, h20=2.94×, b300_sxm=6.00×, ascend_950pr=2.67×, h100_sxm=1.67×, rtx4090=0.50×, rtx5090=0.67×, vera_rubin=6.00×, h800_sxm=1.67×, rtx_pro_6000=2.00×, h200_sxm=2.94×, b200_sxm=3.75×, gb200=3.85×, gb300=5.78× |
| HBM 带宽 | 1.0 TB/s | 8.0 TB/s | 4.1 TB/s | 0.9 TB/s | 5.3 TB/s | 1.3 TB/s | 4.1 TB/s | 8.0 TB/s | 1.6 TB/s | 3.4 TB/s | 1.0 TB/s | 1.8 TB/s | 22.0 TB/s | 3.4 TB/s | 1.6 TB/s | 4.8 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | mi355x=7.94×, h20_96gb=4.07×, l20=0.86×, mi308x=5.26×, rtx_pro_5000=1.33×, h20=4.07×, b300_sxm=7.94×, ascend_950pr=1.59×, h100_sxm=3.32×, rtx4090=1.00×, rtx5090=1.79×, vera_rubin=21.83×, h800_sxm=3.32×, rtx_pro_6000=1.58×, h200_sxm=4.76×, b200_sxm=7.94×, gb200=7.94×, gb300=7.94× |
| BF16/FP16 TFLOPS | 330 TFLOPS | 2517 TFLOPS | 148 TFLOPS | 239 TFLOPS | 203 TFLOPS | 274 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 425 TFLOPS | 989 TFLOPS | 330 TFLOPS | 419 TFLOPS | 8750 TFLOPS | 989 TFLOPS | 468 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | mi355x=7.63×, h20_96gb=0.45×, l20=0.72×, mi308x=0.62×, rtx_pro_5000=0.83×, h20=0.45×, b300_sxm=6.82×, ascend_950pr=1.29×, h100_sxm=3.00×, rtx4090=1.00×, rtx5090=1.27×, vera_rubin=26.52×, h800_sxm=3.00×, rtx_pro_6000=1.42×, h200_sxm=3.00×, b200_sxm=6.82×, gb200=7.58×, gb300=7.58× |
| FP8 TFLOPS | 661 TFLOPS | 5033 TFLOPS | 296 TFLOPS | 478 TFLOPS | 406 TFLOPS | 549 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 800 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 838 TFLOPS | 17500 TFLOPS | 1979 TFLOPS | 1000 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | mi355x=7.61×, h20_96gb=0.45×, l20=0.72×, mi308x=0.61×, rtx_pro_5000=0.83×, h20=0.45×, b300_sxm=6.81×, ascend_950pr=1.21×, h100_sxm=2.99×, rtx4090=1.00×, rtx5090=1.27×, vera_rubin=26.48×, h800_sxm=2.99×, rtx_pro_6000=1.51×, h200_sxm=2.99×, b200_sxm=6.81×, gb200=7.56×, gb300=7.56× |
| FP4 TFLOPS | — | 10066 TFLOPS | — | — | — | 1098 TFLOPS | — | 13125 TFLOPS | 1600 TFLOPS | — | — | 1678 TFLOPS | 50000 TFLOPS | — | 2000 TFLOPS | — | 9000 TFLOPS | 10000 TFLOPS | 15000 TFLOPS | mi355x=—, h20_96gb=—, l20=—, mi308x=—, rtx_pro_5000=—, h20=—, b300_sxm=—, ascend_950pr=—, h100_sxm=—, rtx4090=—, rtx5090=—, vera_rubin=—, h800_sxm=—, rtx_pro_6000=—, h200_sxm=—, b200_sxm=—, gb200=—, gb300=— |
| TDP | 450 W | 750 W | 500 W | 275 W | 650 W | 250 W | 400 W | 1400 W | 600 W | 700 W | 450 W | 575 W | 1600 W | 700 W | 600 W | 700 W | 1000 W | 1200 W | 1400 W | mi355x=1.67×, h20_96gb=1.11×, l20=0.61×, mi308x=1.44×, rtx_pro_5000=0.56×, h20=0.89×, b300_sxm=3.11×, ascend_950pr=1.33×, h100_sxm=1.56×, rtx4090=1.00×, rtx5090=1.28×, vera_rubin=3.56×, h800_sxm=1.56×, rtx_pro_6000=1.33×, h200_sxm=1.56×, b200_sxm=2.22×, gb200=2.67×, gb300=3.11× |
| SM 架构版本 | 89 | 0 | 90 | 89 | 0 | 100 | 90 | 103 | 0 | 90 | 89 | 100 | 110 | 90 | 100 | 90 | 100 | 100 | 103 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | 4 | — |
| 节点内单 GPU 带宽 | 28 GB/s | 538 GB/s | 450 GB/s | 25 GB/s | 448 GB/s | 48 GB/s | 450 GB/s | 900 GB/s | 150 GB/s | 450 GB/s | 28 GB/s | 48 GB/s | 1800 GB/s | 200 GB/s | 48 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | mi355x=19.20×, h20_96gb=16.07×, l20=0.89×, mi308x=16.00×, rtx_pro_5000=1.71×, h20=16.07×, b300_sxm=32.14×, ascend_950pr=5.36×, h100_sxm=16.07×, rtx4090=1.00×, rtx5090=1.71×, vera_rubin=64.29×, h800_sxm=7.14×, rtx_pro_6000=1.71×, h200_sxm=16.07×, b200_sxm=32.14×, gb200=32.14×, gb300=32.14× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 900 GB/s | mi355x=1.00×, h20_96gb=1.00×, l20=1.00×, mi308x=1.00×, rtx_pro_5000=1.00×, h20=1.00×, b300_sxm=2.00×, ascend_950pr=1.00×, h100_sxm=1.00×, rtx4090=1.00×, rtx5090=1.00×, vera_rubin=36.00×, h800_sxm=1.00×, rtx_pro_6000=1.00×, h200_sxm=1.00×, b200_sxm=2.00×, gb200=18.00×, gb300=18.00× |
| 互联拓扑 | pcie | fullmesh | nvswitch | pcie | fullmesh | pcie | nvswitch | nvswitch | fullmesh | nvswitch | pcie | pcie | nvswitch | nvswitch | pcie | nvswitch | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | mi355x=2.00×, h20_96gb=2.00×, l20=1.00×, mi308x=2.00×, rtx_pro_5000=2.00×, h20=2.00×, b300_sxm=4.00×, ascend_950pr=2.00×, h100_sxm=2.00×, rtx4090=1.00×, rtx5090=2.00×, vera_rubin=4.00×, h800_sxm=2.00×, rtx_pro_6000=2.00×, h200_sxm=2.00×, b200_sxm=4.00×, gb200=2.00×, gb300=2.00× |

## 端到端对比

| 指标 | rtx4090_48gb | mi355x | h20_96gb | l20 | mi308x | rtx_pro_5000 | h20 | b300_sxm | ascend_950pr | h100_sxm | rtx4090 | rtx5090 | vera_rubin | h800_sxm | rtx_pro_6000 | h200_sxm | b200_sxm | gb200 | gb300 | 对比(vs rtx4090_48gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| 单 decode step 延时(= TPOT) | 38.012 ms | 2.819 ms | 9.345 ms | 44.347 ms | 7.229 ms | 16.782 ms | 9.345 ms | 2.819 ms | 14.097 ms | 11.438 ms | 38.012 ms | 12.531 ms | 1.025 ms | 11.438 ms | 14.123 ms | 7.982 ms | 2.819 ms | 2.819 ms | 2.819 ms | mi355x=0.07×, h20_96gb=0.25×, l20=1.17×, mi308x=0.19×, rtx_pro_5000=0.44×, h20=0.25×, b300_sxm=0.07×, ascend_950pr=0.37×, h100_sxm=0.30×, rtx4090=1.00×, rtx5090=0.33×, vera_rubin=0.03×, h800_sxm=0.30×, rtx_pro_6000=0.37×, h200_sxm=0.21×, b200_sxm=0.07×, gb200=0.07×, gb300=0.07×  (越低越好) |
| tokens/s/gpu | 26.308 | 354.685 | 107.005 | 22.549 | 138.324 | 59.587 | 107.005 | 354.685 | 70.937 | 87.431 | 26.308 | 79.804 | 975.384 | 87.431 | 70.804 | 125.275 | 354.685 | 354.685 | 354.685 | mi355x=13.48×, h20_96gb=4.07×, l20=0.86×, mi308x=5.26×, rtx_pro_5000=2.26×, h20=4.07×, b300_sxm=13.48×, ascend_950pr=2.70×, h100_sxm=3.32×, rtx4090=1.00×, rtx5090=3.03×, vera_rubin=37.08×, h800_sxm=3.32×, rtx_pro_6000=2.69×, h200_sxm=4.76×, b200_sxm=13.48×, gb200=13.48×, gb300=13.48×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.190 ms | 0.018 ms | 0.425 ms | 0.263 ms | 0.310 ms | 0.161 ms | 0.425 ms | 0.017 ms | 0.107 ms | 0.064 ms | 0.190 ms | 0.106 ms | 0.004 ms | 0.064 ms | 0.092 ms | 0.064 ms | 0.020 ms | 0.018 ms | 0.015 ms | mi355x=0.09×, h20_96gb=2.23×, l20=1.38×, mi308x=1.63×, rtx_pro_5000=0.85×, h20=2.23×, b300_sxm=0.09×, ascend_950pr=0.56×, h100_sxm=0.33×, rtx4090=1.00×, rtx5090=0.56×, vera_rubin=0.02×, h800_sxm=0.33×, rtx_pro_6000=0.48×, h200_sxm=0.33×, b200_sxm=0.10×, gb200=0.09×, gb300=0.08×  (越低越好) |
| Σ sol_mem(SDK 口径) | 38.012 ms | 2.819 ms | 9.345 ms | 44.347 ms | 7.229 ms | 16.782 ms | 9.345 ms | 2.819 ms | 14.097 ms | 11.438 ms | 38.012 ms | 12.531 ms | 1.025 ms | 11.438 ms | 14.124 ms | 7.982 ms | 2.819 ms | 2.819 ms | 2.819 ms | mi355x=0.07×, h20_96gb=0.25×, l20=1.17×, mi308x=0.19×, rtx_pro_5000=0.44×, h20=0.25×, b300_sxm=0.07×, ascend_950pr=0.37×, h100_sxm=0.30×, rtx4090=1.00×, rtx5090=0.33×, vera_rubin=0.03×, h800_sxm=0.30×, rtx_pro_6000=0.37×, h200_sxm=0.21×, b200_sxm=0.07×, gb200=0.07×, gb300=0.07×  (越低越好) |
| MFU | 0.50 % | 0.62 % | 4.54 % | 0.59 % | 4.28 % | 0.96 % | 4.54 % | 0.61 % | 0.76 % | 0.56 % | 0.50 % | 0.84 % | 0.43 % | 0.56 % | 0.65 % | 0.80 % | 0.70 % | 0.63 % | 0.54 % | mi355x=1.25×, h20_96gb=9.08×, l20=1.18×, mi308x=8.56×, rtx_pro_5000=1.92×, h20=9.08×, b300_sxm=1.21×, ascend_950pr=1.52×, h100_sxm=1.11×, rtx4090=1.00×, rtx5090=1.68×, vera_rubin=0.86×, h800_sxm=1.11×, rtx_pro_6000=1.30×, h200_sxm=1.59×, b200_sxm=1.39×, gb200=1.25×, gb300=1.08×  (越高越好) |
| MBU | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | mi355x=1.00×, h20_96gb=1.00×, l20=1.00×, mi308x=1.00×, rtx_pro_5000=1.00×, h20=1.00×, b300_sxm=1.00×, ascend_950pr=1.00×, h100_sxm=1.00×, rtx4090=1.00×, rtx5090=1.00×, vera_rubin=1.00×, h800_sxm=1.00×, rtx_pro_6000=1.00×, h200_sxm=1.00×, b200_sxm=1.00×, gb200=1.00×, gb300=1.00×  (越高越好) |
| 显存合计 / 容量 | 713.1 / 48 GiB (❌ OOM) | 404.7 / 288 GiB (❌ OOM) | 713.1 / 96 GiB (❌ OOM) | 713.1 / 48 GiB (❌ OOM) | 713.1 / 192 GiB (❌ OOM) | 404.7 / 72 GiB (❌ OOM) | 713.1 / 141 GiB (❌ OOM) | 404.7 / 288 GiB (❌ OOM) | 404.7 / 128 GiB (❌ OOM) | 713.1 / 80 GiB (❌ OOM) | 713.1 / 24 GiB (❌ OOM) | 404.7 / 32 GiB (❌ OOM) | 404.7 / 288 GiB (❌ OOM) | 713.1 / 80 GiB (❌ OOM) | 404.7 / 96 GiB (❌ OOM) | 713.1 / 141 GiB (❌ OOM) | 404.7 / 180 GiB (❌ OOM) | 404.7 / 185 GiB (❌ OOM) | 404.7 / 278 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | rtx4090_48gb | mi355x | h20_96gb | l20 | mi308x | rtx_pro_5000 | h20 | b300_sxm | ascend_950pr | h100_sxm | rtx4090 | rtx5090 | vera_rubin | h800_sxm | rtx_pro_6000 | h200_sxm | b200_sxm | gb200 | gb300 | 差值(vs rtx4090_48gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 23.380 ms | 1.657 ms | 5.748 ms | 27.276 ms | 4.447 ms | 9.863 ms | 5.748 ms | 1.657 ms | 8.285 ms | 7.035 ms | 23.380 ms | 7.365 ms | 0.603 ms | 7.035 ms | 8.301 ms | 4.910 ms | 1.657 ms | 1.657 ms | 1.657 ms | -21.723 ms | 0.07× |
| Attention | 12.492 ms | 0.893 ms | 3.071 ms | 14.574 ms | 2.376 ms | 5.314 ms | 3.071 ms | 0.893 ms | 4.463 ms | 3.759 ms | 12.492 ms | 3.968 ms | 0.325 ms | 3.759 ms | 4.472 ms | 2.623 ms | 0.893 ms | 0.893 ms | 0.893 ms | -11.599 ms | 0.07× |
| GEMM | 2.133 ms | 0.269 ms | 0.524 ms | 2.488 ms | 0.406 ms | 1.600 ms | 0.524 ms | 0.269 ms | 1.344 ms | 0.642 ms | 2.133 ms | 1.194 ms | 0.098 ms | 0.642 ms | 1.346 ms | 0.448 ms | 0.269 ms | 0.269 ms | 0.269 ms | -1.864 ms | 0.13× |
| Elementwise / Norm | 0.008 ms | 0.001 ms | 0.002 ms | 0.009 ms | 0.001 ms | 0.006 ms | 0.002 ms | 0.001 ms | 0.005 ms | 0.002 ms | 0.008 ms | 0.004 ms | 0.000 ms | 0.002 ms | 0.005 ms | 0.002 ms | 0.001 ms | 0.001 ms | 0.001 ms | -0.007 ms | 0.13× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`rtx4090_48gb` 单卡吞吐(tokens/s/gpu)= **26.3**,`mi355x` = **354.7**,后者高 **13.48×**。问:为什么 `rtx4090_48gb` 吞吐更低?

### 第一步:`rtx4090_48gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `rtx4090_48gb` 的 TPOT?

| 算子大类 | `rtx4090_48gb` ms(占比) | `mi355x` ms(占比) |
|---|---|---|
| MoE 计算 | 23.380  (61.5%) | 1.657  (58.8%) |
| Attention | 12.492  (32.9%) | 0.893  (31.7%) |
| GEMM | 2.133  (5.6%) | 0.269  (9.5%) |

### 第三步:根因 —— 哪个硬件轴让 `rtx4090_48gb` 受限?

- **MoE 计算**(`rtx4090_48gb` 耗 **23.38 ms**,占 62%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `rtx4090_48gb` 此轴 = 1.008e+12,`mi355x` = 8.000e+12(差 **7.94×**)。  若 `rtx4090_48gb` 拥有 `mi355x` 的 mem_bw,这段延时会降到 ≈ 2.95 ms(省 20.43 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`rtx4090_48gb` 耗 **12.49 ms**,占 33%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `rtx4090_48gb` 此轴 = 1.008e+12,`mi355x` = 8.000e+12(差 **7.94×**)。  若 `rtx4090_48gb` 拥有 `mi355x` 的 mem_bw,这段延时会降到 ≈ 1.57 ms(省 10.92 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`rtx4090_48gb` 耗 **2.13 ms**,占 6%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `rtx4090_48gb` 此轴 = 1.008e+12,`mi355x` = 8.000e+12(差 **7.94×**)。  若 `rtx4090_48gb` 拥有 `mi355x` 的 mem_bw,这段延时会降到 ≈ 0.27 ms(省 1.86 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **38.012 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.012 ms |
| TPOT(decode 平均每 token) | 38.012 ms |
| tokens/s/gpu | 26.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.190 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.012 ms |
| MFU(Σ sol_math / 每步实测) | 0.50% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **713.05** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 23.380 | 61.5% | 7 |
| Attention | 12.492 | 32.9% | 7 |
| GEMM | 2.133 | 5.6% | 28 |
| Elementwise / Norm | 0.008 | 0.0% | 28 |
| **合计** | **38.012** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `330,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **2.819 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 2.819 ms |
| TPOT(decode 平均每 token) | 2.819 ms |
| tokens/s/gpu | 354.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.018 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.819 ms |
| MFU(Σ sol_math / 每步实测) | 0.62% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1.657 | 58.8% | 7 |
| Attention | 0.893 | 31.7% | 7 |
| GEMM | 0.269 | 9.5% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **2.819** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,066,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,033,000,000,000,000` |
| `attn_tc_flops` | `2,516,600,000,000,000` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **9.345 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.345 ms |
| TPOT(decode 平均每 token) | 9.345 ms |
| tokens/s/gpu | 107.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.425 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.345 ms |
| MFU(Σ sol_math / 每步实测) | 4.54% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **713.05** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.748 | 61.5% | 7 |
| Attention | 3.071 | 32.9% | 7 |
| GEMM | 0.524 | 5.6% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **9.345** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `148,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **44.347 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 44.347 ms |
| TPOT(decode 平均每 token) | 44.347 ms |
| tokens/s/gpu | 22.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.263 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 44.347 ms |
| MFU(Σ sol_math / 每步实测) | 0.59% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **713.05** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 27.276 | 61.5% | 7 |
| Attention | 14.574 | 32.9% | 7 |
| GEMM | 2.488 | 5.6% | 28 |
| Elementwise / Norm | 0.009 | 0.0% | 28 |
| **合计** | **44.347** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `478,000,000,000,000` |
| `indexer_fp8_tc_flops` | `478,000,000,000,000` |
| `attn_tc_flops` | `239,000,000,000,000` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **7.229 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 7.229 ms |
| TPOT(decode 平均每 token) | 7.229 ms |
| tokens/s/gpu | 138.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.310 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.229 ms |
| MFU(Σ sol_math / 每步实测) | 4.28% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **713.05** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 4.447 | 61.5% | 7 |
| Attention | 2.376 | 32.9% | 7 |
| GEMM | 0.406 | 5.6% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **7.229** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `406,000,000,000,000` |
| `indexer_fp8_tc_flops` | `406,000,000,000,000` |
| `attn_tc_flops` | `203,000,000,000,000` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **16.782 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.782 ms |
| TPOT(decode 平均每 token) | 16.782 ms |
| tokens/s/gpu | 59.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.161 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16.782 ms |
| MFU(Σ sol_math / 每步实测) | 0.96% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 9.863 | 58.8% | 7 |
| Attention | 5.314 | 31.7% | 7 |
| GEMM | 1.600 | 9.5% | 28 |
| Elementwise / Norm | 0.006 | 0.0% | 28 |
| **合计** | **16.782** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,098,000,000,000,000` |
| `indexer_fp8_tc_flops` | `549,000,000,000,000` |
| `attn_tc_flops` | `274,000,000,000,000` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **9.345 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.345 ms |
| TPOT(decode 平均每 token) | 9.345 ms |
| tokens/s/gpu | 107.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.425 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.345 ms |
| MFU(Σ sol_math / 每步实测) | 4.54% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **713.05** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.748 | 61.5% | 7 |
| Attention | 3.071 | 32.9% | 7 |
| GEMM | 0.524 | 5.6% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **9.345** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `148,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **2.819 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 2.819 ms |
| TPOT(decode 平均每 token) | 2.819 ms |
| tokens/s/gpu | 354.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.017 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.819 ms |
| MFU(Σ sol_math / 每步实测) | 0.61% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1.657 | 58.8% | 7 |
| Attention | 0.893 | 31.7% | 7 |
| GEMM | 0.269 | 9.5% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **2.819** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `13,125,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `2,250,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **14.097 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.097 ms |
| TPOT(decode 平均每 token) | 14.097 ms |
| tokens/s/gpu | 70.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.107 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.097 ms |
| MFU(Σ sol_math / 每步实测) | 0.76% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.285 | 58.8% | 7 |
| Attention | 4.463 | 31.7% | 7 |
| GEMM | 1.344 | 9.5% | 28 |
| Elementwise / Norm | 0.005 | 0.0% | 28 |
| **合计** | **14.097** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,600,000,000,000,000` |
| `indexer_fp8_tc_flops` | `800,000,000,000,000` |
| `attn_tc_flops` | `425,000,000,000,000` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **11.438 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.438 ms |
| TPOT(decode 平均每 token) | 11.438 ms |
| tokens/s/gpu | 87.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.064 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.438 ms |
| MFU(Σ sol_math / 每步实测) | 0.56% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **713.05** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.035 | 61.5% | 7 |
| Attention | 3.759 | 32.9% | 7 |
| GEMM | 0.642 | 5.6% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **11.438** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `989,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| 单 decode step 延时(= TPOT) | **38.012 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.012 ms |
| TPOT(decode 平均每 token) | 38.012 ms |
| tokens/s/gpu | 26.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.190 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.012 ms |
| MFU(Σ sol_math / 每步实测) | 0.50% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **713.05** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 23.380 | 61.5% | 7 |
| Attention | 12.492 | 32.9% | 7 |
| GEMM | 2.133 | 5.6% | 28 |
| Elementwise / Norm | 0.008 | 0.0% | 28 |
| **合计** | **38.012** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `330,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **12.531 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.531 ms |
| TPOT(decode 平均每 token) | 12.531 ms |
| tokens/s/gpu | 79.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.106 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.531 ms |
| MFU(Σ sol_math / 每步实测) | 0.84% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.365 | 58.8% | 7 |
| Attention | 3.968 | 31.7% | 7 |
| GEMM | 1.194 | 9.5% | 28 |
| Elementwise / Norm | 0.004 | 0.0% | 28 |
| **合计** | **12.531** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,678,000,000,000,000` |
| `indexer_fp8_tc_flops` | `838,000,000,000,000` |
| `attn_tc_flops` | `419,000,000,000,000` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`vera_rubin`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **1.025 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 1.025 ms |
| TPOT(decode 平均每 token) | 1.025 ms |
| tokens/s/gpu | 975.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.004 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1.025 ms |
| MFU(Σ sol_math / 每步实测) | 0.43% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 0.603 | 58.8% | 7 |
| Attention | 0.325 | 31.7% | 7 |
| GEMM | 0.098 | 9.5% | 28 |
| Elementwise / Norm | 0.000 | 0.0% | 28 |
| **合计** | **1.025** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `50,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `17,500,000,000,000,000` |
| `attn_tc_flops` | `8,750,000,000,000,000` |
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_float16` | `8,750,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **11.438 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.438 ms |
| TPOT(decode 平均每 token) | 11.438 ms |
| tokens/s/gpu | 87.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.064 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.438 ms |
| MFU(Σ sol_math / 每步实测) | 0.56% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **713.05** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.035 | 61.5% | 7 |
| Attention | 3.759 | 32.9% | 7 |
| GEMM | 0.642 | 5.6% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **11.438** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,979,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,979,000,000,000,000` |
| `attn_tc_flops` | `989,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **14.123 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.124 ms |
| TPOT(decode 平均每 token) | 14.123 ms |
| tokens/s/gpu | 70.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.092 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.124 ms |
| MFU(Σ sol_math / 每步实测) | 0.65% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.301 | 58.8% | 7 |
| Attention | 4.472 | 31.7% | 7 |
| GEMM | 1.346 | 9.5% | 28 |
| Elementwise / Norm | 0.005 | 0.0% | 28 |
| **合计** | **14.124** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `2,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,000,000,000,000,000` |
| `attn_tc_flops` | `468,000,000,000,000` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **7.982 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 7.982 ms |
| TPOT(decode 平均每 token) | 7.982 ms |
| tokens/s/gpu | 125.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.064 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.982 ms |
| MFU(Σ sol_math / 每步实测) | 0.80% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **713.05** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 4.910 | 61.5% | 7 |
| Attention | 2.623 | 32.9% | 7 |
| GEMM | 0.448 | 5.6% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **7.982** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `989,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **2.819 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 2.819 ms |
| TPOT(decode 平均每 token) | 2.819 ms |
| tokens/s/gpu | 354.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.020 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.819 ms |
| MFU(Σ sol_math / 每步实测) | 0.70% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 180.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1.657 | 58.8% | 7 |
| Attention | 0.893 | 31.7% | 7 |
| GEMM | 0.269 | 9.5% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **2.819** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `9,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `2,250,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **2.819 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 2.819 ms |
| TPOT(decode 平均每 token) | 2.819 ms |
| tokens/s/gpu | 354.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.018 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.819 ms |
| MFU(Σ sol_math / 每步实测) | 0.63% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 185.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1.657 | 58.8% | 7 |
| Attention | 0.893 | 31.7% | 7 |
| GEMM | 0.269 | 9.5% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **2.819** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `2,500,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **2.819 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 2.819 ms |
| TPOT(decode 平均每 token) | 2.819 ms |
| tokens/s/gpu | 354.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.015 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.819 ms |
| MFU(Σ sol_math / 每步实测) | 0.54% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 277.5  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1.657 | 58.8% | 7 |
| Attention | 0.893 | 31.7% | 7 |
| GEMM | 0.269 | 9.5% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **2.819** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `15,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `2,500,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | rtx4090 | h20_96gb | b300_sxm | b200_sxm | rtx4090_48gb | h800_sxm | l20 | h200_sxm | ascend_950pr | mi308x | rtx_pro_6000 | mi355x | h100_sxm | gb300 | rtx5090 | gb200 | rtx_pro_5000 | vera_rubin | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 24 GiB | 96 GiB | 288 GiB | 180 GiB | 48 GiB | 80 GiB | 48 GiB | 141 GiB | 128 GiB | 192 GiB | 96 GiB | 288 GiB | 80 GiB | 278 GiB | 32 GiB | 185 GiB | 72 GiB | 288 GiB | rtx4090=0.17×, h20_96gb=0.68×, b300_sxm=2.04×, b200_sxm=1.28×, rtx4090_48gb=0.34×, h800_sxm=0.57×, l20=0.34×, h200_sxm=1.00×, ascend_950pr=0.91×, mi308x=1.36×, rtx_pro_6000=0.68×, mi355x=2.04×, h100_sxm=0.57×, gb300=1.97×, rtx5090=0.23×, gb200=1.31×, rtx_pro_5000=0.51×, vera_rubin=2.04× |
| HBM 带宽 | 4.1 TB/s | 1.0 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 1.0 TB/s | 3.4 TB/s | 0.9 TB/s | 4.8 TB/s | 1.6 TB/s | 5.3 TB/s | 1.6 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 1.8 TB/s | 8.0 TB/s | 1.3 TB/s | 22.0 TB/s | rtx4090=0.25×, h20_96gb=1.00×, b300_sxm=1.95×, b200_sxm=1.95×, rtx4090_48gb=0.25×, h800_sxm=0.82×, l20=0.21×, h200_sxm=1.17×, ascend_950pr=0.39×, mi308x=1.29×, rtx_pro_6000=0.39×, mi355x=1.95×, h100_sxm=0.82×, gb300=1.95×, rtx5090=0.44×, gb200=1.95×, rtx_pro_5000=0.33×, vera_rubin=5.37× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 330 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 330 TFLOPS | 989 TFLOPS | 239 TFLOPS | 989 TFLOPS | 425 TFLOPS | 203 TFLOPS | 468 TFLOPS | 2517 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 419 TFLOPS | 2500 TFLOPS | 274 TFLOPS | 8750 TFLOPS | rtx4090=2.23×, h20_96gb=1.00×, b300_sxm=15.20×, b200_sxm=15.20×, rtx4090_48gb=2.23×, h800_sxm=6.68×, l20=1.61×, h200_sxm=6.68×, ascend_950pr=2.87×, mi308x=1.37×, rtx_pro_6000=3.16×, mi355x=17.00×, h100_sxm=6.68×, gb300=16.89×, rtx5090=2.83×, gb200=16.89×, rtx_pro_5000=1.85×, vera_rubin=59.12× |
| FP8 TFLOPS | 296 TFLOPS | 661 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 661 TFLOPS | 1979 TFLOPS | 478 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 406 TFLOPS | 1000 TFLOPS | 5033 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 838 TFLOPS | 5000 TFLOPS | 549 TFLOPS | 17500 TFLOPS | rtx4090=2.23×, h20_96gb=1.00×, b300_sxm=15.20×, b200_sxm=15.20×, rtx4090_48gb=2.23×, h800_sxm=6.69×, l20=1.61×, h200_sxm=6.68×, ascend_950pr=2.70×, mi308x=1.37×, rtx_pro_6000=3.38×, mi355x=17.00×, h100_sxm=6.68×, gb300=16.89×, rtx5090=2.83×, gb200=16.89×, rtx_pro_5000=1.85×, vera_rubin=59.12× |
| FP4 TFLOPS | — | — | — | 13125 TFLOPS | 9000 TFLOPS | — | — | — | — | 1600 TFLOPS | — | 2000 TFLOPS | 10066 TFLOPS | — | 15000 TFLOPS | 1678 TFLOPS | 10000 TFLOPS | 1098 TFLOPS | 50000 TFLOPS | rtx4090=—, h20_96gb=—, b300_sxm=—, b200_sxm=—, rtx4090_48gb=—, h800_sxm=—, l20=—, h200_sxm=—, ascend_950pr=—, mi308x=—, rtx_pro_6000=—, mi355x=—, h100_sxm=—, gb300=—, rtx5090=—, gb200=—, rtx_pro_5000=—, vera_rubin=— |
| TDP | 400 W | 450 W | 500 W | 1400 W | 1000 W | 450 W | 700 W | 275 W | 700 W | 600 W | 650 W | 600 W | 750 W | 700 W | 1400 W | 575 W | 1200 W | 250 W | 1600 W | rtx4090=1.12×, h20_96gb=1.25×, b300_sxm=3.50×, b200_sxm=2.50×, rtx4090_48gb=1.12×, h800_sxm=1.75×, l20=0.69×, h200_sxm=1.75×, ascend_950pr=1.50×, mi308x=1.62×, rtx_pro_6000=1.50×, mi355x=1.88×, h100_sxm=1.75×, gb300=3.50×, rtx5090=1.44×, gb200=3.00×, rtx_pro_5000=0.62×, vera_rubin=4.00× |
| SM 架构版本 | 90 | 89 | 90 | 103 | 100 | 89 | 90 | 89 | 90 | 0 | 0 | 100 | 0 | 90 | 103 | 100 | 100 | 100 | 110 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 28 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 28 GB/s | 200 GB/s | 25 GB/s | 450 GB/s | 150 GB/s | 448 GB/s | 48 GB/s | 538 GB/s | 450 GB/s | 900 GB/s | 48 GB/s | 900 GB/s | 48 GB/s | 1800 GB/s | rtx4090=0.06×, h20_96gb=1.00×, b300_sxm=2.00×, b200_sxm=2.00×, rtx4090_48gb=0.06×, h800_sxm=0.44×, l20=0.06×, h200_sxm=1.00×, ascend_950pr=0.33×, mi308x=1.00×, rtx_pro_6000=0.11×, mi355x=1.19×, h100_sxm=1.00×, gb300=2.00×, rtx5090=0.11×, gb200=2.00×, rtx_pro_5000=0.11×, vera_rubin=4.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 1800 GB/s | rtx4090=1.00×, h20_96gb=1.00×, b300_sxm=2.00×, b200_sxm=2.00×, rtx4090_48gb=1.00×, h800_sxm=1.00×, l20=1.00×, h200_sxm=1.00×, ascend_950pr=1.00×, mi308x=1.00×, rtx_pro_6000=1.00×, mi355x=1.00×, h100_sxm=1.00×, gb300=18.00×, rtx5090=1.00×, gb200=18.00×, rtx_pro_5000=1.00×, vera_rubin=36.00× |
| 互联拓扑 | nvswitch | pcie | nvswitch | nvswitch | nvswitch | pcie | nvswitch | pcie | nvswitch | fullmesh | fullmesh | pcie | fullmesh | nvswitch | nvswitch | pcie | nvswitch | pcie | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | rtx4090=0.50×, h20_96gb=1.00×, b300_sxm=2.00×, b200_sxm=2.00×, rtx4090_48gb=0.50×, h800_sxm=1.00×, l20=0.50×, h200_sxm=1.00×, ascend_950pr=1.00×, mi308x=1.00×, rtx_pro_6000=1.00×, mi355x=1.00×, h100_sxm=1.00×, gb300=1.00×, rtx5090=1.00×, gb200=1.00×, rtx_pro_5000=1.00×, vera_rubin=2.00× |

## 端到端对比

| 指标 | h20 | rtx4090 | h20_96gb | b300_sxm | b200_sxm | rtx4090_48gb | h800_sxm | l20 | h200_sxm | ascend_950pr | mi308x | rtx_pro_6000 | mi355x | h100_sxm | gb300 | rtx5090 | gb200 | rtx_pro_5000 | vera_rubin | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| 单 decode step 延时(= TPOT) | 9.416 ms | 38.298 ms | 9.416 ms | 2.855 ms | 2.855 ms | 38.298 ms | 11.524 ms | 44.681 ms | 8.043 ms | 14.277 ms | 7.284 ms | 14.304 ms | 2.855 ms | 11.524 ms | 2.855 ms | 12.691 ms | 2.855 ms | 16.997 ms | 1.038 ms | rtx4090=4.07×, h20_96gb=1.00×, b300_sxm=0.30×, b200_sxm=0.30×, rtx4090_48gb=4.07×, h800_sxm=1.22×, l20=4.75×, h200_sxm=0.85×, ascend_950pr=1.52×, mi308x=0.77×, rtx_pro_6000=1.52×, mi355x=0.30×, h100_sxm=1.22×, gb300=0.30×, rtx5090=1.35×, gb200=0.30×, rtx_pro_5000=1.81×, vera_rubin=0.11×  (越低越好) |
| tokens/s/gpu | 106.206 | 26.111 | 106.206 | 350.209 | 350.209 | 26.111 | 86.778 | 22.381 | 124.339 | 70.042 | 137.291 | 69.910 | 350.209 | 86.778 | 350.209 | 78.797 | 350.209 | 58.835 | 963.075 | rtx4090=0.25×, h20_96gb=1.00×, b300_sxm=3.30×, b200_sxm=3.30×, rtx4090_48gb=0.25×, h800_sxm=0.82×, l20=0.21×, h200_sxm=1.17×, ascend_950pr=0.66×, mi308x=1.29×, rtx_pro_6000=0.66×, mi355x=3.30×, h100_sxm=0.82×, gb300=3.30×, rtx5090=0.74×, gb200=3.30×, rtx_pro_5000=0.55×, vera_rubin=9.07×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.485 ms | 0.217 ms | 0.485 ms | 0.021 ms | 0.024 ms | 0.217 ms | 0.073 ms | 0.300 ms | 0.073 ms | 0.129 ms | 0.354 ms | 0.110 ms | 0.021 ms | 0.073 ms | 0.019 ms | 0.127 ms | 0.021 ms | 0.194 ms | 0.005 ms | rtx4090=0.45×, h20_96gb=1.00×, b300_sxm=0.04×, b200_sxm=0.05×, rtx4090_48gb=0.45×, h800_sxm=0.15×, l20=0.62×, h200_sxm=0.15×, ascend_950pr=0.27×, mi308x=0.73×, rtx_pro_6000=0.23×, mi355x=0.04×, h100_sxm=0.15×, gb300=0.04×, rtx5090=0.26×, gb200=0.04×, rtx_pro_5000=0.40×, vera_rubin=0.01×  (越低越好) |
| Σ sol_mem(SDK 口径) | 9.416 ms | 38.298 ms | 9.416 ms | 2.855 ms | 2.855 ms | 38.298 ms | 11.524 ms | 44.681 ms | 8.043 ms | 14.277 ms | 7.284 ms | 14.304 ms | 2.855 ms | 11.524 ms | 2.855 ms | 12.691 ms | 2.855 ms | 16.997 ms | 1.038 ms | rtx4090=4.07×, h20_96gb=1.00×, b300_sxm=0.30×, b200_sxm=0.30×, rtx4090_48gb=4.07×, h800_sxm=1.22×, l20=4.75×, h200_sxm=0.85×, ascend_950pr=1.52×, mi308x=0.77×, rtx_pro_6000=1.52×, mi355x=0.30×, h100_sxm=1.22×, gb300=0.30×, rtx5090=1.35×, gb200=0.30×, rtx_pro_5000=1.81×, vera_rubin=0.11×  (越低越好) |
| MFU | 5.15 % | 0.57 % | 5.15 % | 0.74 % | 0.83 % | 0.57 % | 0.63 % | 0.67 % | 0.90 % | 0.91 % | 4.86 % | 0.77 % | 0.74 % | 0.63 % | 0.66 % | 1.00 % | 0.75 % | 1.14 % | 0.52 % | rtx4090=0.11×, h20_96gb=1.00×, b300_sxm=0.14×, b200_sxm=0.16×, rtx4090_48gb=0.11×, h800_sxm=0.12×, l20=0.13×, h200_sxm=0.18×, ascend_950pr=0.18×, mi308x=0.94×, rtx_pro_6000=0.15×, mi355x=0.14×, h100_sxm=0.12×, gb300=0.13×, rtx5090=0.19×, gb200=0.14×, rtx_pro_5000=0.22×, vera_rubin=0.10×  (越高越好) |
| MBU | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | rtx4090=1.00×, h20_96gb=1.00×, b300_sxm=1.00×, b200_sxm=1.00×, rtx4090_48gb=1.00×, h800_sxm=1.00×, l20=1.00×, h200_sxm=1.00×, ascend_950pr=1.00×, mi308x=1.00×, rtx_pro_6000=1.00×, mi355x=1.00×, h100_sxm=1.00×, gb300=1.00×, rtx5090=1.00×, gb200=1.00×, rtx_pro_5000=1.00×, vera_rubin=1.00×  (越高越好) |
| 显存合计 / 容量 | 714.6 / 141 GiB (❌ OOM) | 714.6 / 24 GiB (❌ OOM) | 714.6 / 96 GiB (❌ OOM) | 406.3 / 288 GiB (❌ OOM) | 406.3 / 180 GiB (❌ OOM) | 714.6 / 48 GiB (❌ OOM) | 714.6 / 80 GiB (❌ OOM) | 714.6 / 48 GiB (❌ OOM) | 714.6 / 141 GiB (❌ OOM) | 406.3 / 128 GiB (❌ OOM) | 714.6 / 192 GiB (❌ OOM) | 406.3 / 96 GiB (❌ OOM) | 406.3 / 288 GiB (❌ OOM) | 714.6 / 80 GiB (❌ OOM) | 406.3 / 278 GiB (❌ OOM) | 406.3 / 32 GiB (❌ OOM) | 406.3 / 185 GiB (❌ OOM) | 406.3 / 72 GiB (❌ OOM) | 406.3 / 288 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | h20 | rtx4090 | h20_96gb | b300_sxm | b200_sxm | rtx4090_48gb | h800_sxm | l20 | h200_sxm | ascend_950pr | mi308x | rtx_pro_6000 | mi355x | h100_sxm | gb300 | rtx5090 | gb200 | rtx_pro_5000 | vera_rubin | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 5.748 ms | 23.380 ms | 5.748 ms | 1.657 ms | 1.657 ms | 23.380 ms | 7.035 ms | 27.276 ms | 4.910 ms | 8.285 ms | 4.447 ms | 8.301 ms | 1.657 ms | 7.035 ms | 1.657 ms | 7.365 ms | 1.657 ms | 9.863 ms | 0.603 ms | +17.632 ms | 4.07× |
| Attention | 3.141 ms | 12.778 ms | 3.141 ms | 0.929 ms | 0.929 ms | 12.778 ms | 3.845 ms | 14.907 ms | 2.683 ms | 4.644 ms | 2.430 ms | 4.652 ms | 0.929 ms | 3.845 ms | 0.929 ms | 4.128 ms | 0.929 ms | 5.528 ms | 0.338 ms | +9.636 ms | 4.07× |
| GEMM | 0.524 ms | 2.133 ms | 0.524 ms | 0.269 ms | 0.269 ms | 2.133 ms | 0.642 ms | 2.488 ms | 0.448 ms | 1.344 ms | 0.406 ms | 1.346 ms | 0.269 ms | 0.642 ms | 0.269 ms | 1.194 ms | 0.269 ms | 1.600 ms | 0.098 ms | +1.608 ms | 4.07× |
| Elementwise / Norm | 0.002 ms | 0.008 ms | 0.002 ms | 0.001 ms | 0.001 ms | 0.008 ms | 0.002 ms | 0.009 ms | 0.002 ms | 0.005 ms | 0.001 ms | 0.005 ms | 0.001 ms | 0.002 ms | 0.001 ms | 0.004 ms | 0.001 ms | 0.006 ms | 0.000 ms | +0.006 ms | 4.07× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`rtx4090` 单卡吞吐(tokens/s/gpu)= **26.1**,`h20` = **106.2**,后者高 **4.07×**。问:为什么 `rtx4090` 吞吐更低?

### 第一步:`rtx4090` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `rtx4090` 的 TPOT?

| 算子大类 | `rtx4090` ms(占比) | `h20` ms(占比) |
|---|---|---|
| MoE 计算 | 23.380  (61.0%) | 5.748  (61.0%) |
| Attention | 12.778  (33.4%) | 3.141  (33.4%) |
| GEMM | 2.133  (5.6%) | 0.524  (5.6%) |

### 第三步:根因 —— 哪个硬件轴让 `rtx4090` 受限?

- **MoE 计算**(`rtx4090` 耗 **23.38 ms**,占 61%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `rtx4090` 此轴 = 4.100e+12,`h20` = 1.008e+12(差 **0.25×**)。  若 `rtx4090` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 95.10 ms(省 -71.72 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`rtx4090` 耗 **12.78 ms**,占 33%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `rtx4090` 此轴 = 4.100e+12,`h20` = 1.008e+12(差 **0.25×**)。  若 `rtx4090` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 51.97 ms(省 -39.20 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`rtx4090` 耗 **2.13 ms**,占 6%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `rtx4090` 此轴 = 4.100e+12,`h20` = 1.008e+12(差 **0.25×**)。  若 `rtx4090` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 8.68 ms(省 -6.54 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **9.416 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.416 ms |
| TPOT(decode 平均每 token) | 9.416 ms |
| tokens/s/gpu | 106.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.485 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.416 ms |
| MFU(Σ sol_math / 每步实测) | 5.15% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **714.62** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.748 | 61.0% | 7 |
| Attention | 3.141 | 33.4% | 7 |
| GEMM | 0.524 | 5.6% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **9.416** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `148,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| 单 decode step 延时(= TPOT) | **38.298 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.298 ms |
| TPOT(decode 平均每 token) | 38.298 ms |
| tokens/s/gpu | 26.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.217 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.298 ms |
| MFU(Σ sol_math / 每步实测) | 0.57% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **714.62** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 23.380 | 61.0% | 7 |
| Attention | 12.778 | 33.4% | 7 |
| GEMM | 2.133 | 5.6% | 28 |
| Elementwise / Norm | 0.008 | 0.0% | 28 |
| **合计** | **38.298** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `330,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **9.416 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.416 ms |
| TPOT(decode 平均每 token) | 9.416 ms |
| tokens/s/gpu | 106.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.485 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.416 ms |
| MFU(Σ sol_math / 每步实测) | 5.15% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **714.62** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.748 | 61.0% | 7 |
| Attention | 3.141 | 33.4% | 7 |
| GEMM | 0.524 | 5.6% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **9.416** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `148,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **2.855 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 2.855 ms |
| TPOT(decode 平均每 token) | 2.855 ms |
| tokens/s/gpu | 350.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.021 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.855 ms |
| MFU(Σ sol_math / 每步实测) | 0.74% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1.657 | 58.0% | 7 |
| Attention | 0.929 | 32.5% | 7 |
| GEMM | 0.269 | 9.4% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **2.855** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `13,125,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `2,250,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **2.855 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 2.855 ms |
| TPOT(decode 平均每 token) | 2.855 ms |
| tokens/s/gpu | 350.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.024 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.855 ms |
| MFU(Σ sol_math / 每步实测) | 0.83% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 180.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1.657 | 58.0% | 7 |
| Attention | 0.929 | 32.5% | 7 |
| GEMM | 0.269 | 9.4% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **2.855** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `9,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `2,250,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **38.298 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.298 ms |
| TPOT(decode 平均每 token) | 38.298 ms |
| tokens/s/gpu | 26.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.217 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.298 ms |
| MFU(Σ sol_math / 每步实测) | 0.57% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **714.62** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 23.380 | 61.0% | 7 |
| Attention | 12.778 | 33.4% | 7 |
| GEMM | 2.133 | 5.6% | 28 |
| Elementwise / Norm | 0.008 | 0.0% | 28 |
| **合计** | **38.298** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `330,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **11.524 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.524 ms |
| TPOT(decode 平均每 token) | 11.524 ms |
| tokens/s/gpu | 86.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.073 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.524 ms |
| MFU(Σ sol_math / 每步实测) | 0.63% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **714.62** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.035 | 61.0% | 7 |
| Attention | 3.845 | 33.4% | 7 |
| GEMM | 0.642 | 5.6% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **11.524** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,979,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,979,000,000,000,000` |
| `attn_tc_flops` | `989,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **44.681 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 44.681 ms |
| TPOT(decode 平均每 token) | 44.681 ms |
| tokens/s/gpu | 22.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.300 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 44.681 ms |
| MFU(Σ sol_math / 每步实测) | 0.67% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **714.62** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 27.276 | 61.0% | 7 |
| Attention | 14.907 | 33.4% | 7 |
| GEMM | 2.488 | 5.6% | 28 |
| Elementwise / Norm | 0.009 | 0.0% | 28 |
| **合计** | **44.681** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `478,000,000,000,000` |
| `indexer_fp8_tc_flops` | `478,000,000,000,000` |
| `attn_tc_flops` | `239,000,000,000,000` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **8.043 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 8.043 ms |
| TPOT(decode 平均每 token) | 8.043 ms |
| tokens/s/gpu | 124.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.073 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8.043 ms |
| MFU(Σ sol_math / 每步实测) | 0.90% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **714.62** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 4.910 | 61.0% | 7 |
| Attention | 2.683 | 33.4% | 7 |
| GEMM | 0.448 | 5.6% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **8.043** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `989,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **14.277 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.277 ms |
| TPOT(decode 平均每 token) | 14.277 ms |
| tokens/s/gpu | 70.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.129 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.277 ms |
| MFU(Σ sol_math / 每步实测) | 0.91% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.285 | 58.0% | 7 |
| Attention | 4.644 | 32.5% | 7 |
| GEMM | 1.344 | 9.4% | 28 |
| Elementwise / Norm | 0.005 | 0.0% | 28 |
| **合计** | **14.277** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,600,000,000,000,000` |
| `indexer_fp8_tc_flops` | `800,000,000,000,000` |
| `attn_tc_flops` | `425,000,000,000,000` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **7.284 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 7.284 ms |
| TPOT(decode 平均每 token) | 7.284 ms |
| tokens/s/gpu | 137.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.354 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.284 ms |
| MFU(Σ sol_math / 每步实测) | 4.86% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **714.62** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 4.447 | 61.0% | 7 |
| Attention | 2.430 | 33.4% | 7 |
| GEMM | 0.406 | 5.6% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **7.284** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `406,000,000,000,000` |
| `indexer_fp8_tc_flops` | `406,000,000,000,000` |
| `attn_tc_flops` | `203,000,000,000,000` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **14.304 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.304 ms |
| TPOT(decode 平均每 token) | 14.304 ms |
| tokens/s/gpu | 69.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.110 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.304 ms |
| MFU(Σ sol_math / 每步实测) | 0.77% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.301 | 58.0% | 7 |
| Attention | 4.652 | 32.5% | 7 |
| GEMM | 1.346 | 9.4% | 28 |
| Elementwise / Norm | 0.005 | 0.0% | 28 |
| **合计** | **14.304** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `2,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,000,000,000,000,000` |
| `attn_tc_flops` | `468,000,000,000,000` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **2.855 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 2.855 ms |
| TPOT(decode 平均每 token) | 2.855 ms |
| tokens/s/gpu | 350.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.021 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.855 ms |
| MFU(Σ sol_math / 每步实测) | 0.74% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1.657 | 58.0% | 7 |
| Attention | 0.929 | 32.5% | 7 |
| GEMM | 0.269 | 9.4% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **2.855** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,066,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,033,000,000,000,000` |
| `attn_tc_flops` | `2,516,600,000,000,000` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **11.524 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.524 ms |
| TPOT(decode 平均每 token) | 11.524 ms |
| tokens/s/gpu | 86.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.073 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.524 ms |
| MFU(Σ sol_math / 每步实测) | 0.63% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **714.62** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.035 | 61.0% | 7 |
| Attention | 3.845 | 33.4% | 7 |
| GEMM | 0.642 | 5.6% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **11.524** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `989,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **2.855 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 2.855 ms |
| TPOT(decode 平均每 token) | 2.855 ms |
| tokens/s/gpu | 350.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.019 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.855 ms |
| MFU(Σ sol_math / 每步实测) | 0.66% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 277.5  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1.657 | 58.0% | 7 |
| Attention | 0.929 | 32.5% | 7 |
| GEMM | 0.269 | 9.4% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **2.855** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `15,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `2,500,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **12.691 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.691 ms |
| TPOT(decode 平均每 token) | 12.691 ms |
| tokens/s/gpu | 78.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.127 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.691 ms |
| MFU(Σ sol_math / 每步实测) | 1.00% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.365 | 58.0% | 7 |
| Attention | 4.128 | 32.5% | 7 |
| GEMM | 1.194 | 9.4% | 28 |
| Elementwise / Norm | 0.004 | 0.0% | 28 |
| **合计** | **12.691** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,678,000,000,000,000` |
| `indexer_fp8_tc_flops` | `838,000,000,000,000` |
| `attn_tc_flops` | `419,000,000,000,000` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **2.855 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 2.855 ms |
| TPOT(decode 平均每 token) | 2.855 ms |
| tokens/s/gpu | 350.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.021 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.855 ms |
| MFU(Σ sol_math / 每步实测) | 0.75% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 185.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1.657 | 58.0% | 7 |
| Attention | 0.929 | 32.5% | 7 |
| GEMM | 0.269 | 9.4% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **2.855** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `2,500,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **16.997 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.997 ms |
| TPOT(decode 平均每 token) | 16.997 ms |
| tokens/s/gpu | 58.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.194 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16.997 ms |
| MFU(Σ sol_math / 每步实测) | 1.14% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 9.863 | 58.0% | 7 |
| Attention | 5.528 | 32.5% | 7 |
| GEMM | 1.600 | 9.4% | 28 |
| Elementwise / Norm | 0.006 | 0.0% | 28 |
| **合计** | **16.997** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,098,000,000,000,000` |
| `indexer_fp8_tc_flops` | `549,000,000,000,000` |
| `attn_tc_flops` | `274,000,000,000,000` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`vera_rubin`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **1.038 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 1.038 ms |
| TPOT(decode 平均每 token) | 1.038 ms |
| tokens/s/gpu | 963.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.005 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1.038 ms |
| MFU(Σ sol_math / 每步实测) | 0.52% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 0.603 | 58.0% | 7 |
| Attention | 0.338 | 32.5% | 7 |
| GEMM | 0.098 | 9.4% | 28 |
| Elementwise / Norm | 0.000 | 0.0% | 28 |
| **合计** | **1.038** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `50,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `17,500,000,000,000,000` |
| `attn_tc_flops` | `8,750,000,000,000,000` |
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_float16` | `8,750,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | mi308x | h800_sxm | b200_sxm | gb200 | b300_sxm | gb300 | rtx4090_48gb | ascend_950pr | l20 | h20_96gb | mi355x | rtx_pro_6000 | h100_sxm | h200_sxm | vera_rubin | rtx5090 | rtx4090 | rtx_pro_5000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 192 GiB | 80 GiB | 180 GiB | 185 GiB | 288 GiB | 278 GiB | 48 GiB | 128 GiB | 48 GiB | 96 GiB | 288 GiB | 96 GiB | 80 GiB | 141 GiB | 288 GiB | 32 GiB | 24 GiB | 72 GiB | mi308x=1.36×, h800_sxm=0.57×, b200_sxm=1.28×, gb200=1.31×, b300_sxm=2.04×, gb300=1.97×, rtx4090_48gb=0.34×, ascend_950pr=0.91×, l20=0.34×, h20_96gb=0.68×, mi355x=2.04×, rtx_pro_6000=0.68×, h100_sxm=0.57×, h200_sxm=1.00×, vera_rubin=2.04×, rtx5090=0.23×, rtx4090=0.17×, rtx_pro_5000=0.51× |
| HBM 带宽 | 4.1 TB/s | 5.3 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 1.0 TB/s | 1.6 TB/s | 0.9 TB/s | 4.1 TB/s | 8.0 TB/s | 1.6 TB/s | 3.4 TB/s | 4.8 TB/s | 22.0 TB/s | 1.8 TB/s | 1.0 TB/s | 1.3 TB/s | mi308x=1.29×, h800_sxm=0.82×, b200_sxm=1.95×, gb200=1.95×, b300_sxm=1.95×, gb300=1.95×, rtx4090_48gb=0.25×, ascend_950pr=0.39×, l20=0.21×, h20_96gb=1.00×, mi355x=1.95×, rtx_pro_6000=0.39×, h100_sxm=0.82×, h200_sxm=1.17×, vera_rubin=5.37×, rtx5090=0.44×, rtx4090=0.25×, rtx_pro_5000=0.33× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 203 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 330 TFLOPS | 425 TFLOPS | 239 TFLOPS | 148 TFLOPS | 2517 TFLOPS | 468 TFLOPS | 989 TFLOPS | 989 TFLOPS | 8750 TFLOPS | 419 TFLOPS | 330 TFLOPS | 274 TFLOPS | mi308x=1.37×, h800_sxm=6.68×, b200_sxm=15.20×, gb200=16.89×, b300_sxm=15.20×, gb300=16.89×, rtx4090_48gb=2.23×, ascend_950pr=2.87×, l20=1.61×, h20_96gb=1.00×, mi355x=17.00×, rtx_pro_6000=3.16×, h100_sxm=6.68×, h200_sxm=6.68×, vera_rubin=59.12×, rtx5090=2.83×, rtx4090=2.23×, rtx_pro_5000=1.85× |
| FP8 TFLOPS | 296 TFLOPS | 406 TFLOPS | 1979 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 661 TFLOPS | 800 TFLOPS | 478 TFLOPS | 296 TFLOPS | 5033 TFLOPS | 1000 TFLOPS | 1978 TFLOPS | 1978 TFLOPS | 17500 TFLOPS | 838 TFLOPS | 661 TFLOPS | 549 TFLOPS | mi308x=1.37×, h800_sxm=6.69×, b200_sxm=15.20×, gb200=16.89×, b300_sxm=15.20×, gb300=16.89×, rtx4090_48gb=2.23×, ascend_950pr=2.70×, l20=1.61×, h20_96gb=1.00×, mi355x=17.00×, rtx_pro_6000=3.38×, h100_sxm=6.68×, h200_sxm=6.68×, vera_rubin=59.12×, rtx5090=2.83×, rtx4090=2.23×, rtx_pro_5000=1.85× |
| FP4 TFLOPS | — | — | — | 9000 TFLOPS | 10000 TFLOPS | 13125 TFLOPS | 15000 TFLOPS | — | 1600 TFLOPS | — | — | 10066 TFLOPS | 2000 TFLOPS | — | — | 50000 TFLOPS | 1678 TFLOPS | — | 1098 TFLOPS | mi308x=—, h800_sxm=—, b200_sxm=—, gb200=—, b300_sxm=—, gb300=—, rtx4090_48gb=—, ascend_950pr=—, l20=—, h20_96gb=—, mi355x=—, rtx_pro_6000=—, h100_sxm=—, h200_sxm=—, vera_rubin=—, rtx5090=—, rtx4090=—, rtx_pro_5000=— |
| TDP | 400 W | 650 W | 700 W | 1000 W | 1200 W | 1400 W | 1400 W | 450 W | 600 W | 275 W | 500 W | 750 W | 600 W | 700 W | 700 W | 1600 W | 575 W | 450 W | 250 W | mi308x=1.62×, h800_sxm=1.75×, b200_sxm=2.50×, gb200=3.00×, b300_sxm=3.50×, gb300=3.50×, rtx4090_48gb=1.12×, ascend_950pr=1.50×, l20=0.69×, h20_96gb=1.25×, mi355x=1.88×, rtx_pro_6000=1.50×, h100_sxm=1.75×, h200_sxm=1.75×, vera_rubin=4.00×, rtx5090=1.44×, rtx4090=1.12×, rtx_pro_5000=0.62× |
| SM 架构版本 | 90 | 0 | 90 | 100 | 100 | 103 | 103 | 89 | 0 | 89 | 90 | 0 | 100 | 90 | 90 | 110 | 100 | 89 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 448 GB/s | 200 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 28 GB/s | 150 GB/s | 25 GB/s | 450 GB/s | 538 GB/s | 48 GB/s | 450 GB/s | 450 GB/s | 1800 GB/s | 48 GB/s | 28 GB/s | 48 GB/s | mi308x=1.00×, h800_sxm=0.44×, b200_sxm=2.00×, gb200=2.00×, b300_sxm=2.00×, gb300=2.00×, rtx4090_48gb=0.06×, ascend_950pr=0.33×, l20=0.06×, h20_96gb=1.00×, mi355x=1.19×, rtx_pro_6000=0.11×, h100_sxm=1.00×, h200_sxm=1.00×, vera_rubin=4.00×, rtx5090=0.11×, rtx4090=0.06×, rtx_pro_5000=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | mi308x=1.00×, h800_sxm=1.00×, b200_sxm=2.00×, gb200=18.00×, b300_sxm=2.00×, gb300=18.00×, rtx4090_48gb=1.00×, ascend_950pr=1.00×, l20=1.00×, h20_96gb=1.00×, mi355x=1.00×, rtx_pro_6000=1.00×, h100_sxm=1.00×, h200_sxm=1.00×, vera_rubin=36.00×, rtx5090=1.00×, rtx4090=1.00×, rtx_pro_5000=1.00× |
| 互联拓扑 | nvswitch | fullmesh | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | fullmesh | pcie | nvswitch | fullmesh | pcie | nvswitch | nvswitch | nvswitch | pcie | pcie | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | mi308x=1.00×, h800_sxm=1.00×, b200_sxm=2.00×, gb200=1.00×, b300_sxm=2.00×, gb300=1.00×, rtx4090_48gb=0.50×, ascend_950pr=1.00×, l20=0.50×, h20_96gb=1.00×, mi355x=1.00×, rtx_pro_6000=1.00×, h100_sxm=1.00×, h200_sxm=1.00×, vera_rubin=2.00×, rtx5090=1.00×, rtx4090=0.50×, rtx_pro_5000=1.00× |

## 端到端对比

| 指标 | h20 | mi308x | h800_sxm | b200_sxm | gb200 | b300_sxm | gb300 | rtx4090_48gb | ascend_950pr | l20 | h20_96gb | mi355x | rtx_pro_6000 | h100_sxm | h200_sxm | vera_rubin | rtx5090 | rtx4090 | rtx_pro_5000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| 单 decode step 延时(= TPOT) | 9.496 ms | 7.346 ms | 11.622 ms | 2.897 ms | 2.897 ms | 2.897 ms | 2.897 ms | 38.625 ms | 14.483 ms | 45.062 ms | 9.496 ms | 2.897 ms | 14.510 ms | 11.622 ms | 8.111 ms | 1.053 ms | 12.874 ms | 38.625 ms | 17.242 ms | mi308x=0.77×, h800_sxm=1.22×, b200_sxm=0.31×, gb200=0.31×, b300_sxm=0.31×, gb300=0.31×, rtx4090_48gb=4.07×, ascend_950pr=1.53×, l20=4.75×, h20_96gb=1.00×, mi355x=0.31×, rtx_pro_6000=1.53×, h100_sxm=1.22×, h200_sxm=0.85×, vera_rubin=0.11×, rtx5090=1.36×, rtx4090=4.07×, rtx_pro_5000=1.82×  (越低越好) |
| tokens/s/gpu | 105.308 | 136.129 | 86.044 | 345.230 | 345.230 | 345.230 | 345.230 | 25.890 | 69.046 | 22.192 | 105.308 | 345.230 | 68.917 | 86.044 | 123.287 | 949.382 | 77.677 | 25.890 | 57.999 | mi308x=1.29×, h800_sxm=0.82×, b200_sxm=3.28×, gb200=3.28×, b300_sxm=3.28×, gb300=3.28×, rtx4090_48gb=0.25×, ascend_950pr=0.66×, l20=0.21×, h20_96gb=1.00×, mi355x=3.28×, rtx_pro_6000=0.65×, h100_sxm=0.82×, h200_sxm=1.17×, vera_rubin=9.02×, rtx5090=0.74×, rtx4090=0.25×, rtx_pro_5000=0.55×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.554 ms | 0.404 ms | 0.083 ms | 0.028 ms | 0.025 ms | 0.026 ms | 0.023 ms | 0.248 ms | 0.155 ms | 0.343 ms | 0.554 ms | 0.025 ms | 0.130 ms | 0.083 ms | 0.083 ms | 0.007 ms | 0.151 ms | 0.248 ms | 0.231 ms | mi308x=0.73×, h800_sxm=0.15×, b200_sxm=0.05×, gb200=0.05×, b300_sxm=0.05×, gb300=0.04×, rtx4090_48gb=0.45×, ascend_950pr=0.28×, l20=0.62×, h20_96gb=1.00×, mi355x=0.05×, rtx_pro_6000=0.23×, h100_sxm=0.15×, h200_sxm=0.15×, vera_rubin=0.01×, rtx5090=0.27×, rtx4090=0.45×, rtx_pro_5000=0.42×  (越低越好) |
| Σ sol_mem(SDK 口径) | 9.496 ms | 7.346 ms | 11.622 ms | 2.897 ms | 2.897 ms | 2.897 ms | 2.897 ms | 38.625 ms | 14.483 ms | 45.062 ms | 9.496 ms | 2.897 ms | 14.510 ms | 11.622 ms | 8.111 ms | 1.053 ms | 12.874 ms | 38.625 ms | 17.242 ms | mi308x=0.77×, h800_sxm=1.22×, b200_sxm=0.31×, gb200=0.31×, b300_sxm=0.31×, gb300=0.31×, rtx4090_48gb=4.07×, ascend_950pr=1.53×, l20=4.75×, h20_96gb=1.00×, mi355x=0.31×, rtx_pro_6000=1.53×, h100_sxm=1.22×, h200_sxm=0.85×, vera_rubin=0.11×, rtx5090=1.36×, rtx4090=4.07×, rtx_pro_5000=1.82×  (越低越好) |
| MFU | 5.84 % | 5.50 % | 0.71 % | 0.97 % | 0.88 % | 0.88 % | 0.79 % | 0.64 % | 1.07 % | 0.76 % | 5.84 % | 0.87 % | 0.90 % | 0.71 % | 1.02 % | 0.63 % | 1.18 % | 0.64 % | 1.34 % | mi308x=0.94×, h800_sxm=0.12×, b200_sxm=0.17×, gb200=0.15×, b300_sxm=0.15×, gb300=0.14×, rtx4090_48gb=0.11×, ascend_950pr=0.18×, l20=0.13×, h20_96gb=1.00×, mi355x=0.15×, rtx_pro_6000=0.15×, h100_sxm=0.12×, h200_sxm=0.18×, vera_rubin=0.11×, rtx5090=0.20×, rtx4090=0.11×, rtx_pro_5000=0.23×  (越高越好) |
| MBU | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | mi308x=1.00×, h800_sxm=1.00×, b200_sxm=1.00×, gb200=1.00×, b300_sxm=1.00×, gb300=1.00×, rtx4090_48gb=1.00×, ascend_950pr=1.00×, l20=1.00×, h20_96gb=1.00×, mi355x=1.00×, rtx_pro_6000=1.00×, h100_sxm=1.00×, h200_sxm=1.00×, vera_rubin=1.00×, rtx5090=1.00×, rtx4090=1.00×, rtx_pro_5000=1.00×  (越高越好) |
| 显存合计 / 容量 | 716.4 / 141 GiB (❌ OOM) | 716.4 / 192 GiB (❌ OOM) | 716.4 / 80 GiB (❌ OOM) | 408.1 / 180 GiB (❌ OOM) | 408.1 / 185 GiB (❌ OOM) | 408.1 / 288 GiB (❌ OOM) | 408.1 / 278 GiB (❌ OOM) | 716.4 / 48 GiB (❌ OOM) | 408.1 / 128 GiB (❌ OOM) | 716.4 / 48 GiB (❌ OOM) | 716.4 / 96 GiB (❌ OOM) | 408.1 / 288 GiB (❌ OOM) | 408.1 / 96 GiB (❌ OOM) | 716.4 / 80 GiB (❌ OOM) | 716.4 / 141 GiB (❌ OOM) | 408.1 / 288 GiB (❌ OOM) | 408.1 / 32 GiB (❌ OOM) | 716.4 / 24 GiB (❌ OOM) | 408.1 / 72 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | h20 | mi308x | h800_sxm | b200_sxm | gb200 | b300_sxm | gb300 | rtx4090_48gb | ascend_950pr | l20 | h20_96gb | mi355x | rtx_pro_6000 | h100_sxm | h200_sxm | vera_rubin | rtx5090 | rtx4090 | rtx_pro_5000 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 5.748 ms | 4.447 ms | 7.035 ms | 1.657 ms | 1.657 ms | 1.657 ms | 1.657 ms | 23.380 ms | 8.285 ms | 27.276 ms | 5.748 ms | 1.657 ms | 8.301 ms | 7.035 ms | 4.910 ms | 0.603 ms | 7.365 ms | 23.380 ms | 9.863 ms | -1.301 ms | 0.77× |
| Attention | 3.222 ms | 2.492 ms | 3.943 ms | 0.970 ms | 0.970 ms | 0.970 ms | 0.970 ms | 13.105 ms | 4.850 ms | 15.289 ms | 3.222 ms | 0.970 ms | 4.859 ms | 3.943 ms | 2.752 ms | 0.353 ms | 4.311 ms | 13.105 ms | 5.773 ms | -0.729 ms | 0.77× |
| GEMM | 0.524 ms | 0.406 ms | 0.642 ms | 0.269 ms | 0.269 ms | 0.269 ms | 0.269 ms | 2.133 ms | 1.344 ms | 2.488 ms | 0.524 ms | 0.269 ms | 1.346 ms | 0.642 ms | 0.448 ms | 0.098 ms | 1.194 ms | 2.133 ms | 1.600 ms | -0.119 ms | 0.77× |
| Elementwise / Norm | 0.002 ms | 0.001 ms | 0.002 ms | 0.001 ms | 0.001 ms | 0.001 ms | 0.001 ms | 0.008 ms | 0.005 ms | 0.009 ms | 0.002 ms | 0.001 ms | 0.005 ms | 0.002 ms | 0.002 ms | 0.000 ms | 0.004 ms | 0.008 ms | 0.006 ms | -0.000 ms | 0.77× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **105.3**,`mi308x` = **136.1**,后者高 **1.29×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `mi308x` ms(占比) |
|---|---|---|
| MoE 计算 | 5.748  (60.5%) | 4.447  (60.5%) |
| Attention | 3.222  (33.9%) | 2.492  (33.9%) |
| GEMM | 0.524  (5.5%) | 0.406  (5.5%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **5.75 ms**,占 61%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`mi308x` = 5.300e+12(差 **1.29×**)。  若 `h20` 拥有 `mi308x` 的 mem_bw,这段延时会降到 ≈ 4.45 ms(省 1.30 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **3.22 ms**,占 34%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`mi308x` = 5.300e+12(差 **1.29×**)。  若 `h20` 拥有 `mi308x` 的 mem_bw,这段延时会降到 ≈ 2.49 ms(省 0.73 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **0.52 ms**,占 6%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`mi308x` = 5.300e+12(差 **1.29×**)。  若 `h20` 拥有 `mi308x` 的 mem_bw,这段延时会降到 ≈ 0.41 ms(省 0.12 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **9.496 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.496 ms |
| TPOT(decode 平均每 token) | 9.496 ms |
| tokens/s/gpu | 105.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.554 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.496 ms |
| MFU(Σ sol_math / 每步实测) | 5.84% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **716.42** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.748 | 60.5% | 7 |
| Attention | 3.222 | 33.9% | 7 |
| GEMM | 0.524 | 5.5% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **9.496** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `148,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **7.346 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 7.346 ms |
| TPOT(decode 平均每 token) | 7.346 ms |
| tokens/s/gpu | 136.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.404 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.346 ms |
| MFU(Σ sol_math / 每步实测) | 5.50% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **716.42** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 4.447 | 60.5% | 7 |
| Attention | 2.492 | 33.9% | 7 |
| GEMM | 0.406 | 5.5% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **7.346** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `406,000,000,000,000` |
| `indexer_fp8_tc_flops` | `406,000,000,000,000` |
| `attn_tc_flops` | `203,000,000,000,000` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **11.622 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.622 ms |
| TPOT(decode 平均每 token) | 11.622 ms |
| tokens/s/gpu | 86.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.083 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.622 ms |
| MFU(Σ sol_math / 每步实测) | 0.71% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **716.42** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.035 | 60.5% | 7 |
| Attention | 3.943 | 33.9% | 7 |
| GEMM | 0.642 | 5.5% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **11.622** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,979,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,979,000,000,000,000` |
| `attn_tc_flops` | `989,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **2.897 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 2.897 ms |
| TPOT(decode 平均每 token) | 2.897 ms |
| tokens/s/gpu | 345.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.028 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.897 ms |
| MFU(Σ sol_math / 每步实测) | 0.97% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 180.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1.657 | 57.2% | 7 |
| Attention | 0.970 | 33.5% | 7 |
| GEMM | 0.269 | 9.3% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **2.897** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `9,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `2,250,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **2.897 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 2.897 ms |
| TPOT(decode 平均每 token) | 2.897 ms |
| tokens/s/gpu | 345.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.025 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.897 ms |
| MFU(Σ sol_math / 每步实测) | 0.88% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 185.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1.657 | 57.2% | 7 |
| Attention | 0.970 | 33.5% | 7 |
| GEMM | 0.269 | 9.3% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **2.897** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `2,500,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **2.897 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 2.897 ms |
| TPOT(decode 平均每 token) | 2.897 ms |
| tokens/s/gpu | 345.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.026 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.897 ms |
| MFU(Σ sol_math / 每步实测) | 0.88% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1.657 | 57.2% | 7 |
| Attention | 0.970 | 33.5% | 7 |
| GEMM | 0.269 | 9.3% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **2.897** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `13,125,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `2,250,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **2.897 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 2.897 ms |
| TPOT(decode 平均每 token) | 2.897 ms |
| tokens/s/gpu | 345.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.023 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.897 ms |
| MFU(Σ sol_math / 每步实测) | 0.79% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 277.5  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1.657 | 57.2% | 7 |
| Attention | 0.970 | 33.5% | 7 |
| GEMM | 0.269 | 9.3% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **2.897** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `15,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `2,500,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| 单 decode step 延时(= TPOT) | **38.625 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.625 ms |
| TPOT(decode 平均每 token) | 38.625 ms |
| tokens/s/gpu | 25.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.248 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.625 ms |
| MFU(Σ sol_math / 每步实测) | 0.64% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **716.42** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 23.380 | 60.5% | 7 |
| Attention | 13.105 | 33.9% | 7 |
| GEMM | 2.133 | 5.5% | 28 |
| Elementwise / Norm | 0.008 | 0.0% | 28 |
| **合计** | **38.625** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `330,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **14.483 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.483 ms |
| TPOT(decode 平均每 token) | 14.483 ms |
| tokens/s/gpu | 69.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.155 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.483 ms |
| MFU(Σ sol_math / 每步实测) | 1.07% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.285 | 57.2% | 7 |
| Attention | 4.850 | 33.5% | 7 |
| GEMM | 1.344 | 9.3% | 28 |
| Elementwise / Norm | 0.005 | 0.0% | 28 |
| **合计** | **14.483** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,600,000,000,000,000` |
| `indexer_fp8_tc_flops` | `800,000,000,000,000` |
| `attn_tc_flops` | `425,000,000,000,000` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| 单 decode step 延时(= TPOT) | **45.062 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 45.062 ms |
| TPOT(decode 平均每 token) | 45.062 ms |
| tokens/s/gpu | 22.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.343 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 45.062 ms |
| MFU(Σ sol_math / 每步实测) | 0.76% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **716.42** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 27.276 | 60.5% | 7 |
| Attention | 15.289 | 33.9% | 7 |
| GEMM | 2.488 | 5.5% | 28 |
| Elementwise / Norm | 0.009 | 0.0% | 28 |
| **合计** | **45.062** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `478,000,000,000,000` |
| `indexer_fp8_tc_flops` | `478,000,000,000,000` |
| `attn_tc_flops` | `239,000,000,000,000` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **9.496 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.496 ms |
| TPOT(decode 平均每 token) | 9.496 ms |
| tokens/s/gpu | 105.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.554 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.496 ms |
| MFU(Σ sol_math / 每步实测) | 5.84% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **716.42** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.748 | 60.5% | 7 |
| Attention | 3.222 | 33.9% | 7 |
| GEMM | 0.524 | 5.5% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **9.496** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `148,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **2.897 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 2.897 ms |
| TPOT(decode 平均每 token) | 2.897 ms |
| tokens/s/gpu | 345.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.025 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.897 ms |
| MFU(Σ sol_math / 每步实测) | 0.87% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1.657 | 57.2% | 7 |
| Attention | 0.970 | 33.5% | 7 |
| GEMM | 0.269 | 9.3% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 28 |
| **合计** | **2.897** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,066,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,033,000,000,000,000` |
| `attn_tc_flops` | `2,516,600,000,000,000` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **14.510 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.510 ms |
| TPOT(decode 平均每 token) | 14.510 ms |
| tokens/s/gpu | 68.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.130 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.510 ms |
| MFU(Σ sol_math / 每步实测) | 0.90% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.301 | 57.2% | 7 |
| Attention | 4.859 | 33.5% | 7 |
| GEMM | 1.346 | 9.3% | 28 |
| Elementwise / Norm | 0.005 | 0.0% | 28 |
| **合计** | **14.510** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `2,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,000,000,000,000,000` |
| `attn_tc_flops` | `468,000,000,000,000` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **11.622 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.622 ms |
| TPOT(decode 平均每 token) | 11.622 ms |
| tokens/s/gpu | 86.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.083 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.622 ms |
| MFU(Σ sol_math / 每步实测) | 0.71% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **716.42** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.035 | 60.5% | 7 |
| Attention | 3.943 | 33.9% | 7 |
| GEMM | 0.642 | 5.5% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **11.622** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `989,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **8.111 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 8.111 ms |
| TPOT(decode 平均每 token) | 8.111 ms |
| tokens/s/gpu | 123.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.083 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8.111 ms |
| MFU(Σ sol_math / 每步实测) | 1.02% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **716.42** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 4.910 | 60.5% | 7 |
| Attention | 2.752 | 33.9% | 7 |
| GEMM | 0.448 | 5.5% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **8.111** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `989,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`vera_rubin`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **1.053 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 1.053 ms |
| TPOT(decode 平均每 token) | 1.053 ms |
| tokens/s/gpu | 949.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.007 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1.053 ms |
| MFU(Σ sol_math / 每步实测) | 0.63% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 0.603 | 57.2% | 7 |
| Attention | 0.353 | 33.5% | 7 |
| GEMM | 0.098 | 9.3% | 28 |
| Elementwise / Norm | 0.000 | 0.0% | 28 |
| **合计** | **1.053** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `50,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `17,500,000,000,000,000` |
| `attn_tc_flops` | `8,750,000,000,000,000` |
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_float16` | `8,750,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| 单 decode step 延时(= TPOT) | **12.874 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.874 ms |
| TPOT(decode 平均每 token) | 12.874 ms |
| tokens/s/gpu | 77.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.151 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.874 ms |
| MFU(Σ sol_math / 每步实测) | 1.18% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.365 | 57.2% | 7 |
| Attention | 4.311 | 33.5% | 7 |
| GEMM | 1.194 | 9.3% | 28 |
| Elementwise / Norm | 0.004 | 0.0% | 28 |
| **合计** | **12.874** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,678,000,000,000,000` |
| `indexer_fp8_tc_flops` | `838,000,000,000,000` |
| `attn_tc_flops` | `419,000,000,000,000` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| 单 decode step 延时(= TPOT) | **38.625 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 38.625 ms |
| TPOT(decode 平均每 token) | 38.625 ms |
| tokens/s/gpu | 25.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.248 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.625 ms |
| MFU(Σ sol_math / 每步实测) | 0.64% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **716.42** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 23.380 | 60.5% | 7 |
| Attention | 13.105 | 33.9% | 7 |
| GEMM | 2.133 | 5.5% | 28 |
| Elementwise / Norm | 0.008 | 0.0% | 28 |
| **合计** | **38.625** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `330,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **17.242 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 17.242 ms |
| TPOT(decode 平均每 token) | 17.242 ms |
| tokens/s/gpu | 58.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.231 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 17.242 ms |
| MFU(Σ sol_math / 每步实测) | 1.34% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 9.863 | 57.2% | 7 |
| Attention | 5.773 | 33.5% | 7 |
| GEMM | 1.600 | 9.3% | 28 |
| Elementwise / Norm | 0.006 | 0.0% | 28 |
| **合计** | **17.242** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,098,000,000,000,000` |
| `indexer_fp8_tc_flops` | `549,000,000,000,000` |
| `attn_tc_flops` | `274,000,000,000,000` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20_96gb | h20 | gb300 | b300_sxm | l20 | mi308x | h100_sxm | gb200 | h200_sxm | ascend_950pr | mi355x | rtx5090 | rtx4090_48gb | h800_sxm | rtx4090 | b200_sxm | vera_rubin | rtx_pro_6000 | rtx_pro_5000 | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 141 GiB | 278 GiB | 288 GiB | 48 GiB | 192 GiB | 80 GiB | 185 GiB | 141 GiB | 128 GiB | 288 GiB | 32 GiB | 48 GiB | 80 GiB | 24 GiB | 180 GiB | 288 GiB | 96 GiB | 72 GiB | h20=1.47×, gb300=2.89×, b300_sxm=3.00×, l20=0.50×, mi308x=2.00×, h100_sxm=0.83×, gb200=1.93×, h200_sxm=1.47×, ascend_950pr=1.33×, mi355x=3.00×, rtx5090=0.33×, rtx4090_48gb=0.50×, h800_sxm=0.83×, rtx4090=0.25×, b200_sxm=1.88×, vera_rubin=3.00×, rtx_pro_6000=1.00×, rtx_pro_5000=0.75× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 0.9 TB/s | 5.3 TB/s | 3.4 TB/s | 8.0 TB/s | 4.8 TB/s | 1.6 TB/s | 8.0 TB/s | 1.8 TB/s | 1.0 TB/s | 3.4 TB/s | 1.0 TB/s | 8.0 TB/s | 22.0 TB/s | 1.6 TB/s | 1.3 TB/s | h20=1.00×, gb300=1.95×, b300_sxm=1.95×, l20=0.21×, mi308x=1.29×, h100_sxm=0.82×, gb200=1.95×, h200_sxm=1.17×, ascend_950pr=0.39×, mi355x=1.95×, rtx5090=0.44×, rtx4090_48gb=0.25×, h800_sxm=0.82×, rtx4090=0.25×, b200_sxm=1.95×, vera_rubin=5.37×, rtx_pro_6000=0.39×, rtx_pro_5000=0.33× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 239 TFLOPS | 203 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 425 TFLOPS | 2517 TFLOPS | 419 TFLOPS | 330 TFLOPS | 989 TFLOPS | 330 TFLOPS | 2250 TFLOPS | 8750 TFLOPS | 468 TFLOPS | 274 TFLOPS | h20=1.00×, gb300=16.89×, b300_sxm=15.20×, l20=1.61×, mi308x=1.37×, h100_sxm=6.68×, gb200=16.89×, h200_sxm=6.68×, ascend_950pr=2.87×, mi355x=17.00×, rtx5090=2.83×, rtx4090_48gb=2.23×, h800_sxm=6.68×, rtx4090=2.23×, b200_sxm=15.20×, vera_rubin=59.12×, rtx_pro_6000=3.16×, rtx_pro_5000=1.85× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 478 TFLOPS | 406 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 5033 TFLOPS | 838 TFLOPS | 661 TFLOPS | 1979 TFLOPS | 661 TFLOPS | 4500 TFLOPS | 17500 TFLOPS | 1000 TFLOPS | 549 TFLOPS | h20=1.00×, gb300=16.89×, b300_sxm=15.20×, l20=1.61×, mi308x=1.37×, h100_sxm=6.68×, gb200=16.89×, h200_sxm=6.68×, ascend_950pr=2.70×, mi355x=17.00×, rtx5090=2.83×, rtx4090_48gb=2.23×, h800_sxm=6.69×, rtx4090=2.23×, b200_sxm=15.20×, vera_rubin=59.12×, rtx_pro_6000=3.38×, rtx_pro_5000=1.85× |
| FP4 TFLOPS | — | — | 15000 TFLOPS | 13125 TFLOPS | — | — | — | 10000 TFLOPS | — | 1600 TFLOPS | 10066 TFLOPS | 1678 TFLOPS | — | — | — | 9000 TFLOPS | 50000 TFLOPS | 2000 TFLOPS | 1098 TFLOPS | h20=—, gb300=—, b300_sxm=—, l20=—, mi308x=—, h100_sxm=—, gb200=—, h200_sxm=—, ascend_950pr=—, mi355x=—, rtx5090=—, rtx4090_48gb=—, h800_sxm=—, rtx4090=—, b200_sxm=—, vera_rubin=—, rtx_pro_6000=—, rtx_pro_5000=— |
| TDP | 500 W | 400 W | 1400 W | 1400 W | 275 W | 650 W | 700 W | 1200 W | 700 W | 600 W | 750 W | 575 W | 450 W | 700 W | 450 W | 1000 W | 1600 W | 600 W | 250 W | h20=0.80×, gb300=2.80×, b300_sxm=2.80×, l20=0.55×, mi308x=1.30×, h100_sxm=1.40×, gb200=2.40×, h200_sxm=1.40×, ascend_950pr=1.20×, mi355x=1.50×, rtx5090=1.15×, rtx4090_48gb=0.90×, h800_sxm=1.40×, rtx4090=0.90×, b200_sxm=2.00×, vera_rubin=3.20×, rtx_pro_6000=1.20×, rtx_pro_5000=0.50× |
| SM 架构版本 | 90 | 90 | 103 | 103 | 89 | 0 | 90 | 100 | 90 | 0 | 0 | 100 | 89 | 90 | 89 | 100 | 110 | 100 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 25 GB/s | 448 GB/s | 450 GB/s | 900 GB/s | 450 GB/s | 150 GB/s | 538 GB/s | 48 GB/s | 28 GB/s | 200 GB/s | 28 GB/s | 900 GB/s | 1800 GB/s | 48 GB/s | 48 GB/s | h20=1.00×, gb300=2.00×, b300_sxm=2.00×, l20=0.06×, mi308x=1.00×, h100_sxm=1.00×, gb200=2.00×, h200_sxm=1.00×, ascend_950pr=0.33×, mi355x=1.19×, rtx5090=0.11×, rtx4090_48gb=0.06×, h800_sxm=0.44×, rtx4090=0.06×, b200_sxm=2.00×, vera_rubin=4.00×, rtx_pro_6000=0.11×, rtx_pro_5000=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 900 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | h20=1.00×, gb300=18.00×, b300_sxm=2.00×, l20=1.00×, mi308x=1.00×, h100_sxm=1.00×, gb200=18.00×, h200_sxm=1.00×, ascend_950pr=1.00×, mi355x=1.00×, rtx5090=1.00×, rtx4090_48gb=1.00×, h800_sxm=1.00×, rtx4090=1.00×, b200_sxm=2.00×, vera_rubin=36.00×, rtx_pro_6000=1.00×, rtx_pro_5000=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | pcie | fullmesh | nvswitch | nvswitch | nvswitch | fullmesh | fullmesh | pcie | pcie | nvswitch | pcie | nvswitch | nvswitch | pcie | pcie | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | h20=1.00×, gb300=1.00×, b300_sxm=2.00×, l20=0.50×, mi308x=1.00×, h100_sxm=1.00×, gb200=1.00×, h200_sxm=1.00×, ascend_950pr=1.00×, mi355x=1.00×, rtx5090=1.00×, rtx4090_48gb=0.50×, h800_sxm=1.00×, rtx4090=0.50×, b200_sxm=2.00×, vera_rubin=2.00×, rtx_pro_6000=1.00×, rtx_pro_5000=1.00× |

## 端到端对比

| 指标 | h20_96gb | h20 | gb300 | b300_sxm | l20 | mi308x | h100_sxm | gb200 | h200_sxm | ascend_950pr | mi355x | rtx5090 | rtx4090_48gb | h800_sxm | rtx4090 | b200_sxm | vera_rubin | rtx_pro_6000 | rtx_pro_5000 | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| 单 decode step 延时(= TPOT) | 14.846 ms | 14.846 ms | 5.835 ms | 5.835 ms | 67.225 ms | 11.680 ms | 17.977 ms | 5.835 ms | 12.807 ms | 21.830 ms | 5.835 ms | 19.500 ms | 57.744 ms | 17.977 ms | 57.744 ms | 5.835 ms | 3.166 ms | 21.869 ms | 25.824 ms | h20=1.00×, gb300=0.39×, b300_sxm=0.39×, l20=4.53×, mi308x=0.79×, h100_sxm=1.21×, gb200=0.39×, h200_sxm=0.86×, ascend_950pr=1.47×, mi355x=0.39×, rtx5090=1.31×, rtx4090_48gb=3.89×, h800_sxm=1.21×, rtx4090=3.89×, b200_sxm=0.39×, vera_rubin=0.21×, rtx_pro_6000=1.47×, rtx_pro_5000=1.74×  (越低越好) |
| tokens/s/gpu | 67.358 | 67.358 | 171.387 | 171.387 | 14.875 | 85.620 | 55.627 | 171.387 | 78.085 | 45.809 | 171.387 | 51.282 | 17.318 | 55.627 | 17.318 | 171.387 | 315.856 | 45.726 | 38.724 | h20=1.00×, gb300=2.54×, b300_sxm=2.54×, l20=0.22×, mi308x=1.27×, h100_sxm=0.83×, gb200=2.54×, h200_sxm=1.16×, ascend_950pr=0.68×, mi355x=2.54×, rtx5090=0.76×, rtx4090_48gb=0.26×, h800_sxm=0.83×, rtx4090=0.26×, b200_sxm=2.54×, vera_rubin=4.69×, rtx_pro_6000=0.68×, rtx_pro_5000=0.57×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.425 ms | 0.425 ms | 0.015 ms | 0.017 ms | 0.263 ms | 0.310 ms | 0.064 ms | 0.018 ms | 0.064 ms | 0.107 ms | 0.018 ms | 0.106 ms | 0.190 ms | 0.064 ms | 0.190 ms | 0.020 ms | 0.004 ms | 0.092 ms | 0.161 ms | h20=1.00×, gb300=0.04×, b300_sxm=0.04×, l20=0.62×, mi308x=0.73×, h100_sxm=0.15×, gb200=0.04×, h200_sxm=0.15×, ascend_950pr=0.25×, mi355x=0.04×, rtx5090=0.25×, rtx4090_48gb=0.45×, h800_sxm=0.15×, rtx4090=0.45×, b200_sxm=0.05×, vera_rubin=0.01×, rtx_pro_6000=0.22×, rtx_pro_5000=0.38×  (越低越好) |
| Σ sol_mem(SDK 口径) | 9.345 ms | 9.345 ms | 2.819 ms | 2.819 ms | 44.347 ms | 7.229 ms | 11.438 ms | 2.819 ms | 7.982 ms | 14.097 ms | 2.819 ms | 12.531 ms | 38.012 ms | 11.438 ms | 38.012 ms | 2.819 ms | 1.025 ms | 14.124 ms | 16.782 ms | h20=1.00×, gb300=0.30×, b300_sxm=0.30×, l20=4.75×, mi308x=0.77×, h100_sxm=1.22×, gb200=0.30×, h200_sxm=0.85×, ascend_950pr=1.51×, mi355x=0.30×, rtx5090=1.34×, rtx4090_48gb=4.07×, h800_sxm=1.22×, rtx4090=4.07×, b200_sxm=0.30×, vera_rubin=0.11×, rtx_pro_6000=1.51×, rtx_pro_5000=1.80×  (越低越好) |
| MFU | 2.86 % | 2.86 % | 0.26 % | 0.29 % | 0.39 % | 2.65 % | 0.35 % | 0.30 % | 0.50 % | 0.49 % | 0.30 % | 0.54 % | 0.33 % | 0.35 % | 0.33 % | 0.34 % | 0.14 % | 0.42 % | 0.63 % | h20=1.00×, gb300=0.09×, b300_sxm=0.10×, l20=0.14×, mi308x=0.93×, h100_sxm=0.12×, gb200=0.11×, h200_sxm=0.17×, ascend_950pr=0.17×, mi355x=0.11×, rtx5090=0.19×, rtx4090_48gb=0.12×, h800_sxm=0.12×, rtx4090=0.12×, b200_sxm=0.12×, vera_rubin=0.05×, rtx_pro_6000=0.15×, rtx_pro_5000=0.22×  (越高越好) |
| MBU | 62.95 % | 62.95 % | 48.32 % | 48.32 % | 65.97 % | 61.90 % | 63.62 % | 48.32 % | 62.33 % | 64.58 % | 48.32 % | 64.26 % | 65.83 % | 63.62 % | 65.83 % | 48.32 % | 32.38 % | 64.58 % | 64.99 % | h20=1.00×, gb300=0.77×, b300_sxm=0.77×, l20=1.05×, mi308x=0.98×, h100_sxm=1.01×, gb200=0.77×, h200_sxm=0.99×, ascend_950pr=1.03×, mi355x=0.77×, rtx5090=1.02×, rtx4090_48gb=1.05×, h800_sxm=1.01×, rtx4090=1.05×, b200_sxm=0.77×, vera_rubin=0.51×, rtx_pro_6000=1.03×, rtx_pro_5000=1.03×  (越高越好) |
| 显存合计 / 容量 | 713.1 / 96 GiB (❌ OOM) | 713.1 / 141 GiB (❌ OOM) | 404.7 / 278 GiB (❌ OOM) | 404.7 / 288 GiB (❌ OOM) | 713.1 / 48 GiB (❌ OOM) | 713.1 / 192 GiB (❌ OOM) | 713.1 / 80 GiB (❌ OOM) | 404.7 / 185 GiB (❌ OOM) | 713.1 / 141 GiB (❌ OOM) | 404.7 / 128 GiB (❌ OOM) | 404.7 / 288 GiB (❌ OOM) | 404.7 / 32 GiB (❌ OOM) | 713.1 / 48 GiB (❌ OOM) | 713.1 / 80 GiB (❌ OOM) | 713.1 / 24 GiB (❌ OOM) | 404.7 / 180 GiB (❌ OOM) | 404.7 / 288 GiB (❌ OOM) | 404.7 / 96 GiB (❌ OOM) | 404.7 / 72 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | h20_96gb | h20 | gb300 | b300_sxm | l20 | mi308x | h100_sxm | gb200 | h200_sxm | ascend_950pr | mi355x | rtx5090 | rtx4090_48gb | h800_sxm | rtx4090 | b200_sxm | vera_rubin | rtx_pro_6000 | rtx_pro_5000 | 差值(vs h20_96gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 7.185 ms | 7.185 ms | 2.461 ms | 2.461 ms | 34.095 ms | 5.558 ms | 8.794 ms | 2.461 ms | 6.137 ms | 10.356 ms | 2.461 ms | 9.206 ms | 29.225 ms | 8.794 ms | 29.225 ms | 2.461 ms | 1.143 ms | 10.376 ms | 12.329 ms | 0.000 ms | 1.00× |
| Attention | 6.142 ms | 6.142 ms | 2.175 ms | 2.175 ms | 29.147 ms | 4.752 ms | 7.517 ms | 2.175 ms | 5.247 ms | 8.927 ms | 2.175 ms | 7.935 ms | 24.983 ms | 7.517 ms | 24.983 ms | 2.175 ms | 1.039 ms | 8.944 ms | 10.627 ms | 0.000 ms | 1.00× |
| GEMM | 1.045 ms | 1.045 ms | 0.726 ms | 0.726 ms | 3.500 ms | 0.897 ms | 1.192 ms | 0.726 ms | 0.950 ms | 2.070 ms | 0.726 ms | 1.883 ms | 3.056 ms | 1.192 ms | 3.056 ms | 0.726 ms | 0.512 ms | 2.073 ms | 2.389 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 0.473 ms | 0.473 ms | 0.472 ms | 0.472 ms | 0.482 ms | 0.473 ms | 0.474 ms | 0.472 ms | 0.473 ms | 0.477 ms | 0.472 ms | 0.476 ms | 0.481 ms | 0.474 ms | 0.481 ms | 0.472 ms | 0.471 ms | 0.477 ms | 0.478 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **67.4**,`h20` = **67.4**,后者高 **1.00×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TPOT?

| 算子大类 | `h20_96gb` ms(占比) | `h20` ms(占比) |
|---|---|---|
| MoE 计算 | 7.185  (48.4%) | 7.185  (48.4%) |
| Attention | 6.142  (41.4%) | 6.142  (41.4%) |
| GEMM | 1.045  (7.0%) | 1.045  (7.0%) |
| Elementwise / Norm | 0.473  (3.2%) | 0.473  (3.2%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **MoE 计算**(`h20_96gb` 耗 **7.18 ms**,占 48%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 7.18 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`h20_96gb` 耗 **6.14 ms**,占 41%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 6.14 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20_96gb` 耗 **1.05 ms**,占 7%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`h20` = 4.100e+12(差 **1.00×**)。  若 `h20_96gb` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 1.05 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **14.846 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.846 ms |
| TPOT(decode 平均每 token) | 14.846 ms |
| tokens/s/gpu | 67.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.425 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.345 ms |
| MFU(Σ sol_math / 每步实测) | 2.86% |
| MBU(Σ sol_mem / 每步实测)  | 62.95% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **713.05** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.185 | 48.4% | 7 |
| Attention | 6.142 | 41.4% | 7 |
| GEMM | 1.045 | 7.0% | 28 |
| Elementwise / Norm | 0.473 | 3.2% | 28 |
| **合计** | **14.846** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `148,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00397624` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00397624` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **14.846 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.846 ms |
| TPOT(decode 平均每 token) | 14.846 ms |
| tokens/s/gpu | 67.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.425 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.345 ms |
| MFU(Σ sol_math / 每步实测) | 2.86% |
| MBU(Σ sol_mem / 每步实测)  | 62.95% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **713.05** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.185 | 48.4% | 7 |
| Attention | 6.142 | 41.4% | 7 |
| GEMM | 1.045 | 7.0% | 28 |
| Elementwise / Norm | 0.473 | 3.2% | 28 |
| **合计** | **14.846** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `148,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00397624` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00397624` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **5.835 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.835 ms |
| TPOT(decode 平均每 token) | 5.835 ms |
| tokens/s/gpu | 171.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.015 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.819 ms |
| MFU(Σ sol_math / 每步实测) | 0.26% |
| MBU(Σ sol_mem / 每步实测)  | 48.32% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 277.5  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2.461 | 42.2% | 7 |
| Attention | 2.175 | 37.3% | 7 |
| GEMM | 0.726 | 12.4% | 28 |
| Elementwise / Norm | 0.472 | 8.1% | 28 |
| **合计** | **5.835** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `15,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `2,500,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **5.835 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.835 ms |
| TPOT(decode 平均每 token) | 5.835 ms |
| tokens/s/gpu | 171.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.017 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.819 ms |
| MFU(Σ sol_math / 每步实测) | 0.29% |
| MBU(Σ sol_mem / 每步实测)  | 48.32% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2.461 | 42.2% | 7 |
| Attention | 2.175 | 37.3% | 7 |
| GEMM | 0.726 | 12.4% | 28 |
| Elementwise / Norm | 0.472 | 8.1% | 28 |
| **合计** | **5.835** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `13,125,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `2,250,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **67.225 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 67.225 ms |
| TPOT(decode 平均每 token) | 67.225 ms |
| tokens/s/gpu | 14.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.263 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 44.347 ms |
| MFU(Σ sol_math / 每步实测) | 0.39% |
| MBU(Σ sol_mem / 每步实测)  | 65.97% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **713.05** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 34.095 | 50.7% | 7 |
| Attention | 29.147 | 43.4% | 7 |
| GEMM | 3.500 | 5.2% | 28 |
| Elementwise / Norm | 0.482 | 0.7% | 28 |
| **合计** | **67.225** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `478,000,000,000,000` |
| `indexer_fp8_tc_flops` | `478,000,000,000,000` |
| `attn_tc_flops` | `239,000,000,000,000` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **11.680 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.680 ms |
| TPOT(decode 平均每 token) | 11.680 ms |
| tokens/s/gpu | 85.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.310 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.229 ms |
| MFU(Σ sol_math / 每步实测) | 2.65% |
| MBU(Σ sol_mem / 每步实测)  | 61.90% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **713.05** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.558 | 47.6% | 7 |
| Attention | 4.752 | 40.7% | 7 |
| GEMM | 0.897 | 7.7% | 28 |
| Elementwise / Norm | 0.473 | 4.0% | 28 |
| **合计** | **11.680** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `406,000,000,000,000` |
| `indexer_fp8_tc_flops` | `406,000,000,000,000` |
| `attn_tc_flops` | `203,000,000,000,000` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000772084` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00307942` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00307942` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000772084` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **17.977 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 17.977 ms |
| TPOT(decode 平均每 token) | 17.977 ms |
| tokens/s/gpu | 55.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.064 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.438 ms |
| MFU(Σ sol_math / 每步实测) | 0.35% |
| MBU(Σ sol_mem / 每步实测)  | 63.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **713.05** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.794 | 48.9% | 7 |
| Attention | 7.517 | 41.8% | 7 |
| GEMM | 1.192 | 6.6% | 28 |
| Elementwise / Norm | 0.474 | 2.6% | 28 |
| **合计** | **17.977** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `989,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00486103` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00486103` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **5.835 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.835 ms |
| TPOT(decode 平均每 token) | 5.835 ms |
| tokens/s/gpu | 171.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.018 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.819 ms |
| MFU(Σ sol_math / 每步实测) | 0.30% |
| MBU(Σ sol_mem / 每步实测)  | 48.32% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 185.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2.461 | 42.2% | 7 |
| Attention | 2.175 | 37.3% | 7 |
| GEMM | 0.726 | 12.4% | 28 |
| Elementwise / Norm | 0.472 | 8.1% | 28 |
| **合计** | **5.835** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `2,500,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **12.807 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.807 ms |
| TPOT(decode 平均每 token) | 12.807 ms |
| tokens/s/gpu | 78.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.064 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.982 ms |
| MFU(Σ sol_math / 每步实测) | 0.50% |
| MBU(Σ sol_mem / 每步实测)  | 62.33% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **713.05** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.137 | 47.9% | 7 |
| Attention | 5.247 | 41.0% | 7 |
| GEMM | 0.950 | 7.4% | 28 |
| Elementwise / Norm | 0.473 | 3.7% | 28 |
| **合计** | **12.807** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `989,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000852424` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00339883` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00339883` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000852424` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **21.830 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 21.830 ms |
| TPOT(decode 平均每 token) | 21.830 ms |
| tokens/s/gpu | 45.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.107 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.097 ms |
| MFU(Σ sol_math / 每步实测) | 0.49% |
| MBU(Σ sol_mem / 每步实测)  | 64.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 10.356 | 47.4% | 7 |
| Attention | 8.927 | 40.9% | 7 |
| GEMM | 2.070 | 9.5% | 28 |
| Elementwise / Norm | 0.477 | 2.2% | 28 |
| **合计** | **21.830** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,600,000,000,000,000` |
| `indexer_fp8_tc_flops` | `800,000,000,000,000` |
| `attn_tc_flops` | `425,000,000,000,000` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00255183` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0101106` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0101106` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00255183` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **5.835 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.835 ms |
| TPOT(decode 平均每 token) | 5.835 ms |
| tokens/s/gpu | 171.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.018 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.819 ms |
| MFU(Σ sol_math / 每步实测) | 0.30% |
| MBU(Σ sol_mem / 每步实测)  | 48.32% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2.461 | 42.2% | 7 |
| Attention | 2.175 | 37.3% | 7 |
| GEMM | 0.726 | 12.4% | 28 |
| Elementwise / Norm | 0.472 | 8.1% | 28 |
| **合计** | **5.835** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,066,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,033,000,000,000,000` |
| `attn_tc_flops` | `2,516,600,000,000,000` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **19.500 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 19.500 ms |
| TPOT(decode 平均每 token) | 19.500 ms |
| tokens/s/gpu | 51.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.106 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.531 ms |
| MFU(Σ sol_math / 每步实测) | 0.54% |
| MBU(Σ sol_mem / 每步实测)  | 64.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 9.206 | 47.2% | 7 |
| Attention | 7.935 | 40.7% | 7 |
| GEMM | 1.883 | 9.7% | 28 |
| Elementwise / Norm | 0.476 | 2.4% | 28 |
| **合计** | **19.500** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,678,000,000,000,000` |
| `indexer_fp8_tc_flops` | `838,000,000,000,000` |
| `attn_tc_flops` | `419,000,000,000,000` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0022691` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00899982` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00899982` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0022691` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **57.744 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 57.745 ms |
| TPOT(decode 平均每 token) | 57.744 ms |
| tokens/s/gpu | 17.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.190 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.012 ms |
| MFU(Σ sol_math / 每步实测) | 0.33% |
| MBU(Σ sol_mem / 每步实测)  | 65.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **713.05** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 29.225 | 50.6% | 7 |
| Attention | 24.983 | 43.3% | 7 |
| GEMM | 3.056 | 5.3% | 28 |
| Elementwise / Norm | 0.481 | 0.8% | 28 |
| **合计** | **57.745** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `330,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0159303` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0159303` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **17.977 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 17.977 ms |
| TPOT(decode 平均每 token) | 17.977 ms |
| tokens/s/gpu | 55.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.064 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.438 ms |
| MFU(Σ sol_math / 每步实测) | 0.35% |
| MBU(Σ sol_mem / 每步实测)  | 63.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **713.05** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.794 | 48.9% | 7 |
| Attention | 7.517 | 41.8% | 7 |
| GEMM | 1.192 | 6.6% | 28 |
| Elementwise / Norm | 0.474 | 2.6% | 28 |
| **合计** | **17.977** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,979,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,979,000,000,000,000` |
| `attn_tc_flops` | `989,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00486103` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00486103` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| 单 decode step 延时(= TPOT) | **57.744 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 57.745 ms |
| TPOT(decode 平均每 token) | 57.744 ms |
| tokens/s/gpu | 17.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.190 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.012 ms |
| MFU(Σ sol_math / 每步实测) | 0.33% |
| MBU(Σ sol_mem / 每步实测)  | 65.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **713.05** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 29.225 | 50.6% | 7 |
| Attention | 24.983 | 43.3% | 7 |
| GEMM | 3.056 | 5.3% | 28 |
| Elementwise / Norm | 0.481 | 0.8% | 28 |
| **合计** | **57.745** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `330,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0159303` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0159303` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **5.835 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.835 ms |
| TPOT(decode 平均每 token) | 5.835 ms |
| tokens/s/gpu | 171.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.020 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.819 ms |
| MFU(Σ sol_math / 每步实测) | 0.34% |
| MBU(Σ sol_mem / 每步实测)  | 48.32% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 180.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2.461 | 42.2% | 7 |
| Attention | 2.175 | 37.3% | 7 |
| GEMM | 0.726 | 12.4% | 28 |
| Elementwise / Norm | 0.472 | 8.1% | 28 |
| **合计** | **5.835** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `9,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `2,250,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`vera_rubin`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **3.166 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 3.166 ms |
| TPOT(decode 平均每 token) | 3.166 ms |
| tokens/s/gpu | 315.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.004 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1.025 ms |
| MFU(Σ sol_math / 每步实测) | 0.14% |
| MBU(Σ sol_mem / 每步实测)  | 32.38% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1.143 | 36.1% | 7 |
| Attention | 1.039 | 32.8% | 7 |
| GEMM | 0.512 | 16.2% | 28 |
| Elementwise / Norm | 0.471 | 14.9% | 28 |
| **合计** | **3.166** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `50,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `17,500,000,000,000,000` |
| `attn_tc_flops` | `8,750,000,000,000,000` |
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_float16` | `8,750,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000186138` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.000744035` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.000744035` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000186138` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **21.869 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 21.869 ms |
| TPOT(decode 平均每 token) | 21.869 ms |
| tokens/s/gpu | 45.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.092 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.124 ms |
| MFU(Σ sol_math / 每步实测) | 0.42% |
| MBU(Σ sol_mem / 每步实测)  | 64.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 10.376 | 47.4% | 7 |
| Attention | 8.944 | 40.9% | 7 |
| GEMM | 2.073 | 9.5% | 28 |
| Elementwise / Norm | 0.477 | 2.2% | 28 |
| **合计** | **21.869** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `2,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,000,000,000,000,000` |
| `attn_tc_flops` | `468,000,000,000,000` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00255661` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0101293` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0101293` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00255661` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **25.824 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 25.824 ms |
| TPOT(decode 平均每 token) | 25.824 ms |
| tokens/s/gpu | 38.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.161 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16.782 ms |
| MFU(Σ sol_math / 每步实测) | 0.63% |
| MBU(Σ sol_mem / 每步实测)  | 64.99% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 12.329 | 47.7% | 7 |
| Attention | 10.627 | 41.2% | 7 |
| GEMM | 2.389 | 9.3% | 28 |
| Elementwise / Norm | 0.478 | 1.9% | 28 |
| **合计** | **25.824** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,098,000,000,000,000` |
| `indexer_fp8_tc_flops` | `549,000,000,000,000` |
| `attn_tc_flops` | `274,000,000,000,000` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00303605` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0120075` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0120075` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00303605` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b200_sxm | h20_96gb | h100_sxm | gb200 | b300_sxm | gb300 | ascend_950pr | mi308x | rtx4090_48gb | h200_sxm | mi355x | rtx5090 | rtx4090 | h800_sxm | l20 | vera_rubin | rtx_pro_6000 | rtx_pro_5000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 180 GiB | 96 GiB | 80 GiB | 185 GiB | 288 GiB | 278 GiB | 128 GiB | 192 GiB | 48 GiB | 141 GiB | 288 GiB | 32 GiB | 24 GiB | 80 GiB | 48 GiB | 288 GiB | 96 GiB | 72 GiB | b200_sxm=1.28×, h20_96gb=0.68×, h100_sxm=0.57×, gb200=1.31×, b300_sxm=2.04×, gb300=1.97×, ascend_950pr=0.91×, mi308x=1.36×, rtx4090_48gb=0.34×, h200_sxm=1.00×, mi355x=2.04×, rtx5090=0.23×, rtx4090=0.17×, h800_sxm=0.57×, l20=0.34×, vera_rubin=2.04×, rtx_pro_6000=0.68×, rtx_pro_5000=0.51× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 1.6 TB/s | 5.3 TB/s | 1.0 TB/s | 4.8 TB/s | 8.0 TB/s | 1.8 TB/s | 1.0 TB/s | 3.4 TB/s | 0.9 TB/s | 22.0 TB/s | 1.6 TB/s | 1.3 TB/s | b200_sxm=1.95×, h20_96gb=1.00×, h100_sxm=0.82×, gb200=1.95×, b300_sxm=1.95×, gb300=1.95×, ascend_950pr=0.39×, mi308x=1.29×, rtx4090_48gb=0.25×, h200_sxm=1.17×, mi355x=1.95×, rtx5090=0.44×, rtx4090=0.25×, h800_sxm=0.82×, l20=0.21×, vera_rubin=5.37×, rtx_pro_6000=0.39×, rtx_pro_5000=0.33× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 425 TFLOPS | 203 TFLOPS | 330 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 419 TFLOPS | 330 TFLOPS | 989 TFLOPS | 239 TFLOPS | 8750 TFLOPS | 468 TFLOPS | 274 TFLOPS | b200_sxm=15.20×, h20_96gb=1.00×, h100_sxm=6.68×, gb200=16.89×, b300_sxm=15.20×, gb300=16.89×, ascend_950pr=2.87×, mi308x=1.37×, rtx4090_48gb=2.23×, h200_sxm=6.68×, mi355x=17.00×, rtx5090=2.83×, rtx4090=2.23×, h800_sxm=6.68×, l20=1.61×, vera_rubin=59.12×, rtx_pro_6000=3.16×, rtx_pro_5000=1.85× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 800 TFLOPS | 406 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 5033 TFLOPS | 838 TFLOPS | 661 TFLOPS | 1979 TFLOPS | 478 TFLOPS | 17500 TFLOPS | 1000 TFLOPS | 549 TFLOPS | b200_sxm=15.20×, h20_96gb=1.00×, h100_sxm=6.68×, gb200=16.89×, b300_sxm=15.20×, gb300=16.89×, ascend_950pr=2.70×, mi308x=1.37×, rtx4090_48gb=2.23×, h200_sxm=6.68×, mi355x=17.00×, rtx5090=2.83×, rtx4090=2.23×, h800_sxm=6.69×, l20=1.61×, vera_rubin=59.12×, rtx_pro_6000=3.38×, rtx_pro_5000=1.85× |
| FP4 TFLOPS | — | 9000 TFLOPS | — | — | 10000 TFLOPS | 13125 TFLOPS | 15000 TFLOPS | 1600 TFLOPS | — | — | — | 10066 TFLOPS | 1678 TFLOPS | — | — | — | 50000 TFLOPS | 2000 TFLOPS | 1098 TFLOPS | b200_sxm=—, h20_96gb=—, h100_sxm=—, gb200=—, b300_sxm=—, gb300=—, ascend_950pr=—, mi308x=—, rtx4090_48gb=—, h200_sxm=—, mi355x=—, rtx5090=—, rtx4090=—, h800_sxm=—, l20=—, vera_rubin=—, rtx_pro_6000=—, rtx_pro_5000=— |
| TDP | 400 W | 1000 W | 500 W | 700 W | 1200 W | 1400 W | 1400 W | 600 W | 650 W | 450 W | 700 W | 750 W | 575 W | 450 W | 700 W | 275 W | 1600 W | 600 W | 250 W | b200_sxm=2.50×, h20_96gb=1.25×, h100_sxm=1.75×, gb200=3.00×, b300_sxm=3.50×, gb300=3.50×, ascend_950pr=1.50×, mi308x=1.62×, rtx4090_48gb=1.12×, h200_sxm=1.75×, mi355x=1.88×, rtx5090=1.44×, rtx4090=1.12×, h800_sxm=1.75×, l20=0.69×, vera_rubin=4.00×, rtx_pro_6000=1.50×, rtx_pro_5000=0.62× |
| SM 架构版本 | 90 | 100 | 90 | 90 | 100 | 103 | 103 | 0 | 0 | 89 | 90 | 0 | 100 | 89 | 90 | 89 | 110 | 100 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 150 GB/s | 448 GB/s | 28 GB/s | 450 GB/s | 538 GB/s | 48 GB/s | 28 GB/s | 200 GB/s | 25 GB/s | 1800 GB/s | 48 GB/s | 48 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, h100_sxm=1.00×, gb200=2.00×, b300_sxm=2.00×, gb300=2.00×, ascend_950pr=0.33×, mi308x=1.00×, rtx4090_48gb=0.06×, h200_sxm=1.00×, mi355x=1.19×, rtx5090=0.11×, rtx4090=0.06×, h800_sxm=0.44×, l20=0.06×, vera_rubin=4.00×, rtx_pro_6000=0.11×, rtx_pro_5000=0.11× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | 50 GB/s | 50 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, h100_sxm=1.00×, gb200=18.00×, b300_sxm=2.00×, gb300=18.00×, ascend_950pr=1.00×, mi308x=1.00×, rtx4090_48gb=1.00×, h200_sxm=1.00×, mi355x=1.00×, rtx5090=1.00×, rtx4090=1.00×, h800_sxm=1.00×, l20=1.00×, vera_rubin=36.00×, rtx_pro_6000=1.00×, rtx_pro_5000=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | fullmesh | pcie | nvswitch | fullmesh | pcie | pcie | nvswitch | pcie | nvswitch | pcie | pcie | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | b200_sxm=2.00×, h20_96gb=1.00×, h100_sxm=1.00×, gb200=1.00×, b300_sxm=2.00×, gb300=1.00×, ascend_950pr=1.00×, mi308x=1.00×, rtx4090_48gb=0.50×, h200_sxm=1.00×, mi355x=1.00×, rtx5090=1.00×, rtx4090=0.50×, h800_sxm=1.00×, l20=0.50×, vera_rubin=2.00×, rtx_pro_6000=1.00×, rtx_pro_5000=1.00× |

## 端到端对比

| 指标 | h20 | b200_sxm | h20_96gb | h100_sxm | gb200 | b300_sxm | gb300 | ascend_950pr | mi308x | rtx4090_48gb | h200_sxm | mi355x | rtx5090 | rtx4090 | h800_sxm | l20 | vera_rubin | rtx_pro_6000 | rtx_pro_5000 | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| 单 decode step 延时(= TPOT) | 14.987 ms | 5.907 ms | 14.987 ms | 18.149 ms | 5.907 ms | 5.907 ms | 5.907 ms | 22.190 ms | 11.788 ms | 58.316 ms | 12.927 ms | 5.907 ms | 19.820 ms | 58.316 ms | 18.149 ms | 67.892 ms | 3.192 ms | 22.230 ms | 26.253 ms | b200_sxm=0.39×, h20_96gb=1.00×, h100_sxm=1.21×, gb200=0.39×, b300_sxm=0.39×, gb300=0.39×, ascend_950pr=1.48×, mi308x=0.79×, rtx4090_48gb=3.89×, h200_sxm=0.86×, mi355x=0.39×, rtx5090=1.32×, rtx4090=3.89×, h800_sxm=1.21×, l20=4.53×, vera_rubin=0.21×, rtx_pro_6000=1.48×, rtx_pro_5000=1.75×  (越低越好) |
| tokens/s/gpu | 66.726 | 169.296 | 66.726 | 55.099 | 169.296 | 169.296 | 169.296 | 45.065 | 84.829 | 17.148 | 77.360 | 169.296 | 50.453 | 17.148 | 55.099 | 14.729 | 313.263 | 44.984 | 38.091 | b200_sxm=2.54×, h20_96gb=1.00×, h100_sxm=0.83×, gb200=2.54×, b300_sxm=2.54×, gb300=2.54×, ascend_950pr=0.68×, mi308x=1.27×, rtx4090_48gb=0.26×, h200_sxm=1.16×, mi355x=2.54×, rtx5090=0.76×, rtx4090=0.26×, h800_sxm=0.83×, l20=0.22×, vera_rubin=4.69×, rtx_pro_6000=0.67×, rtx_pro_5000=0.57×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.485 ms | 0.024 ms | 0.485 ms | 0.073 ms | 0.021 ms | 0.021 ms | 0.019 ms | 0.129 ms | 0.354 ms | 0.217 ms | 0.073 ms | 0.021 ms | 0.127 ms | 0.217 ms | 0.073 ms | 0.300 ms | 0.005 ms | 0.110 ms | 0.194 ms | b200_sxm=0.05×, h20_96gb=1.00×, h100_sxm=0.15×, gb200=0.04×, b300_sxm=0.04×, gb300=0.04×, ascend_950pr=0.27×, mi308x=0.73×, rtx4090_48gb=0.45×, h200_sxm=0.15×, mi355x=0.04×, rtx5090=0.26×, rtx4090=0.45×, h800_sxm=0.15×, l20=0.62×, vera_rubin=0.01×, rtx_pro_6000=0.23×, rtx_pro_5000=0.40×  (越低越好) |
| Σ sol_mem(SDK 口径) | 9.416 ms | 2.855 ms | 9.416 ms | 11.524 ms | 2.855 ms | 2.855 ms | 2.855 ms | 14.277 ms | 7.284 ms | 38.298 ms | 8.043 ms | 2.855 ms | 12.691 ms | 38.298 ms | 11.524 ms | 44.681 ms | 1.038 ms | 14.304 ms | 16.997 ms | b200_sxm=0.30×, h20_96gb=1.00×, h100_sxm=1.22×, gb200=0.30×, b300_sxm=0.30×, gb300=0.30×, ascend_950pr=1.52×, mi308x=0.77×, rtx4090_48gb=4.07×, h200_sxm=0.85×, mi355x=0.30×, rtx5090=1.35×, rtx4090=4.07×, h800_sxm=1.22×, l20=4.75×, vera_rubin=0.11×, rtx_pro_6000=1.52×, rtx_pro_5000=1.81×  (越低越好) |
| MFU | 3.24 % | 0.40 % | 3.24 % | 0.40 % | 0.36 % | 0.36 % | 0.32 % | 0.58 % | 3.00 % | 0.37 % | 0.56 % | 0.36 % | 0.64 % | 0.37 % | 0.40 % | 0.44 % | 0.17 % | 0.49 % | 0.74 % | b200_sxm=0.12×, h20_96gb=1.00×, h100_sxm=0.12×, gb200=0.11×, b300_sxm=0.11×, gb300=0.10×, ascend_950pr=0.18×, mi308x=0.93×, rtx4090_48gb=0.12×, h200_sxm=0.17×, mi355x=0.11×, rtx5090=0.20×, rtx4090=0.12×, h800_sxm=0.12×, l20=0.14×, vera_rubin=0.05×, rtx_pro_6000=0.15×, rtx_pro_5000=0.23×  (越高越好) |
| MBU | 62.83 % | 48.34 % | 62.83 % | 63.49 % | 48.34 % | 48.34 % | 48.34 % | 64.34 % | 61.79 % | 65.67 % | 62.22 % | 48.34 % | 64.03 % | 65.67 % | 63.49 % | 65.81 % | 32.53 % | 64.34 % | 64.74 % | b200_sxm=0.77×, h20_96gb=1.00×, h100_sxm=1.01×, gb200=0.77×, b300_sxm=0.77×, gb300=0.77×, ascend_950pr=1.02×, mi308x=0.98×, rtx4090_48gb=1.05×, h200_sxm=0.99×, mi355x=0.77×, rtx5090=1.02×, rtx4090=1.05×, h800_sxm=1.01×, l20=1.05×, vera_rubin=0.52×, rtx_pro_6000=1.02×, rtx_pro_5000=1.03×  (越高越好) |
| 显存合计 / 容量 | 714.6 / 141 GiB (❌ OOM) | 406.3 / 180 GiB (❌ OOM) | 714.6 / 96 GiB (❌ OOM) | 714.6 / 80 GiB (❌ OOM) | 406.3 / 185 GiB (❌ OOM) | 406.3 / 288 GiB (❌ OOM) | 406.3 / 278 GiB (❌ OOM) | 406.3 / 128 GiB (❌ OOM) | 714.6 / 192 GiB (❌ OOM) | 714.6 / 48 GiB (❌ OOM) | 714.6 / 141 GiB (❌ OOM) | 406.3 / 288 GiB (❌ OOM) | 406.3 / 32 GiB (❌ OOM) | 714.6 / 24 GiB (❌ OOM) | 714.6 / 80 GiB (❌ OOM) | 714.6 / 48 GiB (❌ OOM) | 406.3 / 288 GiB (❌ OOM) | 406.3 / 96 GiB (❌ OOM) | 406.3 / 72 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | h20 | b200_sxm | h20_96gb | h100_sxm | gb200 | b300_sxm | gb300 | ascend_950pr | mi308x | rtx4090_48gb | h200_sxm | mi355x | rtx5090 | rtx4090 | h800_sxm | l20 | vera_rubin | rtx_pro_6000 | rtx_pro_5000 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 7.185 ms | 2.461 ms | 7.185 ms | 8.794 ms | 2.461 ms | 2.461 ms | 2.461 ms | 10.356 ms | 5.558 ms | 29.225 ms | 6.137 ms | 2.461 ms | 9.206 ms | 29.225 ms | 8.794 ms | 34.095 ms | 1.143 ms | 10.376 ms | 12.329 ms | -4.724 ms | 0.34× |
| Attention | 6.283 ms | 2.247 ms | 6.283 ms | 7.690 ms | 2.247 ms | 2.247 ms | 2.247 ms | 9.287 ms | 4.860 ms | 25.555 ms | 5.367 ms | 2.247 ms | 8.255 ms | 25.555 ms | 7.690 ms | 29.815 ms | 1.065 ms | 9.305 ms | 11.056 ms | -4.035 ms | 0.36× |
| GEMM | 1.045 ms | 0.726 ms | 1.045 ms | 1.192 ms | 0.726 ms | 0.726 ms | 0.726 ms | 2.070 ms | 0.897 ms | 3.056 ms | 0.950 ms | 0.726 ms | 1.883 ms | 3.056 ms | 1.192 ms | 3.500 ms | 0.512 ms | 2.073 ms | 2.389 ms | -0.320 ms | 0.69× |
| Elementwise / Norm | 0.473 ms | 0.472 ms | 0.473 ms | 0.474 ms | 0.472 ms | 0.472 ms | 0.472 ms | 0.477 ms | 0.473 ms | 0.481 ms | 0.473 ms | 0.472 ms | 0.476 ms | 0.481 ms | 0.474 ms | 0.482 ms | 0.471 ms | 0.477 ms | 0.478 ms | -0.001 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **66.7**,`b200_sxm` = **169.3**,后者高 **2.54×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 7.185  (47.9%) | 2.461  (41.7%) |
| Attention | 6.283  (41.9%) | 2.247  (38.0%) |
| GEMM | 1.045  (7.0%) | 0.726  (12.3%) |
| Elementwise / Norm | 0.473  (3.2%) | 0.472  (8.0%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **7.18 ms**,占 48%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 3.68 ms(省 3.50 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **6.28 ms**,占 42%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 3.22 ms(省 3.06 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **1.05 ms**,占 7%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 0.54 ms(省 0.51 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **14.987 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.987 ms |
| TPOT(decode 平均每 token) | 14.987 ms |
| tokens/s/gpu | 66.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.485 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.416 ms |
| MFU(Σ sol_math / 每步实测) | 3.24% |
| MBU(Σ sol_mem / 每步实测)  | 62.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **714.62** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.185 | 47.9% | 7 |
| Attention | 6.283 | 41.9% | 7 |
| GEMM | 1.045 | 7.0% | 28 |
| Elementwise / Norm | 0.473 | 3.2% | 28 |
| **合计** | **14.987** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `148,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00397624` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00397624` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **5.907 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.907 ms |
| TPOT(decode 平均每 token) | 5.907 ms |
| tokens/s/gpu | 169.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.024 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.855 ms |
| MFU(Σ sol_math / 每步实测) | 0.40% |
| MBU(Σ sol_mem / 每步实测)  | 48.34% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 180.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2.461 | 41.7% | 7 |
| Attention | 2.247 | 38.0% | 7 |
| GEMM | 0.726 | 12.3% | 28 |
| Elementwise / Norm | 0.472 | 8.0% | 28 |
| **合计** | **5.907** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `9,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `2,250,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **14.987 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.987 ms |
| TPOT(decode 平均每 token) | 14.987 ms |
| tokens/s/gpu | 66.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.485 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.416 ms |
| MFU(Σ sol_math / 每步实测) | 3.24% |
| MBU(Σ sol_mem / 每步实测)  | 62.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **714.62** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.185 | 47.9% | 7 |
| Attention | 6.283 | 41.9% | 7 |
| GEMM | 1.045 | 7.0% | 28 |
| Elementwise / Norm | 0.473 | 3.2% | 28 |
| **合计** | **14.987** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `148,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00397624` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00397624` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **18.149 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 18.149 ms |
| TPOT(decode 平均每 token) | 18.149 ms |
| tokens/s/gpu | 55.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.073 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.524 ms |
| MFU(Σ sol_math / 每步实测) | 0.40% |
| MBU(Σ sol_mem / 每步实测)  | 63.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **714.62** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.794 | 48.5% | 7 |
| Attention | 7.690 | 42.4% | 7 |
| GEMM | 1.192 | 6.6% | 28 |
| Elementwise / Norm | 0.474 | 2.6% | 28 |
| **合计** | **18.149** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `989,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00486103` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00486103` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **5.907 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.907 ms |
| TPOT(decode 平均每 token) | 5.907 ms |
| tokens/s/gpu | 169.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.021 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.855 ms |
| MFU(Σ sol_math / 每步实测) | 0.36% |
| MBU(Σ sol_mem / 每步实测)  | 48.34% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 185.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2.461 | 41.7% | 7 |
| Attention | 2.247 | 38.0% | 7 |
| GEMM | 0.726 | 12.3% | 28 |
| Elementwise / Norm | 0.472 | 8.0% | 28 |
| **合计** | **5.907** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `2,500,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **5.907 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.907 ms |
| TPOT(decode 平均每 token) | 5.907 ms |
| tokens/s/gpu | 169.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.021 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.855 ms |
| MFU(Σ sol_math / 每步实测) | 0.36% |
| MBU(Σ sol_mem / 每步实测)  | 48.34% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2.461 | 41.7% | 7 |
| Attention | 2.247 | 38.0% | 7 |
| GEMM | 0.726 | 12.3% | 28 |
| Elementwise / Norm | 0.472 | 8.0% | 28 |
| **合计** | **5.907** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `13,125,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `2,250,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **5.907 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.907 ms |
| TPOT(decode 平均每 token) | 5.907 ms |
| tokens/s/gpu | 169.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.019 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.855 ms |
| MFU(Σ sol_math / 每步实测) | 0.32% |
| MBU(Σ sol_mem / 每步实测)  | 48.34% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 277.5  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2.461 | 41.7% | 7 |
| Attention | 2.247 | 38.0% | 7 |
| GEMM | 0.726 | 12.3% | 28 |
| Elementwise / Norm | 0.472 | 8.0% | 28 |
| **合计** | **5.907** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `15,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `2,500,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **22.190 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 22.190 ms |
| TPOT(decode 平均每 token) | 22.190 ms |
| tokens/s/gpu | 45.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.129 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.277 ms |
| MFU(Σ sol_math / 每步实测) | 0.58% |
| MBU(Σ sol_mem / 每步实测)  | 64.34% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 10.356 | 46.7% | 7 |
| Attention | 9.287 | 41.9% | 7 |
| GEMM | 2.070 | 9.3% | 28 |
| Elementwise / Norm | 0.477 | 2.1% | 28 |
| **合计** | **22.190** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,600,000,000,000,000` |
| `indexer_fp8_tc_flops` | `800,000,000,000,000` |
| `attn_tc_flops` | `425,000,000,000,000` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00255183` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0101106` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0101106` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00255183` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **11.788 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.788 ms |
| TPOT(decode 平均每 token) | 11.788 ms |
| tokens/s/gpu | 84.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.354 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.284 ms |
| MFU(Σ sol_math / 每步实测) | 3.00% |
| MBU(Σ sol_mem / 每步实测)  | 61.79% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **714.62** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.558 | 47.1% | 7 |
| Attention | 4.860 | 41.2% | 7 |
| GEMM | 0.897 | 7.6% | 28 |
| Elementwise / Norm | 0.473 | 4.0% | 28 |
| **合计** | **11.788** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `406,000,000,000,000` |
| `indexer_fp8_tc_flops` | `406,000,000,000,000` |
| `attn_tc_flops` | `203,000,000,000,000` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000772084` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00307942` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00307942` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000772084` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **58.316 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 58.317 ms |
| TPOT(decode 平均每 token) | 58.316 ms |
| tokens/s/gpu | 17.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.217 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.298 ms |
| MFU(Σ sol_math / 每步实测) | 0.37% |
| MBU(Σ sol_mem / 每步实测)  | 65.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **714.62** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 29.225 | 50.1% | 7 |
| Attention | 25.555 | 43.8% | 7 |
| GEMM | 3.056 | 5.2% | 28 |
| Elementwise / Norm | 0.481 | 0.8% | 28 |
| **合计** | **58.317** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `330,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0159303` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0159303` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **12.927 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.927 ms |
| TPOT(decode 平均每 token) | 12.927 ms |
| tokens/s/gpu | 77.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.073 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8.043 ms |
| MFU(Σ sol_math / 每步实测) | 0.56% |
| MBU(Σ sol_mem / 每步实测)  | 62.22% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **714.62** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.137 | 47.5% | 7 |
| Attention | 5.367 | 41.5% | 7 |
| GEMM | 0.950 | 7.3% | 28 |
| Elementwise / Norm | 0.473 | 3.7% | 28 |
| **合计** | **12.927** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `989,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000852424` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00339883` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00339883` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000852424` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **5.907 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.907 ms |
| TPOT(decode 平均每 token) | 5.907 ms |
| tokens/s/gpu | 169.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.021 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.855 ms |
| MFU(Σ sol_math / 每步实测) | 0.36% |
| MBU(Σ sol_mem / 每步实测)  | 48.34% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2.461 | 41.7% | 7 |
| Attention | 2.247 | 38.0% | 7 |
| GEMM | 0.726 | 12.3% | 28 |
| Elementwise / Norm | 0.472 | 8.0% | 28 |
| **合计** | **5.907** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,066,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,033,000,000,000,000` |
| `attn_tc_flops` | `2,516,600,000,000,000` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **19.820 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 19.820 ms |
| TPOT(decode 平均每 token) | 19.820 ms |
| tokens/s/gpu | 50.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.127 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.691 ms |
| MFU(Σ sol_math / 每步实测) | 0.64% |
| MBU(Σ sol_mem / 每步实测)  | 64.03% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 9.206 | 46.4% | 7 |
| Attention | 8.255 | 41.7% | 7 |
| GEMM | 1.883 | 9.5% | 28 |
| Elementwise / Norm | 0.476 | 2.4% | 28 |
| **合计** | **19.820** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,678,000,000,000,000` |
| `indexer_fp8_tc_flops` | `838,000,000,000,000` |
| `attn_tc_flops` | `419,000,000,000,000` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0022691` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00899982` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00899982` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.0022691` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| 单 decode step 延时(= TPOT) | **58.316 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 58.317 ms |
| TPOT(decode 平均每 token) | 58.316 ms |
| tokens/s/gpu | 17.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.217 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.298 ms |
| MFU(Σ sol_math / 每步实测) | 0.37% |
| MBU(Σ sol_mem / 每步实测)  | 65.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **714.62** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 29.225 | 50.1% | 7 |
| Attention | 25.555 | 43.8% | 7 |
| GEMM | 3.056 | 5.2% | 28 |
| Elementwise / Norm | 0.481 | 0.8% | 28 |
| **合计** | **58.317** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `330,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0159303` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0159303` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **18.149 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 18.149 ms |
| TPOT(decode 平均每 token) | 18.149 ms |
| tokens/s/gpu | 55.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.073 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.524 ms |
| MFU(Σ sol_math / 每步实测) | 0.40% |
| MBU(Σ sol_mem / 每步实测)  | 63.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **714.62** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.794 | 48.5% | 7 |
| Attention | 7.690 | 42.4% | 7 |
| GEMM | 1.192 | 6.6% | 28 |
| Elementwise / Norm | 0.474 | 2.6% | 28 |
| **合计** | **18.149** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,979,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,979,000,000,000,000` |
| `attn_tc_flops` | `989,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00486103` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00486103` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **67.892 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 67.893 ms |
| TPOT(decode 平均每 token) | 67.892 ms |
| tokens/s/gpu | 14.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.300 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 44.681 ms |
| MFU(Σ sol_math / 每步实测) | 0.44% |
| MBU(Σ sol_mem / 每步实测)  | 65.81% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **714.62** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 34.095 | 50.2% | 7 |
| Attention | 29.815 | 43.9% | 7 |
| GEMM | 3.500 | 5.2% | 28 |
| Elementwise / Norm | 0.482 | 0.7% | 28 |
| **合计** | **67.893** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `478,000,000,000,000` |
| `indexer_fp8_tc_flops` | `478,000,000,000,000` |
| `attn_tc_flops` | `239,000,000,000,000` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`vera_rubin`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **3.192 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 3.192 ms |
| TPOT(decode 平均每 token) | 3.192 ms |
| tokens/s/gpu | 313.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.005 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1.038 ms |
| MFU(Σ sol_math / 每步实测) | 0.17% |
| MBU(Σ sol_mem / 每步实测)  | 32.53% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1.143 | 35.8% | 7 |
| Attention | 1.065 | 33.4% | 7 |
| GEMM | 0.512 | 16.0% | 28 |
| Elementwise / Norm | 0.471 | 14.8% | 28 |
| **合计** | **3.192** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `50,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `17,500,000,000,000,000` |
| `attn_tc_flops` | `8,750,000,000,000,000` |
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_float16` | `8,750,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000186138` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.000744035` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.000744035` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000186138` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **22.230 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 22.230 ms |
| TPOT(decode 平均每 token) | 22.230 ms |
| tokens/s/gpu | 45.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.110 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.304 ms |
| MFU(Σ sol_math / 每步实测) | 0.49% |
| MBU(Σ sol_mem / 每步实测)  | 64.34% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 10.376 | 46.7% | 7 |
| Attention | 9.305 | 41.9% | 7 |
| GEMM | 2.073 | 9.3% | 28 |
| Elementwise / Norm | 0.477 | 2.1% | 28 |
| **合计** | **22.230** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `2,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,000,000,000,000,000` |
| `attn_tc_flops` | `468,000,000,000,000` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00255661` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0101293` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0101293` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00255661` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **26.253 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.253 ms |
| TPOT(decode 平均每 token) | 26.253 ms |
| tokens/s/gpu | 38.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.194 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 16.997 ms |
| MFU(Σ sol_math / 每步实测) | 0.74% |
| MBU(Σ sol_mem / 每步实测)  | 64.74% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 12.329 | 47.0% | 7 |
| Attention | 11.056 | 42.1% | 7 |
| GEMM | 2.389 | 9.1% | 28 |
| Elementwise / Norm | 0.478 | 1.8% | 28 |
| **合计** | **26.253** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,098,000,000,000,000` |
| `indexer_fp8_tc_flops` | `549,000,000,000,000` |
| `attn_tc_flops` | `274,000,000,000,000` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00303605` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0120075` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0120075` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00303605` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | b300_sxm | l20 | h20 | rtx_pro_5000 | h20_96gb | gb200 | gb300 | h100_sxm | ascend_950pr | h800_sxm | rtx_pro_6000 | b200_sxm | mi308x | rtx4090 | h200_sxm | mi355x | rtx5090 | rtx4090_48gb | vera_rubin | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 288 GiB | 48 GiB | 141 GiB | 72 GiB | 96 GiB | 185 GiB | 278 GiB | 80 GiB | 128 GiB | 80 GiB | 96 GiB | 180 GiB | 192 GiB | 24 GiB | 141 GiB | 288 GiB | 32 GiB | 48 GiB | 288 GiB | l20=0.17×, h20=0.49×, rtx_pro_5000=0.25×, h20_96gb=0.33×, gb200=0.64×, gb300=0.96×, h100_sxm=0.28×, ascend_950pr=0.44×, h800_sxm=0.28×, rtx_pro_6000=0.33×, b200_sxm=0.62×, mi308x=0.67×, rtx4090=0.08×, h200_sxm=0.49×, mi355x=1.00×, rtx5090=0.11×, rtx4090_48gb=0.17×, vera_rubin=1.00× |
| HBM 带宽 | 8.0 TB/s | 0.9 TB/s | 4.1 TB/s | 1.3 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 1.6 TB/s | 3.4 TB/s | 1.6 TB/s | 8.0 TB/s | 5.3 TB/s | 1.0 TB/s | 4.8 TB/s | 8.0 TB/s | 1.8 TB/s | 1.0 TB/s | 22.0 TB/s | l20=0.11×, h20=0.51×, rtx_pro_5000=0.17×, h20_96gb=0.51×, gb200=1.00×, gb300=1.00×, h100_sxm=0.42×, ascend_950pr=0.20×, h800_sxm=0.42×, rtx_pro_6000=0.20×, b200_sxm=1.00×, mi308x=0.66×, rtx4090=0.13×, h200_sxm=0.60×, mi355x=1.00×, rtx5090=0.23×, rtx4090_48gb=0.13×, vera_rubin=2.75× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 239 TFLOPS | 148 TFLOPS | 274 TFLOPS | 148 TFLOPS | 2500 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 425 TFLOPS | 989 TFLOPS | 468 TFLOPS | 2250 TFLOPS | 203 TFLOPS | 330 TFLOPS | 989 TFLOPS | 2517 TFLOPS | 419 TFLOPS | 330 TFLOPS | 8750 TFLOPS | l20=0.11×, h20=0.07×, rtx_pro_5000=0.12×, h20_96gb=0.07×, gb200=1.11×, gb300=1.11×, h100_sxm=0.44×, ascend_950pr=0.19×, h800_sxm=0.44×, rtx_pro_6000=0.21×, b200_sxm=1.00×, mi308x=0.09×, rtx4090=0.15×, h200_sxm=0.44×, mi355x=1.12×, rtx5090=0.19×, rtx4090_48gb=0.15×, vera_rubin=3.89× |
| FP8 TFLOPS | 4500 TFLOPS | 478 TFLOPS | 296 TFLOPS | 549 TFLOPS | 296 TFLOPS | 5000 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 800 TFLOPS | 1979 TFLOPS | 1000 TFLOPS | 4500 TFLOPS | 406 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 5033 TFLOPS | 838 TFLOPS | 661 TFLOPS | 17500 TFLOPS | l20=0.11×, h20=0.07×, rtx_pro_5000=0.12×, h20_96gb=0.07×, gb200=1.11×, gb300=1.11×, h100_sxm=0.44×, ascend_950pr=0.18×, h800_sxm=0.44×, rtx_pro_6000=0.22×, b200_sxm=1.00×, mi308x=0.09×, rtx4090=0.15×, h200_sxm=0.44×, mi355x=1.12×, rtx5090=0.19×, rtx4090_48gb=0.15×, vera_rubin=3.89× |
| FP4 TFLOPS | 13125 TFLOPS | — | — | 1098 TFLOPS | — | 10000 TFLOPS | 15000 TFLOPS | — | 1600 TFLOPS | — | 2000 TFLOPS | 9000 TFLOPS | — | — | — | 10066 TFLOPS | 1678 TFLOPS | — | 50000 TFLOPS | l20=—, h20=—, rtx_pro_5000=0.08×, h20_96gb=—, gb200=0.76×, gb300=1.14×, h100_sxm=—, ascend_950pr=0.12×, h800_sxm=—, rtx_pro_6000=0.15×, b200_sxm=0.69×, mi308x=—, rtx4090=—, h200_sxm=—, mi355x=0.77×, rtx5090=0.13×, rtx4090_48gb=—, vera_rubin=3.81× |
| TDP | 1400 W | 275 W | 400 W | 250 W | 500 W | 1200 W | 1400 W | 700 W | 600 W | 700 W | 600 W | 1000 W | 650 W | 450 W | 700 W | 750 W | 575 W | 450 W | 1600 W | l20=0.20×, h20=0.29×, rtx_pro_5000=0.18×, h20_96gb=0.36×, gb200=0.86×, gb300=1.00×, h100_sxm=0.50×, ascend_950pr=0.43×, h800_sxm=0.50×, rtx_pro_6000=0.43×, b200_sxm=0.71×, mi308x=0.46×, rtx4090=0.32×, h200_sxm=0.50×, mi355x=0.54×, rtx5090=0.41×, rtx4090_48gb=0.32×, vera_rubin=1.14× |
| SM 架构版本 | 103 | 89 | 90 | 100 | 90 | 100 | 103 | 90 | 0 | 90 | 100 | 100 | 0 | 89 | 90 | 0 | 100 | 89 | 110 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 4 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 25 GB/s | 450 GB/s | 48 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 150 GB/s | 200 GB/s | 48 GB/s | 900 GB/s | 448 GB/s | 28 GB/s | 450 GB/s | 538 GB/s | 48 GB/s | 28 GB/s | 1800 GB/s | l20=0.03×, h20=0.50×, rtx_pro_5000=0.05×, h20_96gb=0.50×, gb200=1.00×, gb300=1.00×, h100_sxm=0.50×, ascend_950pr=0.17×, h800_sxm=0.22×, rtx_pro_6000=0.05×, b200_sxm=1.00×, mi308x=0.50×, rtx4090=0.03×, h200_sxm=0.50×, mi355x=0.60×, rtx5090=0.05×, rtx4090_48gb=0.03×, vera_rubin=2.00× |
| 节点间单 GPU 带宽 | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 1800 GB/s | l20=0.50×, h20=0.50×, rtx_pro_5000=0.50×, h20_96gb=0.50×, gb200=9.00×, gb300=9.00×, h100_sxm=0.50×, ascend_950pr=0.50×, h800_sxm=0.50×, rtx_pro_6000=0.50×, b200_sxm=1.00×, mi308x=0.50×, rtx4090=0.50×, h200_sxm=0.50×, mi355x=0.50×, rtx5090=0.50×, rtx4090_48gb=0.50×, vera_rubin=18.00× |
| 互联拓扑 | nvswitch | pcie | nvswitch | pcie | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | nvswitch | fullmesh | pcie | nvswitch | fullmesh | pcie | pcie | nvswitch | — |
| PCIe 带宽 | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | l20=0.25×, h20=0.50×, rtx_pro_5000=0.50×, h20_96gb=0.50×, gb200=0.50×, gb300=0.50×, h100_sxm=0.50×, ascend_950pr=0.50×, h800_sxm=0.50×, rtx_pro_6000=0.50×, b200_sxm=1.00×, mi308x=0.50×, rtx4090=0.25×, h200_sxm=0.50×, mi355x=0.50×, rtx5090=0.50×, rtx4090_48gb=0.25×, vera_rubin=1.00× |

## 端到端对比

| 指标 | b300_sxm | l20 | h20 | rtx_pro_5000 | h20_96gb | gb200 | gb300 | h100_sxm | ascend_950pr | h800_sxm | rtx_pro_6000 | b200_sxm | mi308x | rtx4090 | h200_sxm | mi355x | rtx5090 | rtx4090_48gb | vera_rubin | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| 单 decode step 延时(= TPOT) | 5.989 ms | 68.655 ms | 15.147 ms | 26.743 ms | 15.147 ms | 5.989 ms | 5.989 ms | 18.346 ms | 22.602 ms | 18.346 ms | 22.643 ms | 5.989 ms | 11.913 ms | 58.970 ms | 13.064 ms | 5.989 ms | 20.186 ms | 58.970 ms | 3.222 ms | l20=11.46×, h20=2.53×, rtx_pro_5000=4.47×, h20_96gb=2.53×, gb200=1.00×, gb300=1.00×, h100_sxm=3.06×, ascend_950pr=3.77×, h800_sxm=3.06×, rtx_pro_6000=3.78×, b200_sxm=1.00×, mi308x=1.99×, rtx4090=9.85×, h200_sxm=2.18×, mi355x=1.00×, rtx5090=3.37×, rtx4090_48gb=9.85×, vera_rubin=0.54×  (越低越好) |
| tokens/s/gpu | 166.967 | 14.566 | 66.018 | 37.393 | 66.018 | 166.967 | 166.967 | 54.509 | 44.244 | 54.509 | 44.164 | 166.967 | 83.944 | 16.958 | 76.547 | 166.967 | 49.538 | 16.958 | 310.351 | l20=0.09×, h20=0.40×, rtx_pro_5000=0.22×, h20_96gb=0.40×, gb200=1.00×, gb300=1.00×, h100_sxm=0.33×, ascend_950pr=0.26×, h800_sxm=0.33×, rtx_pro_6000=0.26×, b200_sxm=1.00×, mi308x=0.50×, rtx4090=0.10×, h200_sxm=0.46×, mi355x=1.00×, rtx5090=0.30×, rtx4090_48gb=0.10×, vera_rubin=1.86×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.026 ms | 0.343 ms | 0.554 ms | 0.231 ms | 0.554 ms | 0.025 ms | 0.023 ms | 0.083 ms | 0.155 ms | 0.083 ms | 0.130 ms | 0.028 ms | 0.404 ms | 0.248 ms | 0.083 ms | 0.025 ms | 0.151 ms | 0.248 ms | 0.007 ms | l20=13.40×, h20=21.65×, rtx_pro_5000=9.03×, h20_96gb=21.65×, gb200=0.99×, gb300=0.89×, h100_sxm=3.24×, ascend_950pr=6.05×, h800_sxm=3.24×, rtx_pro_6000=5.09×, b200_sxm=1.10×, mi308x=15.78×, rtx4090=9.70×, h200_sxm=3.24×, mi355x=0.98×, rtx5090=5.91×, rtx4090_48gb=9.70×, vera_rubin=0.26×  (越低越好) |
| Σ sol_mem(SDK 口径) | 2.897 ms | 45.062 ms | 9.496 ms | 17.242 ms | 9.496 ms | 2.897 ms | 2.897 ms | 11.622 ms | 14.483 ms | 11.622 ms | 14.510 ms | 2.897 ms | 7.346 ms | 38.625 ms | 8.111 ms | 2.897 ms | 12.874 ms | 38.625 ms | 1.053 ms | l20=15.56×, h20=3.28×, rtx_pro_5000=5.95×, h20_96gb=3.28×, gb200=1.00×, gb300=1.00×, h100_sxm=4.01×, ascend_950pr=5.00×, h800_sxm=4.01×, rtx_pro_6000=5.01×, b200_sxm=1.00×, mi308x=2.54×, rtx4090=13.33×, h200_sxm=2.80×, mi355x=1.00×, rtx5090=4.44×, rtx4090_48gb=13.33×, vera_rubin=0.36×  (越低越好) |
| MFU | 0.43 % | 0.50 % | 3.66 % | 0.86 % | 3.66 % | 0.42 % | 0.38 % | 0.45 % | 0.69 % | 0.45 % | 0.58 % | 0.47 % | 3.39 % | 0.42 % | 0.63 % | 0.42 % | 0.75 % | 0.42 % | 0.21 % | l20=1.17×, h20=8.56×, rtx_pro_5000=2.02×, h20_96gb=8.56×, gb200=0.99×, gb300=0.89×, h100_sxm=1.06×, ascend_950pr=1.60×, h800_sxm=1.06×, rtx_pro_6000=1.35×, b200_sxm=1.10×, mi308x=7.93×, rtx4090=0.98×, h200_sxm=1.49×, mi355x=0.98×, rtx5090=1.75×, rtx4090_48gb=0.98×, vera_rubin=0.48×  (越高越好) |
| MBU | 48.36 % | 65.64 % | 62.69 % | 64.47 % | 62.69 % | 48.36 % | 48.36 % | 63.35 % | 64.08 % | 63.35 % | 64.08 % | 48.36 % | 61.66 % | 65.50 % | 62.09 % | 48.36 % | 63.78 % | 65.50 % | 32.69 % | l20=1.36×, h20=1.30×, rtx_pro_5000=1.33×, h20_96gb=1.30×, gb200=1.00×, gb300=1.00×, h100_sxm=1.31×, ascend_950pr=1.32×, h800_sxm=1.31×, rtx_pro_6000=1.33×, b200_sxm=1.00×, mi308x=1.28×, rtx4090=1.35×, h200_sxm=1.28×, mi355x=1.00×, rtx5090=1.32×, rtx4090_48gb=1.35×, vera_rubin=0.68×  (越高越好) |
| 显存合计 / 容量 | 408.1 / 288 GiB (❌ OOM) | 716.4 / 48 GiB (❌ OOM) | 716.4 / 141 GiB (❌ OOM) | 408.1 / 72 GiB (❌ OOM) | 716.4 / 96 GiB (❌ OOM) | 408.1 / 185 GiB (❌ OOM) | 408.1 / 278 GiB (❌ OOM) | 716.4 / 80 GiB (❌ OOM) | 408.1 / 128 GiB (❌ OOM) | 716.4 / 80 GiB (❌ OOM) | 408.1 / 96 GiB (❌ OOM) | 408.1 / 180 GiB (❌ OOM) | 716.4 / 192 GiB (❌ OOM) | 716.4 / 24 GiB (❌ OOM) | 716.4 / 141 GiB (❌ OOM) | 408.1 / 288 GiB (❌ OOM) | 408.1 / 32 GiB (❌ OOM) | 716.4 / 48 GiB (❌ OOM) | 408.1 / 288 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | b300_sxm | l20 | h20 | rtx_pro_5000 | h20_96gb | gb200 | gb300 | h100_sxm | ascend_950pr | h800_sxm | rtx_pro_6000 | b200_sxm | mi308x | rtx4090 | h200_sxm | mi355x | rtx5090 | rtx4090_48gb | vera_rubin | 差值(vs b300_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 2.461 ms | 34.095 ms | 7.185 ms | 12.329 ms | 7.185 ms | 2.461 ms | 2.461 ms | 8.794 ms | 10.356 ms | 8.794 ms | 10.376 ms | 2.461 ms | 5.558 ms | 29.225 ms | 6.137 ms | 2.461 ms | 9.206 ms | 29.225 ms | 1.143 ms | +31.634 ms | 13.85× |
| Attention | 2.330 ms | 30.577 ms | 6.444 ms | 11.547 ms | 6.444 ms | 2.330 ms | 2.330 ms | 7.886 ms | 9.699 ms | 7.886 ms | 9.717 ms | 2.330 ms | 4.985 ms | 26.209 ms | 5.504 ms | 2.330 ms | 8.621 ms | 26.209 ms | 1.095 ms | +28.248 ms | 13.12× |
| GEMM | 0.726 ms | 3.500 ms | 1.045 ms | 2.389 ms | 1.045 ms | 0.726 ms | 0.726 ms | 1.192 ms | 2.070 ms | 1.192 ms | 2.073 ms | 0.726 ms | 0.897 ms | 3.056 ms | 0.950 ms | 0.726 ms | 1.883 ms | 3.056 ms | 0.512 ms | +2.774 ms | 4.82× |
| Elementwise / Norm | 0.472 ms | 0.482 ms | 0.473 ms | 0.478 ms | 0.473 ms | 0.472 ms | 0.472 ms | 0.474 ms | 0.477 ms | 0.474 ms | 0.477 ms | 0.472 ms | 0.473 ms | 0.481 ms | 0.473 ms | 0.472 ms | 0.476 ms | 0.481 ms | 0.471 ms | +0.010 ms | 1.02× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`l20` 单卡吞吐(tokens/s/gpu)= **14.6**,`b300_sxm` = **167.0**,后者高 **11.46×**。问:为什么 `l20` 吞吐更低?

### 第一步:`l20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `l20` 的 TPOT?

| 算子大类 | `l20` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 34.095  (49.7%) | 2.461  (41.1%) |
| Attention | 30.577  (44.5%) | 2.330  (38.9%) |
| GEMM | 3.500  (5.1%) | 0.726  (12.1%) |

### 第三步:根因 —— 哪个硬件轴让 `l20` 受限?

- **MoE 计算**(`l20` 耗 **34.10 ms**,占 50%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `l20` 此轴 = 8.000e+12,`b300_sxm` = 8.640e+11(差 **0.11×**)。  若 `l20` 拥有 `b300_sxm` 的 mem_bw,这段延时会降到 ≈ 315.70 ms(省 -281.60 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`l20` 耗 **30.58 ms**,占 45%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `l20` 此轴 = 8.000e+12,`b300_sxm` = 8.640e+11(差 **0.11×**)。  若 `l20` 拥有 `b300_sxm` 的 mem_bw,这段延时会降到 ≈ 283.12 ms(省 -252.55 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`l20` 耗 **3.50 ms**,占 5%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `l20` 此轴 = 8.000e+12,`b300_sxm` = 8.640e+11(差 **0.11×**)。  若 `l20` 拥有 `b300_sxm` 的 mem_bw,这段延时会降到 ≈ 32.41 ms(省 -28.91 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **5.989 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.989 ms |
| TPOT(decode 平均每 token) | 5.989 ms |
| tokens/s/gpu | 167.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.026 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.897 ms |
| MFU(Σ sol_math / 每步实测) | 0.43% |
| MBU(Σ sol_mem / 每步实测)  | 48.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2.461 | 41.1% | 7 |
| Attention | 2.330 | 38.9% | 7 |
| GEMM | 0.726 | 12.1% | 28 |
| Elementwise / Norm | 0.472 | 7.9% | 28 |
| **合计** | **5.989** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `13,125,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `2,250,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `13,125,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `tc_flops_nvfp4` | `13,125,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| 单 decode step 延时(= TPOT) | **68.655 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 68.655 ms |
| TPOT(decode 平均每 token) | 68.655 ms |
| tokens/s/gpu | 14.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.343 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 45.062 ms |
| MFU(Σ sol_math / 每步实测) | 0.50% |
| MBU(Σ sol_mem / 每步实测)  | 65.64% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **716.42** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 34.095 | 49.7% | 7 |
| Attention | 30.577 | 44.5% | 7 |
| GEMM | 3.500 | 5.1% | 28 |
| Elementwise / Norm | 0.482 | 0.7% | 28 |
| **合计** | **68.655** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `864,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `478,000,000,000,000` |
| `indexer_fp8_tc_flops` | `478,000,000,000,000` |
| `attn_tc_flops` | `239,000,000,000,000` |
| `float16_tc_flops` | `239,000,000,000,000` |
| `fp8_tc_flops` | `478,000,000,000,000` |
| `int8_tc_flops` | `478,000,000,000,000` |
| `tc_flops_float16` | `239,000,000,000,000` |
| `tc_flops_fp8` | `478,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0185239` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00471281` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **15.147 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.147 ms |
| TPOT(decode 平均每 token) | 15.147 ms |
| tokens/s/gpu | 66.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.554 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.496 ms |
| MFU(Σ sol_math / 每步实测) | 3.66% |
| MBU(Σ sol_mem / 每步实测)  | 62.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **716.42** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.185 | 47.4% | 7 |
| Attention | 6.444 | 42.5% | 7 |
| GEMM | 1.045 | 6.9% | 28 |
| Elementwise / Norm | 0.473 | 3.1% | 28 |
| **合计** | **15.147** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `148,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00397624` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00397624` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **26.743 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.743 ms |
| TPOT(decode 平均每 token) | 26.743 ms |
| tokens/s/gpu | 37.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.231 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 17.242 ms |
| MFU(Σ sol_math / 每步实测) | 0.86% |
| MBU(Σ sol_mem / 每步实测)  | 64.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 12.329 | 46.1% | 7 |
| Attention | 11.547 | 43.2% | 7 |
| GEMM | 2.389 | 8.9% | 28 |
| Elementwise / Norm | 0.478 | 1.8% | 28 |
| **合计** | **26.743** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,344,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,098,000,000,000,000` |
| `indexer_fp8_tc_flops` | `549,000,000,000,000` |
| `attn_tc_flops` | `274,000,000,000,000` |
| `float16_tc_flops` | `274,000,000,000,000` |
| `fp8_tc_flops` | `549,000,000,000,000` |
| `fp4_tc_flops` | `1,098,000,000,000,000` |
| `int8_tc_flops` | `549,000,000,000,000` |
| `tc_flops_float16` | `274,000,000,000,000` |
| `tc_flops_nvfp4` | `1,098,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00303605` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0120075` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0120075` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00303605` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **15.147 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.147 ms |
| TPOT(decode 平均每 token) | 15.147 ms |
| tokens/s/gpu | 66.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.554 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.496 ms |
| MFU(Σ sol_math / 每步实测) | 3.66% |
| MBU(Σ sol_mem / 每步实测)  | 62.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **716.42** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.185 | 47.4% | 7 |
| Attention | 6.444 | 42.5% | 7 |
| GEMM | 1.045 | 6.9% | 28 |
| Elementwise / Norm | 0.473 | 3.1% | 28 |
| **合计** | **15.147** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,100,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `296,000,000,000,000` |
| `indexer_fp8_tc_flops` | `296,000,000,000,000` |
| `attn_tc_flops` | `148,000,000,000,000` |
| `float16_tc_flops` | `148,000,000,000,000` |
| `fp8_tc_flops` | `296,000,000,000,000` |
| `int8_tc_flops` | `296,000,000,000,000` |
| `tc_flops_float16` | `148,000,000,000,000` |
| `tc_flops_fp8` | `296,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00397624` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00397624` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000997778` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **5.989 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.989 ms |
| TPOT(decode 平均每 token) | 5.989 ms |
| tokens/s/gpu | 167.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.025 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.897 ms |
| MFU(Σ sol_math / 每步实测) | 0.42% |
| MBU(Σ sol_mem / 每步实测)  | 48.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 185.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2.461 | 41.1% | 7 |
| Attention | 2.330 | 38.9% | 7 |
| GEMM | 0.726 | 12.1% | 28 |
| Elementwise / Norm | 0.472 | 7.9% | 28 |
| **合计** | **5.989** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `2,500,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `tc_flops_nvfp4` | `10,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **5.989 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.989 ms |
| TPOT(decode 平均每 token) | 5.989 ms |
| tokens/s/gpu | 167.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.023 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.897 ms |
| MFU(Σ sol_math / 每步实测) | 0.38% |
| MBU(Σ sol_mem / 每步实测)  | 48.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 277.5  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2.461 | 41.1% | 7 |
| Attention | 2.330 | 38.9% | 7 |
| GEMM | 0.726 | 12.1% | 28 |
| Elementwise / Norm | 0.472 | 7.9% | 28 |
| **合计** | **5.989** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `15,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,000,000,000,000,000` |
| `attn_tc_flops` | `2,500,000,000,000,000` |
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `15,000,000,000,000,000` |
| `int8_tc_flops` | `165,000,000,000,000` |
| `tc_flops_float16` | `2,500,000,000,000,000` |
| `tc_flops_nvfp4` | `15,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **18.346 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 18.346 ms |
| TPOT(decode 平均每 token) | 18.346 ms |
| tokens/s/gpu | 54.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.083 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.622 ms |
| MFU(Σ sol_math / 每步实测) | 0.45% |
| MBU(Σ sol_mem / 每步实测)  | 63.35% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **716.42** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.794 | 47.9% | 7 |
| Attention | 7.886 | 43.0% | 7 |
| GEMM | 1.192 | 6.5% | 28 |
| Elementwise / Norm | 0.474 | 2.6% | 28 |
| **合计** | **18.346** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `989,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00486103` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00486103` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **22.602 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 22.602 ms |
| TPOT(decode 平均每 token) | 22.602 ms |
| tokens/s/gpu | 44.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.155 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.483 ms |
| MFU(Σ sol_math / 每步实测) | 0.69% |
| MBU(Σ sol_mem / 每步实测)  | 64.08% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 10.356 | 45.8% | 7 |
| Attention | 9.699 | 42.9% | 7 |
| GEMM | 2.070 | 9.2% | 28 |
| Elementwise / Norm | 0.477 | 2.1% | 28 |
| **合计** | **22.602** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,600,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,600,000,000,000,000` |
| `indexer_fp8_tc_flops` | `800,000,000,000,000` |
| `attn_tc_flops` | `425,000,000,000,000` |
| `float16_tc_flops` | `425,000,000,000,000` |
| `fp8_tc_flops` | `800,000,000,000,000` |
| `fp4_tc_flops` | `1,600,000,000,000,000` |
| `int8_tc_flops` | `800,000,000,000,000` |
| `tc_flops_float16` | `425,000,000,000,000` |
| `tc_flops_nvfp4` | `1,600,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00255183` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0101106` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0101106` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00255183` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **18.346 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 18.346 ms |
| TPOT(decode 平均每 token) | 18.346 ms |
| tokens/s/gpu | 54.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.083 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.622 ms |
| MFU(Σ sol_math / 每步实测) | 0.45% |
| MBU(Σ sol_mem / 每步实测)  | 63.35% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **716.42** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 8.794 | 47.9% | 7 |
| Attention | 7.886 | 43.0% | 7 |
| GEMM | 1.192 | 6.5% | 28 |
| Elementwise / Norm | 0.474 | 2.6% | 28 |
| **合计** | **18.346** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,350,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,979,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,979,000,000,000,000` |
| `attn_tc_flops` | `989,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,979,000,000,000,000` |
| `int8_tc_flops` | `1,979,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `tc_flops_fp8` | `1,979,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00486103` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00486103` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00122082` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **22.643 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 22.643 ms |
| TPOT(decode 平均每 token) | 22.643 ms |
| tokens/s/gpu | 44.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.130 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 14.510 ms |
| MFU(Σ sol_math / 每步实测) | 0.58% |
| MBU(Σ sol_mem / 每步实测)  | 64.08% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 10.376 | 45.8% | 7 |
| Attention | 9.717 | 42.9% | 7 |
| GEMM | 2.073 | 9.2% | 28 |
| Elementwise / Norm | 0.477 | 2.1% | 28 |
| **合计** | **22.643** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,597,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `2,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,000,000,000,000,000` |
| `attn_tc_flops` | `468,000,000,000,000` |
| `float16_tc_flops` | `468,000,000,000,000` |
| `fp8_tc_flops` | `1,000,000,000,000,000` |
| `fp4_tc_flops` | `2,000,000,000,000,000` |
| `int8_tc_flops` | `1,000,000,000,000,000` |
| `tc_flops_float16` | `468,000,000,000,000` |
| `tc_flops_nvfp4` | `2,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00255661` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0101293` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0101293` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00255661` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **5.989 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.989 ms |
| TPOT(decode 平均每 token) | 5.989 ms |
| tokens/s/gpu | 167.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.028 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.897 ms |
| MFU(Σ sol_math / 每步实测) | 0.47% |
| MBU(Σ sol_mem / 每步实测)  | 48.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 180.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2.461 | 41.1% | 7 |
| Attention | 2.330 | 38.9% | 7 |
| GEMM | 0.726 | 12.1% | 28 |
| Elementwise / Norm | 0.472 | 7.9% | 28 |
| **合计** | **5.989** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `9,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `4,500,000,000,000,000` |
| `attn_tc_flops` | `2,250,000,000,000,000` |
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_float16` | `2,250,000,000,000,000` |
| `tc_flops_nvfp4` | `9,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **11.913 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.913 ms |
| TPOT(decode 平均每 token) | 11.913 ms |
| tokens/s/gpu | 83.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.404 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.346 ms |
| MFU(Σ sol_math / 每步实测) | 3.39% |
| MBU(Σ sol_mem / 每步实测)  | 61.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **716.42** / 192.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.558 | 46.7% | 7 |
| Attention | 4.985 | 41.8% | 7 |
| GEMM | 0.897 | 7.5% | 28 |
| Elementwise / Norm | 0.473 | 4.0% | 28 |
| **合计** | **11.913** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `5,300,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `406,000,000,000,000` |
| `indexer_fp8_tc_flops` | `406,000,000,000,000` |
| `attn_tc_flops` | `203,000,000,000,000` |
| `float16_tc_flops` | `203,000,000,000,000` |
| `fp8_tc_flops` | `406,000,000,000,000` |
| `int8_tc_flops` | `406,000,000,000,000` |
| `tc_flops_float16` | `203,000,000,000,000` |
| `tc_flops_fp8` | `406,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000772084` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00307942` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00307942` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000772084` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| 单 decode step 延时(= TPOT) | **58.970 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 58.970 ms |
| TPOT(decode 平均每 token) | 58.970 ms |
| tokens/s/gpu | 17.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.248 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.625 ms |
| MFU(Σ sol_math / 每步实测) | 0.42% |
| MBU(Σ sol_mem / 每步实测)  | 65.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **716.42** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 29.225 | 49.6% | 7 |
| Attention | 26.209 | 44.4% | 7 |
| GEMM | 3.056 | 5.2% | 28 |
| Elementwise / Norm | 0.481 | 0.8% | 28 |
| **合计** | **58.970** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `330,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0159303` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0159303` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **13.064 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 13.064 ms |
| TPOT(decode 平均每 token) | 13.064 ms |
| tokens/s/gpu | 76.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.083 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8.111 ms |
| MFU(Σ sol_math / 每步实测) | 0.63% |
| MBU(Σ sol_mem / 每步实测)  | 62.09% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **716.42** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.137 | 47.0% | 7 |
| Attention | 5.504 | 42.1% | 7 |
| GEMM | 0.950 | 7.3% | 28 |
| Elementwise / Norm | 0.473 | 3.6% | 28 |
| **合计** | **13.064** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `4,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,978,000,000,000,000` |
| `indexer_fp8_tc_flops` | `1,978,000,000,000,000` |
| `attn_tc_flops` | `989,000,000,000,000` |
| `float16_tc_flops` | `989,000,000,000,000` |
| `fp8_tc_flops` | `1,978,000,000,000,000` |
| `int8_tc_flops` | `1,978,000,000,000,000` |
| `tc_flops_float16` | `989,000,000,000,000` |
| `tc_flops_fp8` | `1,978,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000852424` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00339883` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00339883` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000852424` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **5.989 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 5.989 ms |
| TPOT(decode 平均每 token) | 5.989 ms |
| tokens/s/gpu | 167.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.025 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2.897 ms |
| MFU(Σ sol_math / 每步实测) | 0.42% |
| MBU(Σ sol_mem / 每步实测)  | 48.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 2.461 | 41.1% | 7 |
| Attention | 2.330 | 38.9% | 7 |
| GEMM | 0.726 | 12.1% | 28 |
| Elementwise / Norm | 0.472 | 7.9% | 28 |
| **合计** | **5.989** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `8,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `10,066,000,000,000,000` |
| `indexer_fp8_tc_flops` | `5,033,000,000,000,000` |
| `attn_tc_flops` | `2,516,600,000,000,000` |
| `float16_tc_flops` | `2,516,600,000,000,000` |
| `fp8_tc_flops` | `5,033,000,000,000,000` |
| `fp4_tc_flops` | `10,066,000,000,000,000` |
| `int8_tc_flops` | `5,033,000,000,000,000` |
| `tc_flops_float16` | `2,516,600,000,000,000` |
| `tc_flops_nvfp4` | `10,066,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00204277` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000511673` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| 单 decode step 延时(= TPOT) | **20.186 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 20.186 ms |
| TPOT(decode 平均每 token) | 20.186 ms |
| tokens/s/gpu | 49.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.151 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.874 ms |
| MFU(Σ sol_math / 每步实测) | 0.75% |
| MBU(Σ sol_mem / 每步实测)  | 63.78% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 9.206 | 45.6% | 7 |
| Attention | 8.621 | 42.7% | 7 |
| GEMM | 1.883 | 9.3% | 28 |
| Elementwise / Norm | 0.476 | 2.4% | 28 |
| **合计** | **20.186** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,800,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,678,000,000,000,000` |
| `indexer_fp8_tc_flops` | `838,000,000,000,000` |
| `attn_tc_flops` | `419,000,000,000,000` |
| `float16_tc_flops` | `419,000,000,000,000` |
| `fp8_tc_flops` | `838,000,000,000,000` |
| `fp4_tc_flops` | `1,678,000,000,000,000` |
| `int8_tc_flops` | `838,000,000,000,000` |
| `tc_flops_float16` | `419,000,000,000,000` |
| `tc_flops_nvfp4` | `1,678,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0022691` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00899982` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00899982` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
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
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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
| 单 decode step 延时(= TPOT) | **58.970 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 58.970 ms |
| TPOT(decode 平均每 token) | 58.970 ms |
| tokens/s/gpu | 17.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.248 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 38.625 ms |
| MFU(Σ sol_math / 每步实测) | 0.42% |
| MBU(Σ sol_mem / 每步实测)  | 65.50% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 708.52 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **716.42** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 29.225 | 49.6% | 7 |
| Attention | 26.209 | 44.4% | 7 |
| GEMM | 3.056 | 5.2% | 28 |
| Elementwise / Norm | 0.481 | 0.8% | 28 |
| **合计** | **58.970** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `1,008,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `661,000,000,000,000` |
| `indexer_fp8_tc_flops` | `661,000,000,000,000` |
| `attn_tc_flops` | `330,000,000,000,000` |
| `float16_tc_flops` | `330,000,000,000,000` |
| `fp8_tc_flops` | `661,000,000,000,000` |
| `int8_tc_flops` | `661,000,000,000,000` |
| `tc_flops_float16` | `330,000,000,000,000` |
| `tc_flops_fp8` | `661,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0159303` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.0159303` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00404296` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`vera_rubin`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **3.222 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 3.222 ms |
| TPOT(decode 平均每 token) | 3.222 ms |
| tokens/s/gpu | 310.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.007 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1.053 ms |
| MFU(Σ sol_math / 每步实测) | 0.21% |
| MBU(Σ sol_mem / 每步实测)  | 32.69% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 288.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 1.143 | 35.5% | 7 |
| Attention | 1.095 | 34.0% | 7 |
| GEMM | 0.512 | 15.9% | 28 |
| Elementwise / Norm | 0.471 | 14.6% | 28 |
| **合计** | **3.222** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `22,000,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `50,000,000,000,000,000` |
| `indexer_fp8_tc_flops` | `17,500,000,000,000,000` |
| `attn_tc_flops` | `8,750,000,000,000,000` |
| `float16_tc_flops` | `8,750,000,000,000,000` |
| `fp8_tc_flops` | `17,500,000,000,000,000` |
| `fp4_tc_flops` | `50,000,000,000,000,000` |
| `int8_tc_flops` | `550,000,000,000,000` |
| `tc_flops_float16` | `8,750,000,000,000,000` |
| `tc_flops_nvfp4` | `50,000,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000186138` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.000744035` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.000744035` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.000186138` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

