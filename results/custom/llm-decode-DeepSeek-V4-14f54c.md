# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e vera_rubin --model deepseek-ai/DeepSeek-V4 --best-parallel --quant best --db-mode sol empirical --tpot-slo 50 --osl 200 --isl 1000 --wordy --report results/custom/llm-decode-DeepSeek-V4-14f54c.md
```
# 紧凑汇总

> **模型**:deepseek-ai/DeepSeek-V4  **量化**:`fp8`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=1k BS | ISL=1k tok/s/gpu | ISL=1k MFU | ISL=1k vs H20 |
| --- | --- | --- | --- | --- | --- | --- |
| `h20` | `SOL` | 1/8/8 | 1 | **67** | 19.6% | 1.00x |
| `h20_96gb` | `SOL` | 1/8/8 | 1 | **67** | 19.6% | 1.00x |
| `b200_sxm` | `SOL` | 1/8/8 | 761 | **15231** | 57.4% | 227.96x |
| `b300_sxm` | `SOL` | 1/8/8 | 769 | **15387** | 54.7% | 230.30x |
| `gb200` | `SOL` | 1/64/64 | 993 | **19869** | 68.6% | 297.39x |
| `gb300` | `SOL` | 1/64/64 | 1039 | **20790** | 67.4% | 311.17x |
| `h100_sxm` | `SOL` | 1/8/8 | 1 | **56** | 14.2% | 0.84x |
| `h800_sxm` | `SOL` | 1/8/8 | 1 | **56** | 14.4% | 0.84x |
| `ascend_950pr` | `SOL` | 1/4/4 | 1 | **38** | 10.0% | 0.57x |
| `h200_sxm` | `SOL` | 1/8/8 | 1 | **76** | 19.3% | 1.14x |
| `l20` | `SOL` | 1/8/8 | 1 | **16** | 5.0% | 0.24x |
| `mi308x` | `SOL` | 1/8/8 | 9 | **202** | 12.9% | 3.02x |
| `mi355x` | `SOL` | 1/8/8 | 607 | **12140** | 56.6% | 181.71x |
| `rtx4090` | `SOL` | 1/8/8 | 1 | **19** | 5.6% | 0.28x |
| `rtx4090_48gb` | `SOL` | 1/8/8 | 1 | **19** | 5.6% | 0.28x |
| `rtx5090` | `SOL` | 1/8/8 | 1 | **42** | 11.6% | 0.63x |
| `rtx_pro_5000` | `SOL` | 1/8/8 | 1 | **32** | 9.1% | 0.48x |
| `rtx_pro_6000` | `SOL` | 1/8/8 | 1 | **38** | 10.4% | 0.56x |
| `vera_rubin` | `SOL` | 1/64/64 | 2763 | **55264** | 64.9% | 827.14x |
| `h20` | `EMPIRICAL` | 1/8/8 | 1 | **33** | 9.6% | 1.00x |
| `h20_96gb` | `EMPIRICAL` | 1/8/8 | 1 | **33** | 9.6% | 1.00x |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 82 | **1642** | 10.6% | 49.98x |
| `b300_sxm` | `EMPIRICAL` | 1/8/8 | 82 | **1642** | 10.2% | 49.98x |
| `gb200` | `EMPIRICAL` | 1/64/64 | 527 | **10555** | 38.8% | 321.29x |
| `gb300` | `EMPIRICAL` | 1/64/64 | 551 | **11021** | 38.0% | 335.49x |
| `h100_sxm` | `EMPIRICAL` | 1/8/8 | 1 | **28** | 7.1% | 0.85x |
| `h800_sxm` | `EMPIRICAL` | 1/8/8 | 1 | **28** | 7.1% | 0.85x |
| `ascend_950pr` | `EMPIRICAL` | 1/4/4 | 1 | **20** | 5.4% | 0.62x |
| `h200_sxm` | `EMPIRICAL` | 1/8/8 | 1 | **37** | 9.4% | 1.13x |
| `l20` | `EMPIRICAL` | 1/8/8 | 1 | **8** | 2.6% | 0.25x |
| `mi308x` | `EMPIRICAL` | 1/8/8 | 3 | **62** | 7.4% | 1.90x |
| `mi355x` | `EMPIRICAL` | 1/8/8 | 62 | **1240** | 10.2% | 37.75x |
| `rtx4090` | `EMPIRICAL` | 1/8/8 | 1 | **10** | 2.9% | 0.29x |
| `rtx4090_48gb` | `EMPIRICAL` | 1/8/8 | 1 | **10** | 2.9% | 0.29x |
| `rtx5090` | `EMPIRICAL` | 1/8/8 | 1 | **22** | 6.2% | 0.68x |
| `rtx_pro_5000` | `EMPIRICAL` | 1/8/8 | 1 | **17** | 4.9% | 0.53x |
| `rtx_pro_6000` | `EMPIRICAL` | 1/8/8 | 1 | **20** | 5.5% | 0.61x |
| `vera_rubin` | `EMPIRICAL` | 1/64/64 | 1506 | **30128** | 37.6% | 917.11x |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — |
| `ppu_zw610` | `SOL` | — | **不支持 FP8** | — | — | — |
| `ppu_zw810` | `SOL` | — | **不支持 FP8** | — | — | — |
| `ppu_zw810e` | `SOL` | — | **不支持 FP8** | — | — | — |

# 执行总结 (decode)

> **模型**:deepseek-ai/DeepSeek-V4  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`fp8` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=1000 BS | ISL=1000 TPOT | ISL=1000 tok/s/gpu |
| --- | --- | --- | --- | --- |
| `h20` | `SOL` | 1 | 15.0 ms | **67** |
| `h20_96gb` | `SOL` | 1 | 15.0 ms | **67** |
| `b200_sxm` | `SOL` | 761 | 50.0 ms | **15231** |
| `b300_sxm` | `SOL` | 769 | 50.0 ms | **15387** |
| `gb200` | `SOL` | 993 | 50.0 ms | **19869** |
| `gb300` | `SOL` | 1039 | 50.0 ms | **20790** |
| `h100_sxm` | `SOL` | 1 | 17.8 ms | **56** |
| `h800_sxm` | `SOL` | 1 | 17.8 ms | **56** |
| `ascend_950pr` | `SOL` | 1 | 26.3 ms | **38** |
| `h200_sxm` | `SOL` | 1 | 13.1 ms | **76** |
| `l20` | `SOL` | 1 | 62.2 ms | **16** |
| `mi308x` | `SOL` | 9 | 44.6 ms | **202** |
| `mi355x` | `SOL` | 607 | 50.0 ms | **12140** |
| `rtx4090` | `SOL` | 1 | 53.6 ms | **19** |
| `rtx4090_48gb` | `SOL` | 1 | 53.6 ms | **19** |
| `rtx5090` | `SOL` | 1 | 23.8 ms | **42** |
| `rtx_pro_5000` | `SOL` | 1 | 31.0 ms | **32** |
| `rtx_pro_6000` | `SOL` | 1 | 26.5 ms | **38** |
| `vera_rubin` | `SOL` | 2763 | 50.0 ms | **55264** |
| `h20` | `EMPIRICAL` | 1 | 30.4 ms | **33** |
| `h20_96gb` | `EMPIRICAL` | 1 | 30.4 ms | **33** |
| `b200_sxm` | `EMPIRICAL` | 82 | 49.9 ms | **1642** |
| `b300_sxm` | `EMPIRICAL` | 82 | 49.9 ms | **1642** |
| `gb200` | `EMPIRICAL` | 527 | 49.9 ms | **10555** |
| `gb300` | `EMPIRICAL` | 551 | 50.0 ms | **11021** |
| `h100_sxm` | `EMPIRICAL` | 1 | 35.8 ms | **28** |
| `h800_sxm` | `EMPIRICAL` | 1 | 35.9 ms | **28** |
| `ascend_950pr` | `EMPIRICAL` | 1 | 49.4 ms | **20** |
| `h200_sxm` | `EMPIRICAL` | 1 | 27.0 ms | **37** |
| `l20` | `EMPIRICAL` | 1 | 120.5 ms | **8** |
| `mi308x` | `EMPIRICAL` | 3 | 48.1 ms | **62** |
| `mi355x` | `EMPIRICAL` | 62 | 50.0 ms | **1240** |
| `rtx4090` | `EMPIRICAL` | 1 | 104.2 ms | **10** |
| `rtx4090_48gb` | `EMPIRICAL` | 1 | 104.2 ms | **10** |
| `rtx5090` | `EMPIRICAL` | 1 | 44.9 ms | **22** |
| `rtx_pro_5000` | `EMPIRICAL` | 1 | 57.8 ms | **17** |
| `rtx_pro_6000` | `EMPIRICAL` | 1 | 49.7 ms | **20** |
| `vera_rubin` | `EMPIRICAL` | 1506 | 50.0 ms | **30128** |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — |
| `ppu_zw610` | `SOL` | **不支持 FP8** | — | — |
| `ppu_zw810` | `SOL` | **不支持 FP8** | — | — |
| `ppu_zw810e` | `SOL` | **不支持 FP8** | — | — |

## 详细指标

| 卡型 | 模式 | ISL=1000 MFU | ISL=1000 MBU | ISL=1000 comm% |
| --- | --- | --- | --- | --- |
| `h20` | `SOL` | 19.6% | 83.6% | 0% |
| `h20_96gb` | `SOL` | 19.6% | 83.6% | 0% |
| `b200_sxm` | `SOL` | 57.4% | 78.6% | 0% |
| `b300_sxm` | `SOL` | 54.7% | 79.0% | 0% |
| `gb200` | `SOL` | 68.6% | 68.5% | 0% |
| `gb300` | `SOL` | 67.4% | 71.3% | 0% |
| `h100_sxm` | `SOL` | 14.2% | 86.2% | 0% |
| `h800_sxm` | `SOL` | 14.4% | 86.0% | 0% |
| `ascend_950pr` | `SOL` | 10.0% | 90.5% | 0% |
| `h200_sxm` | `SOL` | 19.3% | 81.3% | 0% |
| `l20` | `SOL` | 5.0% | 95.5% | 0% |
| `mi308x` | `SOL` | 12.9% | 94.0% | 0% |
| `mi355x` | `SOL` | 56.6% | 69.4% | 0% |
| `rtx4090` | `SOL` | 5.6% | 94.8% | 0% |
| `rtx4090_48gb` | `SOL` | 5.6% | 94.8% | 0% |
| `rtx5090` | `SOL` | 11.6% | 88.9% | 0% |
| `rtx_pro_5000` | `SOL` | 9.1% | 91.5% | 0% |
| `rtx_pro_6000` | `SOL` | 10.4% | 90.1% | 0% |
| `vera_rubin` | `SOL` | 64.9% | 63.2% | 0% |
| `h20` | `EMPIRICAL` | 9.6% | 41.1% | 0% |
| `h20_96gb` | `EMPIRICAL` | 9.6% | 41.1% | 0% |
| `b200_sxm` | `EMPIRICAL` | 10.6% | 38.2% | 0% |
| `b300_sxm` | `EMPIRICAL` | 10.2% | 38.2% | 0% |
| `gb200` | `EMPIRICAL` | 38.8% | 40.9% | 0% |
| `gb300` | `EMPIRICAL` | 38.0% | 42.2% | 0% |
| `h100_sxm` | `EMPIRICAL` | 7.1% | 42.8% | 0% |
| `h800_sxm` | `EMPIRICAL` | 7.1% | 42.7% | 0% |
| `ascend_950pr` | `EMPIRICAL` | 5.4% | 48.2% | 0% |
| `h200_sxm` | `EMPIRICAL` | 9.4% | 39.6% | 0% |
| `l20` | `EMPIRICAL` | 2.6% | 49.3% | 0% |
| `mi308x` | `EMPIRICAL` | 7.4% | 39.3% | 0% |
| `mi355x` | `EMPIRICAL` | 10.2% | 37.0% | 0% |
| `rtx4090` | `EMPIRICAL` | 2.9% | 48.8% | 0% |
| `rtx4090_48gb` | `EMPIRICAL` | 2.9% | 48.8% | 0% |
| `rtx5090` | `EMPIRICAL` | 6.2% | 47.2% | 0% |
| `rtx_pro_5000` | `EMPIRICAL` | 4.9% | 49.1% | 0% |
| `rtx_pro_6000` | `EMPIRICAL` | 5.5% | 48.0% | 0% |
| `vera_rubin` | `EMPIRICAL` | 37.6% | 36.0% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `h20` (SOL) BS | `h20` (SOL) TPOT ms | `h20` (SOL) tok/s/gpu | `h20_96gb` (SOL) BS | `h20_96gb` (SOL) TPOT ms | `h20_96gb` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TPOT ms | `b200_sxm` (SOL) tok/s/gpu | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TPOT ms | `b300_sxm` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TPOT ms | `gb200` (SOL) tok/s/gpu | `gb300` (SOL) BS | `gb300` (SOL) TPOT ms | `gb300` (SOL) tok/s/gpu | `h100_sxm` (SOL) BS | `h100_sxm` (SOL) TPOT ms | `h100_sxm` (SOL) tok/s/gpu | `h800_sxm` (SOL) BS | `h800_sxm` (SOL) TPOT ms | `h800_sxm` (SOL) tok/s/gpu | `ascend_950pr` (SOL) BS | `ascend_950pr` (SOL) TPOT ms | `ascend_950pr` (SOL) tok/s/gpu | `h200_sxm` (SOL) BS | `h200_sxm` (SOL) TPOT ms | `h200_sxm` (SOL) tok/s/gpu | `l20` (SOL) BS | `l20` (SOL) TPOT ms | `l20` (SOL) tok/s/gpu | `mi308x` (SOL) BS | `mi308x` (SOL) TPOT ms | `mi308x` (SOL) tok/s/gpu | `mi355x` (SOL) BS | `mi355x` (SOL) TPOT ms | `mi355x` (SOL) tok/s/gpu | `rtx4090` (SOL) BS | `rtx4090` (SOL) TPOT ms | `rtx4090` (SOL) tok/s/gpu | `rtx4090_48gb` (SOL) BS | `rtx4090_48gb` (SOL) TPOT ms | `rtx4090_48gb` (SOL) tok/s/gpu | `rtx5090` (SOL) BS | `rtx5090` (SOL) TPOT ms | `rtx5090` (SOL) tok/s/gpu | `rtx_pro_5000` (SOL) BS | `rtx_pro_5000` (SOL) TPOT ms | `rtx_pro_5000` (SOL) tok/s/gpu | `rtx_pro_6000` (SOL) BS | `rtx_pro_6000` (SOL) TPOT ms | `rtx_pro_6000` (SOL) tok/s/gpu | `vera_rubin` (SOL) BS | `vera_rubin` (SOL) TPOT ms | `vera_rubin` (SOL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TPOT ms | `h20` (EMPIRICAL) tok/s/gpu | `h20_96gb` (EMPIRICAL) BS | `h20_96gb` (EMPIRICAL) TPOT ms | `h20_96gb` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TPOT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TPOT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TPOT ms | `gb200` (EMPIRICAL) tok/s/gpu | `gb300` (EMPIRICAL) BS | `gb300` (EMPIRICAL) TPOT ms | `gb300` (EMPIRICAL) tok/s/gpu | `h100_sxm` (EMPIRICAL) BS | `h100_sxm` (EMPIRICAL) TPOT ms | `h100_sxm` (EMPIRICAL) tok/s/gpu | `h800_sxm` (EMPIRICAL) BS | `h800_sxm` (EMPIRICAL) TPOT ms | `h800_sxm` (EMPIRICAL) tok/s/gpu | `ascend_950pr` (EMPIRICAL) BS | `ascend_950pr` (EMPIRICAL) TPOT ms | `ascend_950pr` (EMPIRICAL) tok/s/gpu | `h200_sxm` (EMPIRICAL) BS | `h200_sxm` (EMPIRICAL) TPOT ms | `h200_sxm` (EMPIRICAL) tok/s/gpu | `l20` (EMPIRICAL) BS | `l20` (EMPIRICAL) TPOT ms | `l20` (EMPIRICAL) tok/s/gpu | `mi308x` (EMPIRICAL) BS | `mi308x` (EMPIRICAL) TPOT ms | `mi308x` (EMPIRICAL) tok/s/gpu | `mi355x` (EMPIRICAL) BS | `mi355x` (EMPIRICAL) TPOT ms | `mi355x` (EMPIRICAL) tok/s/gpu | `rtx4090` (EMPIRICAL) BS | `rtx4090` (EMPIRICAL) TPOT ms | `rtx4090` (EMPIRICAL) tok/s/gpu | `rtx4090_48gb` (EMPIRICAL) BS | `rtx4090_48gb` (EMPIRICAL) TPOT ms | `rtx4090_48gb` (EMPIRICAL) tok/s/gpu | `rtx5090` (EMPIRICAL) BS | `rtx5090` (EMPIRICAL) TPOT ms | `rtx5090` (EMPIRICAL) tok/s/gpu | `rtx_pro_5000` (EMPIRICAL) BS | `rtx_pro_5000` (EMPIRICAL) TPOT ms | `rtx_pro_5000` (EMPIRICAL) tok/s/gpu | `rtx_pro_6000` (EMPIRICAL) BS | `rtx_pro_6000` (EMPIRICAL) TPOT ms | `rtx_pro_6000` (EMPIRICAL) tok/s/gpu | `vera_rubin` (EMPIRICAL) BS | `vera_rubin` (EMPIRICAL) TPOT ms | `vera_rubin` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1000 | 1 | 15.0 | **67** | 1 | 15.0 | **67** | 761 | 50.0 | **15231** | 769 | 50.0 | **15387** | 993 | 50.0 | **19869** | 1039 | 50.0 | **20790** | 1 | 17.8 | **56** | 1 | 17.8 | **56** | 1 | 26.3 | **38** | 1 | 13.1 | **76** | 1 | 62.2 | **16** | 9 | 44.6 | **202** | 607 | 50.0 | **12140** | 1 | 53.6 | **19** | 1 | 53.6 | **19** | 1 | 23.8 | **42** | 1 | 31.0 | **32** | 1 | 26.5 | **38** | 2763 | 50.0 | **55264** | 1 | 30.4 | **33** | 1 | 30.4 | **33** | 82 | 49.9 | **1642** | 82 | 49.9 | **1642** | 527 | 49.9 | **10555** | 551 | 50.0 | **11021** | 1 | 35.8 | **28** | 1 | 35.9 | **28** | 1 | 49.4 | **20** | 1 | 27.0 | **37** | 1 | 120.5 | **8** | 3 | 48.1 | **62** | 62 | 50.0 | **1240** | 1 | 104.2 | **10** | 1 | 104.2 | **10** | 1 | 44.9 | **22** | 1 | 57.8 | **17** | 1 | 49.7 | **20** | 1506 | 50.0 | **30128** |
# 各 ISL 详细拆解

## ISL=1000, `h20` (SOL), BS=1, TPOT=15.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.398 | 36.1% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.0848 ms** × 61 层 = **5.173 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0037 ms** × 61 层 = **0.225 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 18,432B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 1.209 | 8.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×6144×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.655 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×3072 (fp8)  → 单次 **0.0054 ms** × 61 层 = **0.328 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0037 ms** × 61 层 = **0.225 ms** |
| * MoE Communication | 2.461 | 16.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=450,000,000,000B/s  → 单次 **0.0403 ms** × 61 层 = **2.461 ms** |
| * MoE Compute | 5.899 | 39.4% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.0967 ms** × 61 层 = **5.899 ms** |
| **总计** | **14.968** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:14.97 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `h20_96gb` (SOL), BS=1, TPOT=15.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 5.398 | 36.1% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.0848 ms** × 61 层 = **5.173 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0037 ms** × 61 层 = **0.225 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 18,432B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 1.209 | 8.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×6144×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.655 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×3072 (fp8)  → 单次 **0.0054 ms** × 61 层 = **0.328 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0037 ms** × 61 层 = **0.225 ms** |
| * MoE Communication | 2.461 | 16.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=450,000,000,000B/s  → 单次 **0.0403 ms** × 61 层 = **2.461 ms** |
| * MoE Compute | 5.899 | 39.4% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.0967 ms** × 61 层 = **5.899 ms** |
| **总计** | **14.968** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:14.97 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `b200_sxm` (SOL), BS=761, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.360 | 48.8% | `generation_attention` (query_wideep_generation_mla, memory): attn b=761 s=1176 n=?/n_kv=? h=?  → 单次 **0.3968 ms** × 61 层 = **24.204 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, compute): GEMM 761×2112×7168 (nvfp4)  → 单次 **0.0026 ms** × 61 层 = **0.156 ms** |
| Logits + Other | 0.001 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 10,909,696B  → 单次 **0.0014 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.440 | 0.9% | `generation_add_norm_1` (query_mem_op, memory): mem-op 43,638,784B  → 单次 **0.0055 ms** × 61 层 = **0.333 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 14,026,752B  → 单次 **0.0018 ms** × 61 层 = **0.107 ms** |
| * GEMM | 0.838 | 1.7% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 761×6144×7168 (nvfp4)  → 单次 **0.0074 ms** × 61 层 = **0.454 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 761×7168×3072 (nvfp4)  → 单次 **0.0037 ms** × 61 层 = **0.227 ms**<br>`generation_downscale_gemm` (query_gemm, compute): GEMM 761×2112×7168 (nvfp4)  → 单次 **0.0026 ms** × 61 层 = **0.156 ms** |
| * MoE Communication | 10.269 | 20.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=761·topk=6, H=7168, D+C=32,729,088+65,458,176B, intra on bw=900,000,000,000B/s  → 单次 **0.1683 ms** × 61 层 = **10.269 ms** |
| * MoE Compute | 14.061 | 28.1% | `generation_moe` (query_moe, memory): MoE tok=6088·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2305 ms** × 61 层 = **14.061 ms** |
| **总计** | **49.970** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.97 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `b300_sxm` (SOL), BS=769, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 24.539 | 49.1% | `generation_attention` (query_wideep_generation_mla, memory): attn b=769 s=1176 n=?/n_kv=? h=?  → 单次 **0.4005 ms** × 61 层 = **24.431 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, compute): GEMM 769×2112×7168 (nvfp4)  → 单次 **0.0018 ms** × 61 层 = **0.108 ms** |
| Logits + Other | 0.001 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 11,024,384B  → 单次 **0.0014 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.444 | 0.9% | `generation_add_norm_1` (query_mem_op, memory): mem-op 44,097,536B  → 单次 **0.0055 ms** × 61 层 = **0.336 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 14,174,208B  → 单次 **0.0018 ms** × 61 层 = **0.108 ms** |
| * GEMM | 0.580 | 1.2% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 769×6144×7168 (nvfp4)  → 单次 **0.0052 ms** × 61 层 = **0.315 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 769×7168×3072 (nvfp4)  → 单次 **0.0026 ms** × 61 层 = **0.157 ms**<br>`generation_downscale_gemm` (query_gemm, compute): GEMM 769×2112×7168 (nvfp4)  → 单次 **0.0018 ms** × 61 层 = **0.108 ms** |
| * MoE Communication | 10.352 | 20.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=769·topk=6, H=7168, D+C=33,073,152+66,146,304B, intra on bw=900,000,000,000B/s  → 单次 **0.1697 ms** × 61 层 = **10.352 ms** |
| * MoE Compute | 14.066 | 28.1% | `generation_moe` (query_moe, memory): MoE tok=6152·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2306 ms** × 61 层 = **14.066 ms** |
| **总计** | **49.983** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.98 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `gb200` (SOL), BS=993, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 30.967 | 62.0% | `generation_attention` (query_wideep_generation_mla, memory): attn b=993 s=1176 n=?/n_kv=? h=?  → 单次 **0.5046 ms** × 61 层 = **30.784 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, compute): GEMM 993×2112×7168 (nvfp4)  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| Logits + Other | 0.002 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,235,648B  → 单次 **0.0018 ms** × 1 层 = **0.002 ms** |
| * Elementwise / Norm | 0.574 | 1.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 56,942,592B  → 单次 **0.0071 ms** × 61 层 = **0.434 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 18,302,976B  → 单次 **0.0023 ms** × 61 层 = **0.140 ms** |
| * GEMM | 0.984 | 2.0% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 993×6144×7168 (nvfp4)  → 单次 **0.0087 ms** × 61 层 = **0.534 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 993×7168×3072 (nvfp4)  → 单次 **0.0044 ms** × 61 层 = **0.267 ms**<br>`generation_downscale_gemm` (query_gemm, compute): GEMM 993×2112×7168 (nvfp4)  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * MoE Communication | 12.656 | 25.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=993·topk=6, H=7168, D+C=42,706,944+85,413,888B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.2075 ms** × 61 层 = **12.656 ms** |
| * MoE Compute | 4.802 | 9.6% | `generation_moe` (query_moe, compute): MoE tok=63552·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0787 ms** × 61 层 = **4.802 ms** |
| **总计** | **49.984** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.98 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `gb300` (SOL), BS=1039, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 32.216 | 64.5% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1039 s=1176 n=?/n_kv=? h=?  → 单次 **0.5260 ms** × 61 层 = **32.088 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, compute): GEMM 1039×2112×7168 (nvfp4)  → 单次 **0.0021 ms** × 61 层 = **0.128 ms** |
| Logits + Other | 0.002 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,895,104B  → 单次 **0.0019 ms** × 1 层 = **0.002 ms** |
| * Elementwise / Norm | 0.600 | 1.2% | `generation_add_norm_1` (query_mem_op, memory): mem-op 59,580,416B  → 单次 **0.0074 ms** × 61 层 = **0.454 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 19,150,848B  → 单次 **0.0024 ms** × 61 层 = **0.146 ms** |
| * GEMM | 0.686 | 1.4% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 1039×6144×7168 (nvfp4)  → 单次 **0.0061 ms** × 61 层 = **0.372 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 1039×7168×3072 (nvfp4)  → 单次 **0.0031 ms** × 61 层 = **0.186 ms**<br>`generation_downscale_gemm` (query_gemm, compute): GEMM 1039×2112×7168 (nvfp4)  → 单次 **0.0021 ms** × 61 层 = **0.128 ms** |
| * MoE Communication | 13.129 | 26.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1039·topk=6, H=7168, D+C=44,685,312+89,370,624B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.2152 ms** × 61 层 = **13.129 ms** |
| * MoE Compute | 3.349 | 6.7% | `generation_moe` (query_moe, compute): MoE tok=66496·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0549 ms** × 61 层 = **3.349 ms** |
| **总计** | **49.983** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.98 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `h100_sxm` (SOL), BS=1, TPOT=17.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.607 | 37.2% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.1038 ms** × 61 层 = **6.331 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 18,432B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 1.479 | 8.3% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×6144×7168 (fp8)  → 单次 **0.0132 ms** × 61 层 = **0.802 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×3072 (fp8)  → 单次 **0.0066 ms** × 61 层 = **0.401 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms** |
| * MoE Communication | 2.461 | 13.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=450,000,000,000B/s  → 单次 **0.0403 ms** × 61 层 = **2.461 ms** |
| * MoE Compute | 7.220 | 40.6% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1184 ms** × 61 层 = **7.220 ms** |
| **总计** | **17.768** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:17.77 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `h800_sxm` (SOL), BS=1, TPOT=17.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.607 | 37.1% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.1038 ms** × 61 层 = **6.331 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 18,432B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 1.479 | 8.3% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×6144×7168 (fp8)  → 单次 **0.0132 ms** × 61 层 = **0.802 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×3072 (fp8)  → 单次 **0.0066 ms** × 61 层 = **0.401 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0045 ms** × 61 层 = **0.276 ms** |
| * MoE Communication | 2.486 | 14.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=200,000,000,000B/s  → 单次 **0.0408 ms** × 61 层 = **2.486 ms** |
| * MoE Compute | 7.220 | 40.6% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1184 ms** × 61 层 = **7.220 ms** |
| **总计** | **17.793** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:17.79 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `ascend_950pr` (SOL), BS=1, TPOT=26.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.580 | 51.6% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.2173 ms** × 61 层 = **13.255 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.325 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.003 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 18,432B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 1.742 | 6.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×6144×7168 (nvfp4)  → 单次 **0.0155 ms** × 61 层 = **0.945 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×3072 (nvfp4)  → 单次 **0.0077 ms** × 61 层 = **0.472 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.325 ms** |
| * MoE Communication | 2.515 | 9.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=1.500e+11B/s  → 单次 **0.0412 ms** × 61 层 = **2.515 ms** |
| * MoE Compute | 8.503 | 32.3% | `generation_moe` (query_moe, memory): MoE tok=4·topk=6, H=7168, I=3072, E=384/EP=4  → 单次 **0.1394 ms** × 61 层 = **8.503 ms** |
| **总计** | **26.343** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:26.34 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `h200_sxm` (SOL), BS=1, TPOT=13.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.611 | 35.1% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.0724 ms** × 61 层 = **4.418 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0032 ms** × 61 层 = **0.193 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.001 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 18,432B  → 单次 **0.0000 ms** × 61 层 = **0.000 ms** |
| * GEMM | 1.032 | 7.9% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×6144×7168 (fp8)  → 单次 **0.0092 ms** × 61 层 = **0.560 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×3072 (fp8)  → 单次 **0.0046 ms** × 61 层 = **0.280 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0032 ms** × 61 层 = **0.193 ms** |
| * MoE Communication | 2.461 | 18.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=450,000,000,000B/s  → 单次 **0.0403 ms** × 61 层 = **2.461 ms** |
| * MoE Compute | 5.039 | 38.3% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.0826 ms** × 61 层 = **5.039 ms** |
| **总计** | **13.144** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:13.14 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `l20` (SOL), BS=1, TPOT=62.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 25.616 | 41.2% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.4024 ms** × 61 层 = **24.546 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0175 ms** × 61 层 = **1.069 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.004 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 18,432B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 5.735 | 9.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×6144×7168 (fp8)  → 单次 **0.0510 ms** × 61 层 = **3.110 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×3072 (fp8)  → 单次 **0.0255 ms** × 61 层 = **1.555 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0175 ms** × 61 层 = **1.069 ms** |
| * MoE Communication | 2.810 | 4.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=25,000,000,000B/s  → 单次 **0.0461 ms** × 61 层 = **2.810 ms** |
| * MoE Compute | 27.994 | 45.0% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.4589 ms** × 61 层 = **27.994 ms** |
| **总计** | **62.160** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:62.16 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `mi308x` (SOL), BS=9, TPOT=44.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4.519 | 10.1% | `generation_attention` (query_wideep_generation_mla, memory): attn b=9 s=1176 n=?/n_kv=? h=?  → 单次 **0.0712 ms** × 61 层 = **4.344 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 9×2112×7168 (fp8)  → 单次 **0.0029 ms** × 61 层 = **0.175 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 129,024B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.008 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 516,096B  → 单次 **0.0001 ms** × 61 层 = **0.006 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 165,888B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms** |
| * GEMM | 0.938 | 2.1% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 9×6144×7168 (fp8)  → 单次 **0.0083 ms** × 61 层 = **0.508 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 9×7168×3072 (fp8)  → 单次 **0.0042 ms** × 61 层 = **0.254 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 9×2112×7168 (fp8)  → 单次 **0.0029 ms** × 61 层 = **0.175 ms** |
| * MoE Communication | 2.666 | 6.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=9·topk=6, H=7168, D+C=387,072+774,144B, intra on bw=4.480e+11B/s  → 单次 **0.0437 ms** × 61 层 = **2.666 ms** |
| * MoE Compute | 36.510 | 81.8% | `generation_moe` (query_moe, memory): MoE tok=72·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.5985 ms** × 61 层 = **36.510 ms** |
| **总计** | **44.640** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:44.64 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `mi355x` (SOL), BS=607, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.948 | 39.9% | `generation_attention` (query_wideep_generation_mla, memory): attn b=607 s=1176 n=?/n_kv=? h=?  → 单次 **0.3252 ms** × 61 层 = **19.837 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, compute): GEMM 607×2112×7168 (nvfp4)  → 单次 **0.0018 ms** × 61 层 = **0.111 ms** |
| Logits + Other | 0.001 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 8,701,952B  → 单次 **0.0011 ms** × 1 层 = **0.001 ms** |
| * Elementwise / Norm | 0.351 | 0.7% | `generation_add_norm_1` (query_mem_op, memory): mem-op 34,807,808B  → 单次 **0.0044 ms** × 61 层 = **0.265 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 11,188,224B  → 单次 **0.0014 ms** × 61 层 = **0.085 ms** |
| * GEMM | 0.597 | 1.2% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 607×6144×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.324 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 607×7168×3072 (nvfp4)  → 单次 **0.0027 ms** × 61 层 = **0.162 ms**<br>`generation_downscale_gemm` (query_gemm, compute): GEMM 607×2112×7168 (nvfp4)  → 单次 **0.0018 ms** × 61 层 = **0.111 ms** |
| * MoE Communication | 15.137 | 30.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=607·topk=6, H=7168, D+C=26,105,856+52,211,712B, intra on bw=5.375e+11B/s  → 单次 **0.2482 ms** × 61 层 = **15.137 ms** |
| * MoE Compute | 13.968 | 27.9% | `generation_moe` (query_moe, memory): MoE tok=4856·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2290 ms** × 61 层 = **13.968 ms** |
| **总计** | **50.003** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:50.00 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `rtx4090` (SOL), BS=1, TPOT=53.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.956 | 40.9% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.3449 ms** × 61 层 = **21.040 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 18,432B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 4.916 | 9.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×6144×7168 (fp8)  → 单次 **0.0437 ms** × 61 层 = **2.666 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×3072 (fp8)  → 单次 **0.0219 ms** × 61 层 = **1.333 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms** |
| * MoE Communication | 2.771 | 5.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=28,000,000,000B/s  → 单次 **0.0454 ms** × 61 层 = **2.771 ms** |
| * MoE Compute | 23.995 | 44.7% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.3934 ms** × 61 层 = **23.995 ms** |
| **总计** | **53.642** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:53.64 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `rtx4090_48gb` (SOL), BS=1, TPOT=53.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 21.956 | 40.9% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.3449 ms** × 61 层 = **21.040 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.005 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0001 ms** × 61 层 = **0.003 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 18,432B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 4.916 | 9.2% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×6144×7168 (fp8)  → 单次 **0.0437 ms** × 61 层 = **2.666 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×3072 (fp8)  → 单次 **0.0219 ms** × 61 层 = **1.333 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (fp8)  → 单次 **0.0150 ms** × 61 层 = **0.917 ms** |
| * MoE Communication | 2.771 | 5.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=28,000,000,000B/s  → 单次 **0.0454 ms** × 61 层 = **2.771 ms** |
| * MoE Compute | 23.995 | 44.7% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.3934 ms** × 61 层 = **23.995 ms** |
| **总计** | **53.642** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:53.64 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `rtx5090` (SOL), BS=1, TPOT=23.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 12.071 | 50.7% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.1932 ms** × 61 层 = **11.782 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0047 ms** × 61 层 = **0.289 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.003 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 18,432B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 1.548 | 6.5% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×6144×7168 (nvfp4)  → 单次 **0.0138 ms** × 61 层 = **0.840 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×3072 (nvfp4)  → 单次 **0.0069 ms** × 61 层 = **0.420 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0047 ms** × 61 层 = **0.289 ms** |
| * MoE Communication | 2.633 | 11.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=48,000,000,000B/s  → 单次 **0.0432 ms** × 61 层 = **2.633 ms** |
| * MoE Compute | 7.558 | 31.7% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1239 ms** × 61 层 = **7.558 ms** |
| **总计** | **23.813** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:23.81 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `rtx_pro_5000` (SOL), BS=1, TPOT=31.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 16.166 | 52.2% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.2587 ms** × 61 层 = **15.780 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.003 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.003 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 18,432B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 2.074 | 6.7% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×6144×7168 (nvfp4)  → 单次 **0.0184 ms** × 61 层 = **1.125 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×3072 (nvfp4)  → 单次 **0.0092 ms** × 61 层 = **0.562 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0063 ms** × 61 层 = **0.387 ms** |
| * MoE Communication | 2.633 | 8.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=48,000,000,000B/s  → 单次 **0.0432 ms** × 61 层 = **2.633 ms** |
| * MoE Compute | 10.123 | 32.7% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1659 ms** × 61 层 = **10.123 ms** |
| **总计** | **30.999** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:31.00 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `rtx_pro_6000` (SOL), BS=1, TPOT=26.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.605 | 51.3% | `generation_attention` (query_wideep_generation_mla, memory): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.2177 ms** × 61 层 = **13.280 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.325 ms** |
| Logits + Other | 0.000 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 14,336B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| * Elementwise / Norm | 0.003 | 0.0% | `generation_add_norm_1` (query_mem_op, memory): mem-op 57,344B  → 单次 **0.0000 ms** × 61 层 = **0.002 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 18,432B  → 单次 **0.0000 ms** × 61 层 = **0.001 ms** |
| * GEMM | 1.745 | 6.6% | `generation_gate_ffn1_gemm` (query_gemm, memory): GEMM 1×6144×7168 (nvfp4)  → 单次 **0.0155 ms** × 61 层 = **0.947 ms**<br>`generation_ffn2_gemm` (query_gemm, memory): GEMM 1×7168×3072 (nvfp4)  → 单次 **0.0078 ms** × 61 层 = **0.473 ms**<br>`generation_downscale_gemm` (query_gemm, memory): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0053 ms** × 61 层 = **0.325 ms** |
| * MoE Communication | 2.633 | 9.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=48,000,000,000B/s  → 单次 **0.0432 ms** × 61 层 = **2.633 ms** |
| * MoE Compute | 8.519 | 32.1% | `generation_moe` (query_moe, memory): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.1397 ms** × 61 层 = **8.519 ms** |
| **总计** | **26.506** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:26.51 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `vera_rubin` (SOL), BS=2763, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 29.549 | 59.1% | `generation_attention` (query_wideep_generation_mla, memory): attn b=2763 s=1176 n=?/n_kv=? h=?  → 单次 **0.4827 ms** × 61 层 = **29.447 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, compute): GEMM 2763×2112×7168 (nvfp4)  → 单次 **0.0017 ms** × 61 层 = **0.102 ms** |
| Logits + Other | 0.002 | 0.0% | `generation_embedding` (query_mem_op, memory): mem-op 39,610,368B  → 单次 **0.0018 ms** × 1 层 = **0.002 ms** |
| * Elementwise / Norm | 0.581 | 1.2% | `generation_add_norm_1` (query_mem_op, memory): mem-op 158,441,472B  → 单次 **0.0072 ms** × 61 层 = **0.439 ms**<br>`generation_act_gate` (query_mem_op, memory): mem-op 50,927,616B  → 单次 **0.0023 ms** × 61 层 = **0.141 ms** |
| * GEMM | 0.547 | 1.1% | `generation_gate_ffn1_gemm` (query_gemm, compute): GEMM 2763×6144×7168 (nvfp4)  → 单次 **0.0049 ms** × 61 层 = **0.297 ms**<br>`generation_ffn2_gemm` (query_gemm, compute): GEMM 2763×7168×3072 (nvfp4)  → 单次 **0.0024 ms** × 61 层 = **0.148 ms**<br>`generation_downscale_gemm` (query_gemm, compute): GEMM 2763×2112×7168 (nvfp4)  → 单次 **0.0017 ms** × 61 层 = **0.102 ms** |
| * MoE Communication | 16.653 | 33.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=2763·topk=6, H=7168, D+C=118,831,104+237,662,208B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **0.2730 ms** × 61 层 = **16.653 ms** |
| * MoE Compute | 2.672 | 5.3% | `generation_moe` (query_moe, compute): MoE tok=176832·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0438 ms** × 61 层 = **2.672 ms** |
| **总计** | **50.004** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:50.00 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `h20` (EMPIRICAL), BS=1, TPOT=30.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.976 | 26.2% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.1211 ms** × 61 层 = **7.390 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.367 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0046): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0015): mem-op 18,432B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 2.426 | 8.0% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×6144×7168 (fp8)  → 单次 **0.0184 ms** × 61 层 = **1.124 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×3072 (fp8)  → 单次 **0.0117 ms** × 61 层 = **0.715 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms** |
| * MoE Communication | 4.921 | 16.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=450,000,000,000B/s  → 单次 **0.0807 ms** × 61 层 = **4.921 ms** |
| * MoE Compute | 14.748 | 48.4% | `generation_moe` (query_moe, memory, empirical ÷0.4): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2418 ms** × 61 层 = **14.748 ms** |
| **总计** | **30.442** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.44 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `h20_96gb` (EMPIRICAL), BS=1, TPOT=30.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.976 | 26.2% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.1211 ms** × 61 层 = **7.390 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0012): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.367 | 1.2% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0046): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0015): mem-op 18,432B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 2.426 | 8.0% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×6144×7168 (fp8)  → 单次 **0.0184 ms** × 61 层 = **1.124 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×3072 (fp8)  → 单次 **0.0117 ms** × 61 层 = **0.715 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms** |
| * MoE Communication | 4.921 | 16.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=450,000,000,000B/s  → 单次 **0.0807 ms** × 61 层 = **4.921 ms** |
| * MoE Compute | 14.748 | 48.4% | `generation_moe` (query_moe, memory, empirical ÷0.4): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2418 ms** × 61 层 = **14.748 ms** |
| **总计** | **30.442** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:30.44 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `b200_sxm` (EMPIRICAL), BS=82, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.459 | 14.9% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=82 s=1176 n=?/n_kv=? h=?  → 单次 **0.1159 ms** × 61 层 = **7.069 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.390 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.046): mem-op 1,175,552B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.425 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.16): mem-op 4,702,208B  → 单次 **0.0037 ms** × 61 层 = **0.228 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.058): mem-op 1,511,424B  → 单次 **0.0032 ms** × 61 层 = **0.197 ms** |
| * GEMM | 1.365 | 2.7% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×6144×7168 (nvfp4)  → 单次 **0.0090 ms** × 61 层 = **0.547 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×7168×3072 (nvfp4)  → 单次 **0.0070 ms** × 61 层 = **0.428 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.390 ms** |
| * MoE Communication | 6.567 | 13.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=82·topk=6, H=7168, D+C=3,526,656+7,053,312B, intra on bw=900,000,000,000B/s  → 单次 **0.1077 ms** × 61 层 = **6.567 ms** |
| * MoE Compute | 34.125 | 68.3% | `generation_moe` (query_moe, memory, empirical ÷0.4): MoE tok=656·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.5594 ms** × 61 层 = **34.125 ms** |
| **总计** | **49.944** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.94 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `b300_sxm` (EMPIRICAL), BS=82, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7.459 | 14.9% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=82 s=1176 n=?/n_kv=? h=?  → 单次 **0.1159 ms** × 61 层 = **7.069 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.390 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.046): mem-op 1,175,552B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.425 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.16): mem-op 4,702,208B  → 单次 **0.0037 ms** × 61 层 = **0.228 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.058): mem-op 1,511,424B  → 单次 **0.0032 ms** × 61 层 = **0.197 ms** |
| * GEMM | 1.365 | 2.7% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×6144×7168 (nvfp4)  → 单次 **0.0090 ms** × 61 层 = **0.547 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×7168×3072 (nvfp4)  → 单次 **0.0070 ms** × 61 层 = **0.428 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.390 ms** |
| * MoE Communication | 6.567 | 13.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=82·topk=6, H=7168, D+C=3,526,656+7,053,312B, intra on bw=900,000,000,000B/s  → 单次 **0.1077 ms** × 61 层 = **6.567 ms** |
| * MoE Compute | 34.125 | 68.3% | `generation_moe` (query_moe, memory, empirical ÷0.4): MoE tok=656·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.5594 ms** × 61 层 = **34.125 ms** |
| **总计** | **49.944** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.94 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `gb200` (EMPIRICAL), BS=527, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 25.524 | 51.1% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=527 s=1176 n=?/n_kv=? h=?  → 单次 **0.4114 ms** × 61 层 = **25.097 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 527×2112×7168 (nvfp4)  → 单次 **0.0070 ms** × 61 层 = **0.427 ms** |
| Logits + Other | 0.004 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.23): mem-op 7,555,072B  → 单次 **0.0042 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 0.747 | 1.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.49): mem-op 30,220,288B  → 单次 **0.0077 ms** × 61 层 = **0.471 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.27): mem-op 9,713,664B  → 单次 **0.0045 ms** × 61 层 = **0.276 ms** |
| * GEMM | 1.568 | 3.1% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 527×6144×7168 (nvfp4)  → 单次 **0.0108 ms** × 61 层 = **0.659 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 527×7168×3072 (nvfp4)  → 单次 **0.0079 ms** × 61 层 = **0.482 ms**<br>`generation_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 527×2112×7168 (nvfp4)  → 单次 **0.0070 ms** × 61 层 = **0.427 ms** |
| * MoE Communication | 15.724 | 31.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=527·topk=6, H=7168, D+C=22,665,216+45,330,432B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.2578 ms** × 61 层 = **15.724 ms** |
| * MoE Compute | 6.371 | 12.8% | `generation_moe` (query_moe, compute, empirical ÷0.4): MoE tok=33728·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.1044 ms** × 61 层 = **6.371 ms** |
| **总计** | **49.937** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.94 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `gb300` (EMPIRICAL), BS=551, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 26.483 | 53.0% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=551 s=1176 n=?/n_kv=? h=?  → 单次 **0.4274 ms** × 61 层 = **26.069 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 551×2112×7168 (nvfp4)  → 单次 **0.0068 ms** × 61 层 = **0.414 ms** |
| Logits + Other | 0.004 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.23): mem-op 7,899,136B  → 单次 **0.0042 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 0.764 | 1.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.5): mem-op 31,596,544B  → 单次 **0.0079 ms** × 61 层 = **0.484 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.28): mem-op 10,156,032B  → 单次 **0.0046 ms** × 61 层 = **0.280 ms** |
| * GEMM | 1.447 | 2.9% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 551×6144×7168 (nvfp4)  → 单次 **0.0095 ms** × 61 层 = **0.580 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 551×7168×3072 (nvfp4)  → 单次 **0.0074 ms** × 61 层 = **0.453 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 551×2112×7168 (nvfp4)  → 单次 **0.0068 ms** × 61 层 = **0.414 ms** |
| * MoE Communication | 16.218 | 32.4% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=551·topk=6, H=7168, D+C=23,697,408+47,394,816B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.2659 ms** × 61 层 = **16.218 ms** |
| * MoE Compute | 5.085 | 10.2% | `generation_moe` (query_moe, memory, empirical ÷0.4): MoE tok=35264·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0834 ms** × 61 层 = **5.085 ms** |
| **总计** | **50.001** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:50.00 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `h100_sxm` (EMPIRICAL), BS=1, TPOT=35.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9.694 | 27.1% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.1483 ms** × 61 层 = **9.044 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.368 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0018): mem-op 18,432B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 2.764 | 7.7% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×6144×7168 (fp8)  → 单次 **0.0214 ms** × 61 层 = **1.308 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×3072 (fp8)  → 单次 **0.0132 ms** × 61 层 = **0.806 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms** |
| * MoE Communication | 4.921 | 13.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=450,000,000,000B/s  → 单次 **0.0807 ms** × 61 层 = **4.921 ms** |
| * MoE Compute | 18.050 | 50.4% | `generation_moe` (query_moe, memory, empirical ÷0.4): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2959 ms** × 61 层 = **18.050 ms** |
| **总计** | **35.799** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:35.80 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `h800_sxm` (EMPIRICAL), BS=1, TPOT=35.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9.694 | 27.0% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.1483 ms** × 61 层 = **9.044 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0014): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.368 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0057): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0018): mem-op 18,432B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 2.764 | 7.7% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×6144×7168 (fp8)  → 单次 **0.0214 ms** × 61 层 = **1.308 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×3072 (fp8)  → 单次 **0.0132 ms** × 61 层 = **0.806 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.650 ms** |
| * MoE Communication | 4.973 | 13.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=200,000,000,000B/s  → 单次 **0.0815 ms** × 61 层 = **4.973 ms** |
| * MoE Compute | 18.050 | 50.3% | `generation_moe` (query_moe, memory, empirical ÷0.4): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2959 ms** × 61 层 = **18.050 ms** |
| **总计** | **35.851** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:35.85 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `ascend_950pr` (EMPIRICAL), BS=1, TPOT=49.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.647 | 39.8% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.3104 ms** × 61 层 = **18.936 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.711 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.003): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.370 | 0.7% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.012): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0038): mem-op 18,432B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 3.093 | 6.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×6144×7168 (nvfp4)  → 单次 **0.0244 ms** × 61 层 = **1.486 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×3072 (nvfp4)  → 单次 **0.0147 ms** × 61 层 = **0.896 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.711 ms** |
| * MoE Communication | 5.030 | 10.2% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=1.500e+11B/s  → 单次 **0.0825 ms** × 61 层 = **5.030 ms** |
| * MoE Compute | 21.258 | 43.0% | `generation_moe` (query_moe, memory, empirical ÷0.4): MoE tok=4·topk=6, H=7168, I=3072, E=384/EP=4  → 单次 **0.3485 ms** × 61 层 = **21.258 ms** |
| **总计** | **49.400** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.40 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `h200_sxm` (EMPIRICAL), BS=1, TPOT=27.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.858 | 25.4% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.1035 ms** × 61 层 = **6.312 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0089 ms** × 61 层 = **0.546 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.00099): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.367 | 1.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.004): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0013): mem-op 18,432B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 2.205 | 8.2% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×6144×7168 (fp8)  → 单次 **0.0165 ms** × 61 层 = **1.005 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×3072 (fp8)  → 单次 **0.0107 ms** × 61 层 = **0.655 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0089 ms** × 61 层 = **0.546 ms** |
| * MoE Communication | 4.921 | 18.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=450,000,000,000B/s  → 单次 **0.0807 ms** × 61 层 = **4.921 ms** |
| * MoE Compute | 12.597 | 46.7% | `generation_moe` (query_moe, memory, empirical ÷0.4): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.2065 ms** × 61 层 = **12.597 ms** |
| **总计** | **26.952** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:26.95 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `l20` (EMPIRICAL), BS=1, TPOT=120.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 36.708 | 30.5% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.5749 ms** × 61 层 = **35.066 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0269 ms** × 61 层 = **1.642 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0055): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.373 | 0.3% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.022): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.188 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.007): mem-op 18,432B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms** |
| * GEMM | 7.779 | 6.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×6144×7168 (fp8)  → 单次 **0.0637 ms** × 61 层 = **3.888 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×3072 (fp8)  → 单次 **0.0369 ms** × 61 层 = **2.249 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0269 ms** × 61 层 = **1.642 ms** |
| * MoE Communication | 5.621 | 4.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=25,000,000,000B/s  → 单次 **0.0921 ms** × 61 层 = **5.621 ms** |
| * MoE Compute | 69.985 | 58.1% | `generation_moe` (query_moe, memory, empirical ÷0.4): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **1.1473 ms** × 61 层 = **69.985 ms** |
| **总计** | **120.468** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:120.47 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `mi308x` (EMPIRICAL), BS=3, TPOT=48.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.362 | 13.2% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=3 s=1176 n=?/n_kv=? h=?  → 单次 **0.0957 ms** × 61 层 = **5.838 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×2112×7168 (fp8)  → 单次 **0.0086 ms** × 61 层 = **0.523 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0027): mem-op 43,008B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.369 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.011): mem-op 172,032B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0035): mem-op 55,296B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 2.085 | 4.3% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×6144×7168 (fp8)  → 单次 **0.0154 ms** × 61 层 = **0.939 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×7168×3072 (fp8)  → 单次 **0.0102 ms** × 61 层 = **0.622 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×2112×7168 (fp8)  → 单次 **0.0086 ms** × 61 层 = **0.523 ms** |
| * MoE Communication | 5.031 | 10.5% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=3·topk=6, H=7168, D+C=129,024+258,048B, intra on bw=4.480e+11B/s  → 单次 **0.0825 ms** × 61 层 = **5.031 ms** |
| * MoE Compute | 34.226 | 71.2% | `generation_moe` (query_moe, memory, empirical ÷0.4): MoE tok=24·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.5611 ms** × 61 层 = **34.226 ms** |
| **总计** | **48.076** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:48.08 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `mi355x` (EMPIRICAL), BS=62, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6.648 | 13.3% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=62 s=1176 n=?/n_kv=? h=?  → 单次 **0.1026 ms** × 61 层 = **6.258 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 62×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.389 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.035): mem-op 888,832B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.411 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.12): mem-op 3,555,328B  → 单次 **0.0036 ms** × 61 层 = **0.217 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.045): mem-op 1,142,784B  → 单次 **0.0032 ms** × 61 层 = **0.194 ms** |
| * GEMM | 1.361 | 2.7% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 62×6144×7168 (nvfp4)  → 单次 **0.0089 ms** × 61 层 = **0.546 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 62×7168×3072 (nvfp4)  → 单次 **0.0070 ms** × 61 层 = **0.426 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 62×2112×7168 (nvfp4)  → 单次 **0.0064 ms** × 61 层 = **0.389 ms** |
| * MoE Communication | 7.474 | 15.0% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=62·topk=6, H=7168, D+C=2,666,496+5,332,992B, intra on bw=5.375e+11B/s  → 单次 **0.1225 ms** × 61 层 = **7.474 ms** |
| * MoE Compute | 34.094 | 68.2% | `generation_moe` (query_moe, memory, empirical ÷0.4): MoE tok=496·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.5589 ms** × 61 层 = **34.094 ms** |
| **总计** | **49.991** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.99 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `rtx4090` (EMPIRICAL), BS=1, TPOT=104.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.508 | 30.2% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.4927 ms** × 61 层 = **30.057 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.372 | 0.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.006): mem-op 18,432B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 6.755 | 6.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×6144×7168 (fp8)  → 单次 **0.0546 ms** × 61 层 = **3.332 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×3072 (fp8)  → 单次 **0.0323 ms** × 61 层 = **1.971 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms** |
| * MoE Communication | 5.541 | 5.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=28,000,000,000B/s  → 单次 **0.0908 ms** × 61 层 = **5.541 ms** |
| * MoE Compute | 59.987 | 57.6% | `generation_moe` (query_moe, memory, empirical ÷0.4): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.9834 ms** × 61 层 = **59.987 ms** |
| **总计** | **104.165** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:104.17 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `rtx4090_48gb` (EMPIRICAL), BS=1, TPOT=104.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.508 | 30.2% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.4927 ms** × 61 层 = **30.057 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0047): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.372 | 0.4% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.019): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.187 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.006): mem-op 18,432B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 6.755 | 6.5% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×6144×7168 (fp8)  → 单次 **0.0546 ms** × 61 层 = **3.332 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×3072 (fp8)  → 单次 **0.0323 ms** × 61 层 = **1.971 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (fp8)  → 单次 **0.0238 ms** × 61 层 = **1.451 ms** |
| * MoE Communication | 5.541 | 5.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=28,000,000,000B/s  → 单次 **0.0908 ms** × 61 层 = **5.541 ms** |
| * MoE Compute | 59.987 | 57.6% | `generation_moe` (query_moe, memory, empirical ÷0.4): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.9834 ms** × 61 层 = **59.987 ms** |
| **总计** | **104.165** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:104.17 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `rtx5090` (EMPIRICAL), BS=1, TPOT=44.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 17.498 | 39.0% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.2759 ms** × 61 层 = **16.832 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0109 ms** × 61 层 = **0.666 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0026): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.369 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.01): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0034): mem-op 18,432B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 2.851 | 6.4% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×6144×7168 (nvfp4)  → 单次 **0.0222 ms** × 61 层 = **1.355 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×3072 (nvfp4)  → 单次 **0.0136 ms** × 61 层 = **0.830 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0109 ms** × 61 层 = **0.666 ms** |
| * MoE Communication | 5.266 | 11.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=48,000,000,000B/s  → 单次 **0.0863 ms** × 61 层 = **5.266 ms** |
| * MoE Compute | 18.896 | 42.1% | `generation_moe` (query_moe, memory, empirical ÷0.4): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.3098 ms** × 61 层 = **18.896 ms** |
| **总计** | **44.882** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:44.88 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `rtx_pro_5000` (EMPIRICAL), BS=1, TPOT=57.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.331 | 40.4% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.3695 ms** × 61 层 = **22.542 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0129 ms** × 61 层 = **0.788 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0035): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.370 | 0.6% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.014): mem-op 57,344B  → 单次 **0.0031 ms** × 61 层 = **0.186 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0045): mem-op 18,432B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 3.507 | 6.1% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×6144×7168 (nvfp4)  → 单次 **0.0280 ms** × 61 层 = **1.711 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×3072 (nvfp4)  → 单次 **0.0165 ms** × 61 层 = **1.008 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0129 ms** × 61 层 = **0.788 ms** |
| * MoE Communication | 5.266 | 9.1% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=48,000,000,000B/s  → 单次 **0.0863 ms** × 61 层 = **5.266 ms** |
| * MoE Compute | 25.307 | 43.8% | `generation_moe` (query_moe, memory, empirical ÷0.4): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.4149 ms** × 61 层 = **25.307 ms** |
| **总计** | **57.784** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:57.78 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `rtx_pro_6000` (EMPIRICAL), BS=1, TPOT=49.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19.683 | 39.6% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1 s=1193 n=?/n_kv=? h=?  → 单次 **0.3110 ms** × 61 层 = **18.971 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.712 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.003): mem-op 14,336B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.370 | 0.7% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.012): mem-op 57,344B  → 单次 **0.0030 ms** × 61 层 = **0.186 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.0038): mem-op 18,432B  → 单次 **0.0030 ms** × 61 层 = **0.184 ms** |
| * GEMM | 3.097 | 6.2% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×6144×7168 (nvfp4)  → 单次 **0.0244 ms** × 61 层 = **1.488 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×7168×3072 (nvfp4)  → 单次 **0.0147 ms** × 61 层 = **0.897 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×2112×7168 (nvfp4)  → 单次 **0.0117 ms** × 61 层 = **0.712 ms** |
| * MoE Communication | 5.266 | 10.6% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1·topk=6, H=7168, D+C=43,008+86,016B, intra on bw=48,000,000,000B/s  → 单次 **0.0863 ms** × 61 层 = **5.266 ms** |
| * MoE Compute | 21.298 | 42.8% | `generation_moe` (query_moe, memory, empirical ÷0.4): MoE tok=8·topk=6, H=7168, I=3072, E=384/EP=8  → 单次 **0.3491 ms** × 61 层 = **21.298 ms** |
| **总计** | **49.716** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.72 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=1000, `vera_rubin` (EMPIRICAL), BS=1506, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 23.924 | 47.9% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=1506 s=1176 n=?/n_kv=? h=?  → 单次 **0.3861 ms** × 61 层 = **23.549 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1506×2112×7168 (nvfp4)  → 单次 **0.0061 ms** × 61 层 = **0.375 ms** |
| Logits + Other | 0.004 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.23): mem-op 21,590,016B  → 单次 **0.0042 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 0.762 | 1.5% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.5): mem-op 86,360,064B  → 单次 **0.0079 ms** × 61 层 = **0.482 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.28): mem-op 27,758,592B  → 单次 **0.0046 ms** × 61 层 = **0.279 ms** |
| * GEMM | 1.288 | 2.6% | `generation_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1506×6144×7168 (nvfp4)  → 单次 **0.0083 ms** × 61 层 = **0.507 ms**<br>`generation_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1506×7168×3072 (nvfp4)  → 单次 **0.0067 ms** × 61 层 = **0.406 ms**<br>`generation_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1506×2112×7168 (nvfp4)  → 单次 **0.0061 ms** × 61 层 = **0.375 ms** |
| * MoE Communication | 20.374 | 40.8% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1506·topk=6, H=7168, D+C=64,770,048+129,540,096B, intra+inter×16 on bw=1,800,000,000,000B/s ∥ 1.800e+12B/s  → 单次 **0.3340 ms** × 61 层 = **20.374 ms** |
| * MoE Compute | 3.641 | 7.3% | `generation_moe` (query_moe, compute, empirical ÷0.4): MoE tok=96384·topk=6, H=7168, I=3072, E=384/EP=64  → 单次 **0.0597 ms** × 61 层 = **3.641 ms** |
| **总计** | **49.993** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.99 ms(100.0%)  — 通信/计算 = 0.00×

## 通信 vs 计算汇总


**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 14.97 | 100.0% | 0.00× |

**`h20_96gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 14.97 | 100.0% | 0.00× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 49.97 | 100.0% | 0.00× |

