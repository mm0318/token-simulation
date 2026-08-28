# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e ppu_m890p ppu_m890l ppu_m530 --model zai-org/GLM-5 --best-parallel --wordy --quant best --db-mode sol empirical --tpot-slo 50 --isl 4000 32000 64000 --osl 200 --report results/llm-decode-GLM5.md
```
# 紧凑汇总

> **模型**:zai-org/GLM-5  **量化**:`nvfp4`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `rtx_pro_5000` | `SOL` | 1/1/1 | 1 | **60** | 1.0% | 0.56x | 1 | **59** | 1.1% | 0.55x | 1 | **58** | 1.3% | 0.55x |
| `h20_96gb` | `SOL` | 1/1/1 | 1 | **107** | 4.5% | 1.00x | 1 | **106** | 5.2% | 1.00x | 1 | **105** | 5.8% | 1.00x |
| `mi308x` | `SOL` | 1/1/1 | 1 | **138** | 4.3% | 1.29x | 1 | **137** | 4.9% | 1.29x | 1 | **136** | 5.5% | 1.29x |
| `h20` | `SOL` | 1/1/1 | 1 | **107** | 4.5% | 1.00x | 1 | **106** | 5.2% | 1.00x | 1 | **105** | 5.8% | 1.00x |
| `rtx4090_48gb` | `SOL` | 1/1/1 | 1 | **26** | 0.5% | 0.25x | 1 | **26** | 0.6% | 0.25x | 1 | **26** | 0.6% | 0.25x |
| `h800_sxm` | `SOL` | 1/1/1 | 1 | **87** | 0.6% | 0.82x | 1 | **87** | 0.6% | 0.82x | 1 | **86** | 0.7% | 0.82x |
| `rtx_pro_6000` | `SOL` | 1/1/1 | 1 | **71** | 0.7% | 0.66x | 1 | **70** | 0.8% | 0.66x | 1 | **69** | 0.9% | 0.65x |
| `b300_sxm` | `SOL` | 1/1/1 | 1 | **355** | 0.6% | 3.31x | 1 | **350** | 0.7% | 3.30x | 1 | **345** | 0.9% | 3.28x |
| `ascend_950pr` | `SOL` | 1/1/1 | 1 | **71** | 0.8% | 0.66x | 1 | **70** | 0.9% | 0.66x | 1 | **69** | 1.1% | 0.66x |
| `rtx4090` | `SOL` | 1/1/1 | 1 | **26** | 0.5% | 0.25x | 1 | **26** | 0.6% | 0.25x | 1 | **26** | 0.6% | 0.25x |
| `l20` | `SOL` | 1/1/1 | 1 | **23** | 0.6% | 0.21x | 1 | **22** | 0.7% | 0.21x | 1 | **22** | 0.8% | 0.21x |
| `mi355x` | `SOL` | 1/1/1 | 1 | **355** | 0.6% | 3.31x | 1 | **350** | 0.7% | 3.30x | 1 | **345** | 0.9% | 3.28x |
| `rtx5090` | `SOL` | 1/1/1 | 1 | **80** | 0.8% | 0.75x | 1 | **79** | 1.0% | 0.74x | 1 | **78** | 1.2% | 0.74x |
| `ppu_m530` | `SOL` | 1/1/1 | 1 | **106** | 1.9% | 0.99x | 1 | **105** | 2.3% | 0.99x | 1 | **104** | 2.7% | 0.98x |
| `h100_sxm` | `SOL` | 1/1/1 | 1 | **87** | 0.6% | 0.82x | 1 | **87** | 0.6% | 0.82x | 1 | **86** | 0.7% | 0.82x |
| `ppu_m890l` | `SOL` | 1/1/1 | 1 | **151** | 1.7% | 1.41x | 1 | **149** | 2.1% | 1.40x | 1 | **147** | 2.4% | 1.39x |
| `ppu_m890p` | `SOL` | 1/1/1 | 1 | **151** | 1.6% | 1.41x | 1 | **149** | 1.9% | 1.40x | 1 | **147** | 2.2% | 1.39x |
| `gb200` | `SOL` | 1/1/1 | 1 | **355** | 0.6% | 3.31x | 1 | **350** | 0.7% | 3.30x | 1 | **345** | 0.9% | 3.28x |
| `h200_sxm` | `SOL` | 1/1/1 | 1 | **125** | 0.8% | 1.17x | 1 | **124** | 0.9% | 1.17x | 1 | **123** | 1.0% | 1.17x |
| `gb300` | `SOL` | 1/1/1 | 1 | **355** | 0.5% | 3.31x | 1 | **350** | 0.7% | 3.30x | 1 | **345** | 0.8% | 3.28x |
| `b200_sxm` | `SOL` | 1/1/1 | 1 | **355** | 0.7% | 3.31x | 1 | **350** | 0.8% | 3.30x | 1 | **345** | 1.0% | 3.28x |
| `h20` | `EMPIRICAL` | 1/1/1 | 1 | **67** | 2.9% | 1.00x | 1 | **67** | 3.2% | 1.00x | 1 | **66** | 3.7% | 1.00x |
| `h20_96gb` | `EMPIRICAL` | 1/1/1 | 1 | **67** | 2.9% | 1.00x | 1 | **67** | 3.2% | 1.00x | 1 | **66** | 3.7% | 1.00x |
| `h200_sxm` | `EMPIRICAL` | 1/1/1 | 1 | **78** | 0.5% | 1.16x | 1 | **77** | 0.6% | 1.16x | 1 | **77** | 0.6% | 1.16x |
| `b200_sxm` | `EMPIRICAL` | 1/1/1 | 1 | **171** | 0.3% | 2.54x | 1 | **169** | 0.4% | 2.54x | 1 | **167** | 0.5% | 2.53x |
| `gb300` | `EMPIRICAL` | 1/1/1 | 1 | **171** | 0.3% | 2.54x | 1 | **169** | 0.3% | 2.54x | 1 | **167** | 0.4% | 2.53x |
| `h800_sxm` | `EMPIRICAL` | 1/1/1 | 1 | **56** | 0.4% | 0.83x | 1 | **55** | 0.4% | 0.83x | 1 | **55** | 0.5% | 0.83x |
| `mi308x` | `EMPIRICAL` | 1/1/1 | 1 | **86** | 2.7% | 1.27x | 1 | **85** | 3.0% | 1.27x | 1 | **84** | 3.4% | 1.27x |
| `b300_sxm` | `EMPIRICAL` | 1/1/1 | 1 | **171** | 0.3% | 2.54x | 1 | **169** | 0.4% | 2.54x | 1 | **167** | 0.4% | 2.53x |
| `gb200` | `EMPIRICAL` | 1/1/1 | 1 | **171** | 0.3% | 2.54x | 1 | **169** | 0.4% | 2.54x | 1 | **167** | 0.4% | 2.53x |
| `rtx4090` | `EMPIRICAL` | 1/1/1 | 1 | **17** | 0.3% | 0.26x | 1 | **17** | 0.4% | 0.26x | 1 | **17** | 0.4% | 0.26x |
| `ppu_m890p` | `EMPIRICAL` | 1/1/1 | 1 | **93** | 1.0% | 1.38x | 1 | **92** | 1.2% | 1.38x | 1 | **90** | 1.4% | 1.37x |
| `h100_sxm` | `EMPIRICAL` | 1/1/1 | 1 | **56** | 0.4% | 0.83x | 1 | **55** | 0.4% | 0.83x | 1 | **55** | 0.5% | 0.83x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/1/1 | 1 | **17** | 0.3% | 0.26x | 1 | **17** | 0.4% | 0.26x | 1 | **17** | 0.4% | 0.26x |
| `ascend_950pr` | `EMPIRICAL` | 1/1/1 | 1 | **46** | 0.5% | 0.68x | 1 | **45** | 0.6% | 0.68x | 1 | **44** | 0.7% | 0.67x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/1/1 | 1 | **39** | 0.6% | 0.57x | 1 | **38** | 0.7% | 0.57x | 1 | **37** | 0.9% | 0.57x |
| `l20` | `EMPIRICAL` | 1/1/1 | 1 | **15** | 0.4% | 0.22x | 1 | **15** | 0.4% | 0.22x | 1 | **15** | 0.5% | 0.22x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/1/1 | 1 | **46** | 0.4% | 0.68x | 1 | **45** | 0.5% | 0.67x | 1 | **44** | 0.6% | 0.67x |
| `ppu_m890l` | `EMPIRICAL` | 1/1/1 | 1 | **93** | 1.1% | 1.38x | 1 | **92** | 1.3% | 1.38x | 1 | **90** | 1.5% | 1.37x |
| `ppu_m530` | `EMPIRICAL` | 1/1/1 | 1 | **67** | 1.2% | 1.00x | 1 | **66** | 1.4% | 0.99x | 1 | **65** | 1.7% | 0.99x |
| `rtx5090` | `EMPIRICAL` | 1/1/1 | 1 | **51** | 0.5% | 0.76x | 1 | **50** | 0.6% | 0.76x | 1 | **50** | 0.7% | 0.75x |
| `mi355x` | `EMPIRICAL` | 1/1/1 | 1 | **171** | 0.3% | 2.54x | 1 | **169** | 0.4% | 2.54x | 1 | **167** | 0.4% | 2.53x |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (decode)

> **模型**:zai-org/GLM-5  **并行**:TP=1 DP=1 EP=1 MoE-TP=1  **量化 baseline**:`nvfp4` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TPOT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TPOT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TPOT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `rtx_pro_5000` | `SOL` | 1 | 16.8 ms | **60** | 1 | 17.0 ms | **59** | 1 | 17.2 ms | **58** |
| `h20_96gb` | `SOL` | 1 | 9.3 ms | **107** | 1 | 9.4 ms | **106** | 1 | 9.5 ms | **105** |
| `mi308x` | `SOL` | 1 | 7.2 ms | **138** | 1 | 7.3 ms | **137** | 1 | 7.3 ms | **136** |
| `h20` | `SOL` | 1 | 9.3 ms | **107** | 1 | 9.4 ms | **106** | 1 | 9.5 ms | **105** |
| `rtx4090_48gb` | `SOL` | 1 | 38.0 ms | **26** | 1 | 38.3 ms | **26** | 1 | 38.6 ms | **26** |
| `h800_sxm` | `SOL` | 1 | 11.4 ms | **87** | 1 | 11.5 ms | **87** | 1 | 11.6 ms | **86** |
| `rtx_pro_6000` | `SOL` | 1 | 14.1 ms | **71** | 1 | 14.3 ms | **70** | 1 | 14.5 ms | **69** |
| `b300_sxm` | `SOL` | 1 | 2.8 ms | **355** | 1 | 2.9 ms | **350** | 1 | 2.9 ms | **345** |
| `ascend_950pr` | `SOL` | 1 | 14.1 ms | **71** | 1 | 14.3 ms | **70** | 1 | 14.5 ms | **69** |
| `rtx4090` | `SOL` | 1 | 38.0 ms | **26** | 1 | 38.3 ms | **26** | 1 | 38.6 ms | **26** |
| `l20` | `SOL` | 1 | 44.3 ms | **23** | 1 | 44.7 ms | **22** | 1 | 45.1 ms | **22** |
| `mi355x` | `SOL` | 1 | 2.8 ms | **355** | 1 | 2.9 ms | **350** | 1 | 2.9 ms | **345** |
| `rtx5090` | `SOL` | 1 | 12.5 ms | **80** | 1 | 12.7 ms | **79** | 1 | 12.9 ms | **78** |
| `ppu_m530` | `SOL` | 1 | 9.4 ms | **106** | 1 | 9.5 ms | **105** | 1 | 9.7 ms | **104** |
| `h100_sxm` | `SOL` | 1 | 11.4 ms | **87** | 1 | 11.5 ms | **87** | 1 | 11.6 ms | **86** |
| `ppu_m890l` | `SOL` | 1 | 6.6 ms | **151** | 1 | 6.7 ms | **149** | 1 | 6.8 ms | **147** |
| `ppu_m890p` | `SOL` | 1 | 6.6 ms | **151** | 1 | 6.7 ms | **149** | 1 | 6.8 ms | **147** |
| `gb200` | `SOL` | 1 | 2.8 ms | **355** | 1 | 2.9 ms | **350** | 1 | 2.9 ms | **345** |
| `h200_sxm` | `SOL` | 1 | 8.0 ms | **125** | 1 | 8.0 ms | **124** | 1 | 8.1 ms | **123** |
| `gb300` | `SOL` | 1 | 2.8 ms | **355** | 1 | 2.9 ms | **350** | 1 | 2.9 ms | **345** |
| `b200_sxm` | `SOL` | 1 | 2.8 ms | **355** | 1 | 2.9 ms | **350** | 1 | 2.9 ms | **345** |
| `h20` | `EMPIRICAL` | 1 | 14.8 ms | **67** | 1 | 15.0 ms | **67** | 1 | 15.1 ms | **66** |
| `h20_96gb` | `EMPIRICAL` | 1 | 14.8 ms | **67** | 1 | 15.0 ms | **67** | 1 | 15.1 ms | **66** |
| `h200_sxm` | `EMPIRICAL` | 1 | 12.8 ms | **78** | 1 | 12.9 ms | **77** | 1 | 13.1 ms | **77** |
| `b200_sxm` | `EMPIRICAL` | 1 | 5.8 ms | **171** | 1 | 5.9 ms | **169** | 1 | 6.0 ms | **167** |
| `gb300` | `EMPIRICAL` | 1 | 5.8 ms | **171** | 1 | 5.9 ms | **169** | 1 | 6.0 ms | **167** |
| `h800_sxm` | `EMPIRICAL` | 1 | 18.0 ms | **56** | 1 | 18.1 ms | **55** | 1 | 18.3 ms | **55** |
| `mi308x` | `EMPIRICAL` | 1 | 11.7 ms | **86** | 1 | 11.8 ms | **85** | 1 | 11.9 ms | **84** |
| `b300_sxm` | `EMPIRICAL` | 1 | 5.8 ms | **171** | 1 | 5.9 ms | **169** | 1 | 6.0 ms | **167** |
| `gb200` | `EMPIRICAL` | 1 | 5.8 ms | **171** | 1 | 5.9 ms | **169** | 1 | 6.0 ms | **167** |
| `rtx4090` | `EMPIRICAL` | 1 | 57.7 ms | **17** | 1 | 58.3 ms | **17** | 1 | 59.0 ms | **17** |
| `ppu_m890p` | `EMPIRICAL` | 1 | 10.7 ms | **93** | 1 | 10.9 ms | **92** | 1 | 11.1 ms | **90** |
| `h100_sxm` | `EMPIRICAL` | 1 | 18.0 ms | **56** | 1 | 18.1 ms | **55** | 1 | 18.3 ms | **55** |
| `rtx4090_48gb` | `EMPIRICAL` | 1 | 57.7 ms | **17** | 1 | 58.3 ms | **17** | 1 | 59.0 ms | **17** |
| `ascend_950pr` | `EMPIRICAL` | 1 | 21.8 ms | **46** | 1 | 22.2 ms | **45** | 1 | 22.6 ms | **44** |
| `rtx_pro_5000` | `EMPIRICAL` | 1 | 25.8 ms | **39** | 1 | 26.3 ms | **38** | 1 | 26.7 ms | **37** |
| `l20` | `EMPIRICAL` | 1 | 67.2 ms | **15** | 1 | 67.9 ms | **15** | 1 | 68.7 ms | **15** |
| `rtx_pro_6000` | `EMPIRICAL` | 1 | 21.9 ms | **46** | 1 | 22.2 ms | **45** | 1 | 22.6 ms | **44** |
| `ppu_m890l` | `EMPIRICAL` | 1 | 10.7 ms | **93** | 1 | 10.9 ms | **92** | 1 | 11.1 ms | **90** |
| `ppu_m530` | `EMPIRICAL` | 1 | 14.8 ms | **67** | 1 | 15.1 ms | **66** | 1 | 15.4 ms | **65** |
| `rtx5090` | `EMPIRICAL` | 1 | 19.5 ms | **51** | 1 | 19.8 ms | **50** | 1 | 20.2 ms | **50** |
| `mi355x` | `EMPIRICAL` | 1 | 5.8 ms | **171** | 1 | 5.9 ms | **169** | 1 | 6.0 ms | **167** |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — | — | — | — | — | — | — |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `rtx_pro_5000` | `SOL` | 1.0% | 100.0% | 0% | 1.1% | 100.0% | 0% | 1.3% | 100.0% | 0% |
| `h20_96gb` | `SOL` | 4.5% | 100.0% | 0% | 5.2% | 100.0% | 0% | 5.8% | 100.0% | 0% |
| `mi308x` | `SOL` | 4.3% | 100.0% | 0% | 4.9% | 100.0% | 0% | 5.5% | 100.0% | 0% |
| `h20` | `SOL` | 4.5% | 100.0% | 0% | 5.2% | 100.0% | 0% | 5.8% | 100.0% | 0% |
| `rtx4090_48gb` | `SOL` | 0.5% | 100.0% | 0% | 0.6% | 100.0% | 0% | 0.6% | 100.0% | 0% |
| `h800_sxm` | `SOL` | 0.6% | 100.0% | 0% | 0.6% | 100.0% | 0% | 0.7% | 100.0% | 0% |
| `rtx_pro_6000` | `SOL` | 0.7% | 100.0% | 0% | 0.8% | 100.0% | 0% | 0.9% | 100.0% | 0% |
| `b300_sxm` | `SOL` | 0.6% | 100.0% | 0% | 0.7% | 100.0% | 0% | 0.9% | 100.0% | 0% |
| `ascend_950pr` | `SOL` | 0.8% | 100.0% | 0% | 0.9% | 100.0% | 0% | 1.1% | 100.0% | 0% |
| `rtx4090` | `SOL` | 0.5% | 100.0% | 0% | 0.6% | 100.0% | 0% | 0.6% | 100.0% | 0% |
| `l20` | `SOL` | 0.6% | 100.0% | 0% | 0.7% | 100.0% | 0% | 0.8% | 100.0% | 0% |
| `mi355x` | `SOL` | 0.6% | 100.0% | 0% | 0.7% | 100.0% | 0% | 0.9% | 100.0% | 0% |
| `rtx5090` | `SOL` | 0.8% | 100.0% | 0% | 1.0% | 100.0% | 0% | 1.2% | 100.0% | 0% |
| `ppu_m530` | `SOL` | 1.9% | 100.0% | 0% | 2.3% | 100.0% | 0% | 2.7% | 100.0% | 0% |
| `h100_sxm` | `SOL` | 0.6% | 100.0% | 0% | 0.6% | 100.0% | 0% | 0.7% | 100.0% | 0% |
| `ppu_m890l` | `SOL` | 1.7% | 100.0% | 0% | 2.1% | 100.0% | 0% | 2.4% | 100.0% | 0% |
| `ppu_m890p` | `SOL` | 1.6% | 100.0% | 0% | 1.9% | 100.0% | 0% | 2.2% | 100.0% | 0% |
| `gb200` | `SOL` | 0.6% | 100.0% | 0% | 0.7% | 100.0% | 0% | 0.9% | 100.0% | 0% |
| `h200_sxm` | `SOL` | 0.8% | 100.0% | 0% | 0.9% | 100.0% | 0% | 1.0% | 100.0% | 0% |
| `gb300` | `SOL` | 0.5% | 100.0% | 0% | 0.7% | 100.0% | 0% | 0.8% | 100.0% | 0% |
| `b200_sxm` | `SOL` | 0.7% | 100.0% | 0% | 0.8% | 100.0% | 0% | 1.0% | 100.0% | 0% |
| `h20` | `EMPIRICAL` | 2.9% | 62.9% | 0% | 3.2% | 62.8% | 0% | 3.7% | 62.7% | 0% |
| `h20_96gb` | `EMPIRICAL` | 2.9% | 62.9% | 0% | 3.2% | 62.8% | 0% | 3.7% | 62.7% | 0% |
| `h200_sxm` | `EMPIRICAL` | 0.5% | 62.3% | 0% | 0.6% | 62.2% | 0% | 0.6% | 62.1% | 0% |
| `b200_sxm` | `EMPIRICAL` | 0.3% | 48.3% | 0% | 0.4% | 48.3% | 0% | 0.5% | 48.4% | 0% |
| `gb300` | `EMPIRICAL` | 0.3% | 48.3% | 0% | 0.3% | 48.3% | 0% | 0.4% | 48.4% | 0% |
| `h800_sxm` | `EMPIRICAL` | 0.4% | 63.6% | 0% | 0.4% | 63.5% | 0% | 0.5% | 63.3% | 0% |
| `mi308x` | `EMPIRICAL` | 2.7% | 61.9% | 0% | 3.0% | 61.8% | 0% | 3.4% | 61.7% | 0% |
| `b300_sxm` | `EMPIRICAL` | 0.3% | 48.3% | 0% | 0.4% | 48.3% | 0% | 0.4% | 48.4% | 0% |
| `gb200` | `EMPIRICAL` | 0.3% | 48.3% | 0% | 0.4% | 48.3% | 0% | 0.4% | 48.4% | 0% |
| `rtx4090` | `EMPIRICAL` | 0.3% | 65.8% | 0% | 0.4% | 65.7% | 0% | 0.4% | 65.5% | 0% |
| `ppu_m890p` | `EMPIRICAL` | 1.0% | 61.8% | 0% | 1.2% | 61.6% | 0% | 1.4% | 61.4% | 0% |
| `h100_sxm` | `EMPIRICAL` | 0.4% | 63.6% | 0% | 0.4% | 63.5% | 0% | 0.5% | 63.3% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 0.3% | 65.8% | 0% | 0.4% | 65.7% | 0% | 0.4% | 65.5% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 0.5% | 64.6% | 0% | 0.6% | 64.3% | 0% | 0.7% | 64.1% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 0.6% | 65.0% | 0% | 0.7% | 64.7% | 0% | 0.9% | 64.5% | 0% |
| `l20` | `EMPIRICAL` | 0.4% | 66.0% | 0% | 0.4% | 65.8% | 0% | 0.5% | 65.6% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 0.4% | 64.6% | 0% | 0.5% | 64.3% | 0% | 0.6% | 64.1% | 0% |
| `ppu_m890l` | `EMPIRICAL` | 1.1% | 61.8% | 0% | 1.3% | 61.6% | 0% | 1.5% | 61.4% | 0% |
| `ppu_m530` | `EMPIRICAL` | 1.2% | 63.3% | 0% | 1.4% | 63.1% | 0% | 1.7% | 62.9% | 0% |
| `rtx5090` | `EMPIRICAL` | 0.5% | 64.3% | 0% | 0.6% | 64.0% | 0% | 0.7% | 63.8% | 0% |
| `mi355x` | `EMPIRICAL` | 0.3% | 48.3% | 0% | 0.4% | 48.3% | 0% | 0.4% | 48.4% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TPOT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TPOT ms | `h20_96gb` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TPOT ms | `mi308x` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TPOT ms | `h20` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TPOT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TPOT ms | `h800_sxm` (SOL) tok/s/gpu | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TPOT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TPOT ms | `b300_sxm` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TPOT ms | `ascend_950pr` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TPOT ms | `rtx4090` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TPOT ms | `l20` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TPOT ms | `mi355x` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TPOT ms | `rtx5090` (SOL) tok/s/gpu | `ppu_m530` (SOL) BS | `ppu_m530` (SOL) TPOT ms | `ppu_m530` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TPOT ms | `h100_sxm` (SOL) tok/s/gpu | `ppu_m890l` (SOL) BS | `ppu_m890l` (SOL) TPOT ms | `ppu_m890l` (SOL) tok/s/gpu | `ppu_m890p` (SOL) BS | `ppu_m890p` (SOL) TPOT ms | `ppu_m890p` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TPOT ms | `gb200` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TPOT ms | `h200_sxm` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TPOT ms | `gb300` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TPOT ms | `b200_sxm` (SOL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TPOT ms | `h20` (EMPIRICAL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TPOT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TPOT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TPOT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TPOT ms | `gb300` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TPOT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TPOT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TPOT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TPOT ms | `gb200` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TPOT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `ppu_m890p` (EMPIRICAL) BS | `ppu_m890p` (EMPIRICAL) TPOT ms | `ppu_m890p` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TPOT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TPOT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TPOT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TPOT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TPOT ms | `l20` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TPOT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu | `ppu_m890l` (EMPIRICAL) BS | `ppu_m890l` (EMPIRICAL) TPOT ms | `ppu_m890l` (EMPIRICAL) tok/s/gpu | `ppu_m530` (EMPIRICAL) BS | `ppu_m530` (EMPIRICAL) TPOT ms | `ppu_m530` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TPOT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TPOT ms | `mi355x` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 1 | 16.8 | **60** | 1 | 9.3 | **107** | 1 | 7.2 | **138** | 1 | 9.3 | **107** | 1 | 38.0 | **26** | 1 | 11.4 | **87** | 1 | 14.1 | **71** | 1 | 2.8 | **355** | 1 | 14.1 | **71** | 1 | 38.0 | **26** | 1 | 44.3 | **23** | 1 | 2.8 | **355** | 1 | 12.5 | **80** | 1 | 9.4 | **106** | 1 | 11.4 | **87** | 1 | 6.6 | **151** | 1 | 6.6 | **151** | 1 | 2.8 | **355** | 1 | 8.0 | **125** | 1 | 2.8 | **355** | 1 | 2.8 | **355** | 1 | 14.8 | **67** | 1 | 14.8 | **67** | 1 | 12.8 | **78** | 1 | 5.8 | **171** | 1 | 5.8 | **171** | 1 | 18.0 | **56** | 1 | 11.7 | **86** | 1 | 5.8 | **171** | 1 | 5.8 | **171** | 1 | 57.7 | **17** | 1 | 10.7 | **93** | 1 | 18.0 | **56** | 1 | 57.7 | **17** | 1 | 21.8 | **46** | 1 | 25.8 | **39** | 1 | 67.2 | **15** | 1 | 21.9 | **46** | 1 | 10.7 | **93** | 1 | 14.8 | **67** | 1 | 19.5 | **51** | 1 | 5.8 | **171** |
| 32000 | 1 | 17.0 | **59** | 1 | 9.4 | **106** | 1 | 7.3 | **137** | 1 | 9.4 | **106** | 1 | 38.3 | **26** | 1 | 11.5 | **87** | 1 | 14.3 | **70** | 1 | 2.9 | **350** | 1 | 14.3 | **70** | 1 | 38.3 | **26** | 1 | 44.7 | **22** | 1 | 2.9 | **350** | 1 | 12.7 | **79** | 1 | 9.5 | **105** | 1 | 11.5 | **87** | 1 | 6.7 | **149** | 1 | 6.7 | **149** | 1 | 2.9 | **350** | 1 | 8.0 | **124** | 1 | 2.9 | **350** | 1 | 2.9 | **350** | 1 | 15.0 | **67** | 1 | 15.0 | **67** | 1 | 12.9 | **77** | 1 | 5.9 | **169** | 1 | 5.9 | **169** | 1 | 18.1 | **55** | 1 | 11.8 | **85** | 1 | 5.9 | **169** | 1 | 5.9 | **169** | 1 | 58.3 | **17** | 1 | 10.9 | **92** | 1 | 18.1 | **55** | 1 | 58.3 | **17** | 1 | 22.2 | **45** | 1 | 26.3 | **38** | 1 | 67.9 | **15** | 1 | 22.2 | **45** | 1 | 10.9 | **92** | 1 | 15.1 | **66** | 1 | 19.8 | **50** | 1 | 5.9 | **169** |
| 64000 | 1 | 17.2 | **58** | 1 | 9.5 | **105** | 1 | 7.3 | **136** | 1 | 9.5 | **105** | 1 | 38.6 | **26** | 1 | 11.6 | **86** | 1 | 14.5 | **69** | 1 | 2.9 | **345** | 1 | 14.5 | **69** | 1 | 38.6 | **26** | 1 | 45.1 | **22** | 1 | 2.9 | **345** | 1 | 12.9 | **78** | 1 | 9.7 | **104** | 1 | 11.6 | **86** | 1 | 6.8 | **147** | 1 | 6.8 | **147** | 1 | 2.9 | **345** | 1 | 8.1 | **123** | 1 | 2.9 | **345** | 1 | 2.9 | **345** | 1 | 15.1 | **66** | 1 | 15.1 | **66** | 1 | 13.1 | **77** | 1 | 6.0 | **167** | 1 | 6.0 | **167** | 1 | 18.3 | **55** | 1 | 11.9 | **84** | 1 | 6.0 | **167** | 1 | 6.0 | **167** | 1 | 59.0 | **17** | 1 | 11.1 | **90** | 1 | 18.3 | **55** | 1 | 59.0 | **17** | 1 | 22.6 | **44** | 1 | 26.7 | **37** | 1 | 68.7 | **15** | 1 | 22.6 | **44** | 1 | 11.1 | **90** | 1 | 15.4 | **65** | 1 | 20.2 | **50** | 1 | 6.0 | **167** |
# 各 ISL 详细拆解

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

## ISL=4000, `ppu_m530` (SOL), BS=1, TPOT=9.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.976 | 31.7% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0381 ms** × 78 层 = **2.976 ms** |
| Logits + Other | 0.793 | 8.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.7931 ms** × 1 层 = **0.793 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.003 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms** |
| * GEMM | 0.103 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0013 ms** × 78 层 = **0.103 ms** |
| * MoE Compute | 5.523 | 58.8% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0708 ms** × 78 层 = **5.523 ms** |
| **总计** | **9.398** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:9.40 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.626 ms, group_b=0.691 ms → 计入 max = 5.626 ms;被遮蔽的 group_b(0.691 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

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

## ISL=4000, `ppu_m890l` (SOL), BS=1, TPOT=6.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.100 | 31.7% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0269 ms** × 78 层 = **2.100 ms** |
| Logits + Other | 0.560 | 8.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5598 ms** × 1 层 = **0.560 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.072 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0009 ms** × 78 层 = **0.072 ms** |
| * MoE Compute | 3.899 | 58.8% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0500 ms** × 78 层 = **3.899 ms** |
| **总计** | **6.634** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6.63 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=3.971 ms, group_b=0.488 ms → 计入 max = 3.971 ms;被遮蔽的 group_b(0.488 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `ppu_m890p` (SOL), BS=1, TPOT=6.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.100 | 31.7% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0269 ms** × 78 层 = **2.100 ms** |
| Logits + Other | 0.560 | 8.4% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5598 ms** × 1 层 = **0.560 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.072 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0009 ms** × 78 层 = **0.072 ms** |
| * MoE Compute | 3.899 | 58.8% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0500 ms** × 78 层 = **3.899 ms** |
| **总计** | **6.634** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6.63 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=3.971 ms, group_b=0.488 ms → 计入 max = 3.971 ms;被遮蔽的 group_b(0.488 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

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

## ISL=32000, `ppu_m530` (SOL), BS=1, TPOT=9.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.096 | 32.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0397 ms** × 78 层 = **3.096 ms** |
| Logits + Other | 0.793 | 8.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.7931 ms** × 1 层 = **0.793 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.003 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms** |
| * GEMM | 0.103 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0013 ms** × 78 层 = **0.103 ms** |
| * MoE Compute | 5.523 | 58.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0708 ms** × 78 层 = **5.523 ms** |
| **总计** | **9.518** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:9.52 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.626 ms, group_b=0.691 ms → 计入 max = 5.626 ms;被遮蔽的 group_b(0.691 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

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

## ISL=32000, `ppu_m890p` (SOL), BS=1, TPOT=6.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.185 | 32.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0280 ms** × 78 层 = **2.185 ms** |
| Logits + Other | 0.560 | 8.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5598 ms** × 1 层 = **0.560 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.072 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0009 ms** × 78 层 = **0.072 ms** |
| * MoE Compute | 3.899 | 58.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0500 ms** × 78 层 = **3.899 ms** |
| **总计** | **6.719** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6.72 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=3.971 ms, group_b=0.488 ms → 计入 max = 3.971 ms;被遮蔽的 group_b(0.488 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=32000, `ppu_m890l` (SOL), BS=1, TPOT=6.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.185 | 32.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0280 ms** × 78 层 = **2.185 ms** |
| Logits + Other | 0.560 | 8.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5598 ms** × 1 层 = **0.560 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.072 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0009 ms** × 78 层 = **0.072 ms** |
| * MoE Compute | 3.899 | 58.0% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0500 ms** × 78 层 = **3.899 ms** |
| **总计** | **6.719** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6.72 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=3.971 ms, group_b=0.488 ms → 计入 max = 3.971 ms;被遮蔽的 group_b(0.488 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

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

## ISL=64000, `ppu_m530` (SOL), BS=1, TPOT=9.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 3.233 | 33.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0414 ms** × 78 层 = **3.233 ms** |
| Logits + Other | 0.793 | 8.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.7931 ms** × 1 层 = **0.793 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.003 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.002 ms** |
| * GEMM | 0.103 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0013 ms** × 78 层 = **0.103 ms** |
| * MoE Compute | 5.523 | 57.2% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0708 ms** × 78 层 = **5.523 ms** |
| **总计** | **9.655** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:9.66 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.626 ms, group_b=0.691 ms → 计入 max = 5.626 ms;被遮蔽的 group_b(0.691 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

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

## ISL=64000, `ppu_m890l` (SOL), BS=1, TPOT=6.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.282 | 33.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0293 ms** × 78 层 = **2.282 ms** |
| Logits + Other | 0.560 | 8.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5598 ms** × 1 层 = **0.560 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.072 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0009 ms** × 78 层 = **0.072 ms** |
| * MoE Compute | 3.899 | 57.2% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0500 ms** × 78 层 = **3.899 ms** |
| **总计** | **6.816** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6.82 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=3.971 ms, group_b=0.488 ms → 计入 max = 3.971 ms;被遮蔽的 group_b(0.488 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ppu_m890p` (SOL), BS=1, TPOT=6.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2.282 | 33.5% | `generation_attention` (query_generation_dsa_module, memory): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0293 ms** × 78 层 = **2.282 ms** |
| Logits + Other | 0.560 | 8.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 1×154880×6144 (float16)  → 单次 **0.5598 ms** × 1 层 = **0.560 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 12,288B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.002 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 49,152B  → 单次 **0.0000 ms** × 78 层 = **0.001 ms** |
| * GEMM | 0.072 | 1.1% | `generation_router_gemm` (query_gemm, memory): GEMM 1×256×6144 (float16)  → 单次 **0.0009 ms** × 78 层 = **0.072 ms** |
| * MoE Compute | 3.899 | 57.2% | `generation_moe` (query_moe, memory): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0500 ms** × 78 层 = **3.899 ms** |
| **总计** | **6.816** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6.82 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=3.971 ms, group_b=0.488 ms → 计入 max = 3.971 ms;被遮蔽的 group_b(0.488 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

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

## ISL=4000, `ppu_m890p` (EMPIRICAL), BS=1, TPOT=10.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.201 | 39.2% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0539 ms** × 78 层 = **4.201 ms** |
| Logits + Other | 0.703 | 6.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.6998 ms** × 1 层 = **0.700 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.471 | 4.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0048): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0048): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.481 | 4.5% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0062 ms** × 78 层 = **0.481 ms** |
| * MoE Compute | 4.874 | 45.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0625 ms** × 78 层 = **4.874 ms** |
| **总计** | **10.729** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:10.73 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.354 ms, group_b=1.624 ms → 计入 max = 5.354 ms;被遮蔽的 group_b(1.624 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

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

## ISL=4000, `ppu_m890l` (EMPIRICAL), BS=1, TPOT=10.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.201 | 39.2% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0539 ms** × 78 层 = **4.201 ms** |
| Logits + Other | 0.703 | 6.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.6998 ms** × 1 层 = **0.700 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.471 | 4.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0048): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0048): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.481 | 4.5% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0062 ms** × 78 层 = **0.481 ms** |
| * MoE Compute | 4.874 | 45.4% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0625 ms** × 78 层 = **4.874 ms** |
| **总计** | **10.729** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:10.73 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.354 ms, group_b=1.624 ms → 计入 max = 5.354 ms;被遮蔽的 group_b(1.624 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=4000, `ppu_m530` (EMPIRICAL), BS=1, TPOT=14.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.951 | 40.1% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=4193 n=?/n_kv=? h=?  → 单次 **0.0763 ms** × 78 层 = **5.951 ms** |
| Logits + Other | 0.994 | 6.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.9914 ms** × 1 层 = **0.991 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0017): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.472 | 3.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0068): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.236 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0068): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.236 ms** |
| * GEMM | 0.518 | 3.5% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0066 ms** × 78 层 = **0.518 ms** |
| * MoE Compute | 6.904 | 46.5% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0885 ms** × 78 层 = **6.904 ms** |
| **总计** | **14.840** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:14.84 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.423 ms, group_b=1.878 ms → 计入 max = 7.423 ms;被遮蔽的 group_b(1.878 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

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

## ISL=32000, `ppu_m890p` (EMPIRICAL), BS=1, TPOT=10.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.370 | 40.1% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0560 ms** × 78 层 = **4.370 ms** |
| Logits + Other | 0.703 | 6.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.6998 ms** × 1 层 = **0.700 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.471 | 4.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0048): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0048): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.481 | 4.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0062 ms** × 78 层 = **0.481 ms** |
| * MoE Compute | 4.874 | 44.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0625 ms** × 78 层 = **4.874 ms** |
| **总计** | **10.898** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:10.90 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.354 ms, group_b=1.624 ms → 计入 max = 5.354 ms;被遮蔽的 group_b(1.624 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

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

## ISL=32000, `ppu_m530` (EMPIRICAL), BS=1, TPOT=15.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.192 | 41.1% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0794 ms** × 78 层 = **6.192 ms** |
| Logits + Other | 0.994 | 6.6% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.9914 ms** × 1 层 = **0.991 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0017): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.472 | 3.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0068): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.236 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0068): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.236 ms** |
| * GEMM | 0.518 | 3.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0066 ms** × 78 层 = **0.518 ms** |
| * MoE Compute | 6.904 | 45.8% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0885 ms** × 78 层 = **6.904 ms** |
| **总计** | **15.081** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:15.08 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.423 ms, group_b=1.878 ms → 计入 max = 7.423 ms;被遮蔽的 group_b(1.878 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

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

## ISL=32000, `ppu_m890l` (EMPIRICAL), BS=1, TPOT=10.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.370 | 40.1% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=32193 n=?/n_kv=? h=?  → 单次 **0.0560 ms** × 78 层 = **4.370 ms** |
| Logits + Other | 0.703 | 6.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.6998 ms** × 1 层 = **0.700 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.471 | 4.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0048): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0048): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.481 | 4.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0062 ms** × 78 层 = **0.481 ms** |
| * MoE Compute | 4.874 | 44.7% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0625 ms** × 78 层 = **4.874 ms** |
| **总计** | **10.898** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:10.90 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.354 ms, group_b=1.624 ms → 计入 max = 5.354 ms;被遮蔽的 group_b(1.624 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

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

## ISL=64000, `ppu_m530` (EMPIRICAL), BS=1, TPOT=15.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.466 | 42.1% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0829 ms** × 78 层 = **6.466 ms** |
| Logits + Other | 0.994 | 6.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.9914 ms** × 1 层 = **0.991 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0017): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.472 | 3.1% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0068): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.236 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0068): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.236 ms** |
| * GEMM | 0.518 | 3.4% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0066 ms** × 78 层 = **0.518 ms** |
| * MoE Compute | 6.904 | 45.0% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0885 ms** × 78 层 = **6.904 ms** |
| **总计** | **15.355** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:15.36 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=7.423 ms, group_b=1.878 ms → 计入 max = 7.423 ms;被遮蔽的 group_b(1.878 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## ISL=64000, `ppu_m890l` (EMPIRICAL), BS=1, TPOT=11.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.564 | 41.1% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0585 ms** × 78 层 = **4.564 ms** |
| Logits + Other | 0.703 | 6.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.6998 ms** × 1 层 = **0.700 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.471 | 4.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0048): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0048): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.481 | 4.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0062 ms** × 78 层 = **0.481 ms** |
| * MoE Compute | 4.874 | 43.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0625 ms** × 78 层 = **4.874 ms** |
| **总计** | **11.092** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:11.09 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.354 ms, group_b=1.624 ms → 计入 max = 5.354 ms;被遮蔽的 group_b(1.624 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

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

## ISL=64000, `ppu_m890p` (EMPIRICAL), BS=1, TPOT=11.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.564 | 41.1% | `generation_attention` (query_generation_dsa_module, memory, empirical ÷0.5): attn b=1 s=64193 n=?/n_kv=? h=?  → 单次 **0.0585 ms** × 78 层 = **4.564 ms** |
| Logits + Other | 0.703 | 6.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×154880×6144 (float16)  → 单次 **0.6998 ms** × 1 层 = **0.700 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 12,288B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.471 | 4.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0048): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms**<br>`generation_add_norm_2` (query_mem_op, memory, empirical ÷0.0048): mem-op 49,152B  → 单次 **0.0030 ms** × 78 层 = **0.235 ms** |
| * GEMM | 0.481 | 4.3% | `generation_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×256×6144 (float16)  → 单次 **0.0062 ms** × 78 层 = **0.481 ms** |
| * MoE Compute | 4.874 | 43.9% | `generation_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1·topk=8, H=6144, I=2048, E=256/EP=1  → 单次 **0.0625 ms** × 78 层 = **4.874 ms** |
| **总计** | **11.092** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:11.09 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=5.354 ms, group_b=1.624 ms → 计入 max = 5.354 ms;被遮蔽的 group_b(1.624 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm

## 通信 vs 计算汇总


**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 16.78 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 17.00 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 17.24 | 100.0% | 0.00× |

**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 9.35 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 9.42 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 9.50 | 100.0% | 0.00× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 7.23 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 7.28 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 7.35 | 100.0% | 0.00× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 9.35 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 9.42 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 9.50 | 100.0% | 0.00× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 38.01 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 38.30 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 38.62 | 100.0% | 0.00× |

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

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 38.01 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 38.30 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 38.62 | 100.0% | 0.00× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 44.35 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 44.68 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 45.06 | 100.0% | 0.00× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 2.82 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2.86 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2.90 | 100.0% | 0.00× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 12.53 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 12.69 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 12.87 | 100.0% | 0.00× |

**`ppu_m530` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 9.40 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 9.52 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 9.66 | 100.0% | 0.00× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 11.44 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 11.52 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 11.62 | 100.0% | 0.00× |

**`ppu_m890l` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 6.63 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 6.72 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 6.82 | 100.0% | 0.00× |

**`ppu_m890p` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 6.63 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 6.72 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 6.82 | 100.0% | 0.00× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 2.82 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2.86 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2.90 | 100.0% | 0.00× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 7.98 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 8.04 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 8.11 | 100.0% | 0.00× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 2.82 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2.86 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2.90 | 100.0% | 0.00× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 2.82 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 2.86 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 2.90 | 100.0% | 0.00× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 14.85 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 14.99 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 15.15 | 100.0% | 0.00× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 14.85 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 14.99 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 15.15 | 100.0% | 0.00× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 12.81 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 12.93 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 13.06 | 100.0% | 0.00× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 5.83 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 5.91 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 5.99 | 100.0% | 0.00× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 5.83 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 5.91 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 5.99 | 100.0% | 0.00× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 17.98 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 18.15 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 18.35 | 100.0% | 0.00× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 11.68 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 11.79 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 11.91 | 100.0% | 0.00× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 5.83 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 5.91 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 5.99 | 100.0% | 0.00× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 5.83 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 5.91 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 5.99 | 100.0% | 0.00× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 57.74 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 58.32 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 58.97 | 100.0% | 0.00× |

**`ppu_m890p` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 10.73 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 10.90 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 11.09 | 100.0% | 0.00× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 17.98 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 18.15 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 18.35 | 100.0% | 0.00× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 57.74 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 58.32 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 58.97 | 100.0% | 0.00× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 21.83 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 22.19 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 22.60 | 100.0% | 0.00× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 25.82 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 26.25 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 26.74 | 100.0% | 0.00× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 67.23 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 67.89 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 68.66 | 100.0% | 0.00× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 21.87 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 22.23 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 22.64 | 100.0% | 0.00× |

**`ppu_m890l` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 10.73 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 10.90 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 11.09 | 100.0% | 0.00× |

**`ppu_m530` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 14.84 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 15.08 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 15.36 | 100.0% | 0.00× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 19.50 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 19.82 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 20.19 | 100.0% | 0.00× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 5.83 | 100.0% | 0.00× |
| 32000 | 0.00 | 0.0% | 5.91 | 100.0% | 0.00× |
| 64000 | 0.00 | 0.0% | 5.99 | 100.0% | 0.00× |

# 系统对比总览

## 硬件规格对比

| 指标 | rtx_pro_5000 | h20_96gb | mi308x | h20 | rtx4090_48gb | h800_sxm | rtx_pro_6000 | b300_sxm | ascend_950pr | rtx4090 | l20 | mi355x | rtx5090 | ppu_m530 | h100_sxm | ppu_m890l | ppu_m890p | gb200 | h200_sxm | gb300 | b200_sxm | 对比(vs rtx_pro_5000) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 72 GiB | 96 GiB | 192 GiB | 141 GiB | 48 GiB | 80 GiB | 96 GiB | 288 GiB | 128 GiB | 24 GiB | 48 GiB | 288 GiB | 32 GiB | 64 GiB | 80 GiB | 96 GiB | 144 GiB | 185 GiB | 141 GiB | 278 GiB | 180 GiB | h20_96gb=1.33×, mi308x=2.67×, h20=1.96×, rtx4090_48gb=0.67×, h800_sxm=1.11×, rtx_pro_6000=1.33×, b300_sxm=4.00×, ascend_950pr=1.78×, rtx4090=0.33×, l20=0.67×, mi355x=4.00×, rtx5090=0.44×, ppu_m530=0.89×, h100_sxm=1.11×, ppu_m890l=1.33×, ppu_m890p=2.00×, gb200=2.57×, h200_sxm=1.96×, gb300=3.85×, b200_sxm=2.50× |
| HBM 带宽 | 1.3 TB/s | 4.1 TB/s | 5.3 TB/s | 4.1 TB/s | 1.0 TB/s | 3.4 TB/s | 1.6 TB/s | 8.0 TB/s | 1.6 TB/s | 1.0 TB/s | 0.9 TB/s | 8.0 TB/s | 1.8 TB/s | 2.4 TB/s | 3.4 TB/s | 3.4 TB/s | 3.4 TB/s | 8.0 TB/s | 4.8 TB/s | 8.0 TB/s | 8.0 TB/s | h20_96gb=3.05×, mi308x=3.94×, h20=3.05×, rtx4090_48gb=0.75×, h800_sxm=2.49×, rtx_pro_6000=1.19×, b300_sxm=5.95×, ascend_950pr=1.19×, rtx4090=0.75×, l20=0.64×, mi355x=5.95×, rtx5090=1.34×, ppu_m530=1.79×, h100_sxm=2.49×, ppu_m890l=2.53×, ppu_m890p=2.53×, gb200=5.95×, h200_sxm=3.57×, gb300=5.95×, b200_sxm=5.95× |
| BF16/FP16 TFLOPS | 274 TFLOPS | 148 TFLOPS | 203 TFLOPS | 148 TFLOPS | 330 TFLOPS | 989 TFLOPS | 468 TFLOPS | 2250 TFLOPS | 425 TFLOPS | 330 TFLOPS | 239 TFLOPS | 2517 TFLOPS | 419 TFLOPS | 246 TFLOPS | 989 TFLOPS | 383 TFLOPS | 415 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | h20_96gb=0.54×, mi308x=0.74×, h20=0.54×, rtx4090_48gb=1.20×, h800_sxm=3.61×, rtx_pro_6000=1.71×, b300_sxm=8.21×, ascend_950pr=1.55×, rtx4090=1.20×, l20=0.87×, mi355x=9.18×, rtx5090=1.53×, ppu_m530=0.90×, h100_sxm=3.61×, ppu_m890l=1.40×, ppu_m890p=1.51×, gb200=9.12×, h200_sxm=3.61×, gb300=9.12×, b200_sxm=8.21× |
| FP8 TFLOPS | 549 TFLOPS | 296 TFLOPS | 406 TFLOPS | 296 TFLOPS | 661 TFLOPS | 1979 TFLOPS | 1000 TFLOPS | 4500 TFLOPS | 800 TFLOPS | 661 TFLOPS | 478 TFLOPS | 5033 TFLOPS | 838 TFLOPS | 491 TFLOPS | 1978 TFLOPS | 766 TFLOPS | 830 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | h20_96gb=0.54×, mi308x=0.74×, h20=0.54×, rtx4090_48gb=1.20×, h800_sxm=3.60×, rtx_pro_6000=1.82×, b300_sxm=8.20×, ascend_950pr=1.46×, rtx4090=1.20×, l20=0.87×, mi355x=9.17×, rtx5090=1.53×, ppu_m530=0.89×, h100_sxm=3.60×, ppu_m890l=1.40×, ppu_m890p=1.51×, gb200=9.11×, h200_sxm=3.60×, gb300=9.11×, b200_sxm=8.20× |
| FP4 TFLOPS | 1098 TFLOPS | — | — | — | — | — | 2000 TFLOPS | 13125 TFLOPS | 1600 TFLOPS | — | — | 10066 TFLOPS | 1678 TFLOPS | 982 TFLOPS | — | 1532 TFLOPS | 1660 TFLOPS | 10000 TFLOPS | — | 15000 TFLOPS | 9000 TFLOPS | h20_96gb=—, mi308x=—, h20=—, rtx4090_48gb=—, h800_sxm=—, rtx_pro_6000=1.82×, b300_sxm=11.95×, ascend_950pr=1.46×, rtx4090=—, l20=—, mi355x=9.17×, rtx5090=1.53×, ppu_m530=0.89×, h100_sxm=—, ppu_m890l=1.40×, ppu_m890p=1.51×, gb200=9.11×, h200_sxm=—, gb300=13.66×, b200_sxm=8.20× |
| TDP | 250 W | 500 W | 650 W | 400 W | 450 W | 700 W | 600 W | 1400 W | 600 W | 450 W | 275 W | 750 W | 575 W | 450 W | 700 W | 850 W | 1000 W | 1200 W | 700 W | 1400 W | 1000 W | h20_96gb=2.00×, mi308x=2.60×, h20=1.60×, rtx4090_48gb=1.80×, h800_sxm=2.80×, rtx_pro_6000=2.40×, b300_sxm=5.60×, ascend_950pr=2.40×, rtx4090=1.80×, l20=1.10×, mi355x=3.00×, rtx5090=2.30×, ppu_m530=1.80×, h100_sxm=2.80×, ppu_m890l=3.40×, ppu_m890p=4.00×, gb200=4.80×, h200_sxm=2.80×, gb300=5.60×, b200_sxm=4.00× |
| SM 架构版本 | 100 | 90 | 0 | 90 | 89 | 90 | 100 | 103 | 0 | 89 | 89 | 0 | 100 | 0 | 90 | 0 | 0 | 100 | 90 | 103 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 64 | 8 | 64 | 64 | 4 | 8 | 4 | 8 | — |
| 节点内单 GPU 带宽 | 48 GB/s | 450 GB/s | 448 GB/s | 450 GB/s | 28 GB/s | 200 GB/s | 48 GB/s | 900 GB/s | 150 GB/s | 28 GB/s | 25 GB/s | 538 GB/s | 48 GB/s | 400 GB/s | 450 GB/s | 800 GB/s | 800 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | h20_96gb=9.38×, mi308x=9.33×, h20=9.38×, rtx4090_48gb=0.58×, h800_sxm=4.17×, rtx_pro_6000=1.00×, b300_sxm=18.75×, ascend_950pr=3.12×, rtx4090=0.58×, l20=0.52×, mi355x=11.20×, rtx5090=1.00×, ppu_m530=8.33×, h100_sxm=9.38×, ppu_m890l=16.67×, ppu_m890p=16.67×, gb200=18.75×, h200_sxm=9.38×, gb300=18.75×, b200_sxm=18.75× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 800 GB/s | 800 GB/s | 900 GB/s | 50 GB/s | 900 GB/s | 100 GB/s | h20_96gb=1.00×, mi308x=1.00×, h20=1.00×, rtx4090_48gb=1.00×, h800_sxm=1.00×, rtx_pro_6000=1.00×, b300_sxm=2.00×, ascend_950pr=1.00×, rtx4090=1.00×, l20=1.00×, mi355x=1.00×, rtx5090=1.00×, ppu_m530=8.00×, h100_sxm=1.00×, ppu_m890l=16.00×, ppu_m890p=16.00×, gb200=18.00×, h200_sxm=1.00×, gb300=18.00×, b200_sxm=2.00× |
| 互联拓扑 | pcie | nvswitch | fullmesh | nvswitch | pcie | nvswitch | pcie | nvswitch | fullmesh | pcie | pcie | fullmesh | pcie | icn_switch | nvswitch | icn_switch | icn_switch | nvswitch | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | h20_96gb=1.00×, mi308x=1.00×, h20=1.00×, rtx4090_48gb=0.50×, h800_sxm=1.00×, rtx_pro_6000=1.00×, b300_sxm=2.00×, ascend_950pr=1.00×, rtx4090=0.50×, l20=0.50×, mi355x=1.00×, rtx5090=1.00×, ppu_m530=2.00×, h100_sxm=1.00×, ppu_m890l=2.00×, ppu_m890p=2.00×, gb200=1.00×, h200_sxm=1.00×, gb300=1.00×, b200_sxm=2.00× |

## 端到端对比

| 指标 | rtx_pro_5000 | h20_96gb | mi308x | h20 | rtx4090_48gb | h800_sxm | rtx_pro_6000 | b300_sxm | ascend_950pr | rtx4090 | l20 | mi355x | rtx5090 | ppu_m530 | h100_sxm | ppu_m890l | ppu_m890p | gb200 | h200_sxm | gb300 | b200_sxm | 对比(vs rtx_pro_5000) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| 单 decode step 延时(= TPOT) | 16.782 ms | 9.345 ms | 7.229 ms | 9.345 ms | 38.012 ms | 11.438 ms | 14.123 ms | 2.819 ms | 14.097 ms | 38.012 ms | 44.347 ms | 2.819 ms | 12.531 ms | 9.398 ms | 11.438 ms | 6.634 ms | 6.634 ms | 2.819 ms | 7.982 ms | 2.819 ms | 2.819 ms | h20_96gb=0.56×, mi308x=0.43×, h20=0.56×, rtx4090_48gb=2.27×, h800_sxm=0.68×, rtx_pro_6000=0.84×, b300_sxm=0.17×, ascend_950pr=0.84×, rtx4090=2.27×, l20=2.64×, mi355x=0.17×, rtx5090=0.75×, ppu_m530=0.56×, h100_sxm=0.68×, ppu_m890l=0.40×, ppu_m890p=0.40×, gb200=0.17×, h200_sxm=0.48×, gb300=0.17×, b200_sxm=0.17×  (越低越好) |
| tokens/s/gpu | 59.587 | 107.005 | 138.324 | 107.005 | 26.308 | 87.431 | 70.804 | 354.685 | 70.937 | 26.308 | 22.549 | 354.685 | 79.804 | 106.406 | 87.431 | 150.741 | 150.741 | 354.685 | 125.275 | 354.685 | 354.685 | h20_96gb=1.80×, mi308x=2.32×, h20=1.80×, rtx4090_48gb=0.44×, h800_sxm=1.47×, rtx_pro_6000=1.19×, b300_sxm=5.95×, ascend_950pr=1.19×, rtx4090=0.44×, l20=0.38×, mi355x=5.95×, rtx5090=1.34×, ppu_m530=1.79×, h100_sxm=1.47×, ppu_m890l=2.53×, ppu_m890p=2.53×, gb200=5.95×, h200_sxm=2.10×, gb300=5.95×, b200_sxm=5.95×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.161 ms | 0.425 ms | 0.310 ms | 0.425 ms | 0.190 ms | 0.064 ms | 0.092 ms | 0.017 ms | 0.107 ms | 0.190 ms | 0.263 ms | 0.018 ms | 0.106 ms | 0.180 ms | 0.064 ms | 0.116 ms | 0.107 ms | 0.018 ms | 0.064 ms | 0.015 ms | 0.020 ms | h20_96gb=2.63×, mi308x=1.92×, h20=2.63×, rtx4090_48gb=1.18×, h800_sxm=0.39×, rtx_pro_6000=0.57×, b300_sxm=0.11×, ascend_950pr=0.66×, rtx4090=1.18×, l20=1.63×, mi355x=0.11×, rtx5090=0.65×, ppu_m530=1.12×, h100_sxm=0.39×, ppu_m890l=0.72×, ppu_m890p=0.66×, gb200=0.11×, h200_sxm=0.39×, gb300=0.09×, b200_sxm=0.12×  (越低越好) |
| Σ sol_mem(SDK 口径) | 16.782 ms | 9.345 ms | 7.229 ms | 9.345 ms | 38.012 ms | 11.438 ms | 14.124 ms | 2.819 ms | 14.097 ms | 38.012 ms | 44.347 ms | 2.819 ms | 12.531 ms | 9.398 ms | 11.438 ms | 6.634 ms | 6.634 ms | 2.819 ms | 7.982 ms | 2.819 ms | 2.819 ms | h20_96gb=0.56×, mi308x=0.43×, h20=0.56×, rtx4090_48gb=2.27×, h800_sxm=0.68×, rtx_pro_6000=0.84×, b300_sxm=0.17×, ascend_950pr=0.84×, rtx4090=2.27×, l20=2.64×, mi355x=0.17×, rtx5090=0.75×, ppu_m530=0.56×, h100_sxm=0.68×, ppu_m890l=0.40×, ppu_m890p=0.40×, gb200=0.17×, h200_sxm=0.48×, gb300=0.17×, b200_sxm=0.17×  (越低越好) |
| MFU | 0.96 % | 4.54 % | 4.28 % | 4.54 % | 0.50 % | 0.56 % | 0.65 % | 0.61 % | 0.76 % | 0.50 % | 0.59 % | 0.62 % | 0.84 % | 1.92 % | 0.56 % | 1.74 % | 1.61 % | 0.63 % | 0.80 % | 0.54 % | 0.70 % | h20_96gb=4.72×, mi308x=4.45×, h20=4.72×, rtx4090_48gb=0.52×, h800_sxm=0.58×, rtx_pro_6000=0.68×, b300_sxm=0.63×, ascend_950pr=0.79×, rtx4090=0.52×, l20=0.62×, mi355x=0.65×, rtx5090=0.88×, ppu_m530=1.99×, h100_sxm=0.58×, ppu_m890l=1.81×, ppu_m890p=1.67×, gb200=0.65×, h200_sxm=0.83×, gb300=0.56×, b200_sxm=0.73×  (越高越好) |
| MBU | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | h20_96gb=1.00×, mi308x=1.00×, h20=1.00×, rtx4090_48gb=1.00×, h800_sxm=1.00×, rtx_pro_6000=1.00×, b300_sxm=1.00×, ascend_950pr=1.00×, rtx4090=1.00×, l20=1.00×, mi355x=1.00×, rtx5090=1.00×, ppu_m530=1.00×, h100_sxm=1.00×, ppu_m890l=1.00×, ppu_m890p=1.00×, gb200=1.00×, h200_sxm=1.00×, gb300=1.00×, b200_sxm=1.00×  (越高越好) |
| 显存合计 / 容量 | 404.7 / 72 GiB (❌ OOM) | 713.1 / 96 GiB (❌ OOM) | 713.1 / 192 GiB (❌ OOM) | 713.1 / 141 GiB (❌ OOM) | 713.1 / 48 GiB (❌ OOM) | 713.1 / 80 GiB (❌ OOM) | 404.7 / 96 GiB (❌ OOM) | 404.7 / 288 GiB (❌ OOM) | 404.7 / 128 GiB (❌ OOM) | 713.1 / 24 GiB (❌ OOM) | 713.1 / 48 GiB (❌ OOM) | 404.7 / 288 GiB (❌ OOM) | 404.7 / 32 GiB (❌ OOM) | 404.7 / 64 GiB (❌ OOM) | 713.1 / 80 GiB (❌ OOM) | 404.7 / 96 GiB (❌ OOM) | 404.7 / 144 GiB (❌ OOM) | 404.7 / 185 GiB (❌ OOM) | 713.1 / 141 GiB (❌ OOM) | 404.7 / 278 GiB (❌ OOM) | 404.7 / 180 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | rtx_pro_5000 | h20_96gb | mi308x | h20 | rtx4090_48gb | h800_sxm | rtx_pro_6000 | b300_sxm | ascend_950pr | rtx4090 | l20 | mi355x | rtx5090 | ppu_m530 | h100_sxm | ppu_m890l | ppu_m890p | gb200 | h200_sxm | gb300 | b200_sxm | 差值(vs rtx_pro_5000) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 9.863 ms | 5.748 ms | 4.447 ms | 5.748 ms | 23.380 ms | 7.035 ms | 8.301 ms | 1.657 ms | 8.285 ms | 23.380 ms | 27.276 ms | 1.657 ms | 7.365 ms | 5.523 ms | 7.035 ms | 3.899 ms | 3.899 ms | 1.657 ms | 4.910 ms | 1.657 ms | 1.657 ms | -4.115 ms | 0.58× |
| Attention | 5.314 ms | 3.071 ms | 2.376 ms | 3.071 ms | 12.492 ms | 3.759 ms | 4.472 ms | 0.893 ms | 4.463 ms | 12.492 ms | 14.574 ms | 0.893 ms | 3.968 ms | 2.976 ms | 3.759 ms | 2.100 ms | 2.100 ms | 0.893 ms | 2.623 ms | 0.893 ms | 0.893 ms | -2.242 ms | 0.58× |
| GEMM | 1.600 ms | 0.524 ms | 0.406 ms | 0.524 ms | 2.133 ms | 0.642 ms | 1.346 ms | 0.269 ms | 1.344 ms | 2.133 ms | 2.488 ms | 0.269 ms | 1.194 ms | 0.896 ms | 0.642 ms | 0.632 ms | 0.632 ms | 0.269 ms | 0.448 ms | 0.269 ms | 0.269 ms | -1.075 ms | 0.33× |
| Elementwise / Norm | 0.006 ms | 0.002 ms | 0.001 ms | 0.002 ms | 0.008 ms | 0.002 ms | 0.005 ms | 0.001 ms | 0.005 ms | 0.008 ms | 0.009 ms | 0.001 ms | 0.004 ms | 0.003 ms | 0.002 ms | 0.002 ms | 0.002 ms | 0.001 ms | 0.002 ms | 0.001 ms | 0.001 ms | -0.004 ms | 0.33× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`rtx_pro_5000` 单卡吞吐(tokens/s/gpu)= **59.6**,`h20_96gb` = **107.0**,后者高 **1.80×**。问:为什么 `rtx_pro_5000` 吞吐更低?

### 第一步:`rtx_pro_5000` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `rtx_pro_5000` 的 TPOT?

| 算子大类 | `rtx_pro_5000` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| MoE 计算 | 9.863  (58.8%) | 5.748  (61.5%) |
| Attention | 5.314  (31.7%) | 3.071  (32.9%) |
| GEMM | 1.600  (9.5%) | 0.524  (5.6%) |

### 第三步:根因 —— 哪个硬件轴让 `rtx_pro_5000` 受限?

- **MoE 计算**(`rtx_pro_5000` 耗 **9.86 ms**,占 59%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `rtx_pro_5000` 此轴 = 1.344e+12,`h20_96gb` = 4.100e+12(差 **3.05×**)。  若 `rtx_pro_5000` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 3.23 ms(省 6.63 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`rtx_pro_5000` 耗 **5.31 ms**,占 32%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `rtx_pro_5000` 此轴 = 1.344e+12,`h20_96gb` = 4.100e+12(差 **3.05×**)。  若 `rtx_pro_5000` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 1.74 ms(省 3.57 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`rtx_pro_5000` 耗 **1.60 ms**,占 10%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `rtx_pro_5000` 此轴 = 1.344e+12,`h20_96gb` = 4.100e+12(差 **3.05×**)。  若 `rtx_pro_5000` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 0.52 ms(省 1.08 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **9.398 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.398 ms |
| TPOT(decode 平均每 token) | 9.398 ms |
| tokens/s/gpu | 106.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.180 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.398 ms |
| MFU(Σ sol_math / 每步实测) | 1.92% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.523 | 58.8% | 7 |
| Attention | 2.976 | 31.7% | 7 |
| GEMM | 0.896 | 9.5% | 28 |
| Elementwise / Norm | 0.003 | 0.0% | 28 |
| **合计** | **9.398** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `982,000,000,000,000` |
| `indexer_fp8_tc_flops` | `491,000,000,000,000` |
| `attn_tc_flops` | `246,000,000,000,000` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |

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


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **6.634 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 6.634 ms |
| TPOT(decode 平均每 token) | 6.634 ms |
| tokens/s/gpu | 150.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.116 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.634 ms |
| MFU(Σ sol_math / 每步实测) | 1.74% |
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
| MoE 计算 | 3.899 | 58.8% | 7 |
| Attention | 2.100 | 31.7% | 7 |
| GEMM | 0.632 | 9.5% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **6.634** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,532,000,000,000,000` |
| `indexer_fp8_tc_flops` | `766,000,000,000,000` |
| `attn_tc_flops` | `383,000,000,000,000` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **6.634 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 6.634 ms |
| TPOT(decode 平均每 token) | 6.634 ms |
| tokens/s/gpu | 150.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.107 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.634 ms |
| MFU(Σ sol_math / 每步实测) | 1.61% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 144.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 3.899 | 58.8% | 7 |
| Attention | 2.100 | 31.7% | 7 |
| GEMM | 0.632 | 9.5% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **6.634** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,660,000,000,000,000` |
| `indexer_fp8_tc_flops` | `830,000,000,000,000` |
| `attn_tc_flops` | `415,000,000,000,000` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | b200_sxm | gb200 | h100_sxm | gb300 | h800_sxm | mi308x | b300_sxm | rtx5090 | rtx4090_48gb | rtx_pro_5000 | h200_sxm | rtx4090 | l20 | ppu_m530 | ascend_950pr | rtx_pro_6000 | mi355x | ppu_m890p | ppu_m890l | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 180 GiB | 185 GiB | 80 GiB | 278 GiB | 80 GiB | 192 GiB | 288 GiB | 32 GiB | 48 GiB | 72 GiB | 141 GiB | 24 GiB | 48 GiB | 64 GiB | 128 GiB | 96 GiB | 288 GiB | 144 GiB | 96 GiB | h20_96gb=0.68×, b200_sxm=1.28×, gb200=1.31×, h100_sxm=0.57×, gb300=1.97×, h800_sxm=0.57×, mi308x=1.36×, b300_sxm=2.04×, rtx5090=0.23×, rtx4090_48gb=0.34×, rtx_pro_5000=0.51×, h200_sxm=1.00×, rtx4090=0.17×, l20=0.34×, ppu_m530=0.45×, ascend_950pr=0.91×, rtx_pro_6000=0.68×, mi355x=2.04×, ppu_m890p=1.02×, ppu_m890l=0.68× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 8.0 TB/s | 3.4 TB/s | 5.3 TB/s | 8.0 TB/s | 1.8 TB/s | 1.0 TB/s | 1.3 TB/s | 4.8 TB/s | 1.0 TB/s | 0.9 TB/s | 2.4 TB/s | 1.6 TB/s | 1.6 TB/s | 8.0 TB/s | 3.4 TB/s | 3.4 TB/s | h20_96gb=1.00×, b200_sxm=1.95×, gb200=1.95×, h100_sxm=0.82×, gb300=1.95×, h800_sxm=0.82×, mi308x=1.29×, b300_sxm=1.95×, rtx5090=0.44×, rtx4090_48gb=0.25×, rtx_pro_5000=0.33×, h200_sxm=1.17×, rtx4090=0.25×, l20=0.21×, ppu_m530=0.59×, ascend_950pr=0.39×, rtx_pro_6000=0.39×, mi355x=1.95×, ppu_m890p=0.83×, ppu_m890l=0.83× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 203 TFLOPS | 2250 TFLOPS | 419 TFLOPS | 330 TFLOPS | 274 TFLOPS | 989 TFLOPS | 330 TFLOPS | 239 TFLOPS | 246 TFLOPS | 425 TFLOPS | 468 TFLOPS | 2517 TFLOPS | 415 TFLOPS | 383 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, gb200=16.89×, h100_sxm=6.68×, gb300=16.89×, h800_sxm=6.68×, mi308x=1.37×, b300_sxm=15.20×, rtx5090=2.83×, rtx4090_48gb=2.23×, rtx_pro_5000=1.85×, h200_sxm=6.68×, rtx4090=2.23×, l20=1.61×, ppu_m530=1.66×, ascend_950pr=2.87×, rtx_pro_6000=3.16×, mi355x=17.00×, ppu_m890p=2.80×, ppu_m890l=2.59× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 1978 TFLOPS | 5000 TFLOPS | 1979 TFLOPS | 406 TFLOPS | 4500 TFLOPS | 838 TFLOPS | 661 TFLOPS | 549 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 478 TFLOPS | 491 TFLOPS | 800 TFLOPS | 1000 TFLOPS | 5033 TFLOPS | 830 TFLOPS | 766 TFLOPS | h20_96gb=1.00×, b200_sxm=15.20×, gb200=16.89×, h100_sxm=6.68×, gb300=16.89×, h800_sxm=6.69×, mi308x=1.37×, b300_sxm=15.20×, rtx5090=2.83×, rtx4090_48gb=2.23×, rtx_pro_5000=1.85×, h200_sxm=6.68×, rtx4090=2.23×, l20=1.61×, ppu_m530=1.66×, ascend_950pr=2.70×, rtx_pro_6000=3.38×, mi355x=17.00×, ppu_m890p=2.80×, ppu_m890l=2.59× |
| FP4 TFLOPS | — | — | 9000 TFLOPS | 10000 TFLOPS | — | 15000 TFLOPS | — | — | 13125 TFLOPS | 1678 TFLOPS | — | 1098 TFLOPS | — | — | — | 982 TFLOPS | 1600 TFLOPS | 2000 TFLOPS | 10066 TFLOPS | 1660 TFLOPS | 1532 TFLOPS | h20_96gb=—, b200_sxm=—, gb200=—, h100_sxm=—, gb300=—, h800_sxm=—, mi308x=—, b300_sxm=—, rtx5090=—, rtx4090_48gb=—, rtx_pro_5000=—, h200_sxm=—, rtx4090=—, l20=—, ppu_m530=—, ascend_950pr=—, rtx_pro_6000=—, mi355x=—, ppu_m890p=—, ppu_m890l=— |
| TDP | 400 W | 500 W | 1000 W | 1200 W | 700 W | 1400 W | 700 W | 650 W | 1400 W | 575 W | 450 W | 250 W | 700 W | 450 W | 275 W | 450 W | 600 W | 600 W | 750 W | 1000 W | 850 W | h20_96gb=1.25×, b200_sxm=2.50×, gb200=3.00×, h100_sxm=1.75×, gb300=3.50×, h800_sxm=1.75×, mi308x=1.62×, b300_sxm=3.50×, rtx5090=1.44×, rtx4090_48gb=1.12×, rtx_pro_5000=0.62×, h200_sxm=1.75×, rtx4090=1.12×, l20=0.69×, ppu_m530=1.12×, ascend_950pr=1.50×, rtx_pro_6000=1.50×, mi355x=1.88×, ppu_m890p=2.50×, ppu_m890l=2.12× |
| SM 架构版本 | 90 | 90 | 100 | 100 | 90 | 103 | 90 | 0 | 103 | 100 | 89 | 100 | 90 | 89 | 89 | 0 | 0 | 100 | 0 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 64 | 4 | 8 | 8 | 64 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 900 GB/s | 200 GB/s | 448 GB/s | 900 GB/s | 48 GB/s | 28 GB/s | 48 GB/s | 450 GB/s | 28 GB/s | 25 GB/s | 400 GB/s | 150 GB/s | 48 GB/s | 538 GB/s | 800 GB/s | 800 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, gb200=2.00×, h100_sxm=1.00×, gb300=2.00×, h800_sxm=0.44×, mi308x=1.00×, b300_sxm=2.00×, rtx5090=0.11×, rtx4090_48gb=0.06×, rtx_pro_5000=0.11×, h200_sxm=1.00×, rtx4090=0.06×, l20=0.06×, ppu_m530=0.89×, ascend_950pr=0.33×, rtx_pro_6000=0.11×, mi355x=1.19×, ppu_m890p=1.78×, ppu_m890l=1.78× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 800 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, gb200=18.00×, h100_sxm=1.00×, gb300=18.00×, h800_sxm=1.00×, mi308x=1.00×, b300_sxm=2.00×, rtx5090=1.00×, rtx4090_48gb=1.00×, rtx_pro_5000=1.00×, h200_sxm=1.00×, rtx4090=1.00×, l20=1.00×, ppu_m530=8.00×, ascend_950pr=1.00×, rtx_pro_6000=1.00×, mi355x=1.00×, ppu_m890p=16.00×, ppu_m890l=16.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | pcie | pcie | nvswitch | pcie | pcie | icn_switch | fullmesh | pcie | fullmesh | icn_switch | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | h20_96gb=1.00×, b200_sxm=2.00×, gb200=1.00×, h100_sxm=1.00×, gb300=1.00×, h800_sxm=1.00×, mi308x=1.00×, b300_sxm=2.00×, rtx5090=1.00×, rtx4090_48gb=0.50×, rtx_pro_5000=1.00×, h200_sxm=1.00×, rtx4090=0.50×, l20=0.50×, ppu_m530=2.00×, ascend_950pr=1.00×, rtx_pro_6000=1.00×, mi355x=1.00×, ppu_m890p=2.00×, ppu_m890l=2.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | b200_sxm | gb200 | h100_sxm | gb300 | h800_sxm | mi308x | b300_sxm | rtx5090 | rtx4090_48gb | rtx_pro_5000 | h200_sxm | rtx4090 | l20 | ppu_m530 | ascend_950pr | rtx_pro_6000 | mi355x | ppu_m890p | ppu_m890l | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| 单 decode step 延时(= TPOT) | 9.416 ms | 9.416 ms | 2.855 ms | 2.855 ms | 11.524 ms | 2.855 ms | 11.524 ms | 7.284 ms | 2.855 ms | 12.691 ms | 38.298 ms | 16.997 ms | 8.043 ms | 38.298 ms | 44.681 ms | 9.518 ms | 14.277 ms | 14.304 ms | 2.855 ms | 6.719 ms | 6.719 ms | h20_96gb=1.00×, b200_sxm=0.30×, gb200=0.30×, h100_sxm=1.22×, gb300=0.30×, h800_sxm=1.22×, mi308x=0.77×, b300_sxm=0.30×, rtx5090=1.35×, rtx4090_48gb=4.07×, rtx_pro_5000=1.81×, h200_sxm=0.85×, rtx4090=4.07×, l20=4.75×, ppu_m530=1.01×, ascend_950pr=1.52×, rtx_pro_6000=1.52×, mi355x=0.30×, ppu_m890p=0.71×, ppu_m890l=0.71×  (越低越好) |
| tokens/s/gpu | 106.206 | 106.206 | 350.209 | 350.209 | 86.778 | 350.209 | 86.778 | 137.291 | 350.209 | 78.797 | 26.111 | 58.835 | 124.339 | 26.111 | 22.381 | 105.063 | 70.042 | 69.910 | 350.209 | 148.839 | 148.839 | h20_96gb=1.00×, b200_sxm=3.30×, gb200=3.30×, h100_sxm=0.82×, gb300=3.30×, h800_sxm=0.82×, mi308x=1.29×, b300_sxm=3.30×, rtx5090=0.74×, rtx4090_48gb=0.25×, rtx_pro_5000=0.55×, h200_sxm=1.17×, rtx4090=0.25×, l20=0.21×, ppu_m530=0.99×, ascend_950pr=0.66×, rtx_pro_6000=0.66×, mi355x=3.30×, ppu_m890p=1.40×, ppu_m890l=1.40×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.485 ms | 0.485 ms | 0.024 ms | 0.021 ms | 0.073 ms | 0.019 ms | 0.073 ms | 0.354 ms | 0.021 ms | 0.127 ms | 0.217 ms | 0.194 ms | 0.073 ms | 0.217 ms | 0.300 ms | 0.217 ms | 0.129 ms | 0.110 ms | 0.021 ms | 0.128 ms | 0.139 ms | h20_96gb=1.00×, b200_sxm=0.05×, gb200=0.04×, h100_sxm=0.15×, gb300=0.04×, h800_sxm=0.15×, mi308x=0.73×, b300_sxm=0.04×, rtx5090=0.26×, rtx4090_48gb=0.45×, rtx_pro_5000=0.40×, h200_sxm=0.15×, rtx4090=0.45×, l20=0.62×, ppu_m530=0.45×, ascend_950pr=0.27×, rtx_pro_6000=0.23×, mi355x=0.04×, ppu_m890p=0.26×, ppu_m890l=0.29×  (越低越好) |
| Σ sol_mem(SDK 口径) | 9.416 ms | 9.416 ms | 2.855 ms | 2.855 ms | 11.524 ms | 2.855 ms | 11.524 ms | 7.284 ms | 2.855 ms | 12.691 ms | 38.298 ms | 16.997 ms | 8.043 ms | 38.298 ms | 44.681 ms | 9.518 ms | 14.277 ms | 14.304 ms | 2.855 ms | 6.719 ms | 6.719 ms | h20_96gb=1.00×, b200_sxm=0.30×, gb200=0.30×, h100_sxm=1.22×, gb300=0.30×, h800_sxm=1.22×, mi308x=0.77×, b300_sxm=0.30×, rtx5090=1.35×, rtx4090_48gb=4.07×, rtx_pro_5000=1.81×, h200_sxm=0.85×, rtx4090=4.07×, l20=4.75×, ppu_m530=1.01×, ascend_950pr=1.52×, rtx_pro_6000=1.52×, mi355x=0.30×, ppu_m890p=0.71×, ppu_m890l=0.71×  (越低越好) |
| MFU | 5.15 % | 5.15 % | 0.83 % | 0.75 % | 0.63 % | 0.66 % | 0.63 % | 4.86 % | 0.74 % | 1.00 % | 0.57 % | 1.14 % | 0.90 % | 0.57 % | 0.67 % | 2.28 % | 0.91 % | 0.77 % | 0.74 % | 1.91 % | 2.07 % | h20_96gb=1.00×, b200_sxm=0.16×, gb200=0.14×, h100_sxm=0.12×, gb300=0.13×, h800_sxm=0.12×, mi308x=0.94×, b300_sxm=0.14×, rtx5090=0.19×, rtx4090_48gb=0.11×, rtx_pro_5000=0.22×, h200_sxm=0.18×, rtx4090=0.11×, l20=0.13×, ppu_m530=0.44×, ascend_950pr=0.18×, rtx_pro_6000=0.15×, mi355x=0.14×, ppu_m890p=0.37×, ppu_m890l=0.40×  (越高越好) |
| MBU | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | h20_96gb=1.00×, b200_sxm=1.00×, gb200=1.00×, h100_sxm=1.00×, gb300=1.00×, h800_sxm=1.00×, mi308x=1.00×, b300_sxm=1.00×, rtx5090=1.00×, rtx4090_48gb=1.00×, rtx_pro_5000=1.00×, h200_sxm=1.00×, rtx4090=1.00×, l20=1.00×, ppu_m530=1.00×, ascend_950pr=1.00×, rtx_pro_6000=1.00×, mi355x=1.00×, ppu_m890p=1.00×, ppu_m890l=1.00×  (越高越好) |
| 显存合计 / 容量 | 714.6 / 141 GiB (❌ OOM) | 714.6 / 96 GiB (❌ OOM) | 406.3 / 180 GiB (❌ OOM) | 406.3 / 185 GiB (❌ OOM) | 714.6 / 80 GiB (❌ OOM) | 406.3 / 278 GiB (❌ OOM) | 714.6 / 80 GiB (❌ OOM) | 714.6 / 192 GiB (❌ OOM) | 406.3 / 288 GiB (❌ OOM) | 406.3 / 32 GiB (❌ OOM) | 714.6 / 48 GiB (❌ OOM) | 406.3 / 72 GiB (❌ OOM) | 714.6 / 141 GiB (❌ OOM) | 714.6 / 24 GiB (❌ OOM) | 714.6 / 48 GiB (❌ OOM) | 406.3 / 64 GiB (❌ OOM) | 406.3 / 128 GiB (❌ OOM) | 406.3 / 96 GiB (❌ OOM) | 406.3 / 288 GiB (❌ OOM) | 406.3 / 144 GiB (❌ OOM) | 406.3 / 96 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b200_sxm | gb200 | h100_sxm | gb300 | h800_sxm | mi308x | b300_sxm | rtx5090 | rtx4090_48gb | rtx_pro_5000 | h200_sxm | rtx4090 | l20 | ppu_m530 | ascend_950pr | rtx_pro_6000 | mi355x | ppu_m890p | ppu_m890l | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 5.748 ms | 5.748 ms | 1.657 ms | 1.657 ms | 7.035 ms | 1.657 ms | 7.035 ms | 4.447 ms | 1.657 ms | 7.365 ms | 23.380 ms | 9.863 ms | 4.910 ms | 23.380 ms | 27.276 ms | 5.523 ms | 8.285 ms | 8.301 ms | 1.657 ms | 3.899 ms | 3.899 ms | 0.000 ms | 1.00× |
| Attention | 3.141 ms | 3.141 ms | 0.929 ms | 0.929 ms | 3.845 ms | 0.929 ms | 3.845 ms | 2.430 ms | 0.929 ms | 4.128 ms | 12.778 ms | 5.528 ms | 2.683 ms | 12.778 ms | 14.907 ms | 3.096 ms | 4.644 ms | 4.652 ms | 0.929 ms | 2.185 ms | 2.185 ms | 0.000 ms | 1.00× |
| GEMM | 0.524 ms | 0.524 ms | 0.269 ms | 0.269 ms | 0.642 ms | 0.269 ms | 0.642 ms | 0.406 ms | 0.269 ms | 1.194 ms | 2.133 ms | 1.600 ms | 0.448 ms | 2.133 ms | 2.488 ms | 0.896 ms | 1.344 ms | 1.346 ms | 0.269 ms | 0.632 ms | 0.632 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 0.002 ms | 0.002 ms | 0.001 ms | 0.001 ms | 0.002 ms | 0.001 ms | 0.002 ms | 0.001 ms | 0.001 ms | 0.004 ms | 0.008 ms | 0.006 ms | 0.002 ms | 0.008 ms | 0.009 ms | 0.003 ms | 0.005 ms | 0.005 ms | 0.001 ms | 0.002 ms | 0.002 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **106.2**,`h20_96gb` = **106.2**,后者高 **1.00×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| MoE 计算 | 5.748  (61.0%) | 5.748  (61.0%) |
| Attention | 3.141  (33.4%) | 3.141  (33.4%) |
| GEMM | 0.524  (5.6%) | 0.524  (5.6%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **5.75 ms**,占 61%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 5.75 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **3.14 ms**,占 33%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 3.14 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **0.52 ms**,占 6%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 0.52 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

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


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **9.518 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.518 ms |
| TPOT(decode 平均每 token) | 9.518 ms |
| tokens/s/gpu | 105.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.217 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.518 ms |
| MFU(Σ sol_math / 每步实测) | 2.28% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.523 | 58.0% | 7 |
| Attention | 3.096 | 32.5% | 7 |
| GEMM | 0.896 | 9.4% | 28 |
| Elementwise / Norm | 0.003 | 0.0% | 28 |
| **合计** | **9.518** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `982,000,000,000,000` |
| `indexer_fp8_tc_flops` | `491,000,000,000,000` |
| `attn_tc_flops` | `246,000,000,000,000` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |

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


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **6.719 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 6.719 ms |
| TPOT(decode 平均每 token) | 6.719 ms |
| tokens/s/gpu | 148.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.128 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.719 ms |
| MFU(Σ sol_math / 每步实测) | 1.91% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 144.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 3.899 | 58.0% | 7 |
| Attention | 2.185 | 32.5% | 7 |
| GEMM | 0.632 | 9.4% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **6.719** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,660,000,000,000,000` |
| `indexer_fp8_tc_flops` | `830,000,000,000,000` |
| `attn_tc_flops` | `415,000,000,000,000` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **6.719 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 6.719 ms |
| TPOT(decode 平均每 token) | 6.719 ms |
| tokens/s/gpu | 148.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.139 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.719 ms |
| MFU(Σ sol_math / 每步实测) | 2.07% |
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
| MoE 计算 | 3.899 | 58.0% | 7 |
| Attention | 2.185 | 32.5% | 7 |
| GEMM | 0.632 | 9.4% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **6.719** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,532,000,000,000,000` |
| `indexer_fp8_tc_flops` | `766,000,000,000,000` |
| `attn_tc_flops` | `383,000,000,000,000` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20_96gb | b200_sxm | b300_sxm | gb200 | h20 | mi308x | h100_sxm | rtx4090_48gb | mi355x | h800_sxm | rtx_pro_5000 | l20 | gb300 | rtx_pro_6000 | rtx5090 | ascend_950pr | ppu_m530 | h200_sxm | rtx4090 | ppu_m890l | ppu_m890p | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 180 GiB | 288 GiB | 185 GiB | 141 GiB | 192 GiB | 80 GiB | 48 GiB | 288 GiB | 80 GiB | 72 GiB | 48 GiB | 278 GiB | 96 GiB | 32 GiB | 128 GiB | 64 GiB | 141 GiB | 24 GiB | 96 GiB | 144 GiB | b200_sxm=1.88×, b300_sxm=3.00×, gb200=1.93×, h20=1.47×, mi308x=2.00×, h100_sxm=0.83×, rtx4090_48gb=0.50×, mi355x=3.00×, h800_sxm=0.83×, rtx_pro_5000=0.75×, l20=0.50×, gb300=2.89×, rtx_pro_6000=1.00×, rtx5090=0.33×, ascend_950pr=1.33×, ppu_m530=0.67×, h200_sxm=1.47×, rtx4090=0.25×, ppu_m890l=1.00×, ppu_m890p=1.50× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 5.3 TB/s | 3.4 TB/s | 1.0 TB/s | 8.0 TB/s | 3.4 TB/s | 1.3 TB/s | 0.9 TB/s | 8.0 TB/s | 1.6 TB/s | 1.8 TB/s | 1.6 TB/s | 2.4 TB/s | 4.8 TB/s | 1.0 TB/s | 3.4 TB/s | 3.4 TB/s | b200_sxm=1.95×, b300_sxm=1.95×, gb200=1.95×, h20=1.00×, mi308x=1.29×, h100_sxm=0.82×, rtx4090_48gb=0.25×, mi355x=1.95×, h800_sxm=0.82×, rtx_pro_5000=0.33×, l20=0.21×, gb300=1.95×, rtx_pro_6000=0.39×, rtx5090=0.44×, ascend_950pr=0.39×, ppu_m530=0.59×, h200_sxm=1.17×, rtx4090=0.25×, ppu_m890l=0.83×, ppu_m890p=0.83× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 203 TFLOPS | 989 TFLOPS | 330 TFLOPS | 2517 TFLOPS | 989 TFLOPS | 274 TFLOPS | 239 TFLOPS | 2500 TFLOPS | 468 TFLOPS | 419 TFLOPS | 425 TFLOPS | 246 TFLOPS | 989 TFLOPS | 330 TFLOPS | 383 TFLOPS | 415 TFLOPS | b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, h20=1.00×, mi308x=1.37×, h100_sxm=6.68×, rtx4090_48gb=2.23×, mi355x=17.00×, h800_sxm=6.68×, rtx_pro_5000=1.85×, l20=1.61×, gb300=16.89×, rtx_pro_6000=3.16×, rtx5090=2.83×, ascend_950pr=2.87×, ppu_m530=1.66×, h200_sxm=6.68×, rtx4090=2.23×, ppu_m890l=2.59×, ppu_m890p=2.80× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 406 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 5033 TFLOPS | 1979 TFLOPS | 549 TFLOPS | 478 TFLOPS | 5000 TFLOPS | 1000 TFLOPS | 838 TFLOPS | 800 TFLOPS | 491 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 766 TFLOPS | 830 TFLOPS | b200_sxm=15.20×, b300_sxm=15.20×, gb200=16.89×, h20=1.00×, mi308x=1.37×, h100_sxm=6.68×, rtx4090_48gb=2.23×, mi355x=17.00×, h800_sxm=6.69×, rtx_pro_5000=1.85×, l20=1.61×, gb300=16.89×, rtx_pro_6000=3.38×, rtx5090=2.83×, ascend_950pr=2.70×, ppu_m530=1.66×, h200_sxm=6.68×, rtx4090=2.23×, ppu_m890l=2.59×, ppu_m890p=2.80× |
| FP4 TFLOPS | — | 9000 TFLOPS | 13125 TFLOPS | 10000 TFLOPS | — | — | — | — | 10066 TFLOPS | — | 1098 TFLOPS | — | 15000 TFLOPS | 2000 TFLOPS | 1678 TFLOPS | 1600 TFLOPS | 982 TFLOPS | — | — | 1532 TFLOPS | 1660 TFLOPS | b200_sxm=—, b300_sxm=—, gb200=—, h20=—, mi308x=—, h100_sxm=—, rtx4090_48gb=—, mi355x=—, h800_sxm=—, rtx_pro_5000=—, l20=—, gb300=—, rtx_pro_6000=—, rtx5090=—, ascend_950pr=—, ppu_m530=—, h200_sxm=—, rtx4090=—, ppu_m890l=—, ppu_m890p=— |
| TDP | 500 W | 1000 W | 1400 W | 1200 W | 400 W | 650 W | 700 W | 450 W | 750 W | 700 W | 250 W | 275 W | 1400 W | 600 W | 575 W | 600 W | 450 W | 700 W | 450 W | 850 W | 1000 W | b200_sxm=2.00×, b300_sxm=2.80×, gb200=2.40×, h20=0.80×, mi308x=1.30×, h100_sxm=1.40×, rtx4090_48gb=0.90×, mi355x=1.50×, h800_sxm=1.40×, rtx_pro_5000=0.50×, l20=0.55×, gb300=2.80×, rtx_pro_6000=1.20×, rtx5090=1.15×, ascend_950pr=1.20×, ppu_m530=0.90×, h200_sxm=1.40×, rtx4090=0.90×, ppu_m890l=1.70×, ppu_m890p=2.00× |
| SM 架构版本 | 90 | 100 | 103 | 100 | 90 | 0 | 90 | 89 | 0 | 90 | 100 | 89 | 103 | 100 | 100 | 0 | 0 | 90 | 89 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 4 | 64 | 8 | 8 | 64 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 900 GB/s | 900 GB/s | 450 GB/s | 448 GB/s | 450 GB/s | 28 GB/s | 538 GB/s | 200 GB/s | 48 GB/s | 25 GB/s | 900 GB/s | 48 GB/s | 48 GB/s | 150 GB/s | 400 GB/s | 450 GB/s | 28 GB/s | 800 GB/s | 800 GB/s | b200_sxm=2.00×, b300_sxm=2.00×, gb200=2.00×, h20=1.00×, mi308x=1.00×, h100_sxm=1.00×, rtx4090_48gb=0.06×, mi355x=1.19×, h800_sxm=0.44×, rtx_pro_5000=0.11×, l20=0.06×, gb300=2.00×, rtx_pro_6000=0.11×, rtx5090=0.11×, ascend_950pr=0.33×, ppu_m530=0.89×, h200_sxm=1.00×, rtx4090=0.06×, ppu_m890l=1.78×, ppu_m890p=1.78× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 800 GB/s | b200_sxm=2.00×, b300_sxm=2.00×, gb200=18.00×, h20=1.00×, mi308x=1.00×, h100_sxm=1.00×, rtx4090_48gb=1.00×, mi355x=1.00×, h800_sxm=1.00×, rtx_pro_5000=1.00×, l20=1.00×, gb300=18.00×, rtx_pro_6000=1.00×, rtx5090=1.00×, ascend_950pr=1.00×, ppu_m530=8.00×, h200_sxm=1.00×, rtx4090=1.00×, ppu_m890l=16.00×, ppu_m890p=16.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | pcie | fullmesh | nvswitch | pcie | pcie | nvswitch | pcie | pcie | fullmesh | icn_switch | nvswitch | pcie | icn_switch | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 128 GB/s | b200_sxm=2.00×, b300_sxm=2.00×, gb200=1.00×, h20=1.00×, mi308x=1.00×, h100_sxm=1.00×, rtx4090_48gb=0.50×, mi355x=1.00×, h800_sxm=1.00×, rtx_pro_5000=1.00×, l20=0.50×, gb300=1.00×, rtx_pro_6000=1.00×, rtx5090=1.00×, ascend_950pr=1.00×, ppu_m530=2.00×, h200_sxm=1.00×, rtx4090=0.50×, ppu_m890l=2.00×, ppu_m890p=2.00× |

## 端到端对比

| 指标 | h20_96gb | b200_sxm | b300_sxm | gb200 | h20 | mi308x | h100_sxm | rtx4090_48gb | mi355x | h800_sxm | rtx_pro_5000 | l20 | gb300 | rtx_pro_6000 | rtx5090 | ascend_950pr | ppu_m530 | h200_sxm | rtx4090 | ppu_m890l | ppu_m890p | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| 单 decode step 延时(= TPOT) | 9.496 ms | 2.897 ms | 2.897 ms | 2.897 ms | 9.496 ms | 7.346 ms | 11.622 ms | 38.625 ms | 2.897 ms | 11.622 ms | 17.242 ms | 45.062 ms | 2.897 ms | 14.510 ms | 12.874 ms | 14.483 ms | 9.655 ms | 8.111 ms | 38.625 ms | 6.816 ms | 6.816 ms | b200_sxm=0.31×, b300_sxm=0.31×, gb200=0.31×, h20=1.00×, mi308x=0.77×, h100_sxm=1.22×, rtx4090_48gb=4.07×, mi355x=0.31×, h800_sxm=1.22×, rtx_pro_5000=1.82×, l20=4.75×, gb300=0.31×, rtx_pro_6000=1.53×, rtx5090=1.36×, ascend_950pr=1.53×, ppu_m530=1.02×, h200_sxm=0.85×, rtx4090=4.07×, ppu_m890l=0.72×, ppu_m890p=0.72×  (越低越好) |
| tokens/s/gpu | 105.308 | 345.230 | 345.230 | 345.230 | 105.308 | 136.129 | 86.044 | 25.890 | 345.230 | 86.044 | 57.999 | 22.192 | 345.230 | 68.917 | 77.677 | 69.046 | 103.569 | 123.287 | 25.890 | 146.723 | 146.723 | b200_sxm=3.28×, b300_sxm=3.28×, gb200=3.28×, h20=1.00×, mi308x=1.29×, h100_sxm=0.82×, rtx4090_48gb=0.25×, mi355x=3.28×, h800_sxm=0.82×, rtx_pro_5000=0.55×, l20=0.21×, gb300=3.28×, rtx_pro_6000=0.65×, rtx5090=0.74×, ascend_950pr=0.66×, ppu_m530=0.98×, h200_sxm=1.17×, rtx4090=0.25×, ppu_m890l=1.39×, ppu_m890p=1.39×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.554 ms | 0.028 ms | 0.026 ms | 0.025 ms | 0.554 ms | 0.404 ms | 0.083 ms | 0.248 ms | 0.025 ms | 0.083 ms | 0.231 ms | 0.343 ms | 0.023 ms | 0.130 ms | 0.151 ms | 0.155 ms | 0.258 ms | 0.083 ms | 0.248 ms | 0.166 ms | 0.153 ms | b200_sxm=0.05×, b300_sxm=0.05×, gb200=0.05×, h20=1.00×, mi308x=0.73×, h100_sxm=0.15×, rtx4090_48gb=0.45×, mi355x=0.05×, h800_sxm=0.15×, rtx_pro_5000=0.42×, l20=0.62×, gb300=0.04×, rtx_pro_6000=0.23×, rtx5090=0.27×, ascend_950pr=0.28×, ppu_m530=0.47×, h200_sxm=0.15×, rtx4090=0.45×, ppu_m890l=0.30×, ppu_m890p=0.28×  (越低越好) |
| Σ sol_mem(SDK 口径) | 9.496 ms | 2.897 ms | 2.897 ms | 2.897 ms | 9.496 ms | 7.346 ms | 11.622 ms | 38.625 ms | 2.897 ms | 11.622 ms | 17.242 ms | 45.062 ms | 2.897 ms | 14.510 ms | 12.874 ms | 14.483 ms | 9.655 ms | 8.111 ms | 38.625 ms | 6.816 ms | 6.816 ms | b200_sxm=0.31×, b300_sxm=0.31×, gb200=0.31×, h20=1.00×, mi308x=0.77×, h100_sxm=1.22×, rtx4090_48gb=4.07×, mi355x=0.31×, h800_sxm=1.22×, rtx_pro_5000=1.82×, l20=4.75×, gb300=0.31×, rtx_pro_6000=1.53×, rtx5090=1.36×, ascend_950pr=1.53×, ppu_m530=1.02×, h200_sxm=0.85×, rtx4090=4.07×, ppu_m890l=0.72×, ppu_m890p=0.72×  (越低越好) |
| MFU | 5.84 % | 0.97 % | 0.88 % | 0.88 % | 5.84 % | 5.50 % | 0.71 % | 0.64 % | 0.87 % | 0.71 % | 1.34 % | 0.76 % | 0.79 % | 0.90 % | 1.18 % | 1.07 % | 2.67 % | 1.02 % | 0.64 % | 2.43 % | 2.24 % | b200_sxm=0.17×, b300_sxm=0.15×, gb200=0.15×, h20=1.00×, mi308x=0.94×, h100_sxm=0.12×, rtx4090_48gb=0.11×, mi355x=0.15×, h800_sxm=0.12×, rtx_pro_5000=0.23×, l20=0.13×, gb300=0.14×, rtx_pro_6000=0.15×, rtx5090=0.20×, ascend_950pr=0.18×, ppu_m530=0.46×, h200_sxm=0.18×, rtx4090=0.11×, ppu_m890l=0.42×, ppu_m890p=0.38×  (越高越好) |
| MBU | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | 100.00 % | b200_sxm=1.00×, b300_sxm=1.00×, gb200=1.00×, h20=1.00×, mi308x=1.00×, h100_sxm=1.00×, rtx4090_48gb=1.00×, mi355x=1.00×, h800_sxm=1.00×, rtx_pro_5000=1.00×, l20=1.00×, gb300=1.00×, rtx_pro_6000=1.00×, rtx5090=1.00×, ascend_950pr=1.00×, ppu_m530=1.00×, h200_sxm=1.00×, rtx4090=1.00×, ppu_m890l=1.00×, ppu_m890p=1.00×  (越高越好) |
| 显存合计 / 容量 | 716.4 / 96 GiB (❌ OOM) | 408.1 / 180 GiB (❌ OOM) | 408.1 / 288 GiB (❌ OOM) | 408.1 / 185 GiB (❌ OOM) | 716.4 / 141 GiB (❌ OOM) | 716.4 / 192 GiB (❌ OOM) | 716.4 / 80 GiB (❌ OOM) | 716.4 / 48 GiB (❌ OOM) | 408.1 / 288 GiB (❌ OOM) | 716.4 / 80 GiB (❌ OOM) | 408.1 / 72 GiB (❌ OOM) | 716.4 / 48 GiB (❌ OOM) | 408.1 / 278 GiB (❌ OOM) | 408.1 / 96 GiB (❌ OOM) | 408.1 / 32 GiB (❌ OOM) | 408.1 / 128 GiB (❌ OOM) | 408.1 / 64 GiB (❌ OOM) | 716.4 / 141 GiB (❌ OOM) | 716.4 / 24 GiB (❌ OOM) | 408.1 / 96 GiB (❌ OOM) | 408.1 / 144 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | h20_96gb | b200_sxm | b300_sxm | gb200 | h20 | mi308x | h100_sxm | rtx4090_48gb | mi355x | h800_sxm | rtx_pro_5000 | l20 | gb300 | rtx_pro_6000 | rtx5090 | ascend_950pr | ppu_m530 | h200_sxm | rtx4090 | ppu_m890l | ppu_m890p | 差值(vs h20_96gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 5.748 ms | 1.657 ms | 1.657 ms | 1.657 ms | 5.748 ms | 4.447 ms | 7.035 ms | 23.380 ms | 1.657 ms | 7.035 ms | 9.863 ms | 27.276 ms | 1.657 ms | 8.301 ms | 7.365 ms | 8.285 ms | 5.523 ms | 4.910 ms | 23.380 ms | 3.899 ms | 3.899 ms | -4.091 ms | 0.29× |
| Attention | 3.222 ms | 0.970 ms | 0.970 ms | 0.970 ms | 3.222 ms | 2.492 ms | 3.943 ms | 13.105 ms | 0.970 ms | 3.943 ms | 5.773 ms | 15.289 ms | 0.970 ms | 4.859 ms | 4.311 ms | 4.850 ms | 3.233 ms | 2.752 ms | 13.105 ms | 2.282 ms | 2.282 ms | -2.252 ms | 0.30× |
| GEMM | 0.524 ms | 0.269 ms | 0.269 ms | 0.269 ms | 0.524 ms | 0.406 ms | 0.642 ms | 2.133 ms | 0.269 ms | 0.642 ms | 1.600 ms | 2.488 ms | 0.269 ms | 1.346 ms | 1.194 ms | 1.344 ms | 0.896 ms | 0.448 ms | 2.133 ms | 0.632 ms | 0.632 ms | -0.256 ms | 0.51× |
| Elementwise / Norm | 0.002 ms | 0.001 ms | 0.001 ms | 0.001 ms | 0.002 ms | 0.001 ms | 0.002 ms | 0.008 ms | 0.001 ms | 0.002 ms | 0.006 ms | 0.009 ms | 0.001 ms | 0.005 ms | 0.004 ms | 0.005 ms | 0.003 ms | 0.002 ms | 0.008 ms | 0.002 ms | 0.002 ms | -0.001 ms | 0.51× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20_96gb` 单卡吞吐(tokens/s/gpu)= **105.3**,`b200_sxm` = **345.2**,后者高 **3.28×**。问:为什么 `h20_96gb` 吞吐更低?

### 第一步:`h20_96gb` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20_96gb` 的 TPOT?

| 算子大类 | `h20_96gb` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 5.748  (60.5%) | 1.657  (57.2%) |
| Attention | 3.222  (33.9%) | 0.970  (33.5%) |
| GEMM | 0.524  (5.5%) | 0.269  (9.3%) |

### 第三步:根因 —— 哪个硬件轴让 `h20_96gb` 受限?

- **MoE 计算**(`h20_96gb` 耗 **5.75 ms**,占 61%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20_96gb` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 2.95 ms(省 2.80 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`h20_96gb` 耗 **3.22 ms**,占 34%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20_96gb` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 1.65 ms(省 1.57 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20_96gb` 耗 **0.52 ms**,占 6%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20_96gb` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20_96gb` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 0.27 ms(省 0.26 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **9.655 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.655 ms |
| TPOT(decode 平均每 token) | 9.655 ms |
| tokens/s/gpu | 103.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.258 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.655 ms |
| MFU(Σ sol_math / 每步实测) | 2.67% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.523 | 57.2% | 7 |
| Attention | 3.233 | 33.5% | 7 |
| GEMM | 0.896 | 9.3% | 28 |
| Elementwise / Norm | 0.003 | 0.0% | 28 |
| **合计** | **9.655** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `982,000,000,000,000` |
| `indexer_fp8_tc_flops` | `491,000,000,000,000` |
| `attn_tc_flops` | `246,000,000,000,000` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |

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


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **6.816 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 6.816 ms |
| TPOT(decode 平均每 token) | 6.816 ms |
| tokens/s/gpu | 146.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.166 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.816 ms |
| MFU(Σ sol_math / 每步实测) | 2.43% |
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
| MoE 计算 | 3.899 | 57.2% | 7 |
| Attention | 2.282 | 33.5% | 7 |
| GEMM | 0.632 | 9.3% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **6.816** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,532,000,000,000,000` |
| `indexer_fp8_tc_flops` | `766,000,000,000,000` |
| `attn_tc_flops` | `383,000,000,000,000` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **6.816 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 6.816 ms |
| TPOT(decode 平均每 token) | 6.816 ms |
| tokens/s/gpu | 146.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.153 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.816 ms |
| MFU(Σ sol_math / 每步实测) | 2.24% |
| MBU(Σ sol_mem / 每步实测)  | 100.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 144.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 3.899 | 57.2% | 7 |
| Attention | 2.282 | 33.5% | 7 |
| GEMM | 0.632 | 9.3% | 28 |
| Elementwise / Norm | 0.002 | 0.0% | 28 |
| **合计** | **6.816** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,660,000,000,000,000` |
| `indexer_fp8_tc_flops` | `830,000,000,000,000` |
| `attn_tc_flops` | `415,000,000,000,000` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | h20_96gb | h200_sxm | b200_sxm | gb300 | h800_sxm | mi308x | b300_sxm | gb200 | rtx4090 | ppu_m890p | h100_sxm | rtx4090_48gb | ascend_950pr | rtx_pro_5000 | l20 | rtx_pro_6000 | ppu_m890l | ppu_m530 | rtx5090 | mi355x | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 96 GiB | 141 GiB | 180 GiB | 278 GiB | 80 GiB | 192 GiB | 288 GiB | 185 GiB | 24 GiB | 144 GiB | 80 GiB | 48 GiB | 128 GiB | 72 GiB | 48 GiB | 96 GiB | 96 GiB | 64 GiB | 32 GiB | 288 GiB | h20_96gb=0.68×, h200_sxm=1.00×, b200_sxm=1.28×, gb300=1.97×, h800_sxm=0.57×, mi308x=1.36×, b300_sxm=2.04×, gb200=1.31×, rtx4090=0.17×, ppu_m890p=1.02×, h100_sxm=0.57×, rtx4090_48gb=0.34×, ascend_950pr=0.91×, rtx_pro_5000=0.51×, l20=0.34×, rtx_pro_6000=0.68×, ppu_m890l=0.68×, ppu_m530=0.45×, rtx5090=0.23×, mi355x=2.04× |
| HBM 带宽 | 4.1 TB/s | 4.1 TB/s | 4.8 TB/s | 8.0 TB/s | 8.0 TB/s | 3.4 TB/s | 5.3 TB/s | 8.0 TB/s | 8.0 TB/s | 1.0 TB/s | 3.4 TB/s | 3.4 TB/s | 1.0 TB/s | 1.6 TB/s | 1.3 TB/s | 0.9 TB/s | 1.6 TB/s | 3.4 TB/s | 2.4 TB/s | 1.8 TB/s | 8.0 TB/s | h20_96gb=1.00×, h200_sxm=1.17×, b200_sxm=1.95×, gb300=1.95×, h800_sxm=0.82×, mi308x=1.29×, b300_sxm=1.95×, gb200=1.95×, rtx4090=0.25×, ppu_m890p=0.83×, h100_sxm=0.82×, rtx4090_48gb=0.25×, ascend_950pr=0.39×, rtx_pro_5000=0.33×, l20=0.21×, rtx_pro_6000=0.39×, ppu_m890l=0.83×, ppu_m530=0.59×, rtx5090=0.44×, mi355x=1.95× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 989 TFLOPS | 203 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 330 TFLOPS | 415 TFLOPS | 989 TFLOPS | 330 TFLOPS | 425 TFLOPS | 274 TFLOPS | 239 TFLOPS | 468 TFLOPS | 383 TFLOPS | 246 TFLOPS | 419 TFLOPS | 2517 TFLOPS | h20_96gb=1.00×, h200_sxm=6.68×, b200_sxm=15.20×, gb300=16.89×, h800_sxm=6.68×, mi308x=1.37×, b300_sxm=15.20×, gb200=16.89×, rtx4090=2.23×, ppu_m890p=2.80×, h100_sxm=6.68×, rtx4090_48gb=2.23×, ascend_950pr=2.87×, rtx_pro_5000=1.85×, l20=1.61×, rtx_pro_6000=3.16×, ppu_m890l=2.59×, ppu_m530=1.66×, rtx5090=2.83×, mi355x=17.00× |
| FP8 TFLOPS | 296 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 1979 TFLOPS | 406 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 661 TFLOPS | 830 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 800 TFLOPS | 549 TFLOPS | 478 TFLOPS | 1000 TFLOPS | 766 TFLOPS | 491 TFLOPS | 838 TFLOPS | 5033 TFLOPS | h20_96gb=1.00×, h200_sxm=6.68×, b200_sxm=15.20×, gb300=16.89×, h800_sxm=6.69×, mi308x=1.37×, b300_sxm=15.20×, gb200=16.89×, rtx4090=2.23×, ppu_m890p=2.80×, h100_sxm=6.68×, rtx4090_48gb=2.23×, ascend_950pr=2.70×, rtx_pro_5000=1.85×, l20=1.61×, rtx_pro_6000=3.38×, ppu_m890l=2.59×, ppu_m530=1.66×, rtx5090=2.83×, mi355x=17.00× |
| FP4 TFLOPS | — | — | — | 9000 TFLOPS | 15000 TFLOPS | — | — | 13125 TFLOPS | 10000 TFLOPS | — | 1660 TFLOPS | — | — | 1600 TFLOPS | 1098 TFLOPS | — | 2000 TFLOPS | 1532 TFLOPS | 982 TFLOPS | 1678 TFLOPS | 10066 TFLOPS | h20_96gb=—, h200_sxm=—, b200_sxm=—, gb300=—, h800_sxm=—, mi308x=—, b300_sxm=—, gb200=—, rtx4090=—, ppu_m890p=—, h100_sxm=—, rtx4090_48gb=—, ascend_950pr=—, rtx_pro_5000=—, l20=—, rtx_pro_6000=—, ppu_m890l=—, ppu_m530=—, rtx5090=—, mi355x=— |
| TDP | 400 W | 500 W | 700 W | 1000 W | 1400 W | 700 W | 650 W | 1400 W | 1200 W | 450 W | 1000 W | 700 W | 450 W | 600 W | 250 W | 275 W | 600 W | 850 W | 450 W | 575 W | 750 W | h20_96gb=1.25×, h200_sxm=1.75×, b200_sxm=2.50×, gb300=3.50×, h800_sxm=1.75×, mi308x=1.62×, b300_sxm=3.50×, gb200=3.00×, rtx4090=1.12×, ppu_m890p=2.50×, h100_sxm=1.75×, rtx4090_48gb=1.12×, ascend_950pr=1.50×, rtx_pro_5000=0.62×, l20=0.69×, rtx_pro_6000=1.50×, ppu_m890l=2.12×, ppu_m530=1.12×, rtx5090=1.44×, mi355x=1.88× |
| SM 架构版本 | 90 | 90 | 90 | 100 | 103 | 90 | 0 | 103 | 100 | 89 | 0 | 90 | 89 | 0 | 100 | 89 | 100 | 0 | 0 | 100 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 4 | 8 | 64 | 8 | 8 | 4 | 8 | 8 | 8 | 64 | 64 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 900 GB/s | 200 GB/s | 448 GB/s | 900 GB/s | 900 GB/s | 28 GB/s | 800 GB/s | 450 GB/s | 28 GB/s | 150 GB/s | 48 GB/s | 25 GB/s | 48 GB/s | 800 GB/s | 400 GB/s | 48 GB/s | 538 GB/s | h20_96gb=1.00×, h200_sxm=1.00×, b200_sxm=2.00×, gb300=2.00×, h800_sxm=0.44×, mi308x=1.00×, b300_sxm=2.00×, gb200=2.00×, rtx4090=0.06×, ppu_m890p=1.78×, h100_sxm=1.00×, rtx4090_48gb=0.06×, ascend_950pr=0.33×, rtx_pro_5000=0.11×, l20=0.06×, rtx_pro_6000=0.11×, ppu_m890l=1.78×, ppu_m530=0.89×, rtx5090=0.11×, mi355x=1.19× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 900 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 400 GB/s | 50 GB/s | 50 GB/s | h20_96gb=1.00×, h200_sxm=1.00×, b200_sxm=2.00×, gb300=18.00×, h800_sxm=1.00×, mi308x=1.00×, b300_sxm=2.00×, gb200=18.00×, rtx4090=1.00×, ppu_m890p=16.00×, h100_sxm=1.00×, rtx4090_48gb=1.00×, ascend_950pr=1.00×, rtx_pro_5000=1.00×, l20=1.00×, rtx_pro_6000=1.00×, ppu_m890l=16.00×, ppu_m530=8.00×, rtx5090=1.00×, mi355x=1.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | fullmesh | nvswitch | nvswitch | pcie | icn_switch | nvswitch | pcie | fullmesh | pcie | pcie | pcie | icn_switch | icn_switch | pcie | fullmesh | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 128 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | h20_96gb=1.00×, h200_sxm=1.00×, b200_sxm=2.00×, gb300=1.00×, h800_sxm=1.00×, mi308x=1.00×, b300_sxm=2.00×, gb200=1.00×, rtx4090=0.50×, ppu_m890p=2.00×, h100_sxm=1.00×, rtx4090_48gb=0.50×, ascend_950pr=1.00×, rtx_pro_5000=1.00×, l20=0.50×, rtx_pro_6000=1.00×, ppu_m890l=2.00×, ppu_m530=2.00×, rtx5090=1.00×, mi355x=1.00× |

## 端到端对比

| 指标 | h20 | h20_96gb | h200_sxm | b200_sxm | gb300 | h800_sxm | mi308x | b300_sxm | gb200 | rtx4090 | ppu_m890p | h100_sxm | rtx4090_48gb | ascend_950pr | rtx_pro_5000 | l20 | rtx_pro_6000 | ppu_m890l | ppu_m530 | rtx5090 | mi355x | 对比(vs h20) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| 单 decode step 延时(= TPOT) | 14.846 ms | 14.846 ms | 12.807 ms | 5.835 ms | 5.835 ms | 17.977 ms | 11.680 ms | 5.835 ms | 5.835 ms | 57.744 ms | 10.729 ms | 17.977 ms | 57.744 ms | 21.830 ms | 25.824 ms | 67.225 ms | 21.869 ms | 10.729 ms | 14.840 ms | 19.500 ms | 5.835 ms | h20_96gb=1.00×, h200_sxm=0.86×, b200_sxm=0.39×, gb300=0.39×, h800_sxm=1.21×, mi308x=0.79×, b300_sxm=0.39×, gb200=0.39×, rtx4090=3.89×, ppu_m890p=0.72×, h100_sxm=1.21×, rtx4090_48gb=3.89×, ascend_950pr=1.47×, rtx_pro_5000=1.74×, l20=4.53×, rtx_pro_6000=1.47×, ppu_m890l=0.72×, ppu_m530=1.00×, rtx5090=1.31×, mi355x=0.39×  (越低越好) |
| tokens/s/gpu | 67.358 | 67.358 | 78.085 | 171.387 | 171.387 | 55.627 | 85.620 | 171.387 | 171.387 | 17.318 | 93.208 | 55.627 | 17.318 | 45.809 | 38.724 | 14.875 | 45.726 | 93.208 | 67.385 | 51.282 | 171.387 | h20_96gb=1.00×, h200_sxm=1.16×, b200_sxm=2.54×, gb300=2.54×, h800_sxm=0.83×, mi308x=1.27×, b300_sxm=2.54×, gb200=2.54×, rtx4090=0.26×, ppu_m890p=1.38×, h100_sxm=0.83×, rtx4090_48gb=0.26×, ascend_950pr=0.68×, rtx_pro_5000=0.57×, l20=0.22×, rtx_pro_6000=0.68×, ppu_m890l=1.38×, ppu_m530=1.00×, rtx5090=0.76×, mi355x=2.54×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.425 ms | 0.425 ms | 0.064 ms | 0.020 ms | 0.015 ms | 0.064 ms | 0.310 ms | 0.017 ms | 0.018 ms | 0.190 ms | 0.107 ms | 0.064 ms | 0.190 ms | 0.107 ms | 0.161 ms | 0.263 ms | 0.092 ms | 0.116 ms | 0.180 ms | 0.106 ms | 0.018 ms | h20_96gb=1.00×, h200_sxm=0.15×, b200_sxm=0.05×, gb300=0.04×, h800_sxm=0.15×, mi308x=0.73×, b300_sxm=0.04×, gb200=0.04×, rtx4090=0.45×, ppu_m890p=0.25×, h100_sxm=0.15×, rtx4090_48gb=0.45×, ascend_950pr=0.25×, rtx_pro_5000=0.38×, l20=0.62×, rtx_pro_6000=0.22×, ppu_m890l=0.27×, ppu_m530=0.42×, rtx5090=0.25×, mi355x=0.04×  (越低越好) |
| Σ sol_mem(SDK 口径) | 9.345 ms | 9.345 ms | 7.982 ms | 2.819 ms | 2.819 ms | 11.438 ms | 7.229 ms | 2.819 ms | 2.819 ms | 38.012 ms | 6.634 ms | 11.438 ms | 38.012 ms | 14.097 ms | 16.782 ms | 44.347 ms | 14.124 ms | 6.634 ms | 9.398 ms | 12.531 ms | 2.819 ms | h20_96gb=1.00×, h200_sxm=0.85×, b200_sxm=0.30×, gb300=0.30×, h800_sxm=1.22×, mi308x=0.77×, b300_sxm=0.30×, gb200=0.30×, rtx4090=4.07×, ppu_m890p=0.71×, h100_sxm=1.22×, rtx4090_48gb=4.07×, ascend_950pr=1.51×, rtx_pro_5000=1.80×, l20=4.75×, rtx_pro_6000=1.51×, ppu_m890l=0.71×, ppu_m530=1.01×, rtx5090=1.34×, mi355x=0.30×  (越低越好) |
| MFU | 2.86 % | 2.86 % | 0.50 % | 0.34 % | 0.26 % | 0.35 % | 2.65 % | 0.29 % | 0.30 % | 0.33 % | 0.99 % | 0.35 % | 0.33 % | 0.49 % | 0.63 % | 0.39 % | 0.42 % | 1.08 % | 1.21 % | 0.54 % | 0.30 % | h20_96gb=1.00×, h200_sxm=0.17×, b200_sxm=0.12×, gb300=0.09×, h800_sxm=0.12×, mi308x=0.93×, b300_sxm=0.10×, gb200=0.11×, rtx4090=0.12×, ppu_m890p=0.35×, h100_sxm=0.12×, rtx4090_48gb=0.12×, ascend_950pr=0.17×, rtx_pro_5000=0.22×, l20=0.14×, rtx_pro_6000=0.15×, ppu_m890l=0.38×, ppu_m530=0.42×, rtx5090=0.19×, mi355x=0.11×  (越高越好) |
| MBU | 62.95 % | 62.95 % | 62.33 % | 48.32 % | 48.32 % | 63.62 % | 61.90 % | 48.32 % | 48.32 % | 65.83 % | 61.83 % | 63.62 % | 65.83 % | 64.58 % | 64.99 % | 65.97 % | 64.58 % | 61.83 % | 63.33 % | 64.26 % | 48.32 % | h20_96gb=1.00×, h200_sxm=0.99×, b200_sxm=0.77×, gb300=0.77×, h800_sxm=1.01×, mi308x=0.98×, b300_sxm=0.77×, gb200=0.77×, rtx4090=1.05×, ppu_m890p=0.98×, h100_sxm=1.01×, rtx4090_48gb=1.05×, ascend_950pr=1.03×, rtx_pro_5000=1.03×, l20=1.05×, rtx_pro_6000=1.03×, ppu_m890l=0.98×, ppu_m530=1.01×, rtx5090=1.02×, mi355x=0.77×  (越高越好) |
| 显存合计 / 容量 | 713.1 / 141 GiB (❌ OOM) | 713.1 / 96 GiB (❌ OOM) | 713.1 / 141 GiB (❌ OOM) | 404.7 / 180 GiB (❌ OOM) | 404.7 / 278 GiB (❌ OOM) | 713.1 / 80 GiB (❌ OOM) | 713.1 / 192 GiB (❌ OOM) | 404.7 / 288 GiB (❌ OOM) | 404.7 / 185 GiB (❌ OOM) | 713.1 / 24 GiB (❌ OOM) | 404.7 / 144 GiB (❌ OOM) | 713.1 / 80 GiB (❌ OOM) | 713.1 / 48 GiB (❌ OOM) | 404.7 / 128 GiB (❌ OOM) | 404.7 / 72 GiB (❌ OOM) | 713.1 / 48 GiB (❌ OOM) | 404.7 / 96 GiB (❌ OOM) | 404.7 / 96 GiB (❌ OOM) | 404.7 / 64 GiB (❌ OOM) | 404.7 / 32 GiB (❌ OOM) | 404.7 / 288 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | h200_sxm | b200_sxm | gb300 | h800_sxm | mi308x | b300_sxm | gb200 | rtx4090 | ppu_m890p | h100_sxm | rtx4090_48gb | ascend_950pr | rtx_pro_5000 | l20 | rtx_pro_6000 | ppu_m890l | ppu_m530 | rtx5090 | mi355x | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 7.185 ms | 7.185 ms | 6.137 ms | 2.461 ms | 2.461 ms | 8.794 ms | 5.558 ms | 2.461 ms | 2.461 ms | 29.225 ms | 4.874 ms | 8.794 ms | 29.225 ms | 10.356 ms | 12.329 ms | 34.095 ms | 10.376 ms | 4.874 ms | 6.904 ms | 9.206 ms | 2.461 ms | 0.000 ms | 1.00× |
| Attention | 6.142 ms | 6.142 ms | 5.247 ms | 2.175 ms | 2.175 ms | 7.517 ms | 4.752 ms | 2.175 ms | 2.175 ms | 24.983 ms | 4.201 ms | 7.517 ms | 24.983 ms | 8.927 ms | 10.627 ms | 29.147 ms | 8.944 ms | 4.201 ms | 5.951 ms | 7.935 ms | 2.175 ms | 0.000 ms | 1.00× |
| GEMM | 1.045 ms | 1.045 ms | 0.950 ms | 0.726 ms | 0.726 ms | 1.192 ms | 0.897 ms | 0.726 ms | 0.726 ms | 3.056 ms | 1.180 ms | 1.192 ms | 3.056 ms | 2.070 ms | 2.389 ms | 3.500 ms | 2.073 ms | 1.180 ms | 1.510 ms | 1.883 ms | 0.726 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 0.473 ms | 0.473 ms | 0.473 ms | 0.472 ms | 0.472 ms | 0.474 ms | 0.473 ms | 0.472 ms | 0.472 ms | 0.481 ms | 0.474 ms | 0.474 ms | 0.481 ms | 0.477 ms | 0.478 ms | 0.482 ms | 0.477 ms | 0.474 ms | 0.475 ms | 0.476 ms | 0.472 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **67.4**,`h20_96gb` = **67.4**,后者高 **1.00×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| MoE 计算 | 7.185  (48.4%) | 7.185  (48.4%) |
| Attention | 6.142  (41.4%) | 6.142  (41.4%) |
| GEMM | 1.045  (7.0%) | 1.045  (7.0%) |
| Elementwise / Norm | 0.473  (3.2%) | 0.473  (3.2%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **7.18 ms**,占 48%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 7.18 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **6.14 ms**,占 41%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 6.14 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **1.05 ms**,占 7%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 1.05 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **10.729 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 10.729 ms |
| TPOT(decode 平均每 token) | 10.729 ms |
| tokens/s/gpu | 93.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.107 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.634 ms |
| MFU(Σ sol_math / 每步实测) | 0.99% |
| MBU(Σ sol_mem / 每步实测)  | 61.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 144.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 4.874 | 45.4% | 7 |
| Attention | 4.201 | 39.2% | 7 |
| GEMM | 1.180 | 11.0% | 28 |
| Elementwise / Norm | 0.474 | 4.4% | 28 |
| **合计** | **10.729** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,660,000,000,000,000` |
| `indexer_fp8_tc_flops` | `830,000,000,000,000` |
| `attn_tc_flops` | `415,000,000,000,000` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00120289` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00478997` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00478997` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00120289` | `final = sol_time / scale` |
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


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **10.729 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 10.729 ms |
| TPOT(decode 平均每 token) | 10.729 ms |
| tokens/s/gpu | 93.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.116 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.634 ms |
| MFU(Σ sol_math / 每步实测) | 1.08% |
| MBU(Σ sol_mem / 每步实测)  | 61.83% |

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
| MoE 计算 | 4.874 | 45.4% | 7 |
| Attention | 4.201 | 39.2% | 7 |
| GEMM | 1.180 | 11.0% | 28 |
| Elementwise / Norm | 0.474 | 4.4% | 28 |
| **合计** | **10.729** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,532,000,000,000,000` |
| `indexer_fp8_tc_flops` | `766,000,000,000,000` |
| `attn_tc_flops` | `383,000,000,000,000` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00120289` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00478997` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00478997` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00120289` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **14.840 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.840 ms |
| TPOT(decode 平均每 token) | 14.840 ms |
| tokens/s/gpu | 67.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.180 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.398 ms |
| MFU(Σ sol_math / 每步实测) | 1.21% |
| MBU(Σ sol_mem / 每步实测)  | 63.33% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 0.24 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **404.73** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.904 | 46.5% | 7 |
| Attention | 5.951 | 40.1% | 7 |
| GEMM | 1.510 | 10.2% | 28 |
| Elementwise / Norm | 0.475 | 3.2% | 28 |
| **合计** | **14.840** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `982,000,000,000,000` |
| `indexer_fp8_tc_flops` | `491,000,000,000,000` |
| `attn_tc_flops` | `246,000,000,000,000` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00170303` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00676891` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00676891` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00170303` | `final = sol_time / scale` |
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


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1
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

# 系统对比总览

## 硬件规格对比

| 指标 | b300_sxm | gb200 | h20 | h20_96gb | b200_sxm | l20 | h200_sxm | rtx4090_48gb | ascend_950pr | h100_sxm | mi308x | mi355x | ppu_m890p | rtx_pro_6000 | h800_sxm | rtx5090 | rtx4090 | gb300 | ppu_m530 | rtx_pro_5000 | ppu_m890l | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 288 GiB | 185 GiB | 141 GiB | 96 GiB | 180 GiB | 48 GiB | 141 GiB | 48 GiB | 128 GiB | 80 GiB | 192 GiB | 288 GiB | 144 GiB | 96 GiB | 80 GiB | 32 GiB | 24 GiB | 278 GiB | 64 GiB | 72 GiB | 96 GiB | gb200=0.64×, h20=0.49×, h20_96gb=0.33×, b200_sxm=0.62×, l20=0.17×, h200_sxm=0.49×, rtx4090_48gb=0.17×, ascend_950pr=0.44×, h100_sxm=0.28×, mi308x=0.67×, mi355x=1.00×, ppu_m890p=0.50×, rtx_pro_6000=0.33×, h800_sxm=0.28×, rtx5090=0.11×, rtx4090=0.08×, gb300=0.96×, ppu_m530=0.22×, rtx_pro_5000=0.25×, ppu_m890l=0.33× |
| HBM 带宽 | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | 4.1 TB/s | 8.0 TB/s | 0.9 TB/s | 4.8 TB/s | 1.0 TB/s | 1.6 TB/s | 3.4 TB/s | 5.3 TB/s | 8.0 TB/s | 3.4 TB/s | 1.6 TB/s | 3.4 TB/s | 1.8 TB/s | 1.0 TB/s | 8.0 TB/s | 2.4 TB/s | 1.3 TB/s | 3.4 TB/s | gb200=1.00×, h20=0.51×, h20_96gb=0.51×, b200_sxm=1.00×, l20=0.11×, h200_sxm=0.60×, rtx4090_48gb=0.13×, ascend_950pr=0.20×, h100_sxm=0.42×, mi308x=0.66×, mi355x=1.00×, ppu_m890p=0.42×, rtx_pro_6000=0.20×, h800_sxm=0.42×, rtx5090=0.23×, rtx4090=0.13×, gb300=1.00×, ppu_m530=0.30×, rtx_pro_5000=0.17×, ppu_m890l=0.42× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 239 TFLOPS | 989 TFLOPS | 330 TFLOPS | 425 TFLOPS | 989 TFLOPS | 203 TFLOPS | 2517 TFLOPS | 415 TFLOPS | 468 TFLOPS | 989 TFLOPS | 419 TFLOPS | 330 TFLOPS | 2500 TFLOPS | 246 TFLOPS | 274 TFLOPS | 383 TFLOPS | gb200=1.11×, h20=0.07×, h20_96gb=0.07×, b200_sxm=1.00×, l20=0.11×, h200_sxm=0.44×, rtx4090_48gb=0.15×, ascend_950pr=0.19×, h100_sxm=0.44×, mi308x=0.09×, mi355x=1.12×, ppu_m890p=0.18×, rtx_pro_6000=0.21×, h800_sxm=0.44×, rtx5090=0.19×, rtx4090=0.15×, gb300=1.11×, ppu_m530=0.11×, rtx_pro_5000=0.12×, ppu_m890l=0.17× |
| FP8 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 478 TFLOPS | 1978 TFLOPS | 661 TFLOPS | 800 TFLOPS | 1978 TFLOPS | 406 TFLOPS | 5033 TFLOPS | 830 TFLOPS | 1000 TFLOPS | 1979 TFLOPS | 838 TFLOPS | 661 TFLOPS | 5000 TFLOPS | 491 TFLOPS | 549 TFLOPS | 766 TFLOPS | gb200=1.11×, h20=0.07×, h20_96gb=0.07×, b200_sxm=1.00×, l20=0.11×, h200_sxm=0.44×, rtx4090_48gb=0.15×, ascend_950pr=0.18×, h100_sxm=0.44×, mi308x=0.09×, mi355x=1.12×, ppu_m890p=0.18×, rtx_pro_6000=0.22×, h800_sxm=0.44×, rtx5090=0.19×, rtx4090=0.15×, gb300=1.11×, ppu_m530=0.11×, rtx_pro_5000=0.12×, ppu_m890l=0.17× |
| FP4 TFLOPS | 13125 TFLOPS | 10000 TFLOPS | — | — | 9000 TFLOPS | — | — | — | 1600 TFLOPS | — | — | 10066 TFLOPS | 1660 TFLOPS | 2000 TFLOPS | — | 1678 TFLOPS | — | 15000 TFLOPS | 982 TFLOPS | 1098 TFLOPS | 1532 TFLOPS | gb200=0.76×, h20=—, h20_96gb=—, b200_sxm=0.69×, l20=—, h200_sxm=—, rtx4090_48gb=—, ascend_950pr=0.12×, h100_sxm=—, mi308x=—, mi355x=0.77×, ppu_m890p=0.13×, rtx_pro_6000=0.15×, h800_sxm=—, rtx5090=0.13×, rtx4090=—, gb300=1.14×, ppu_m530=0.07×, rtx_pro_5000=0.08×, ppu_m890l=0.12× |
| TDP | 1400 W | 1200 W | 400 W | 500 W | 1000 W | 275 W | 700 W | 450 W | 600 W | 700 W | 650 W | 750 W | 1000 W | 600 W | 700 W | 575 W | 450 W | 1400 W | 450 W | 250 W | 850 W | gb200=0.86×, h20=0.29×, h20_96gb=0.36×, b200_sxm=0.71×, l20=0.20×, h200_sxm=0.50×, rtx4090_48gb=0.32×, ascend_950pr=0.43×, h100_sxm=0.50×, mi308x=0.46×, mi355x=0.54×, ppu_m890p=0.71×, rtx_pro_6000=0.43×, h800_sxm=0.50×, rtx5090=0.41×, rtx4090=0.32×, gb300=1.00×, ppu_m530=0.32×, rtx_pro_5000=0.18×, ppu_m890l=0.61× |
| SM 架构版本 | 103 | 100 | 90 | 90 | 100 | 89 | 90 | 89 | 0 | 90 | 0 | 0 | 0 | 100 | 90 | 100 | 89 | 103 | 0 | 100 | 0 | — |
| 每节点 GPU 数 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 8 | 64 | 8 | 8 | 8 | 8 | 4 | 64 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 25 GB/s | 450 GB/s | 28 GB/s | 150 GB/s | 450 GB/s | 448 GB/s | 538 GB/s | 800 GB/s | 48 GB/s | 200 GB/s | 48 GB/s | 28 GB/s | 900 GB/s | 400 GB/s | 48 GB/s | 800 GB/s | gb200=1.00×, h20=0.50×, h20_96gb=0.50×, b200_sxm=1.00×, l20=0.03×, h200_sxm=0.50×, rtx4090_48gb=0.03×, ascend_950pr=0.17×, h100_sxm=0.50×, mi308x=0.50×, mi355x=0.60×, ppu_m890p=0.89×, rtx_pro_6000=0.05×, h800_sxm=0.22×, rtx5090=0.05×, rtx4090=0.03×, gb300=1.00×, ppu_m530=0.44×, rtx_pro_5000=0.05×, ppu_m890l=0.89× |
| 节点间单 GPU 带宽 | 100 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 400 GB/s | 50 GB/s | 800 GB/s | gb200=9.00×, h20=0.50×, h20_96gb=0.50×, b200_sxm=1.00×, l20=0.50×, h200_sxm=0.50×, rtx4090_48gb=0.50×, ascend_950pr=0.50×, h100_sxm=0.50×, mi308x=0.50×, mi355x=0.50×, ppu_m890p=8.00×, rtx_pro_6000=0.50×, h800_sxm=0.50×, rtx5090=0.50×, rtx4090=0.50×, gb300=9.00×, ppu_m530=4.00×, rtx_pro_5000=0.50×, ppu_m890l=8.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | nvswitch | pcie | fullmesh | nvswitch | fullmesh | fullmesh | icn_switch | pcie | nvswitch | pcie | pcie | nvswitch | icn_switch | pcie | icn_switch | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | gb200=0.50×, h20=0.50×, h20_96gb=0.50×, b200_sxm=1.00×, l20=0.25×, h200_sxm=0.50×, rtx4090_48gb=0.25×, ascend_950pr=0.50×, h100_sxm=0.50×, mi308x=0.50×, mi355x=0.50×, ppu_m890p=1.00×, rtx_pro_6000=0.50×, h800_sxm=0.50×, rtx5090=0.50×, rtx4090=0.25×, gb300=0.50×, ppu_m530=1.00×, rtx_pro_5000=0.50×, ppu_m890l=1.00× |

## 端到端对比

| 指标 | b300_sxm | gb200 | h20 | h20_96gb | b200_sxm | l20 | h200_sxm | rtx4090_48gb | ascend_950pr | h100_sxm | mi308x | mi355x | ppu_m890p | rtx_pro_6000 | h800_sxm | rtx5090 | rtx4090 | gb300 | ppu_m530 | rtx_pro_5000 | ppu_m890l | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| 单 decode step 延时(= TPOT) | 5.907 ms | 5.907 ms | 14.987 ms | 14.987 ms | 5.907 ms | 67.892 ms | 12.927 ms | 58.316 ms | 22.190 ms | 18.149 ms | 11.788 ms | 5.907 ms | 10.898 ms | 22.230 ms | 18.149 ms | 19.820 ms | 58.316 ms | 5.907 ms | 15.080 ms | 26.253 ms | 10.898 ms | gb200=1.00×, h20=2.54×, h20_96gb=2.54×, b200_sxm=1.00×, l20=11.49×, h200_sxm=2.19×, rtx4090_48gb=9.87×, ascend_950pr=3.76×, h100_sxm=3.07×, mi308x=2.00×, mi355x=1.00×, ppu_m890p=1.84×, rtx_pro_6000=3.76×, h800_sxm=3.07×, rtx5090=3.36×, rtx4090=9.87×, gb300=1.00×, ppu_m530=2.55×, rtx_pro_5000=4.44×, ppu_m890l=1.84×  (越低越好) |
| tokens/s/gpu | 169.296 | 169.296 | 66.726 | 66.726 | 169.296 | 14.729 | 77.360 | 17.148 | 45.065 | 55.099 | 84.829 | 169.296 | 91.758 | 44.984 | 55.099 | 50.453 | 17.148 | 169.296 | 66.311 | 38.091 | 91.758 | gb200=1.00×, h20=0.39×, h20_96gb=0.39×, b200_sxm=1.00×, l20=0.09×, h200_sxm=0.46×, rtx4090_48gb=0.10×, ascend_950pr=0.27×, h100_sxm=0.33×, mi308x=0.50×, mi355x=1.00×, ppu_m890p=0.54×, rtx_pro_6000=0.27×, h800_sxm=0.33×, rtx5090=0.30×, rtx4090=0.10×, gb300=1.00×, ppu_m530=0.39×, rtx_pro_5000=0.22×, ppu_m890l=0.54×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.021 ms | 0.021 ms | 0.485 ms | 0.485 ms | 0.024 ms | 0.300 ms | 0.073 ms | 0.217 ms | 0.129 ms | 0.073 ms | 0.354 ms | 0.021 ms | 0.128 ms | 0.110 ms | 0.073 ms | 0.127 ms | 0.217 ms | 0.019 ms | 0.217 ms | 0.194 ms | 0.139 ms | gb200=1.01×, h20=23.04×, h20_96gb=23.04×, b200_sxm=1.12×, l20=14.27×, h200_sxm=3.45×, rtx4090_48gb=10.32×, ascend_950pr=6.15×, h100_sxm=3.45×, mi308x=16.79×, mi355x=1.00×, ppu_m890p=6.09×, rtx_pro_6000=5.21×, h800_sxm=3.45×, rtx5090=6.03×, rtx4090=10.32×, gb300=0.89×, ppu_m530=10.28×, rtx_pro_5000=9.21×, ppu_m890l=6.60×  (越低越好) |
| Σ sol_mem(SDK 口径) | 2.855 ms | 2.855 ms | 9.416 ms | 9.416 ms | 2.855 ms | 44.681 ms | 8.043 ms | 38.298 ms | 14.277 ms | 11.524 ms | 7.284 ms | 2.855 ms | 6.719 ms | 14.304 ms | 11.524 ms | 12.691 ms | 38.298 ms | 2.855 ms | 9.518 ms | 16.997 ms | 6.719 ms | gb200=1.00×, h20=3.30×, h20_96gb=3.30×, b200_sxm=1.00×, l20=15.65×, h200_sxm=2.82×, rtx4090_48gb=13.41×, ascend_950pr=5.00×, h100_sxm=4.04×, mi308x=2.55×, mi355x=1.00×, ppu_m890p=2.35×, rtx_pro_6000=5.01×, h800_sxm=4.04×, rtx5090=4.44×, rtx4090=13.41×, gb300=1.00×, ppu_m530=3.33×, rtx_pro_5000=5.95×, ppu_m890l=2.35×  (越低越好) |
| MFU | 0.36 % | 0.36 % | 3.24 % | 3.24 % | 0.40 % | 0.44 % | 0.56 % | 0.37 % | 0.58 % | 0.40 % | 3.00 % | 0.36 % | 1.18 % | 0.49 % | 0.40 % | 0.64 % | 0.37 % | 0.32 % | 1.44 % | 0.74 % | 1.28 % | gb200=1.01×, h20=9.08×, h20_96gb=9.08×, b200_sxm=1.12×, l20=1.24×, h200_sxm=1.58×, rtx4090_48gb=1.05×, ascend_950pr=1.64×, h100_sxm=1.12×, mi308x=8.42×, mi355x=1.00×, ppu_m890p=3.30×, rtx_pro_6000=1.39×, h800_sxm=1.12×, rtx5090=1.80×, rtx4090=1.05×, gb300=0.89×, ppu_m530=4.03×, rtx_pro_5000=2.07×, ppu_m890l=3.58×  (越高越好) |
| MBU | 48.34 % | 48.34 % | 62.83 % | 62.83 % | 48.34 % | 65.81 % | 62.22 % | 65.67 % | 64.34 % | 63.49 % | 61.79 % | 48.34 % | 61.65 % | 64.34 % | 63.49 % | 64.03 % | 65.67 % | 48.34 % | 63.12 % | 64.74 % | 61.65 % | gb200=1.00×, h20=1.30×, h20_96gb=1.30×, b200_sxm=1.00×, l20=1.36×, h200_sxm=1.29×, rtx4090_48gb=1.36×, ascend_950pr=1.33×, h100_sxm=1.31×, mi308x=1.28×, mi355x=1.00×, ppu_m890p=1.28×, rtx_pro_6000=1.33×, h800_sxm=1.31×, rtx5090=1.32×, rtx4090=1.36×, gb300=1.00×, ppu_m530=1.31×, rtx_pro_5000=1.34×, ppu_m890l=1.28×  (越高越好) |
| 显存合计 / 容量 | 406.3 / 288 GiB (❌ OOM) | 406.3 / 185 GiB (❌ OOM) | 714.6 / 141 GiB (❌ OOM) | 714.6 / 96 GiB (❌ OOM) | 406.3 / 180 GiB (❌ OOM) | 714.6 / 48 GiB (❌ OOM) | 714.6 / 141 GiB (❌ OOM) | 714.6 / 48 GiB (❌ OOM) | 406.3 / 128 GiB (❌ OOM) | 714.6 / 80 GiB (❌ OOM) | 714.6 / 192 GiB (❌ OOM) | 406.3 / 288 GiB (❌ OOM) | 406.3 / 144 GiB (❌ OOM) | 406.3 / 96 GiB (❌ OOM) | 714.6 / 80 GiB (❌ OOM) | 406.3 / 32 GiB (❌ OOM) | 714.6 / 24 GiB (❌ OOM) | 406.3 / 278 GiB (❌ OOM) | 406.3 / 64 GiB (❌ OOM) | 406.3 / 72 GiB (❌ OOM) | 406.3 / 96 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | b300_sxm | gb200 | h20 | h20_96gb | b200_sxm | l20 | h200_sxm | rtx4090_48gb | ascend_950pr | h100_sxm | mi308x | mi355x | ppu_m890p | rtx_pro_6000 | h800_sxm | rtx5090 | rtx4090 | gb300 | ppu_m530 | rtx_pro_5000 | ppu_m890l | 差值(vs b300_sxm) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 2.461 ms | 2.461 ms | 7.185 ms | 7.185 ms | 2.461 ms | 34.095 ms | 6.137 ms | 29.225 ms | 10.356 ms | 8.794 ms | 5.558 ms | 2.461 ms | 4.874 ms | 10.376 ms | 8.794 ms | 9.206 ms | 29.225 ms | 2.461 ms | 6.904 ms | 12.329 ms | 4.874 ms | 0.000 ms | 1.00× |
| Attention | 2.247 ms | 2.247 ms | 6.283 ms | 6.283 ms | 2.247 ms | 29.815 ms | 5.367 ms | 25.555 ms | 9.287 ms | 7.690 ms | 4.860 ms | 2.247 ms | 4.370 ms | 9.305 ms | 7.690 ms | 8.255 ms | 25.555 ms | 2.247 ms | 6.192 ms | 11.056 ms | 4.370 ms | 0.000 ms | 1.00× |
| GEMM | 0.726 ms | 0.726 ms | 1.045 ms | 1.045 ms | 0.726 ms | 3.500 ms | 0.950 ms | 3.056 ms | 2.070 ms | 1.192 ms | 0.897 ms | 0.726 ms | 1.180 ms | 2.073 ms | 1.192 ms | 1.883 ms | 3.056 ms | 0.726 ms | 1.510 ms | 2.389 ms | 1.180 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 0.472 ms | 0.472 ms | 0.473 ms | 0.473 ms | 0.472 ms | 0.482 ms | 0.473 ms | 0.481 ms | 0.477 ms | 0.474 ms | 0.473 ms | 0.472 ms | 0.474 ms | 0.477 ms | 0.474 ms | 0.476 ms | 0.481 ms | 0.472 ms | 0.475 ms | 0.478 ms | 0.474 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`b300_sxm` 单卡吞吐(tokens/s/gpu)= **169.3**,`gb200` = **169.3**,后者高 **1.00×**。问:为什么 `b300_sxm` 吞吐更低?

### 第一步:`b300_sxm` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `b300_sxm` 的 TPOT?

| 算子大类 | `b300_sxm` ms(占比) | `gb200` ms(占比) |
|---|---|---|
| MoE 计算 | 2.461  (41.7%) | 2.461  (41.7%) |
| Attention | 2.247  (38.0%) | 2.247  (38.0%) |
| GEMM | 0.726  (12.3%) | 0.726  (12.3%) |
| Elementwise / Norm | 0.472  (8.0%) | 0.472  (8.0%) |

### 第三步:根因 —— 哪个硬件轴让 `b300_sxm` 受限?

- **MoE 计算**(`b300_sxm` 耗 **2.46 ms**,占 42%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `b300_sxm` 此轴 = 8.000e+12,`gb200` = 8.000e+12(差 **1.00×**)。  若 `b300_sxm` 拥有 `gb200` 的 mem_bw,这段延时会降到 ≈ 2.46 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`b300_sxm` 耗 **2.25 ms**,占 38%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `b300_sxm` 此轴 = 8.000e+12,`gb200` = 8.000e+12(差 **1.00×**)。  若 `b300_sxm` 拥有 `gb200` 的 mem_bw,这段延时会降到 ≈ 2.25 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`b300_sxm` 耗 **0.73 ms**,占 12%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `b300_sxm` 此轴 = 8.000e+12,`gb200` = 8.000e+12(差 **1.00×**)。  若 `b300_sxm` 拥有 `gb200` 的 mem_bw,这段延时会降到 ≈ 0.73 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi308x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **10.898 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 10.898 ms |
| TPOT(decode 平均每 token) | 10.898 ms |
| tokens/s/gpu | 91.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.128 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.719 ms |
| MFU(Σ sol_math / 每步实测) | 1.18% |
| MBU(Σ sol_mem / 每步实测)  | 61.65% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 144.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 4.874 | 44.7% | 7 |
| Attention | 4.370 | 40.1% | 7 |
| GEMM | 1.180 | 10.8% | 28 |
| Elementwise / Norm | 0.474 | 4.3% | 28 |
| **合计** | **10.898** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,660,000,000,000,000` |
| `indexer_fp8_tc_flops` | `830,000,000,000,000` |
| `attn_tc_flops` | `415,000,000,000,000` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00120289` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00478997` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00478997` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00120289` | `final = sol_time / scale` |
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


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **15.080 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.081 ms |
| TPOT(decode 平均每 token) | 15.080 ms |
| tokens/s/gpu | 66.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.217 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.518 ms |
| MFU(Σ sol_math / 每步实测) | 1.44% |
| MBU(Σ sol_mem / 每步实测)  | 63.12% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 1.81 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **406.30** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.904 | 45.8% | 7 |
| Attention | 6.192 | 41.1% | 7 |
| GEMM | 1.510 | 10.0% | 28 |
| Elementwise / Norm | 0.475 | 3.1% | 28 |
| **合计** | **15.081** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `982,000,000,000,000` |
| `indexer_fp8_tc_flops` | `491,000,000,000,000` |
| `attn_tc_flops` | `246,000,000,000,000` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00170303` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00676891` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00676891` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00170303` | `final = sol_time / scale` |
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


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=32000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **10.898 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 10.898 ms |
| TPOT(decode 平均每 token) | 10.898 ms |
| tokens/s/gpu | 91.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.139 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.719 ms |
| MFU(Σ sol_math / 每步实测) | 1.28% |
| MBU(Σ sol_mem / 每步实测)  | 61.65% |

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
| MoE 计算 | 4.874 | 44.7% | 7 |
| Attention | 4.370 | 40.1% | 7 |
| GEMM | 1.180 | 10.8% | 28 |
| Elementwise / Norm | 0.474 | 4.3% | 28 |
| **合计** | **10.898** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,532,000,000,000,000` |
| `indexer_fp8_tc_flops` | `766,000,000,000,000` |
| `attn_tc_flops` | `383,000,000,000,000` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00120289` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00478997` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00478997` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00120289` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20_96gb | ascend_950pr | h800_sxm | b300_sxm | h20 | h100_sxm | b200_sxm | rtx4090_48gb | rtx_pro_5000 | gb200 | rtx_pro_6000 | gb300 | l20 | rtx5090 | rtx4090 | h200_sxm | ppu_m530 | ppu_m890l | mi308x | mi355x | ppu_m890p | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 128 GiB | 80 GiB | 288 GiB | 141 GiB | 80 GiB | 180 GiB | 48 GiB | 72 GiB | 185 GiB | 96 GiB | 278 GiB | 48 GiB | 32 GiB | 24 GiB | 141 GiB | 64 GiB | 96 GiB | 192 GiB | 288 GiB | 144 GiB | ascend_950pr=1.33×, h800_sxm=0.83×, b300_sxm=3.00×, h20=1.47×, h100_sxm=0.83×, b200_sxm=1.88×, rtx4090_48gb=0.50×, rtx_pro_5000=0.75×, gb200=1.93×, rtx_pro_6000=1.00×, gb300=2.89×, l20=0.50×, rtx5090=0.33×, rtx4090=0.25×, h200_sxm=1.47×, ppu_m530=0.67×, ppu_m890l=1.00×, mi308x=2.00×, mi355x=3.00×, ppu_m890p=1.50× |
| HBM 带宽 | 4.1 TB/s | 1.6 TB/s | 3.4 TB/s | 8.0 TB/s | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 1.0 TB/s | 1.3 TB/s | 8.0 TB/s | 1.6 TB/s | 8.0 TB/s | 0.9 TB/s | 1.8 TB/s | 1.0 TB/s | 4.8 TB/s | 2.4 TB/s | 3.4 TB/s | 5.3 TB/s | 8.0 TB/s | 3.4 TB/s | ascend_950pr=0.39×, h800_sxm=0.82×, b300_sxm=1.95×, h20=1.00×, h100_sxm=0.82×, b200_sxm=1.95×, rtx4090_48gb=0.25×, rtx_pro_5000=0.33×, gb200=1.95×, rtx_pro_6000=0.39×, gb300=1.95×, l20=0.21×, rtx5090=0.44×, rtx4090=0.25×, h200_sxm=1.17×, ppu_m530=0.59×, ppu_m890l=0.83×, mi308x=1.29×, mi355x=1.95×, ppu_m890p=0.83× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 425 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 989 TFLOPS | 2250 TFLOPS | 330 TFLOPS | 274 TFLOPS | 2500 TFLOPS | 468 TFLOPS | 2500 TFLOPS | 239 TFLOPS | 419 TFLOPS | 330 TFLOPS | 989 TFLOPS | 246 TFLOPS | 383 TFLOPS | 203 TFLOPS | 2517 TFLOPS | 415 TFLOPS | ascend_950pr=2.87×, h800_sxm=6.68×, b300_sxm=15.20×, h20=1.00×, h100_sxm=6.68×, b200_sxm=15.20×, rtx4090_48gb=2.23×, rtx_pro_5000=1.85×, gb200=16.89×, rtx_pro_6000=3.16×, gb300=16.89×, l20=1.61×, rtx5090=2.83×, rtx4090=2.23×, h200_sxm=6.68×, ppu_m530=1.66×, ppu_m890l=2.59×, mi308x=1.37×, mi355x=17.00×, ppu_m890p=2.80× |
| FP8 TFLOPS | 296 TFLOPS | 800 TFLOPS | 1979 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 1978 TFLOPS | 4500 TFLOPS | 661 TFLOPS | 549 TFLOPS | 5000 TFLOPS | 1000 TFLOPS | 5000 TFLOPS | 478 TFLOPS | 838 TFLOPS | 661 TFLOPS | 1978 TFLOPS | 491 TFLOPS | 766 TFLOPS | 406 TFLOPS | 5033 TFLOPS | 830 TFLOPS | ascend_950pr=2.70×, h800_sxm=6.69×, b300_sxm=15.20×, h20=1.00×, h100_sxm=6.68×, b200_sxm=15.20×, rtx4090_48gb=2.23×, rtx_pro_5000=1.85×, gb200=16.89×, rtx_pro_6000=3.38×, gb300=16.89×, l20=1.61×, rtx5090=2.83×, rtx4090=2.23×, h200_sxm=6.68×, ppu_m530=1.66×, ppu_m890l=2.59×, mi308x=1.37×, mi355x=17.00×, ppu_m890p=2.80× |
| FP4 TFLOPS | — | 1600 TFLOPS | — | 13125 TFLOPS | — | — | 9000 TFLOPS | — | 1098 TFLOPS | 10000 TFLOPS | 2000 TFLOPS | 15000 TFLOPS | — | 1678 TFLOPS | — | — | 982 TFLOPS | 1532 TFLOPS | — | 10066 TFLOPS | 1660 TFLOPS | ascend_950pr=—, h800_sxm=—, b300_sxm=—, h20=—, h100_sxm=—, b200_sxm=—, rtx4090_48gb=—, rtx_pro_5000=—, gb200=—, rtx_pro_6000=—, gb300=—, l20=—, rtx5090=—, rtx4090=—, h200_sxm=—, ppu_m530=—, ppu_m890l=—, mi308x=—, mi355x=—, ppu_m890p=— |
| TDP | 500 W | 600 W | 700 W | 1400 W | 400 W | 700 W | 1000 W | 450 W | 250 W | 1200 W | 600 W | 1400 W | 275 W | 575 W | 450 W | 700 W | 450 W | 850 W | 650 W | 750 W | 1000 W | ascend_950pr=1.20×, h800_sxm=1.40×, b300_sxm=2.80×, h20=0.80×, h100_sxm=1.40×, b200_sxm=2.00×, rtx4090_48gb=0.90×, rtx_pro_5000=0.50×, gb200=2.40×, rtx_pro_6000=1.20×, gb300=2.80×, l20=0.55×, rtx5090=1.15×, rtx4090=0.90×, h200_sxm=1.40×, ppu_m530=0.90×, ppu_m890l=1.70×, mi308x=1.30×, mi355x=1.50×, ppu_m890p=2.00× |
| SM 架构版本 | 90 | 0 | 90 | 103 | 90 | 90 | 100 | 89 | 100 | 100 | 100 | 103 | 89 | 100 | 89 | 90 | 0 | 0 | 0 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 4 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | 64 | 64 | 8 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 150 GB/s | 200 GB/s | 900 GB/s | 450 GB/s | 450 GB/s | 900 GB/s | 28 GB/s | 48 GB/s | 900 GB/s | 48 GB/s | 900 GB/s | 25 GB/s | 48 GB/s | 28 GB/s | 450 GB/s | 400 GB/s | 800 GB/s | 448 GB/s | 538 GB/s | 800 GB/s | ascend_950pr=0.33×, h800_sxm=0.44×, b300_sxm=2.00×, h20=1.00×, h100_sxm=1.00×, b200_sxm=2.00×, rtx4090_48gb=0.06×, rtx_pro_5000=0.11×, gb200=2.00×, rtx_pro_6000=0.11×, gb300=2.00×, l20=0.06×, rtx5090=0.11×, rtx4090=0.06×, h200_sxm=1.00×, ppu_m530=0.89×, ppu_m890l=1.78×, mi308x=1.00×, mi355x=1.19×, ppu_m890p=1.78× |
| 节点间单 GPU 带宽 | 50 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 100 GB/s | 50 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 900 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 50 GB/s | 400 GB/s | 800 GB/s | 50 GB/s | 50 GB/s | 800 GB/s | ascend_950pr=1.00×, h800_sxm=1.00×, b300_sxm=2.00×, h20=1.00×, h100_sxm=1.00×, b200_sxm=2.00×, rtx4090_48gb=1.00×, rtx_pro_5000=1.00×, gb200=18.00×, rtx_pro_6000=1.00×, gb300=18.00×, l20=1.00×, rtx5090=1.00×, rtx4090=1.00×, h200_sxm=1.00×, ppu_m530=8.00×, ppu_m890l=16.00×, mi308x=1.00×, mi355x=1.00×, ppu_m890p=16.00× |
| 互联拓扑 | nvswitch | fullmesh | nvswitch | nvswitch | nvswitch | nvswitch | nvswitch | pcie | pcie | nvswitch | pcie | nvswitch | pcie | pcie | pcie | nvswitch | icn_switch | icn_switch | fullmesh | fullmesh | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | 32 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 32 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 64 GB/s | 128 GB/s | ascend_950pr=1.00×, h800_sxm=1.00×, b300_sxm=2.00×, h20=1.00×, h100_sxm=1.00×, b200_sxm=2.00×, rtx4090_48gb=0.50×, rtx_pro_5000=1.00×, gb200=1.00×, rtx_pro_6000=1.00×, gb300=1.00×, l20=0.50×, rtx5090=1.00×, rtx4090=0.50×, h200_sxm=1.00×, ppu_m530=2.00×, ppu_m890l=2.00×, mi308x=1.00×, mi355x=1.00×, ppu_m890p=2.00× |

## 端到端对比

| 指标 | h20_96gb | ascend_950pr | h800_sxm | b300_sxm | h20 | h100_sxm | b200_sxm | rtx4090_48gb | rtx_pro_5000 | gb200 | rtx_pro_6000 | gb300 | l20 | rtx5090 | rtx4090 | h200_sxm | ppu_m530 | ppu_m890l | mi308x | mi355x | ppu_m890p | 对比(vs h20_96gb) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `fp8` | `fp8` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | — |
| 单 decode step 延时(= TPOT) | 15.147 ms | 22.602 ms | 18.346 ms | 5.989 ms | 15.147 ms | 18.346 ms | 5.989 ms | 58.970 ms | 26.743 ms | 5.989 ms | 22.643 ms | 5.989 ms | 68.655 ms | 20.186 ms | 58.970 ms | 13.064 ms | 15.355 ms | 11.092 ms | 11.913 ms | 5.989 ms | 11.092 ms | ascend_950pr=1.49×, h800_sxm=1.21×, b300_sxm=0.40×, h20=1.00×, h100_sxm=1.21×, b200_sxm=0.40×, rtx4090_48gb=3.89×, rtx_pro_5000=1.77×, gb200=0.40×, rtx_pro_6000=1.49×, gb300=0.40×, l20=4.53×, rtx5090=1.33×, rtx4090=3.89×, h200_sxm=0.86×, ppu_m530=1.01×, ppu_m890l=0.73×, mi308x=0.79×, mi355x=0.40×, ppu_m890p=0.73×  (越低越好) |
| tokens/s/gpu | 66.018 | 44.244 | 54.509 | 166.967 | 66.018 | 54.509 | 166.967 | 16.958 | 37.393 | 166.967 | 44.164 | 166.967 | 14.566 | 49.538 | 16.958 | 76.547 | 65.125 | 90.155 | 83.944 | 166.967 | 90.155 | ascend_950pr=0.67×, h800_sxm=0.83×, b300_sxm=2.53×, h20=1.00×, h100_sxm=0.83×, b200_sxm=2.53×, rtx4090_48gb=0.26×, rtx_pro_5000=0.57×, gb200=2.53×, rtx_pro_6000=0.67×, gb300=2.53×, l20=0.22×, rtx5090=0.75×, rtx4090=0.26×, h200_sxm=1.16×, ppu_m530=0.99×, ppu_m890l=1.37×, mi308x=1.27×, mi355x=2.53×, ppu_m890p=1.37×  (越高越好) |
| Σ sol_math(SDK 口径) | 0.554 ms | 0.155 ms | 0.083 ms | 0.026 ms | 0.554 ms | 0.083 ms | 0.028 ms | 0.248 ms | 0.231 ms | 0.025 ms | 0.130 ms | 0.023 ms | 0.343 ms | 0.151 ms | 0.248 ms | 0.083 ms | 0.258 ms | 0.166 ms | 0.404 ms | 0.025 ms | 0.153 ms | ascend_950pr=0.28×, h800_sxm=0.15×, b300_sxm=0.05×, h20=1.00×, h100_sxm=0.15×, b200_sxm=0.05×, rtx4090_48gb=0.45×, rtx_pro_5000=0.42×, gb200=0.05×, rtx_pro_6000=0.23×, gb300=0.04×, l20=0.62×, rtx5090=0.27×, rtx4090=0.45×, h200_sxm=0.15×, ppu_m530=0.47×, ppu_m890l=0.30×, mi308x=0.73×, mi355x=0.05×, ppu_m890p=0.28×  (越低越好) |
| Σ sol_mem(SDK 口径) | 9.496 ms | 14.483 ms | 11.622 ms | 2.897 ms | 9.496 ms | 11.622 ms | 2.897 ms | 38.625 ms | 17.242 ms | 2.897 ms | 14.510 ms | 2.897 ms | 45.062 ms | 12.874 ms | 38.625 ms | 8.111 ms | 9.655 ms | 6.816 ms | 7.346 ms | 2.897 ms | 6.816 ms | ascend_950pr=1.53×, h800_sxm=1.22×, b300_sxm=0.31×, h20=1.00×, h100_sxm=1.22×, b200_sxm=0.31×, rtx4090_48gb=4.07×, rtx_pro_5000=1.82×, gb200=0.31×, rtx_pro_6000=1.53×, gb300=0.31×, l20=4.75×, rtx5090=1.36×, rtx4090=4.07×, h200_sxm=0.85×, ppu_m530=1.02×, ppu_m890l=0.72×, mi308x=0.77×, mi355x=0.31×, ppu_m890p=0.72×  (越低越好) |
| MFU | 3.66 % | 0.69 % | 0.45 % | 0.43 % | 3.66 % | 0.45 % | 0.47 % | 0.42 % | 0.86 % | 0.42 % | 0.58 % | 0.38 % | 0.50 % | 0.75 % | 0.42 % | 0.63 % | 1.68 % | 1.49 % | 3.39 % | 0.42 % | 1.38 % | ascend_950pr=0.19×, h800_sxm=0.12×, b300_sxm=0.12×, h20=1.00×, h100_sxm=0.12×, b200_sxm=0.13×, rtx4090_48gb=0.12×, rtx_pro_5000=0.24×, gb200=0.12×, rtx_pro_6000=0.16×, gb300=0.10×, l20=0.14×, rtx5090=0.20×, rtx4090=0.12×, h200_sxm=0.17×, ppu_m530=0.46×, ppu_m890l=0.41×, mi308x=0.93×, mi355x=0.12×, ppu_m890p=0.38×  (越高越好) |
| MBU | 62.69 % | 64.08 % | 63.35 % | 48.36 % | 62.69 % | 63.35 % | 48.36 % | 65.50 % | 64.47 % | 48.36 % | 64.08 % | 48.36 % | 65.64 % | 63.78 % | 65.50 % | 62.09 % | 62.88 % | 61.45 % | 61.66 % | 48.36 % | 61.45 % | ascend_950pr=1.02×, h800_sxm=1.01×, b300_sxm=0.77×, h20=1.00×, h100_sxm=1.01×, b200_sxm=0.77×, rtx4090_48gb=1.04×, rtx_pro_5000=1.03×, gb200=0.77×, rtx_pro_6000=1.02×, gb300=0.77×, l20=1.05×, rtx5090=1.02×, rtx4090=1.04×, h200_sxm=0.99×, ppu_m530=1.00×, ppu_m890l=0.98×, mi308x=0.98×, mi355x=0.77×, ppu_m890p=0.98×  (越高越好) |
| 显存合计 / 容量 | 716.4 / 96 GiB (❌ OOM) | 408.1 / 128 GiB (❌ OOM) | 716.4 / 80 GiB (❌ OOM) | 408.1 / 288 GiB (❌ OOM) | 716.4 / 141 GiB (❌ OOM) | 716.4 / 80 GiB (❌ OOM) | 408.1 / 180 GiB (❌ OOM) | 716.4 / 48 GiB (❌ OOM) | 408.1 / 72 GiB (❌ OOM) | 408.1 / 185 GiB (❌ OOM) | 408.1 / 96 GiB (❌ OOM) | 408.1 / 278 GiB (❌ OOM) | 716.4 / 48 GiB (❌ OOM) | 408.1 / 32 GiB (❌ OOM) | 716.4 / 24 GiB (❌ OOM) | 716.4 / 141 GiB (❌ OOM) | 408.1 / 64 GiB (❌ OOM) | 408.1 / 96 GiB (❌ OOM) | 716.4 / 192 GiB (❌ OOM) | 408.1 / 288 GiB (❌ OOM) | 408.1 / 144 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | h20_96gb | ascend_950pr | h800_sxm | b300_sxm | h20 | h100_sxm | b200_sxm | rtx4090_48gb | rtx_pro_5000 | gb200 | rtx_pro_6000 | gb300 | l20 | rtx5090 | rtx4090 | h200_sxm | ppu_m530 | ppu_m890l | mi308x | mi355x | ppu_m890p | 差值(vs h20_96gb) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 7.185 ms | 10.356 ms | 8.794 ms | 2.461 ms | 7.185 ms | 8.794 ms | 2.461 ms | 29.225 ms | 12.329 ms | 2.461 ms | 10.376 ms | 2.461 ms | 34.095 ms | 9.206 ms | 29.225 ms | 6.137 ms | 6.904 ms | 4.874 ms | 5.558 ms | 2.461 ms | 4.874 ms | +3.171 ms | 1.44× |
| Attention | 6.444 ms | 9.699 ms | 7.886 ms | 2.330 ms | 6.444 ms | 7.886 ms | 2.330 ms | 26.209 ms | 11.547 ms | 2.330 ms | 9.717 ms | 2.330 ms | 30.577 ms | 8.621 ms | 26.209 ms | 5.504 ms | 6.466 ms | 4.564 ms | 4.985 ms | 2.330 ms | 4.564 ms | +3.255 ms | 1.51× |
| GEMM | 1.045 ms | 2.070 ms | 1.192 ms | 0.726 ms | 1.045 ms | 1.192 ms | 0.726 ms | 3.056 ms | 2.389 ms | 0.726 ms | 2.073 ms | 0.726 ms | 3.500 ms | 1.883 ms | 3.056 ms | 0.950 ms | 1.510 ms | 1.180 ms | 0.897 ms | 0.726 ms | 1.180 ms | +1.024 ms | 1.98× |
| Elementwise / Norm | 0.473 ms | 0.477 ms | 0.474 ms | 0.472 ms | 0.473 ms | 0.474 ms | 0.472 ms | 0.481 ms | 0.478 ms | 0.472 ms | 0.477 ms | 0.472 ms | 0.482 ms | 0.476 ms | 0.481 ms | 0.473 ms | 0.475 ms | 0.474 ms | 0.473 ms | 0.472 ms | 0.474 ms | +0.004 ms | 1.01× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`ascend_950pr` 单卡吞吐(tokens/s/gpu)= **44.2**,`h20_96gb` = **66.0**,后者高 **1.49×**。问:为什么 `ascend_950pr` 吞吐更低?

### 第一步:`ascend_950pr` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `ascend_950pr` 的 TPOT?

| 算子大类 | `ascend_950pr` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| MoE 计算 | 10.356  (45.8%) | 7.185  (47.4%) |
| Attention | 9.699  (42.9%) | 6.444  (42.5%) |
| GEMM | 2.070  (9.2%) | 1.045  (6.9%) |
| Elementwise / Norm | 0.477  (2.1%) | 0.473  (3.1%) |

### 第三步:根因 —— 哪个硬件轴让 `ascend_950pr` 受限?

- **MoE 计算**(`ascend_950pr` 耗 **10.36 ms**,占 46%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ascend_950pr` 此轴 = 4.100e+12,`h20_96gb` = 1.600e+12(差 **0.39×**)。  若 `ascend_950pr` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 26.54 ms(省 -16.18 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`ascend_950pr` 耗 **9.70 ms**,占 43%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ascend_950pr` 此轴 = 4.100e+12,`h20_96gb` = 1.600e+12(差 **0.39×**)。  若 `ascend_950pr` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 24.85 ms(省 -15.15 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`ascend_950pr` 耗 **2.07 ms**,占 9%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ascend_950pr` 此轴 = 4.100e+12,`h20_96gb` = 1.600e+12(差 **0.39×**)。  若 `ascend_950pr` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 5.30 ms(省 -3.23 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b300_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb300`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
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


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m530`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **15.355 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.355 ms |
| TPOT(decode 平均每 token) | 15.355 ms |
| tokens/s/gpu | 65.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.258 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.655 ms |
| MFU(Σ sol_math / 每步实测) | 1.68% |
| MBU(Σ sol_mem / 每步实测)  | 62.88% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 64.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 6.904 | 45.0% | 7 |
| Attention | 6.466 | 42.1% | 7 |
| GEMM | 1.510 | 9.8% | 28 |
| Elementwise / Norm | 0.475 | 3.1% | 28 |
| **合计** | **15.355** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `2,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `982,000,000,000,000` |
| `indexer_fp8_tc_flops` | `491,000,000,000,000` |
| `attn_tc_flops` | `246,000,000,000,000` |
| `float16_tc_flops` | `246,000,000,000,000` |
| `fp8_tc_flops` | `491,000,000,000,000` |
| `fp4_tc_flops` | `982,000,000,000,000` |
| `int8_tc_flops` | `491,000,000,000,000` |
| `tc_flops_float16` | `246,000,000,000,000` |
| `tc_flops_nvfp4` | `982,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00170303` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00676891` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00676891` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00170303` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890l`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **11.092 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.092 ms |
| TPOT(decode 平均每 token) | 11.092 ms |
| tokens/s/gpu | 90.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.166 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.816 ms |
| MFU(Σ sol_math / 每步实测) | 1.49% |
| MBU(Σ sol_mem / 每步实测)  | 61.45% |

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
| MoE 计算 | 4.874 | 43.9% | 7 |
| Attention | 4.564 | 41.1% | 7 |
| GEMM | 1.180 | 10.6% | 28 |
| Elementwise / Norm | 0.474 | 4.3% | 28 |
| **合计** | **11.092** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,532,000,000,000,000` |
| `indexer_fp8_tc_flops` | `766,000,000,000,000` |
| `attn_tc_flops` | `383,000,000,000,000` |
| `float16_tc_flops` | `383,000,000,000,000` |
| `fp8_tc_flops` | `766,000,000,000,000` |
| `fp4_tc_flops` | `1,532,000,000,000,000` |
| `int8_tc_flops` | `766,000,000,000,000` |
| `tc_flops_float16` | `383,000,000,000,000` |
| `tc_flops_nvfp4` | `1,532,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00120289` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00478997` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00478997` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00120289` | `final = sol_time / scale` |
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


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`mi355x`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ppu_m890p`
- **模型**:`zai-org/GLM-5`
- **并行度**:TP=1, DP=1, EP=1, MoE-TP=1, PP=1  → 单 worker 用 **1 张** GPU
- **shape**:ISL=64000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **11.092 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 11.092 ms |
| TPOT(decode 平均每 token) | 11.092 ms |
| tokens/s/gpu | 90.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 0.153 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 6.816 ms |
| MFU(Σ sol_math / 每步实测) | 1.38% |
| MBU(Σ sol_mem / 每步实测)  | 61.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 400.19 |
| KV cache          | 3.60 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **408.09** / 144.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 4.874 | 43.9% | 7 |
| Attention | 4.564 | 41.1% | 7 |
| GEMM | 1.180 | 10.6% | 28 |
| Elementwise / Norm | 0.474 | 4.3% | 28 |
| **合计** | **11.092** | 100.0% | 70 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `mem_bw` | `3,400,000,000,000` |
| `mem_bw_empirical_scaling_factor` | `0.8` |
| `mem_empirical_constant_latency_s` | `3e-06` |
| `gemm_tc_flops` | `1,660,000,000,000,000` |
| `indexer_fp8_tc_flops` | `830,000,000,000,000` |
| `attn_tc_flops` | `415,000,000,000,000` |
| `float16_tc_flops` | `415,000,000,000,000` |
| `fp8_tc_flops` | `830,000,000,000,000` |
| `fp4_tc_flops` | `1,660,000,000,000,000` |
| `int8_tc_flops` | `830,000,000,000,000` |
| `tc_flops_float16` | `415,000,000,000,000` |
| `tc_flops_nvfp4` | `1,660,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00120289` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.00478997` | `final = sol_time / scale` |
| `query_generation_dsa_module/generation_attention/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_2/EMPIRICAL` | `0.00478997` | `final = sol_time / scale` |
| `query_gemm/generation_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_shared_act_gate/EMPIRICAL` | `0.00120289` | `final = sol_time / scale` |
| `query_gemm/generation_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