**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 49.98 | 100.0% | 0.00× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 49.98 | 100.0% | 0.00× |

**`gb300` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 49.98 | 100.0% | 0.00× |

**`h100_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 17.77 | 100.0% | 0.00× |

**`h800_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 17.79 | 100.0% | 0.00× |

**`ascend_950pr` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 26.34 | 100.0% | 0.00× |

**`h200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 13.14 | 100.0% | 0.00× |

**`l20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 62.16 | 100.0% | 0.00× |

**`mi308x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 44.64 | 100.0% | 0.00× |

**`mi355x` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 50.00 | 100.0% | 0.00× |

**`rtx4090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 53.64 | 100.0% | 0.00× |

**`rtx4090_48gb` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 53.64 | 100.0% | 0.00× |

**`rtx5090` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 23.81 | 100.0% | 0.00× |

**`rtx_pro_5000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 31.00 | 100.0% | 0.00× |

**`rtx_pro_6000` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 26.51 | 100.0% | 0.00× |

**`vera_rubin` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 50.00 | 100.0% | 0.00× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 30.44 | 100.0% | 0.00× |

**`h20_96gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 30.44 | 100.0% | 0.00× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 49.94 | 100.0% | 0.00× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 49.94 | 100.0% | 0.00× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 49.94 | 100.0% | 0.00× |

**`gb300` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 50.00 | 100.0% | 0.00× |

**`h100_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 35.80 | 100.0% | 0.00× |

**`h800_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 35.85 | 100.0% | 0.00× |

**`ascend_950pr` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 49.40 | 100.0% | 0.00× |

**`h200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 26.95 | 100.0% | 0.00× |

**`l20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 120.47 | 100.0% | 0.00× |

**`mi308x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 48.08 | 100.0% | 0.00× |

**`mi355x` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 49.99 | 100.0% | 0.00× |

**`rtx4090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 104.17 | 100.0% | 0.00× |

**`rtx4090_48gb` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 104.17 | 100.0% | 0.00× |

**`rtx5090` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 44.88 | 100.0% | 0.00× |

**`rtx_pro_5000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 57.78 | 100.0% | 0.00× |

**`rtx_pro_6000` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 49.72 | 100.0% | 0.00× |

**`vera_rubin` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 1000 | 0.00 | 0.0% | 49.99 | 100.0% | 0.00× |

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
| **local batch(per-DP)** | **1** | **1** | **761** | **769** | **993** | **1039** | **1** | **1** | **1** | **1** | **1** | **9** | **607** | **1** | **1** | **1** | **1** | **1** | **2763** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 8 | 6088 | 6152 | 63552 | 66496 | 8 | 8 | 4 | 8 | 8 | 72 | 4856 | 8 | 8 | 8 | 8 | 8 | 176832 | — |
| 单 decode step 延时(= TPOT) | 14.967 ms | 14.967 ms | 49.964 ms | 49.977 ms | 49.976 ms | 49.975 ms | 17.767 ms | 17.793 ms | 26.342 ms | 13.143 ms | 62.159 ms | 44.640 ms | 49.998 ms | 53.641 ms | 53.641 ms | 23.812 ms | 30.998 ms | 26.505 ms | 49.997 ms | h20_96gb=1.00×, b200_sxm=3.34×, b300_sxm=3.34×, gb200=3.34×, gb300=3.34×, h100_sxm=1.19×, h800_sxm=1.19×, ascend_950pr=1.76×, h200_sxm=0.88×, l20=4.15×, mi308x=2.98×, mi355x=3.34×, rtx4090=3.58×, rtx4090_48gb=3.58×, rtx5090=1.59×, rtx_pro_5000=2.07×, rtx_pro_6000=1.77×, vera_rubin=3.34×  (越低越好) |
| tokens/s/gpu | 66.813 | 66.813 | 15231.007 | 15386.986 | 19869.343 | 20790.266 | 56.284 | 56.203 | 37.962 | 76.085 | 16.088 | 201.611 | 12140.475 | 18.643 | 18.643 | 41.995 | 32.260 | 37.729 | 55263.685 | h20_96gb=1.00×, b200_sxm=227.96×, b300_sxm=230.30×, gb200=297.39×, gb300=311.17×, h100_sxm=0.84×, h800_sxm=0.84×, ascend_950pr=0.57×, h200_sxm=1.14×, l20=0.24×, mi308x=3.02×, mi355x=181.71×, rtx4090=0.28×, rtx4090_48gb=0.28×, rtx5090=0.63×, rtx_pro_5000=0.48×, rtx_pro_6000=0.56×, vera_rubin=827.14×  (越高越好) |
| Σ sol_math(SDK 口径) | 2.931 ms | 2.931 ms | 28.703 ms | 27.365 ms | 34.304 ms | 33.698 ms | 2.531 ms | 2.557 ms | 2.646 ms | 2.531 ms | 3.102 ms | 5.748 ms | 28.283 ms | 2.982 ms | 2.982 ms | 2.763 ms | 2.832 ms | 2.748 ms | 32.439 ms | h20_96gb=1.00×, b200_sxm=9.79×, b300_sxm=9.34×, gb200=11.70×, gb300=11.50×, h100_sxm=0.86×, h800_sxm=0.87×, ascend_950pr=0.90×, h200_sxm=0.86×, l20=1.06×, mi308x=1.96×, mi355x=9.65×, rtx4090=1.02×, rtx4090_48gb=1.02×, rtx5090=0.94×, rtx_pro_5000=0.97×, rtx_pro_6000=0.94×, vera_rubin=11.07×  (越低越好) |
| Σ sol_mem(SDK 口径) | 12.507 ms | 12.507 ms | 39.257 ms | 39.495 ms | 34.254 ms | 35.621 ms | 15.307 ms | 15.307 ms | 23.828 ms | 10.683 ms | 59.350 ms | 41.975 ms | 34.679 ms | 50.872 ms | 50.872 ms | 21.180 ms | 28.367 ms | 23.873 ms | 31.589 ms | h20_96gb=1.00×, b200_sxm=3.14×, b300_sxm=3.16×, gb200=2.74×, gb300=2.85×, h100_sxm=1.22×, h800_sxm=1.22×, ascend_950pr=1.91×, h200_sxm=0.85×, l20=4.75×, mi308x=3.36×, mi355x=2.77×, rtx4090=4.07×, rtx4090_48gb=4.07×, rtx5090=1.69×, rtx_pro_5000=2.27×, rtx_pro_6000=1.91×, vera_rubin=2.53×  (越低越好) |
| MFU | 19.58 % | 19.58 % | 57.44 % | 54.75 % | 68.63 % | 67.42 % | 14.25 % | 14.37 % | 10.04 % | 19.26 % | 4.99 % | 12.88 % | 56.56 % | 5.56 % | 5.56 % | 11.60 % | 9.14 % | 10.37 % | 64.87 % | h20_96gb=1.00×, b200_sxm=2.93×, b300_sxm=2.80×, gb200=3.50×, gb300=3.44×, h100_sxm=0.73×, h800_sxm=0.73×, ascend_950pr=0.51×, h200_sxm=0.98×, l20=0.25×, mi308x=0.66×, mi355x=2.89×, rtx4090=0.28×, rtx4090_48gb=0.28×, rtx5090=0.59×, rtx_pro_5000=0.47×, rtx_pro_6000=0.53×, vera_rubin=3.31×  (越高越好) |
| MBU | 83.56 % | 83.56 % | 78.56 % | 79.02 % | 68.53 % | 71.27 % | 86.15 % | 86.03 % | 90.45 % | 81.28 % | 95.48 % | 94.03 % | 69.36 % | 94.83 % | 94.83 % | 88.94 % | 91.51 % | 90.07 % | 63.17 % | h20_96gb=1.00×, b200_sxm=0.94×, b300_sxm=0.95×, gb200=0.82×, gb300=0.85×, h100_sxm=1.03×, h800_sxm=1.03×, ascend_950pr=1.08×, h200_sxm=0.97×, l20=1.14×, mi308x=1.13×, mi355x=0.83×, rtx4090=1.13×, rtx4090_48gb=1.13×, rtx5090=1.06×, rtx_pro_5000=1.10×, rtx_pro_6000=1.08×, vera_rubin=0.76×  (越高越好) |
| 显存合计 / 容量 | 191.7 / 141 GiB (❌ OOM) | 191.7 / 96 GiB (❌ OOM) | 147.1 / 180 GiB (✅) | 147.4 / 288 GiB (✅) | 69.6 / 185 GiB (✅) | 71.8 / 278 GiB (✅) | 191.7 / 80 GiB (❌ OOM) | 191.7 / 80 GiB (❌ OOM) | 211.8 / 128 GiB (❌ OOM) | 191.7 / 141 GiB (❌ OOM) | 191.7 / 48 GiB (❌ OOM) | 192.0 / 192 GiB (✅) | 139.6 / 288 GiB (✅) | 191.7 / 24 GiB (❌ OOM) | 191.7 / 48 GiB (❌ OOM) | 110.5 / 32 GiB (❌ OOM) | 110.5 / 72 GiB (❌ OOM) | 110.5 / 96 GiB (❌ OOM) | 155.0 / 288 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | max_bs=761  TPOT=49.96ms  tok/s/gpu=15231.0 | max_bs=769  TPOT=49.98ms  tok/s/gpu=15387.0 | max_bs=993  TPOT=49.98ms  tok/s/gpu=19869.3 | max_bs=1039  TPOT=49.98ms  tok/s/gpu=20790.3 | — | — | — | — | — | — | max_bs=9  TPOT=44.64ms  tok/s/gpu=201.6 | max_bs=607  TPOT=50.00ms  tok/s/gpu=12140.5 | — | — | — | — | — | — | — | — | — | — | — | max_bs=2763  TPOT=50.00ms  tok/s/gpu=55263.7 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 5.899 ms | 5.899 ms | 14.061 ms | 14.066 ms | 4.802 ms | 3.349 ms | 7.220 ms | 7.220 ms | 8.503 ms | 5.039 ms | 27.994 ms | 36.510 ms | 13.968 ms | 23.995 ms | 23.995 ms | 7.558 ms | 10.123 ms | 8.519 ms | 2.672 ms | 0.000 ms | 1.00× |
| Attention | 5.173 ms | 5.173 ms | 24.204 ms | 24.431 ms | 30.784 ms | 32.088 ms | 6.331 ms | 6.331 ms | 13.255 ms | 4.418 ms | 24.546 ms | 4.344 ms | 19.837 ms | 21.040 ms | 21.040 ms | 11.782 ms | 15.780 ms | 13.280 ms | 29.447 ms | 0.000 ms | 1.00× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.461 ms | 2.461 ms | 10.269 ms | 10.352 ms | 12.656 ms | 13.129 ms | 2.461 ms | 2.486 ms | 2.515 ms | 2.461 ms | 2.810 ms | 2.666 ms | 15.137 ms | 2.771 ms | 2.771 ms | 2.633 ms | 2.633 ms | 2.633 ms | 16.653 ms | 0.000 ms | 1.00× |
| GEMM | 1.434 ms | 1.434 ms | 0.994 ms | 0.689 ms | 1.167 ms | 0.814 ms | 1.755 ms | 1.755 ms | 2.067 ms | 1.225 ms | 6.805 ms | 1.113 ms | 0.709 ms | 5.833 ms | 5.833 ms | 1.837 ms | 2.461 ms | 2.071 ms | 0.649 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 0.001 ms | 0.001 ms | 0.441 ms | 0.446 ms | 0.576 ms | 0.602 ms | 0.001 ms | 0.001 ms | 0.003 ms | 0.001 ms | 0.005 ms | 0.008 ms | 0.352 ms | 0.005 ms | 0.005 ms | 0.003 ms | 0.003 ms | 0.003 ms | 0.582 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **66.8**,`h20_96gb` = **66.8**,后者高 **1.00×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| MoE 计算 | 5.899  (39.4%) | 5.899  (39.4%) |
| Attention | 5.173  (34.6%) | 5.173  (34.6%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.461  (16.4%) | 2.461  (16.4%) |
| GEMM | 1.434  (9.6%) | 1.434  (9.6%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **5.90 ms**,占 39%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 5.90 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **5.17 ms**,占 35%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 5.17 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **2.46 ms**,占 16%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 2.46 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **14.967 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.968 ms |
| TPOT(decode 平均每 token) | 14.967 ms |
| tokens/s/gpu | 66.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.931 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.507 ms |
| MFU(Σ sol_math / 每步实测) | 19.58% |
| MBU(Σ sol_mem / 每步实测)  | 83.56% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 187.34 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.68** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.899 | 39.4% | 7 |
| Attention | 5.173 | 34.6% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.461 | 16.4% | 7 |
| GEMM | 1.434 | 9.6% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 21 |
| **合计** | **14.968** | 100.0% | 70 |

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

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **14.967 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.968 ms |
| TPOT(decode 平均每 token) | 14.967 ms |
| tokens/s/gpu | 66.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.931 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.507 ms |
| MFU(Σ sol_math / 每步实测) | 19.58% |
| MBU(Σ sol_mem / 每步实测)  | 83.56% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 187.34 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.68** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.899 | 39.4% | 7 |
| Attention | 5.173 | 34.6% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.461 | 16.4% | 7 |
| GEMM | 1.434 | 9.6% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 21 |
| **合计** | **14.968** | 100.0% | 70 |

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

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**761**
- **全局 batch**(DP=1 × per-DP):**761**

### 在 max_bs=761 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.964 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.01 |
| **tokens/s/gpu(单卡吞吐)** | **15231.0** |
| tokens/s(整集群 / 单 decode worker) | 121848.1 |
| seq/s(请求速率) | 612.302 |
| seq/s/gpu | 76.5380 |

### 在 max_bs=761 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 106.13 |
| KV cache         | 29.88 |
| 激活 activations | 6.84 |
| NCCL / 其他       | 4.20 |
| **合计**          | **147.05** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=761 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=761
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
| 单 decode step 延时(= TPOT) | **49.964 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.970 ms |
| TPOT(decode 平均每 token) | 49.964 ms |
| tokens/s/gpu | 15231.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 28.703 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 39.257 ms |
| MFU(Σ sol_math / 每步实测) | 57.44% |
| MBU(Σ sol_mem / 每步实测)  | 78.56% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 106.13 |
| KV cache          | 29.88 |
| 激活 activations  | 6.84 |
| NCCL / 其他        | 4.20 |
| **合计**           | **147.05** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 24.204 | 48.4% | 8 |
| MoE 计算 | 14.061 | 28.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 10.269 | 20.6% | 8 |
| GEMM | 0.994 | 2.0% | 32 |
| Elementwise / Norm | 0.441 | 0.9% | 24 |
| **合计** | **49.970** | 100.0% | 80 |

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


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**769**
- **全局 batch**(DP=1 × per-DP):**769**

### 在 max_bs=769 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.977 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.01 |
| **tokens/s/gpu(单卡吞吐)** | **15387.0** |
| tokens/s(整集群 / 单 decode worker) | 123095.9 |
| seq/s(请求速率) | 618.572 |
| seq/s/gpu | 77.3220 |

### 在 max_bs=769 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 106.13 |
| KV cache         | 30.20 |
| 激活 activations | 6.91 |
| NCCL / 其他       | 4.20 |
| **合计**          | **147.44** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=769 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=769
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
| 单 decode step 延时(= TPOT) | **49.977 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.983 ms |
| TPOT(decode 平均每 token) | 49.977 ms |
| tokens/s/gpu | 15387.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 27.365 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 39.495 ms |
| MFU(Σ sol_math / 每步实测) | 54.75% |
| MBU(Σ sol_mem / 每步实测)  | 79.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 106.13 |
| KV cache          | 30.20 |
| 激活 activations  | 6.91 |
| NCCL / 其他        | 4.20 |
| **合计**           | **147.44** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 24.431 | 48.9% | 8 |
| MoE 计算 | 14.066 | 28.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 10.352 | 20.7% | 8 |
| GEMM | 0.689 | 1.4% | 32 |
| Elementwise / Norm | 0.446 | 0.9% | 24 |
| **合计** | **49.983** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**993**
- **全局 batch**(DP=1 × per-DP):**993**

### 在 max_bs=993 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.976 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.01 |
| **tokens/s/gpu(单卡吞吐)** | **19869.3** |
| tokens/s(整集群 / 单 decode worker) | 1271637.9 |
| seq/s(请求速率) | 6390.140 |
| seq/s/gpu | 99.8460 |

### 在 max_bs=993 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.47 |
| KV cache         | 38.99 |
| 激活 activations | 8.92 |
| NCCL / 其他       | 4.20 |
| **合计**          | **69.58** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=993 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=1000, OSL=200, BS=993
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
| 单 decode step 延时(= TPOT) | **49.976 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.984 ms |
| TPOT(decode 平均每 token) | 49.976 ms |
| tokens/s/gpu | 19869.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 34.304 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 34.254 ms |
| MFU(Σ sol_math / 每步实测) | 68.63% |
| MBU(Σ sol_mem / 每步实测)  | 68.53% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.47 |
| KV cache          | 38.99 |
| 激活 activations  | 8.92 |
| NCCL / 其他        | 4.20 |
| **合计**           | **69.58** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30.784 | 61.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12.656 | 25.3% | 8 |
| MoE 计算 | 4.802 | 9.6% | 8 |
| GEMM | 1.167 | 2.3% | 32 |
| Elementwise / Norm | 0.576 | 1.2% | 24 |
| **合计** | **49.984** | 100.0% | 80 |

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


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1039**
- **全局 batch**(DP=1 × per-DP):**1039**

### 在 max_bs=1039 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.975 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.01 |
| **tokens/s/gpu(单卡吞吐)** | **20790.3** |
| tokens/s(整集群 / 单 decode worker) | 1330577.0 |
| seq/s(请求速率) | 6686.317 |
| seq/s/gpu | 104.4740 |

### 在 max_bs=1039 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.47 |
| KV cache         | 40.80 |
| 激活 activations | 9.33 |
| NCCL / 其他       | 4.20 |
| **合计**          | **71.80** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1039 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1039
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
| 单 decode step 延时(= TPOT) | **49.975 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.983 ms |
| TPOT(decode 平均每 token) | 49.975 ms |
| tokens/s/gpu | 20790.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 33.698 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 35.621 ms |
| MFU(Σ sol_math / 每步实测) | 67.42% |
| MBU(Σ sol_mem / 每步实测)  | 71.27% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.47 |
| KV cache          | 40.80 |
| 激活 activations  | 9.33 |
| NCCL / 其他        | 4.20 |
| **合计**           | **71.80** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 32.088 | 64.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 13.129 | 26.3% | 8 |
| MoE 计算 | 3.349 | 6.7% | 8 |
| GEMM | 0.814 | 1.6% | 32 |
| Elementwise / Norm | 0.602 | 1.2% | 24 |
| **合计** | **49.983** | 100.0% | 80 |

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

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **17.767 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 17.768 ms |
| TPOT(decode 平均每 token) | 17.767 ms |
| tokens/s/gpu | 56.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.531 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.307 ms |
| MFU(Σ sol_math / 每步实测) | 14.25% |
| MBU(Σ sol_mem / 每步实测)  | 86.15% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 187.34 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.68** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.220 | 40.6% | 7 |
| Attention | 6.331 | 35.6% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.461 | 13.8% | 7 |
| GEMM | 1.755 | 9.9% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 21 |
| **合计** | **17.768** | 100.0% | 70 |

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


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **17.793 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 17.793 ms |
| TPOT(decode 平均每 token) | 17.793 ms |
| tokens/s/gpu | 56.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.557 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.307 ms |
| MFU(Σ sol_math / 每步实测) | 14.37% |
| MBU(Σ sol_mem / 每步实测)  | 86.03% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 187.34 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.68** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 7.220 | 40.6% | 7 |
| Attention | 6.331 | 35.6% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.486 | 14.0% | 7 |
| GEMM | 1.755 | 9.9% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 21 |
| **合计** | **17.793** | 100.0% | 70 |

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

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **26.342 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.343 ms |
| TPOT(decode 平均每 token) | 26.342 ms |
| tokens/s/gpu | 38.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.646 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.828 ms |
| MFU(Σ sol_math / 每步实测) | 10.04% |
| MBU(Σ sol_mem / 每步实测)  | 90.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 207.46 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **211.80** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13.255 | 50.3% | 7 |
| MoE 计算 | 8.503 | 32.3% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.515 | 9.5% | 7 |
| GEMM | 2.067 | 7.8% | 28 |
| Elementwise / Norm | 0.003 | 0.0% | 21 |
| **合计** | **26.343** | 100.0% | 70 |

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


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **13.143 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 13.144 ms |
| TPOT(decode 平均每 token) | 13.143 ms |
| tokens/s/gpu | 76.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.531 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.683 ms |
| MFU(Σ sol_math / 每步实测) | 19.26% |
| MBU(Σ sol_mem / 每步实测)  | 81.28% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 187.34 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.68** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 5.039 | 38.3% | 7 |
| Attention | 4.418 | 33.6% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.461 | 18.7% | 7 |
| GEMM | 1.225 | 9.3% | 28 |
| Elementwise / Norm | 0.001 | 0.0% | 21 |
| **合计** | **13.144** | 100.0% | 70 |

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


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **62.159 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 62.160 ms |
| TPOT(decode 平均每 token) | 62.159 ms |
| tokens/s/gpu | 16.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.102 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 59.350 ms |
| MFU(Σ sol_math / 每步实测) | 4.99% |
| MBU(Σ sol_mem / 每步实测)  | 95.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 187.34 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.68** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 27.994 | 45.0% | 7 |
| Attention | 24.546 | 39.5% | 7 |
| GEMM | 6.805 | 10.9% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.810 | 4.5% | 7 |
| Elementwise / Norm | 0.005 | 0.0% | 21 |
| **合计** | **62.160** | 100.0% | 70 |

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


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**9**
- **全局 batch**(DP=1 × per-DP):**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 44.640 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 22.40 |
| **tokens/s/gpu(单卡吞吐)** | **201.6** |
| tokens/s(整集群 / 单 decode worker) | 1612.9 |
| seq/s(请求速率) | 8.105 |
| seq/s/gpu | 1.0130 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 187.34 |
| KV cache         | 0.35 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **191.99** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=9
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
| 单 decode step 延时(= TPOT) | **44.640 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 44.640 ms |
| TPOT(decode 平均每 token) | 44.640 ms |
| tokens/s/gpu | 201.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.748 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 41.975 ms |
| MFU(Σ sol_math / 每步实测) | 12.88% |
| MBU(Σ sol_mem / 每步实测)  | 94.03% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 187.34 |
| KV cache          | 0.35 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.99** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 36.510 | 81.8% | 8 |
| Attention | 4.344 | 9.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.666 | 6.0% | 8 |
| GEMM | 1.113 | 2.5% | 32 |
| Elementwise / Norm | 0.008 | 0.0% | 24 |
| **合计** | **44.640** | 100.0% | 80 |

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


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**607**
- **全局 batch**(DP=1 × per-DP):**607**

### 在 max_bs=607 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.998 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **12140.5** |
| tokens/s(整集群 / 单 decode worker) | 97123.8 |
| seq/s(请求速率) | 488.059 |
| seq/s/gpu | 61.0070 |

### 在 max_bs=607 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 106.13 |
| KV cache         | 23.84 |
| 激活 activations | 5.45 |
| NCCL / 其他       | 4.20 |
| **合计**          | **139.62** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=607 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=607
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
| 单 decode step 延时(= TPOT) | **49.998 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 50.003 ms |
| TPOT(decode 平均每 token) | 49.998 ms |
| tokens/s/gpu | 12140.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 28.283 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 34.679 ms |
| MFU(Σ sol_math / 每步实测) | 56.56% |
| MBU(Σ sol_mem / 每步实测)  | 69.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 106.13 |
| KV cache          | 23.84 |
| 激活 activations  | 5.45 |
| NCCL / 其他        | 4.20 |
| **合计**           | **139.62** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 19.837 | 39.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 15.137 | 30.3% | 8 |
| MoE 计算 | 13.968 | 27.9% | 8 |
| GEMM | 0.709 | 1.4% | 32 |
| Elementwise / Norm | 0.352 | 0.7% | 24 |
| **合计** | **50.003** | 100.0% | 80 |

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


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **53.641 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 53.642 ms |
| TPOT(decode 平均每 token) | 53.641 ms |
| tokens/s/gpu | 18.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.982 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 50.872 ms |
| MFU(Σ sol_math / 每步实测) | 5.56% |
| MBU(Σ sol_mem / 每步实测)  | 94.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 187.34 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.68** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 23.995 | 44.7% | 7 |
| Attention | 21.040 | 39.2% | 7 |
| GEMM | 5.833 | 10.9% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.771 | 5.2% | 7 |
| Elementwise / Norm | 0.005 | 0.0% | 21 |
| **合计** | **53.642** | 100.0% | 70 |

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


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **53.641 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 53.642 ms |
| TPOT(decode 平均每 token) | 53.641 ms |
| tokens/s/gpu | 18.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.982 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 50.872 ms |
| MFU(Σ sol_math / 每步实测) | 5.56% |
| MBU(Σ sol_mem / 每步实测)  | 94.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 187.34 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.68** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 23.995 | 44.7% | 7 |
| Attention | 21.040 | 39.2% | 7 |
| GEMM | 5.833 | 10.9% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.771 | 5.2% | 7 |
| Elementwise / Norm | 0.005 | 0.0% | 21 |
| **合计** | **53.642** | 100.0% | 70 |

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


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **23.812 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.813 ms |
| TPOT(decode 平均每 token) | 23.812 ms |
| tokens/s/gpu | 42.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.763 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 21.180 ms |
| MFU(Σ sol_math / 每步实测) | 11.60% |
| MBU(Σ sol_mem / 每步实测)  | 88.94% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 106.13 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **110.47** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 11.782 | 49.5% | 7 |
| MoE 计算 | 7.558 | 31.7% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.633 | 11.1% | 7 |
| GEMM | 1.837 | 7.7% | 28 |
| Elementwise / Norm | 0.003 | 0.0% | 21 |
| **合计** | **23.813** | 100.0% | 70 |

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


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **30.998 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.999 ms |
| TPOT(decode 平均每 token) | 30.998 ms |
| tokens/s/gpu | 32.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.832 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.367 ms |
| MFU(Σ sol_math / 每步实测) | 9.14% |
| MBU(Σ sol_mem / 每步实测)  | 91.51% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 106.13 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **110.47** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 15.780 | 50.9% | 7 |
| MoE 计算 | 10.123 | 32.7% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.633 | 8.5% | 7 |
| GEMM | 2.461 | 7.9% | 28 |
| Elementwise / Norm | 0.003 | 0.0% | 21 |
| **合计** | **30.999** | 100.0% | 70 |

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


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **26.505 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.506 ms |
| TPOT(decode 平均每 token) | 26.505 ms |
| tokens/s/gpu | 37.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.748 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.873 ms |
| MFU(Σ sol_math / 每步实测) | 10.37% |
| MBU(Σ sol_mem / 每步实测)  | 90.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 106.13 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **110.47** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13.280 | 50.1% | 7 |
| MoE 计算 | 8.519 | 32.1% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.633 | 9.9% | 7 |
| GEMM | 2.071 | 7.8% | 28 |
| Elementwise / Norm | 0.003 | 0.0% | 21 |
| **合计** | **26.506** | 100.0% | 70 |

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


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `sol` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2763**
- **全局 batch**(DP=1 × per-DP):**2763**

### 在 max_bs=2763 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.997 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **55263.7** |
| tokens/s(整集群 / 单 decode worker) | 3536875.9 |
| seq/s(请求速率) | 17773.246 |
| seq/s/gpu | 277.7070 |

### 在 max_bs=2763 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.47 |
| KV cache         | 108.50 |
| 激活 activations | 24.82 |
| NCCL / 其他       | 4.20 |
| **合计**          | **154.99** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2763 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=1000, OSL=200, BS=2763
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
| 单 decode step 延时(= TPOT) | **49.997 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 50.004 ms |
| TPOT(decode 平均每 token) | 49.997 ms |
| tokens/s/gpu | 55263.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 32.439 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 31.589 ms |
| MFU(Σ sol_math / 每步实测) | 64.87% |
| MBU(Σ sol_mem / 每步实测)  | 63.17% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.47 |
| KV cache          | 108.50 |
| 激活 activations  | 24.82 |
| NCCL / 其他        | 4.20 |
| **合计**           | **154.99** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 29.447 | 58.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 16.653 | 33.3% | 8 |
| MoE 计算 | 2.672 | 5.3% | 8 |
| GEMM | 0.649 | 1.3% | 32 |
| Elementwise / Norm | 0.582 | 1.2% | 24 |
| **合计** | **50.004** | 100.0% | 80 |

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
| **local batch(per-DP)** | **1** | **1** | **82** | **82** | **527** | **551** | **1** | **1** | **1** | **1** | **1** | **3** | **62** | **1** | **1** | **1** | **1** | **1** | **1506** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 8 | 656 | 656 | 33728 | 35264 | 8 | 8 | 4 | 8 | 8 | 24 | 496 | 8 | 8 | 8 | 8 | 8 | 96384 | — |
| 单 decode step 延时(= TPOT) | 30.441 ms | 30.441 ms | 49.943 ms | 49.943 ms | 49.931 ms | 49.995 ms | 35.799 ms | 35.850 ms | 49.398 ms | 26.951 ms | 120.465 ms | 48.075 ms | 49.990 ms | 104.163 ms | 104.163 ms | 44.881 ms | 57.782 ms | 49.714 ms | 49.987 ms | h20_96gb=1.00×, b200_sxm=1.64×, b300_sxm=1.64×, gb200=1.64×, gb300=1.64×, h100_sxm=1.18×, h800_sxm=1.18×, ascend_950pr=1.62×, h200_sxm=0.89×, l20=3.96×, mi308x=1.58×, mi355x=1.64×, rtx4090=3.42×, rtx4090_48gb=3.42×, rtx5090=1.47×, rtx_pro_5000=1.90×, rtx_pro_6000=1.63×, vera_rubin=1.64×  (越低越好) |
| tokens/s/gpu | 32.851 | 32.851 | 1641.873 | 1641.873 | 10554.552 | 11021.094 | 27.934 | 27.894 | 20.244 | 37.104 | 8.301 | 62.402 | 1240.243 | 9.600 | 9.600 | 22.281 | 17.306 | 20.115 | 30128.083 | h20_96gb=1.00×, b200_sxm=49.98×, b300_sxm=49.98×, gb200=321.29×, gb300=335.49×, h100_sxm=0.85×, h800_sxm=0.85×, ascend_950pr=0.62×, h200_sxm=1.13×, l20=0.25×, mi308x=1.90×, mi355x=37.75×, rtx4090=0.29×, rtx4090_48gb=0.29×, rtx5090=0.68×, rtx_pro_5000=0.53×, rtx_pro_6000=0.61×, vera_rubin=917.11×  (越高越好) |
| Σ sol_math(SDK 口径) | 2.931 ms | 2.931 ms | 5.270 ms | 5.098 ms | 19.351 ms | 19.017 ms | 2.531 ms | 2.557 ms | 2.646 ms | 2.531 ms | 3.102 ms | 3.543 ms | 5.080 ms | 2.982 ms | 2.982 ms | 2.763 ms | 2.832 ms | 2.748 ms | 18.791 ms | h20_96gb=1.00×, b200_sxm=1.80×, b300_sxm=1.74×, gb200=6.60×, gb300=6.49×, h100_sxm=0.86×, h800_sxm=0.87×, ascend_950pr=0.90×, h200_sxm=0.86×, l20=1.06×, mi308x=1.21×, mi355x=1.73×, rtx4090=1.02×, rtx4090_48gb=1.02×, rtx5090=0.94×, rtx_pro_5000=0.97×, rtx_pro_6000=0.94×, vera_rubin=6.41×  (越低越好) |
| Σ sol_mem(SDK 口径) | 12.507 ms | 12.507 ms | 19.073 ms | 19.073 ms | 20.401 ms | 21.115 ms | 15.307 ms | 15.307 ms | 23.828 ms | 10.683 ms | 59.350 ms | 18.890 ms | 18.479 ms | 50.872 ms | 50.872 ms | 21.180 ms | 28.367 ms | 23.873 ms | 18.001 ms | h20_96gb=1.00×, b200_sxm=1.53×, b300_sxm=1.53×, gb200=1.63×, gb300=1.69×, h100_sxm=1.22×, h800_sxm=1.22×, ascend_950pr=1.91×, h200_sxm=0.85×, l20=4.75×, mi308x=1.51×, mi355x=1.48×, rtx4090=4.07×, rtx4090_48gb=4.07×, rtx5090=1.69×, rtx_pro_5000=2.27×, rtx_pro_6000=1.91×, vera_rubin=1.44×  (越低越好) |
| MFU | 9.63 % | 9.63 % | 10.55 % | 10.21 % | 38.75 % | 38.03 % | 7.07 % | 7.13 % | 5.36 % | 9.39 % | 2.57 % | 7.37 % | 10.16 % | 2.86 % | 2.86 % | 6.16 % | 4.90 % | 5.53 % | 37.59 % | h20_96gb=1.00×, b200_sxm=1.10×, b300_sxm=1.06×, gb200=4.02×, gb300=3.95×, h100_sxm=0.73×, h800_sxm=0.74×, ascend_950pr=0.56×, h200_sxm=0.98×, l20=0.27×, mi308x=0.77×, mi355x=1.06×, rtx4090=0.30×, rtx4090_48gb=0.30×, rtx5090=0.64×, rtx_pro_5000=0.51×, rtx_pro_6000=0.57×, vera_rubin=3.90×  (越高越好) |
| MBU | 41.09 % | 41.09 % | 38.19 % | 38.19 % | 40.85 % | 42.23 % | 42.76 % | 42.70 % | 48.23 % | 39.64 % | 49.27 % | 39.29 % | 36.96 % | 48.84 % | 48.84 % | 47.19 % | 49.09 % | 48.02 % | 36.01 % | h20_96gb=1.00×, b200_sxm=0.93×, b300_sxm=0.93×, gb200=0.99×, gb300=1.03×, h100_sxm=1.04×, h800_sxm=1.04×, ascend_950pr=1.17×, h200_sxm=0.96×, l20=1.20×, mi308x=0.96×, mi355x=0.90×, rtx4090=1.19×, rtx4090_48gb=1.19×, rtx5090=1.15×, rtx_pro_5000=1.19×, rtx_pro_6000=1.17×, vera_rubin=0.88×  (越高越好) |
| 显存合计 / 容量 | 191.7 / 141 GiB (❌ OOM) | 191.7 / 96 GiB (❌ OOM) | 114.3 / 180 GiB (✅) | 114.3 / 288 GiB (✅) | 47.1 / 185 GiB (✅) | 48.3 / 278 GiB (✅) | 191.7 / 80 GiB (❌ OOM) | 191.7 / 80 GiB (❌ OOM) | 211.8 / 128 GiB (❌ OOM) | 191.7 / 141 GiB (❌ OOM) | 191.7 / 48 GiB (❌ OOM) | 191.8 / 192 GiB (✅) | 113.3 / 288 GiB (✅) | 191.7 / 24 GiB (❌ OOM) | 191.7 / 48 GiB (❌ OOM) | 110.5 / 32 GiB (❌ OOM) | 110.5 / 72 GiB (❌ OOM) | 110.5 / 96 GiB (❌ OOM) | 94.3 / 288 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | — | — | max_bs=82  TPOT=49.94ms  tok/s/gpu=1641.9 | max_bs=82  TPOT=49.94ms  tok/s/gpu=1641.9 | max_bs=527  TPOT=49.93ms  tok/s/gpu=10554.6 | max_bs=551  TPOT=49.99ms  tok/s/gpu=11021.1 | — | — | — | — | — | — | max_bs=3  TPOT=48.08ms  tok/s/gpu=62.4 | max_bs=62  TPOT=49.99ms  tok/s/gpu=1240.2 | — | — | — | — | — | — | — | — | — | — | — | max_bs=1506  TPOT=49.99ms  tok/s/gpu=30128.1 |

## 大类耗时对比

| 算子大类 | h20 | h20_96gb | b200_sxm | b300_sxm | gb200 | gb300 | h100_sxm | h800_sxm | ascend_950pr | h200_sxm | l20 | mi308x | mi355x | rtx4090 | rtx4090_48gb | rtx5090 | rtx_pro_5000 | rtx_pro_6000 | vera_rubin | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MoE 计算 | 14.748 ms | 14.748 ms | 34.125 ms | 34.125 ms | 6.371 ms | 5.085 ms | 18.050 ms | 18.050 ms | 21.258 ms | 12.597 ms | 69.985 ms | 34.226 ms | 34.094 ms | 59.987 ms | 59.987 ms | 18.896 ms | 25.307 ms | 21.298 ms | 3.641 ms | 0.000 ms | 1.00× |
| Attention | 7.390 ms | 7.390 ms | 7.069 ms | 7.069 ms | 25.097 ms | 26.069 ms | 9.044 ms | 9.044 ms | 18.936 ms | 6.312 ms | 35.066 ms | 5.838 ms | 6.258 ms | 30.057 ms | 30.057 ms | 16.832 ms | 22.542 ms | 18.971 ms | 23.549 ms | 0.000 ms | 1.00× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.921 ms | 4.921 ms | 6.567 ms | 6.567 ms | 15.724 ms | 16.218 ms | 4.921 ms | 4.973 ms | 5.030 ms | 4.921 ms | 5.621 ms | 5.031 ms | 7.474 ms | 5.541 ms | 5.541 ms | 5.266 ms | 5.266 ms | 5.266 ms | 20.374 ms | 0.000 ms | 1.00× |
| GEMM | 3.012 ms | 3.012 ms | 1.755 ms | 1.755 ms | 1.994 ms | 1.861 ms | 3.414 ms | 3.414 ms | 3.804 ms | 2.751 ms | 9.421 ms | 2.608 ms | 1.750 ms | 8.206 ms | 8.206 ms | 3.517 ms | 4.296 ms | 3.808 ms | 1.663 ms | 0.000 ms | 1.00× |
| Elementwise / Norm | 0.370 ms | 0.370 ms | 0.428 ms | 0.428 ms | 0.751 ms | 0.768 ms | 0.371 ms | 0.371 ms | 0.373 ms | 0.370 ms | 0.376 ms | 0.372 ms | 0.414 ms | 0.375 ms | 0.375 ms | 0.372 ms | 0.373 ms | 0.373 ms | 0.766 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **32.9**,`h20_96gb` = **32.9**,后者高 **1.00×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `h20_96gb` ms(占比) |
|---|---|---|
| MoE 计算 | 14.748  (48.4%) | 14.748  (48.4%) |
| Attention | 7.390  (24.3%) | 7.390  (24.3%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.921  (16.2%) | 4.921  (16.2%) |
| GEMM | 3.012  (9.9%) | 3.012  (9.9%) |
| Elementwise / Norm | 0.370  (1.2%) | 0.370  (1.2%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **14.75 ms**,占 48%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 14.75 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **7.39 ms**,占 24%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`h20_96gb` = 4.100e+12(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 mem_bw,这段延时会降到 ≈ 7.39 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **4.92 ms**,占 16%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`h20_96gb` = 2.960e+14(差 **1.00×**)。  若 `h20` 拥有 `h20_96gb` 的 tc_flops,这段延时会降到 ≈ 4.92 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **30.441 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.442 ms |
| TPOT(decode 平均每 token) | 30.441 ms |
| tokens/s/gpu | 32.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.931 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.507 ms |
| MFU(Σ sol_math / 每步实测) | 9.63% |
| MBU(Σ sol_mem / 每步实测)  | 41.09% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 187.34 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.68** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 14.748 | 48.4% | 7 |
| Attention | 7.390 | 24.3% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.921 | 16.2% | 7 |
| GEMM | 3.012 | 9.9% | 28 |
| Elementwise / Norm | 0.370 | 1.2% | 21 |
| **合计** | **30.442** | 100.0% | 70 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00116383` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0046351` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00149573` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |


# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20_96gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **30.441 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.442 ms |
| TPOT(decode 平均每 token) | 30.441 ms |
| tokens/s/gpu | 32.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.931 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.507 ms |
| MFU(Σ sol_math / 每步实测) | 9.63% |
| MBU(Σ sol_mem / 每步实测)  | 41.09% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 187.34 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.68** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 14.748 | 48.4% | 7 |
| Attention | 7.390 | 24.3% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.921 | 16.2% | 7 |
| GEMM | 3.012 | 9.9% | 28 |
| Elementwise / Norm | 0.370 | 1.2% | 21 |
| **合计** | **30.442** | 100.0% | 70 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00116383` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0046351` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00149573` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**82**
- **全局 batch**(DP=1 × per-DP):**82**

### 在 max_bs=82 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.943 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.02 |
| **tokens/s/gpu(单卡吞吐)** | **1641.9** |
| tokens/s(整集群 / 单 decode worker) | 13135.0 |
| seq/s(请求速率) | 66.005 |
| seq/s/gpu | 8.2510 |

### 在 max_bs=82 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 106.13 |
| KV cache         | 3.22 |
| 激活 activations | 0.74 |
| NCCL / 其他       | 4.20 |
| **合计**          | **114.29** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=82 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=82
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
| 单 decode step 延时(= TPOT) | **49.943 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.944 ms |
| TPOT(decode 平均每 token) | 49.943 ms |
| tokens/s/gpu | 1641.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.270 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 19.073 ms |
| MFU(Σ sol_math / 每步实测) | 10.55% |
| MBU(Σ sol_mem / 每步实测)  | 38.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 106.13 |
| KV cache          | 3.22 |
| 激活 activations  | 0.74 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.29** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 34.125 | 68.3% | 8 |
| Attention | 7.069 | 14.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.567 | 13.1% | 8 |
| GEMM | 1.755 | 3.5% | 32 |
| Elementwise / Norm | 0.428 | 0.9% | 24 |
| **合计** | **49.944** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0461554` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.157382` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0583803` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**82**
- **全局 batch**(DP=1 × per-DP):**82**

### 在 max_bs=82 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.943 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.02 |
| **tokens/s/gpu(单卡吞吐)** | **1641.9** |
| tokens/s(整集群 / 单 decode worker) | 13135.0 |
| seq/s(请求速率) | 66.005 |
| seq/s/gpu | 8.2510 |

### 在 max_bs=82 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 106.13 |
| KV cache         | 3.22 |
| 激活 activations | 0.74 |
| NCCL / 其他       | 4.20 |
| **合计**          | **114.29** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=82 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=82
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
| 单 decode step 延时(= TPOT) | **49.943 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.944 ms |
| TPOT(decode 平均每 token) | 49.943 ms |
| tokens/s/gpu | 1641.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.098 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 19.073 ms |
| MFU(Σ sol_math / 每步实测) | 10.21% |
| MBU(Σ sol_mem / 每步实测)  | 38.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 106.13 |
| KV cache          | 3.22 |
| 激活 activations  | 0.74 |
| NCCL / 其他        | 4.20 |
| **合计**           | **114.29** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 34.125 | 68.3% | 8 |
| Attention | 7.069 | 14.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.567 | 13.1% | 8 |
| GEMM | 1.755 | 3.5% | 32 |
| Elementwise / Norm | 0.428 | 0.9% | 24 |
| **合计** | **49.944** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0461554` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.157382` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0583803` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**527**
- **全局 batch**(DP=1 × per-DP):**527**

### 在 max_bs=527 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.931 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.03 |
| **tokens/s/gpu(单卡吞吐)** | **10554.6** |
| tokens/s(整集群 / 单 decode worker) | 675491.3 |
| seq/s(请求速率) | 3394.429 |
| seq/s/gpu | 53.0380 |

### 在 max_bs=527 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.47 |
| KV cache         | 20.69 |
| 激活 activations | 4.73 |
| NCCL / 其他       | 4.20 |
| **合计**          | **47.10** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=527 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=1000, OSL=200, BS=527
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
| 单 decode step 延时(= TPOT) | **49.931 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.937 ms |
| TPOT(decode 平均每 token) | 49.931 ms |
| tokens/s/gpu | 10554.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 19.351 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 20.401 ms |
| MFU(Σ sol_math / 每步实测) | 38.75% |
| MBU(Σ sol_mem / 每步实测)  | 40.85% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.47 |
| KV cache          | 20.69 |
| 激活 activations  | 4.73 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.10** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 25.097 | 50.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 15.724 | 31.5% | 8 |
| MoE 计算 | 6.371 | 12.8% | 8 |
| GEMM | 1.994 | 4.0% | 32 |
| Elementwise / Norm | 0.751 | 1.5% | 24 |
| **合计** | **49.937** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.225903` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.489196` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.268763` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |


# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**551**
- **全局 batch**(DP=1 × per-DP):**551**

### 在 max_bs=551 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.995 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **11021.1** |
| tokens/s(整集群 / 单 decode worker) | 705350.0 |
| seq/s(请求速率) | 3544.473 |
| seq/s/gpu | 55.3820 |

### 在 max_bs=551 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.47 |
| KV cache         | 21.64 |
| 激活 activations | 4.95 |
| NCCL / 其他       | 4.20 |
| **合计**          | **48.26** / 277.5 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=551 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb300`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=1000, OSL=200, BS=551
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
| 单 decode step 延时(= TPOT) | **49.995 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 50.001 ms |
| TPOT(decode 平均每 token) | 49.995 ms |
| tokens/s/gpu | 11021.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 19.017 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 21.115 ms |
| MFU(Σ sol_math / 每步实测) | 38.03% |
| MBU(Σ sol_mem / 每步实测)  | 42.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.47 |
| KV cache          | 21.64 |
| 激活 activations  | 4.95 |
| NCCL / 其他        | 4.20 |
| **合计**           | **48.26** / 277.5  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 26.069 | 52.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 16.218 | 32.4% | 8 |
| MoE 计算 | 5.085 | 10.2% | 8 |
| GEMM | 1.861 | 3.7% | 32 |
| Elementwise / Norm | 0.768 | 1.5% | 24 |
| **合计** | **50.001** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.233192` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.497617` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.276769` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |


# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h100_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **35.799 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 35.799 ms |
| TPOT(decode 平均每 token) | 35.799 ms |
| tokens/s/gpu | 27.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.531 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.307 ms |
| MFU(Σ sol_math / 每步实测) | 7.07% |
| MBU(Σ sol_mem / 每步实测)  | 42.76% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 187.34 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.68** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 18.050 | 50.4% | 7 |
| Attention | 9.044 | 25.3% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.921 | 13.7% | 7 |
| GEMM | 3.414 | 9.5% | 28 |
| Elementwise / Norm | 0.371 | 1.0% | 21 |
| **合计** | **35.799** | 100.0% | 70 |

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
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00182983` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |


# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h800_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **35.850 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 35.851 ms |
| TPOT(decode 平均每 token) | 35.850 ms |
| tokens/s/gpu | 27.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.557 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 15.307 ms |
| MFU(Σ sol_math / 每步实测) | 7.13% |
| MBU(Σ sol_mem / 每步实测)  | 42.70% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 187.34 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.68** / 80.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 18.050 | 50.3% | 7 |
| Attention | 9.044 | 25.2% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.973 | 13.9% | 7 |
| GEMM | 3.414 | 9.5% | 28 |
| Elementwise / Norm | 0.371 | 1.0% | 21 |
| **合计** | **35.851** | 100.0% | 70 |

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
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00182983` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |


# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`ascend_950pr`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=4, EP=4, MoE-TP=1, PP=1  → 单 worker 用 **4 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **49.398 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.400 ms |
| TPOT(decode 平均每 token) | 49.398 ms |
| tokens/s/gpu | 20.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.646 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.828 ms |
| MFU(Σ sol_math / 每步实测) | 5.36% |
| MBU(Σ sol_mem / 每步实测)  | 48.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 207.46 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **211.80** / 128.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 21.258 | 43.0% | 7 |
| Attention | 18.936 | 38.3% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.030 | 10.2% | 7 |
| GEMM | 3.804 | 7.7% | 28 |
| Elementwise / Norm | 0.373 | 0.8% | 21 |
| **合计** | **49.400** | 100.0% | 70 |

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
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00382166` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |


# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **26.951 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 26.952 ms |
| TPOT(decode 平均每 token) | 26.951 ms |
| tokens/s/gpu | 37.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.531 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.683 ms |
| MFU(Σ sol_math / 每步实测) | 9.39% |
| MBU(Σ sol_mem / 每步实测)  | 39.64% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 187.34 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.68** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 12.597 | 46.7% | 7 |
| Attention | 6.312 | 23.4% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.921 | 18.3% | 7 |
| GEMM | 2.751 | 10.2% | 28 |
| Elementwise / Norm | 0.370 | 1.4% | 21 |
| **合计** | **26.952** | 100.0% | 70 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.000994318` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0039625` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00127796` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |


# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`l20`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **120.465 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 120.468 ms |
| TPOT(decode 平均每 token) | 120.465 ms |
| tokens/s/gpu | 8.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.102 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 59.350 ms |
| MFU(Σ sol_math / 每步实测) | 2.57% |
| MBU(Σ sol_mem / 每步实测)  | 49.27% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 187.34 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.68** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 69.985 | 58.1% | 7 |
| Attention | 35.066 | 29.1% | 7 |
| GEMM | 9.421 | 7.8% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.621 | 4.7% | 7 |
| Elementwise / Norm | 0.376 | 0.3% | 21 |
| **合计** | **120.468** | 100.0% | 70 |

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
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00704846` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |


# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**3**
- **全局 batch**(DP=1 × per-DP):**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 48.075 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.80 |
| **tokens/s/gpu(单卡吞吐)** | **62.4** |
| tokens/s(整集群 / 单 decode worker) | 499.2 |
| seq/s(请求速率) | 2.509 |
| seq/s/gpu | 0.3140 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 187.34 |
| KV cache         | 0.12 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **191.76** / 192.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi308x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=3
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
| 单 decode step 延时(= TPOT) | **48.075 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 48.076 ms |
| TPOT(decode 平均每 token) | 48.075 ms |
| tokens/s/gpu | 62.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.543 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 18.890 ms |
| MFU(Σ sol_math / 每步实测) | 7.37% |
| MBU(Σ sol_mem / 每步实测)  | 39.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 187.34 |
| KV cache          | 0.12 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.76** / 192.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 34.226 | 71.2% | 8 |
| Attention | 5.838 | 12.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.031 | 10.5% | 8 |
| GEMM | 2.608 | 5.4% | 32 |
| Elementwise / Norm | 0.372 | 0.8% | 24 |
| **合计** | **48.076** | 100.0% | 80 |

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
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00346268` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |


# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**62**
- **全局 batch**(DP=1 × per-DP):**62**

### 在 max_bs=62 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.990 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **1240.2** |
| tokens/s(整集群 / 单 decode worker) | 9921.9 |
| seq/s(请求速率) | 49.859 |
| seq/s/gpu | 6.2320 |

### 在 max_bs=62 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 106.13 |
| KV cache         | 2.43 |
| 激活 activations | 0.56 |
| NCCL / 其他       | 4.20 |
| **合计**          | **113.33** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=62 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`mi355x`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=62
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
| 单 decode step 延时(= TPOT) | **49.990 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.991 ms |
| TPOT(decode 平均每 token) | 49.990 ms |
| tokens/s/gpu | 1240.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5.080 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 18.479 ms |
| MFU(Σ sol_math / 每步实测) | 10.16% |
| MBU(Σ sol_mem / 每步实测)  | 36.96% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 106.13 |
| KV cache          | 2.43 |
| 激活 activations  | 0.56 |
| NCCL / 其他        | 4.20 |
| **合计**           | **113.33** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 34.094 | 68.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.474 | 15.0% | 8 |
| Attention | 6.258 | 12.5% | 8 |
| GEMM | 1.750 | 3.5% | 32 |
| Elementwise / Norm | 0.414 | 0.8% | 24 |
| **合计** | **49.991** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0353961` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.124993` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0449411` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |


# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **104.163 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 104.165 ms |
| TPOT(decode 平均每 token) | 104.163 ms |
| tokens/s/gpu | 9.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.982 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 50.872 ms |
| MFU(Σ sol_math / 每步实测) | 2.86% |
| MBU(Σ sol_mem / 每步实测)  | 48.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 187.34 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.68** / 24.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 59.987 | 57.6% | 7 |
| Attention | 30.057 | 28.9% | 7 |
| GEMM | 8.206 | 7.9% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.541 | 5.3% | 7 |
| Elementwise / Norm | 0.375 | 0.4% | 21 |
| **合计** | **104.165** | 100.0% | 70 |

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
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00604915` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |


# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx4090_48gb`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **104.163 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 104.165 ms |
| TPOT(decode 平均每 token) | 104.163 ms |
| tokens/s/gpu | 9.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.982 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 50.872 ms |
| MFU(Σ sol_math / 每步实测) | 2.86% |
| MBU(Σ sol_mem / 每步实测)  | 48.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 187.34 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **191.68** / 48.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 59.987 | 57.6% | 7 |
| Attention | 30.057 | 28.9% | 7 |
| GEMM | 8.206 | 7.9% | 28 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.541 | 5.3% | 7 |
| Elementwise / Norm | 0.375 | 0.4% | 21 |
| **合计** | **104.165** | 100.0% | 70 |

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
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00604915` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |


# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx5090`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **44.881 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 44.882 ms |
| TPOT(decode 平均每 token) | 44.881 ms |
| tokens/s/gpu | 22.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.763 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 21.180 ms |
| MFU(Σ sol_math / 每步实测) | 6.16% |
| MBU(Σ sol_mem / 每步实测)  | 47.19% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 106.13 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **110.47** / 32.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 18.896 | 42.1% | 7 |
| Attention | 16.832 | 37.5% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.266 | 11.7% | 7 |
| GEMM | 3.517 | 7.8% | 28 |
| Elementwise / Norm | 0.372 | 0.8% | 21 |
| **合计** | **44.882** | 100.0% | 70 |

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
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00339883` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |


# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_5000`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **57.782 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 57.784 ms |
| TPOT(decode 平均每 token) | 57.782 ms |
| tokens/s/gpu | 17.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.832 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.367 ms |
| MFU(Σ sol_math / 每步实测) | 4.90% |
| MBU(Σ sol_mem / 每步实测)  | 49.09% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 106.13 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **110.47** / 72.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 25.307 | 43.8% | 7 |
| Attention | 22.542 | 39.0% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.266 | 9.1% | 7 |
| GEMM | 4.296 | 7.4% | 28 |
| Elementwise / Norm | 0.373 | 0.6% | 21 |
| **合计** | **57.784** | 100.0% | 70 |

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
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00454545` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |


# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`rtx_pro_6000`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1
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
| 单 decode step 延时(= TPOT) | **49.714 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.716 ms |
| TPOT(decode 平均每 token) | 49.714 ms |
| tokens/s/gpu | 20.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.748 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.873 ms |
| MFU(Σ sol_math / 每步实测) | 5.53% |
| MBU(Σ sol_mem / 每步实测)  | 48.02% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 106.13 |
| KV cache          | 0.04 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **110.47** / 96.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 21.298 | 42.8% | 7 |
| Attention | 18.971 | 38.2% | 7 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.266 | 10.6% | 7 |
| GEMM | 3.808 | 7.7% | 28 |
| Elementwise / Norm | 0.373 | 0.7% | 21 |
| **合计** | **49.716** | 100.0% | 70 |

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
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0038288` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |


# 系统 `ppu_zw610` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810` 详细拆解

> 不支持 FP8

# 系统 `ppu_zw810e` 详细拆解

> 不支持 FP8

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `empirical` / ISL=1000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1506**
- **全局 batch**(DP=1 × per-DP):**1506**

### 在 max_bs=1506 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.987 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.00 |
| **tokens/s/gpu(单卡吞吐)** | **30128.1** |
| tokens/s(整集群 / 单 decode worker) | 1928197.3 |
| seq/s(请求速率) | 9689.434 |
| seq/s/gpu | 151.3970 |

### 在 max_bs=1506 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 17.47 |
| KV cache         | 59.14 |
| 激活 activations | 13.53 |
| NCCL / 其他       | 4.20 |
| **合计**          | **94.34** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1506 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`vera_rubin`
- **模型**:`deepseek-ai/DeepSeek-V4`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=1000, OSL=200, BS=1506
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
| 单 decode step 延时(= TPOT) | **49.987 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.993 ms |
| TPOT(decode 平均每 token) | 49.987 ms |
| tokens/s/gpu | 30128.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 18.791 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 18.001 ms |
| MFU(Σ sol_math / 每步实测) | 37.59% |
| MBU(Σ sol_mem / 每步实测)  | 36.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 17.47 |
| KV cache          | 59.14 |
| 激活 activations  | 13.53 |
| NCCL / 其他        | 4.20 |
| **合计**           | **94.34** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 23.549 | 47.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 20.374 | 40.8% | 8 |
| MoE 计算 | 3.641 | 7.3% | 8 |
| GEMM | 1.663 | 3.3% | 32 |
| Elementwise / Norm | 0.766 | 1.5% | 24 |
| **合计** | **49.993** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.232182` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.496465` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.275661` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |

