# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system h20 b300_sxm ppu_m890p ppu_m890l ppu_m530 --model Qwen/Qwen3.5-35B-A3B --best-parallel --wordy --quant best --db-mode sol empirical --tpot-slo 50 --isl 4000 32000 64000 --osl 200 --report results/llm-decode-Qwen3.5-35B-A3B.md
```
# 紧凑汇总

> **模型**:Qwen/Qwen3.5-35B-A3B  **量化**:`nvfp4`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 1/8/8 | 1740 | **55187** | 24.7% | 3.16x | 227 | **16220** | 18.9% | 2.33x | 113 | **8928** | 17.8% | 2.22x |
| `ppu_m530` | `SOL` | 1/64/64 | 354 | **15385** | 32.1% | 0.88x | 46 | **4429** | 26.8% | 0.64x | 23 | **2401** | 25.4% | 0.60x |
| `ppu_m890l` | `SOL` | 1/64/64 | 554 | **22833** | 28.7% | 1.31x | 72 | **6626** | 25.1% | 0.95x | 36 | **3594** | 24.1% | 0.89x |
| `ppu_m890p` | `SOL` | 1/64/64 | 853 | **23625** | 26.1% | 1.35x | 111 | **7132** | 20.8% | 1.02x | 55 | **3893** | 19.5% | 0.97x |
| `h20` | `SOL` | 1/8/8 | 809 | **17485** | 57.4% | 1.00x | 105 | **6975** | 43.0% | 1.00x | 52 | **4026** | 38.2% | 1.00x |
| `ppu_m890p` | `EMPIRICAL` | 1/64/64 | 853 | **18697** | 20.6% | 1.41x | 111 | **5063** | 14.7% | 1.04x | 55 | **2713** | 13.6% | 0.99x |
| `b300_sxm` | `EMPIRICAL` | 1/8/8 | 1740 | **41474** | 18.6% | 3.13x | 227 | **11222** | 13.0% | 2.30x | 113 | **6085** | 12.1% | 2.21x |
| `ppu_m890l` | `EMPIRICAL` | 1/64/64 | 554 | **17523** | 22.0% | 1.32x | 72 | **4457** | 16.9% | 0.92x | 36 | **2370** | 15.9% | 0.86x |
| `ppu_m530` | `EMPIRICAL` | 1/64/64 | 354 | **11555** | 24.1% | 0.87x | 46 | **2943** | 17.8% | 0.60x | 23 | **1567** | 16.6% | 0.57x |
| `h20` | `EMPIRICAL` | 1/8/8 | 662 | **13253** | 44.1% | 1.00x | 105 | **4869** | 30.0% | 1.00x | 52 | **2752** | 26.1% | 1.00x |

# 执行总结 (decode)

> **模型**:Qwen/Qwen3.5-35B-A3B  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`nvfp4` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TPOT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TPOT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TPOT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 1740 | 31.5 ms | **55187** | 227 | 14.0 ms | **16220** | 113 | 12.7 ms | **8928** |
| `ppu_m530` | `SOL` | 354 | 23.0 ms | **15385** | 46 | 10.4 ms | **4429** | 23 | 9.6 ms | **2401** |
| `ppu_m890l` | `SOL` | 554 | 24.3 ms | **22833** | 72 | 10.9 ms | **6626** | 36 | 10.0 ms | **3594** |
| `ppu_m890p` | `SOL` | 853 | 36.1 ms | **23625** | 111 | 15.6 ms | **7132** | 55 | 14.1 ms | **3893** |
| `h20` | `SOL` | 809 | 46.3 ms | **17485** | 105 | 15.1 ms | **6975** | 52 | 12.9 ms | **4026** |
| `ppu_m890p` | `EMPIRICAL` | 853 | 45.6 ms | **18697** | 111 | 21.9 ms | **5063** | 55 | 20.3 ms | **2713** |
| `b300_sxm` | `EMPIRICAL` | 1740 | 42.0 ms | **41474** | 227 | 20.2 ms | **11222** | 113 | 18.6 ms | **6085** |
| `ppu_m890l` | `EMPIRICAL` | 554 | 31.6 ms | **17523** | 72 | 16.2 ms | **4457** | 36 | 15.2 ms | **2370** |
| `ppu_m530` | `EMPIRICAL` | 354 | 30.6 ms | **11555** | 46 | 15.6 ms | **2943** | 23 | 14.7 ms | **1567** |
| `h20` | `EMPIRICAL` | 662 | 50.0 ms | **13253** | 105 | 21.6 ms | **4869** | 52 | 18.9 ms | **2752** |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 24.7% | 78.5% | 19% | 18.9% | 84.4% | 16% | 17.8% | 85.1% | 15% |
| `ppu_m530` | `SOL` | 32.1% | 75.3% | 16% | 26.8% | 82.0% | 18% | 25.4% | 81.9% | 18% |
| `ppu_m890l` | `SOL` | 28.7% | 77.4% | 13% | 25.1% | 83.4% | 17% | 24.1% | 83.0% | 17% |
| `ppu_m890p` | `SOL` | 26.1% | 79.2% | 11% | 20.8% | 87.5% | 12% | 19.5% | 87.5% | 12% |
| `h20` | `SOL` | 57.4% | 51.5% | 12% | 43.0% | 78.5% | 14% | 38.2% | 83.7% | 14% |
| `ppu_m890p` | `EMPIRICAL` | 20.6% | 62.6% | 18% | 14.7% | 62.2% | 18% | 13.6% | 61.0% | 17% |
| `b300_sxm` | `EMPIRICAL` | 18.6% | 59.0% | 29% | 13.0% | 58.4% | 22% | 12.1% | 58.0% | 20% |
| `ppu_m890l` | `EMPIRICAL` | 22.0% | 59.4% | 20% | 16.9% | 56.1% | 22% | 15.9% | 54.7% | 22% |
| `ppu_m530` | `EMPIRICAL` | 24.1% | 56.5% | 24% | 17.8% | 54.5% | 24% | 16.6% | 53.4% | 24% |
| `h20` | `EMPIRICAL` | 44.1% | 39.6% | 20% | 30.0% | 54.8% | 20% | 26.1% | 57.2% | 20% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TPOT ms | `b300_sxm` (SOL) tok/s/gpu | `ppu_m530` (SOL) BS | `ppu_m530` (SOL) TPOT ms | `ppu_m530` (SOL) tok/s/gpu | `ppu_m890l` (SOL) BS | `ppu_m890l` (SOL) TPOT ms | `ppu_m890l` (SOL) tok/s/gpu | `ppu_m890p` (SOL) BS | `ppu_m890p` (SOL) TPOT ms | `ppu_m890p` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TPOT ms | `h20` (SOL) tok/s/gpu | `ppu_m890p` (EMPIRICAL) BS | `ppu_m890p` (EMPIRICAL) TPOT ms | `ppu_m890p` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TPOT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `ppu_m890l` (EMPIRICAL) BS | `ppu_m890l` (EMPIRICAL) TPOT ms | `ppu_m890l` (EMPIRICAL) tok/s/gpu | `ppu_m530` (EMPIRICAL) BS | `ppu_m530` (EMPIRICAL) TPOT ms | `ppu_m530` (EMPIRICAL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TPOT ms | `h20` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 1740 | 31.5 | **55187** | 354 | 23.0 | **15385** | 554 | 24.3 | **22833** | 853 | 36.1 | **23625** | 809 | 46.3 | **17485** | 853 | 45.6 | **18697** | 1740 | 42.0 | **41474** | 554 | 31.6 | **17523** | 354 | 30.6 | **11555** | 662 | 50.0 | **13253** |
| 32000 | 227 | 14.0 | **16220** | 46 | 10.4 | **4429** | 72 | 10.9 | **6626** | 111 | 15.6 | **7132** | 105 | 15.1 | **6975** | 111 | 21.9 | **5063** | 227 | 20.2 | **11222** | 72 | 16.2 | **4457** | 46 | 15.6 | **2943** | 105 | 21.6 | **4869** |
| 64000 | 113 | 12.7 | **8928** | 23 | 9.6 | **2401** | 36 | 10.0 | **3594** | 55 | 14.1 | **3893** | 52 | 12.9 | **4026** | 55 | 20.3 | **2713** | 113 | 18.6 | **6085** | 36 | 15.2 | **2370** | 23 | 14.7 | **1567** | 52 | 18.9 | **2752** |
# 各 ISL 详细拆解

## ISL=4000, `b300_sxm` (SOL), BS=1740, TPOT=31.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 14.706 | 46.6% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=1740, s=None  → 单次 **0.4606 ms** × 30 层 = **13.818 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=1740, s=None  → 单次 **0.0160 ms** × 30 层 = **0.481 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, compute): GEMM 1740×14336×2048 (nvfp4)  → 单次 **0.0078 ms** × 30 层 = **0.234 ms**<br>`generation_gdn_norm` (query_mem_op, memory): mem-op 28,508,160B  → 单次 **0.0036 ms** × 30 层 = **0.107 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, compute): GEMM 1740×2048×4096 (nvfp4)  → 单次 **0.0022 ms** × 30 层 = **0.067 ms** |
| GDN MoE AlltoAll | 4.554 | 14.4% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1740·topk=8, H=2048, D+C=28,508,160+57,016,320B, intra on bw=900,000,000,000B/s  → 单次 **0.1518 ms** × 30 层 = **4.554 ms** |
| GDN MoE Compute | 0.378 | 1.2% | `generation_gdn_moe` (query_moe, memory): MoE tok=13920·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0126 ms** × 30 层 = **0.378 ms** |
| GDN Router + Norm | 0.141 | 0.4% | `generation_gdn_ffn_norm` (query_mem_op, memory): mem-op 28,508,160B  → 单次 **0.0036 ms** × 30 层 = **0.107 ms**<br>`generation_gdn_router_gemm` (query_gemm, memory): GEMM 1740×256×2048 (float16)  → 单次 **0.0011 ms** × 30 层 = **0.034 ms** |
| GDN Shared Expert | 0.037 | 0.1% | `generation_gdn_shared_relu2` (query_mem_op, memory): mem-op 3,563,520B  → 单次 **0.0004 ms** × 30 层 = **0.013 ms**<br>`generation_gdn_shared_up_gemm` (query_gemm, memory): GEMM 1740×512×2048 (nvfp4)  → 单次 **0.0004 ms** × 30 层 = **0.012 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory): GEMM 1740×2048×512 (nvfp4)  → 单次 **0.0004 ms** × 30 层 = **0.012 ms** |
| Full Attn Compute | 9.225 | 29.3% | `generation_attention` (query_generation_attention, memory): attn b=1740 s=4176 n=16/n_kv=2 h=256  → 单次 **0.9139 ms** × 10 层 = **9.139 ms**<br>`generation_full_attn_norm` (query_mem_op, memory): mem-op 28,508,160B  → 单次 **0.0036 ms** × 10 层 = **0.036 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 1740×5120×2048 (nvfp4)  → 单次 **0.0028 ms** × 10 层 = **0.028 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 1740×2048×4096 (nvfp4)  → 单次 **0.0022 ms** × 10 层 = **0.022 ms** |
| Full MoE AlltoAll | 1.518 | 4.8% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=1740·topk=8, H=2048, D+C=28,508,160+57,016,320B, intra on bw=900,000,000,000B/s  → 单次 **0.1518 ms** × 10 层 = **1.518 ms** |
| Full MoE Compute | 0.126 | 0.4% | `generation_full_moe` (query_moe, memory): MoE tok=13920·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0126 ms** × 10 层 = **0.126 ms** |
| Full Router + Norm | 0.047 | 0.1% | `generation_full_ffn_norm` (query_mem_op, memory): mem-op 28,508,160B  → 单次 **0.0036 ms** × 10 层 = **0.036 ms**<br>`generation_full_router_gemm` (query_gemm, memory): GEMM 1740×256×2048 (float16)  → 单次 **0.0011 ms** × 10 层 = **0.011 ms** |
| Full Shared Expert | 0.012 | 0.0% | `generation_full_shared_relu2` (query_mem_op, memory): mem-op 3,563,520B  → 单次 **0.0004 ms** × 10 层 = **0.004 ms**<br>`generation_full_shared_up_gemm` (query_gemm, memory): GEMM 1740×512×2048 (nvfp4)  → 单次 **0.0004 ms** × 10 层 = **0.004 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory): GEMM 1740×2048×512 (nvfp4)  → 单次 **0.0004 ms** × 10 层 = **0.004 ms** |
| Logits + Other | 0.787 | 2.5% | `generation_logits_gemm` (query_gemm, compute): GEMM 1740×248320×2048 (float16)  → 单次 **0.7866 ms** × 1 层 = **0.787 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 7,127,040B  → 单次 **0.0009 ms** × 1 层 = **0.001 ms** |
| **总计** | **31.530** | **100%** | |

> 通信合计:6.07 ms(19.3%)  — 计算合计:25.46 ms(80.7%)  — 通信/计算 = 0.24×

## ISL=4000, `ppu_m530` (SOL), BS=354, TPOT=23.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 10.586 | 46.0% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=354, s=None  → 单次 **0.3124 ms** × 30 层 = **9.371 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, compute): GEMM 354×14336×2048 (nvfp4)  → 单次 **0.0212 ms** × 30 层 = **0.635 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=354, s=None  → 单次 **0.0109 ms** × 30 层 = **0.326 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, compute): GEMM 354×2048×4096 (nvfp4)  → 单次 **0.0060 ms** × 30 层 = **0.181 ms**<br>`generation_gdn_norm` (query_mem_op, memory): mem-op 5,799,936B  → 单次 **0.0024 ms** × 30 层 = **0.072 ms** |
| GDN MoE AlltoAll | 2.735 | 11.9% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=354·topk=8, H=2048, D+C=5,799,936+11,599,872B, intra on bw=400,000,000,000B/s  → 单次 **0.0912 ms** × 30 层 = **2.735 ms** |
| GDN MoE Compute | 0.544 | 2.4% | `generation_gdn_moe` (query_moe, compute): MoE tok=22656·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0181 ms** × 30 层 = **0.544 ms** |
| GDN Router + Norm | 0.118 | 0.5% | `generation_gdn_ffn_norm` (query_mem_op, memory): mem-op 5,799,936B  → 单次 **0.0024 ms** × 30 层 = **0.072 ms**<br>`generation_gdn_router_gemm` (query_gemm, compute): GEMM 354×256×2048 (float16)  → 单次 **0.0015 ms** × 30 层 = **0.045 ms** |
| GDN Shared Expert | 0.054 | 0.2% | `generation_gdn_shared_up_gemm` (query_gemm, compute): GEMM 354×512×2048 (nvfp4)  → 单次 **0.0008 ms** × 30 层 = **0.023 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, compute): GEMM 354×2048×512 (nvfp4)  → 单次 **0.0008 ms** × 30 层 = **0.023 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory): mem-op 724,992B  → 单次 **0.0003 ms** × 30 层 = **0.009 ms** |
| Full Attn Compute | 6.358 | 27.6% | `generation_attention` (query_generation_attention, memory): attn b=354 s=4176 n=16/n_kv=2 h=256  → 单次 **0.6198 ms** × 10 层 = **6.198 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 354×5120×2048 (nvfp4)  → 单次 **0.0076 ms** × 10 层 = **0.076 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 354×2048×4096 (nvfp4)  → 单次 **0.0060 ms** × 10 层 = **0.060 ms**<br>`generation_full_attn_norm` (query_mem_op, memory): mem-op 5,799,936B  → 单次 **0.0024 ms** × 10 层 = **0.024 ms** |
| Full MoE AlltoAll | 0.912 | 4.0% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=354·topk=8, H=2048, D+C=5,799,936+11,599,872B, intra on bw=400,000,000,000B/s  → 单次 **0.0912 ms** × 10 层 = **0.912 ms** |
| Full MoE Compute | 0.181 | 0.8% | `generation_full_moe` (query_moe, compute): MoE tok=22656·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0181 ms** × 10 层 = **0.181 ms** |
| Full Router + Norm | 0.039 | 0.2% | `generation_full_ffn_norm` (query_mem_op, memory): mem-op 5,799,936B  → 单次 **0.0024 ms** × 10 层 = **0.024 ms**<br>`generation_full_router_gemm` (query_gemm, compute): GEMM 354×256×2048 (float16)  → 单次 **0.0015 ms** × 10 层 = **0.015 ms** |
| Full Shared Expert | 0.018 | 0.1% | `generation_full_shared_up_gemm` (query_gemm, compute): GEMM 354×512×2048 (nvfp4)  → 单次 **0.0008 ms** × 10 层 = **0.008 ms**<br>`generation_full_shared_down_gemm` (query_gemm, compute): GEMM 354×2048×512 (nvfp4)  → 单次 **0.0008 ms** × 10 层 = **0.008 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory): mem-op 724,992B  → 单次 **0.0003 ms** × 10 层 = **0.003 ms** |
| Logits + Other | 1.464 | 6.4% | `generation_logits_gemm` (query_gemm, compute): GEMM 354×248320×2048 (float16)  → 单次 **1.4637 ms** × 1 层 = **1.464 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 1,449,984B  → 单次 **0.0006 ms** × 1 层 = **0.001 ms** |
| **总计** | **23.011** | **100%** | |

> 通信合计:3.65 ms(15.8%)  — 计算合计:19.36 ms(84.2%)  — 通信/计算 = 0.19×

## ISL=4000, `ppu_m890l` (SOL), BS=554, TPOT=24.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 11.611 | 47.9% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=554, s=None  → 单次 **0.3450 ms** × 30 层 = **10.351 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, compute): GEMM 554×14336×2048 (nvfp4)  → 单次 **0.0212 ms** × 30 层 = **0.637 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=554, s=None  → 单次 **0.0120 ms** × 30 层 = **0.360 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, compute): GEMM 554×2048×4096 (nvfp4)  → 单次 **0.0061 ms** × 30 层 = **0.182 ms**<br>`generation_gdn_norm` (query_mem_op, memory): mem-op 9,076,736B  → 单次 **0.0027 ms** × 30 层 = **0.080 ms** |
| GDN MoE AlltoAll | 2.401 | 9.9% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=554·topk=8, H=2048, D+C=9,076,736+18,153,472B, intra on bw=800,000,000,000B/s  → 单次 **0.0800 ms** × 30 层 = **2.401 ms** |
| GDN MoE Compute | 0.546 | 2.3% | `generation_gdn_moe` (query_moe, compute): MoE tok=35456·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0182 ms** × 30 层 = **0.546 ms** |
| GDN Router + Norm | 0.126 | 0.5% | `generation_gdn_ffn_norm` (query_mem_op, memory): mem-op 9,076,736B  → 单次 **0.0027 ms** × 30 层 = **0.080 ms**<br>`generation_gdn_router_gemm` (query_gemm, compute): GEMM 554×256×2048 (float16)  → 单次 **0.0015 ms** × 30 层 = **0.046 ms** |
| GDN Shared Expert | 0.056 | 0.2% | `generation_gdn_shared_up_gemm` (query_gemm, compute): GEMM 554×512×2048 (nvfp4)  → 单次 **0.0008 ms** × 30 层 = **0.023 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, compute): GEMM 554×2048×512 (nvfp4)  → 单次 **0.0008 ms** × 30 层 = **0.023 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory): mem-op 1,134,592B  → 单次 **0.0003 ms** × 30 层 = **0.010 ms** |
| Full Attn Compute | 7.010 | 28.9% | `generation_attention` (query_generation_attention, memory): attn b=554 s=4176 n=16/n_kv=2 h=256  → 单次 **0.6847 ms** × 10 层 = **6.847 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 554×5120×2048 (nvfp4)  → 单次 **0.0076 ms** × 10 层 = **0.076 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 554×2048×4096 (nvfp4)  → 单次 **0.0061 ms** × 10 层 = **0.061 ms**<br>`generation_full_attn_norm` (query_mem_op, memory): mem-op 9,076,736B  → 单次 **0.0027 ms** × 10 层 = **0.027 ms** |
| Full MoE AlltoAll | 0.800 | 3.3% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=554·topk=8, H=2048, D+C=9,076,736+18,153,472B, intra on bw=800,000,000,000B/s  → 单次 **0.0800 ms** × 10 层 = **0.800 ms** |
| Full MoE Compute | 0.182 | 0.8% | `generation_full_moe` (query_moe, compute): MoE tok=35456·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0182 ms** × 10 层 = **0.182 ms** |
| Full Router + Norm | 0.042 | 0.2% | `generation_full_ffn_norm` (query_mem_op, memory): mem-op 9,076,736B  → 单次 **0.0027 ms** × 10 层 = **0.027 ms**<br>`generation_full_router_gemm` (query_gemm, compute): GEMM 554×256×2048 (float16)  → 单次 **0.0015 ms** × 10 层 = **0.015 ms** |
| Full Shared Expert | 0.019 | 0.1% | `generation_full_shared_up_gemm` (query_gemm, compute): GEMM 554×512×2048 (nvfp4)  → 单次 **0.0008 ms** × 10 层 = **0.008 ms**<br>`generation_full_shared_down_gemm` (query_gemm, compute): GEMM 554×2048×512 (nvfp4)  → 单次 **0.0008 ms** × 10 层 = **0.008 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory): mem-op 1,134,592B  → 单次 **0.0003 ms** × 10 层 = **0.003 ms** |
| Logits + Other | 1.472 | 6.1% | `generation_logits_gemm` (query_gemm, compute): GEMM 554×248320×2048 (float16)  → 单次 **1.4712 ms** × 1 层 = **1.471 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 2,269,184B  → 单次 **0.0007 ms** × 1 层 = **0.001 ms** |
| **总计** | **24.264** | **100%** | |

> 通信合计:3.20 ms(13.2%)  — 计算合计:21.06 ms(86.8%)  — 通信/计算 = 0.15×

## ISL=4000, `ppu_m890p` (SOL), BS=853, TPOT=36.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 17.780 | 49.2% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=853, s=None  → 单次 **0.5313 ms** × 30 层 = **15.938 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, compute): GEMM 853×14336×2048 (nvfp4)  → 单次 **0.0302 ms** × 30 层 = **0.905 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=853, s=None  → 单次 **0.0185 ms** × 30 层 = **0.555 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, compute): GEMM 853×2048×4096 (nvfp4)  → 单次 **0.0086 ms** × 30 层 = **0.259 ms**<br>`generation_gdn_norm` (query_mem_op, memory): mem-op 13,975,552B  → 单次 **0.0041 ms** × 30 层 = **0.123 ms** |
| GDN MoE AlltoAll | 3.050 | 8.4% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=853·topk=8, H=2048, D+C=13,975,552+27,951,104B, intra on bw=800,000,000,000B/s  → 单次 **0.1017 ms** × 30 层 = **3.050 ms** |
| GDN MoE Compute | 0.776 | 2.1% | `generation_gdn_moe` (query_moe, compute): MoE tok=54592·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0259 ms** × 30 层 = **0.776 ms** |
| GDN Router + Norm | 0.188 | 0.5% | `generation_gdn_ffn_norm` (query_mem_op, memory): mem-op 13,975,552B  → 单次 **0.0041 ms** × 30 层 = **0.123 ms**<br>`generation_gdn_router_gemm` (query_gemm, compute): GEMM 853×256×2048 (float16)  → 单次 **0.0022 ms** × 30 层 = **0.065 ms** |
| GDN Shared Expert | 0.080 | 0.2% | `generation_gdn_shared_up_gemm` (query_gemm, compute): GEMM 853×512×2048 (nvfp4)  → 单次 **0.0011 ms** × 30 层 = **0.032 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, compute): GEMM 853×2048×512 (nvfp4)  → 单次 **0.0011 ms** × 30 层 = **0.032 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory): mem-op 1,746,944B  → 单次 **0.0005 ms** × 30 层 = **0.015 ms** |
| Full Attn Compute | 10.777 | 29.8% | `generation_attention` (query_generation_attention, memory): attn b=853 s=4176 n=16/n_kv=2 h=256  → 单次 **1.0542 ms** × 10 层 = **10.542 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 853×5120×2048 (nvfp4)  → 单次 **0.0108 ms** × 10 层 = **0.108 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 853×2048×4096 (nvfp4)  → 单次 **0.0086 ms** × 10 层 = **0.086 ms**<br>`generation_full_attn_norm` (query_mem_op, memory): mem-op 13,975,552B  → 单次 **0.0041 ms** × 10 层 = **0.041 ms** |
| Full MoE AlltoAll | 1.017 | 2.8% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=853·topk=8, H=2048, D+C=13,975,552+27,951,104B, intra on bw=800,000,000,000B/s  → 单次 **0.1017 ms** × 10 层 = **1.017 ms** |
| Full MoE Compute | 0.259 | 0.7% | `generation_full_moe` (query_moe, compute): MoE tok=54592·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0259 ms** × 10 层 = **0.259 ms** |
| Full Router + Norm | 0.063 | 0.2% | `generation_full_ffn_norm` (query_mem_op, memory): mem-op 13,975,552B  → 单次 **0.0041 ms** × 10 层 = **0.041 ms**<br>`generation_full_router_gemm` (query_gemm, compute): GEMM 853×256×2048 (float16)  → 单次 **0.0022 ms** × 10 层 = **0.022 ms** |
| Full Shared Expert | 0.027 | 0.1% | `generation_full_shared_up_gemm` (query_gemm, compute): GEMM 853×512×2048 (nvfp4)  → 单次 **0.0011 ms** × 10 层 = **0.011 ms**<br>`generation_full_shared_down_gemm` (query_gemm, compute): GEMM 853×2048×512 (nvfp4)  → 单次 **0.0011 ms** × 10 层 = **0.011 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory): mem-op 1,746,944B  → 单次 **0.0005 ms** × 10 层 = **0.005 ms** |
| Logits + Other | 2.092 | 5.8% | `generation_logits_gemm` (query_gemm, compute): GEMM 853×248320×2048 (float16)  → 单次 **2.0906 ms** × 1 层 = **2.091 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 3,493,888B  → 单次 **0.0010 ms** × 1 层 = **0.001 ms** |
| **总计** | **36.107** | **100%** | |

> 通信合计:4.07 ms(11.3%)  — 计算合计:32.04 ms(88.7%)  — 通信/计算 = 0.13×

## ISL=4000, `h20` (SOL), BS=809, TPOT=46.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 19.259 | 41.6% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=809, s=None  → 单次 **0.4178 ms** × 30 层 = **12.535 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, compute): GEMM 809×14336×2048 (fp8)  → 单次 **0.1605 ms** × 30 层 = **4.815 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, compute): GEMM 809×2048×4096 (fp8)  → 单次 **0.0459 ms** × 30 层 = **1.376 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=809, s=None  → 单次 **0.0145 ms** × 30 层 = **0.436 ms**<br>`generation_gdn_norm` (query_mem_op, memory): mem-op 13,254,656B  → 单次 **0.0032 ms** × 30 层 = **0.097 ms** |
| GDN MoE AlltoAll | 4.319 | 9.3% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=809·topk=8, H=2048, D+C=13,254,656+26,509,312B, intra on bw=450,000,000,000B/s  → 单次 **0.1440 ms** × 30 层 = **4.319 ms** |
| GDN MoE Compute | 4.127 | 8.9% | `generation_gdn_moe` (query_moe, compute): MoE tok=6472·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.1376 ms** × 30 层 = **4.127 ms** |
| GDN Router + Norm | 0.269 | 0.6% | `generation_gdn_router_gemm` (query_gemm, compute): GEMM 809×256×2048 (float16)  → 单次 **0.0057 ms** × 30 层 = **0.172 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory): mem-op 13,254,656B  → 单次 **0.0032 ms** × 30 层 = **0.097 ms** |
| GDN Shared Expert | 0.356 | 0.8% | `generation_gdn_shared_up_gemm` (query_gemm, compute): GEMM 809×512×2048 (fp8)  → 单次 **0.0057 ms** × 30 层 = **0.172 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, compute): GEMM 809×2048×512 (fp8)  → 单次 **0.0057 ms** × 30 层 = **0.172 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory): mem-op 1,656,832B  → 单次 **0.0004 ms** × 30 层 = **0.012 ms** |
| Full Attn Compute | 9.355 | 20.2% | `generation_attention` (query_generation_attention, memory): attn b=809 s=4176 n=16/n_kv=2 h=256  → 单次 **0.8291 ms** × 10 层 = **8.291 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 809×5120×2048 (fp8)  → 单次 **0.0573 ms** × 10 层 = **0.573 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 809×2048×4096 (fp8)  → 单次 **0.0459 ms** × 10 层 = **0.459 ms**<br>`generation_full_attn_norm` (query_mem_op, memory): mem-op 13,254,656B  → 单次 **0.0032 ms** × 10 层 = **0.032 ms** |
| Full MoE AlltoAll | 1.440 | 3.1% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=809·topk=8, H=2048, D+C=13,254,656+26,509,312B, intra on bw=450,000,000,000B/s  → 单次 **0.1440 ms** × 10 层 = **1.440 ms** |
| Full MoE Compute | 1.376 | 3.0% | `generation_full_moe` (query_moe, compute): MoE tok=6472·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.1376 ms** × 10 层 = **1.376 ms** |
| Full Router + Norm | 0.090 | 0.2% | `generation_full_router_gemm` (query_gemm, compute): GEMM 809×256×2048 (float16)  → 单次 **0.0057 ms** × 10 层 = **0.057 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory): mem-op 13,254,656B  → 单次 **0.0032 ms** × 10 层 = **0.032 ms** |
| Full Shared Expert | 0.119 | 0.3% | `generation_full_shared_up_gemm` (query_gemm, compute): GEMM 809×512×2048 (fp8)  → 单次 **0.0057 ms** × 10 层 = **0.057 ms**<br>`generation_full_shared_down_gemm` (query_gemm, compute): GEMM 809×2048×512 (fp8)  → 单次 **0.0057 ms** × 10 层 = **0.057 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory): mem-op 1,656,832B  → 单次 **0.0004 ms** × 10 层 = **0.004 ms** |
| Logits + Other | 5.561 | 12.0% | `generation_logits_gemm` (query_gemm, compute): GEMM 809×248320×2048 (float16)  → 单次 **5.5598 ms** × 1 层 = **5.560 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 3,313,664B  → 单次 **0.0008 ms** × 1 层 = **0.001 ms** |
| **总计** | **46.269** | **100%** | |

> 通信合计:5.76 ms(12.4%)  — 计算合计:40.51 ms(87.6%)  — 通信/计算 = 0.14×

## ISL=32000, `b300_sxm` (SOL), BS=227, TPOT=14.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1.970 | 14.1% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=227, s=None  → 单次 **0.0601 ms** × 30 层 = **1.803 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, memory): GEMM 227×14336×2048 (nvfp4)  → 单次 **0.0023 ms** × 30 层 = **0.070 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=227, s=None  → 单次 **0.0021 ms** × 30 层 = **0.063 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, memory): GEMM 227×2048×4096 (nvfp4)  → 单次 **0.0007 ms** × 30 层 = **0.021 ms**<br>`generation_gdn_norm` (query_mem_op, memory): mem-op 3,719,168B  → 单次 **0.0005 ms** × 30 层 = **0.014 ms** |
| GDN MoE AlltoAll | 1.638 | 11.7% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=227·topk=8, H=2048, D+C=3,719,168+7,438,336B, intra on bw=900,000,000,000B/s  → 单次 **0.0546 ms** × 30 层 = **1.638 ms** |
| GDN MoE Compute | 0.234 | 1.7% | `generation_gdn_moe` (query_moe, memory): MoE tok=1816·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0078 ms** × 30 层 = **0.234 ms** |
| GDN Router + Norm | 0.022 | 0.2% | `generation_gdn_ffn_norm` (query_mem_op, memory): mem-op 3,719,168B  → 单次 **0.0005 ms** × 30 层 = **0.014 ms**<br>`generation_gdn_router_gemm` (query_gemm, memory): GEMM 227×256×2048 (float16)  → 单次 **0.0003 ms** × 30 层 = **0.008 ms** |
| GDN Shared Expert | 0.009 | 0.1% | `generation_gdn_shared_up_gemm` (query_gemm, memory): GEMM 227×512×2048 (nvfp4)  → 单次 **0.0001 ms** × 30 层 = **0.003 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory): GEMM 227×2048×512 (nvfp4)  → 单次 **0.0001 ms** × 30 层 = **0.003 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory): mem-op 464,896B  → 单次 **0.0001 ms** × 30 层 = **0.002 ms** |
| Full Attn Compute | 9.348 | 66.8% | `generation_attention` (query_generation_attention, memory): attn b=227 s=32176 n=16/n_kv=2 h=256  → 单次 **0.9328 ms** × 10 层 = **9.328 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 227×5120×2048 (nvfp4)  → 单次 **0.0009 ms** × 10 层 = **0.009 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 227×2048×4096 (nvfp4)  → 单次 **0.0007 ms** × 10 层 = **0.007 ms**<br>`generation_full_attn_norm` (query_mem_op, memory): mem-op 3,719,168B  → 单次 **0.0005 ms** × 10 层 = **0.005 ms** |
| Full MoE AlltoAll | 0.546 | 3.9% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=227·topk=8, H=2048, D+C=3,719,168+7,438,336B, intra on bw=900,000,000,000B/s  → 单次 **0.0546 ms** × 10 层 = **0.546 ms** |
| Full MoE Compute | 0.078 | 0.6% | `generation_full_moe` (query_moe, memory): MoE tok=1816·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0078 ms** × 10 层 = **0.078 ms** |
| Full Router + Norm | 0.007 | 0.1% | `generation_full_ffn_norm` (query_mem_op, memory): mem-op 3,719,168B  → 单次 **0.0005 ms** × 10 层 = **0.005 ms**<br>`generation_full_router_gemm` (query_gemm, memory): GEMM 227×256×2048 (float16)  → 单次 **0.0003 ms** × 10 层 = **0.003 ms** |
| Full Shared Expert | 0.003 | 0.0% | `generation_full_shared_up_gemm` (query_gemm, memory): GEMM 227×512×2048 (nvfp4)  → 单次 **0.0001 ms** × 10 层 = **0.001 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory): GEMM 227×2048×512 (nvfp4)  → 单次 **0.0001 ms** × 10 层 = **0.001 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory): mem-op 464,896B  → 单次 **0.0001 ms** × 10 层 = **0.001 ms** |
| Logits + Other | 0.141 | 1.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 227×248320×2048 (float16)  → 单次 **0.1413 ms** × 1 层 = **0.141 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 929,792B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| **总计** | **13.995** | **100%** | |

> 通信合计:2.18 ms(15.6%)  — 计算合计:11.81 ms(84.4%)  — 通信/计算 = 0.18×

## ISL=32000, `ppu_m890l` (SOL), BS=72, TPOT=10.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1.598 | 14.7% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=72, s=None  → 单次 **0.0448 ms** × 30 层 = **1.345 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, memory): GEMM 72×14336×2048 (nvfp4)  → 单次 **0.0051 ms** × 30 层 = **0.152 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=72, s=None  → 单次 **0.0016 ms** × 30 层 = **0.047 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, memory): GEMM 72×2048×4096 (nvfp4)  → 单次 **0.0015 ms** × 30 层 = **0.044 ms**<br>`generation_gdn_norm` (query_mem_op, memory): mem-op 1,179,648B  → 单次 **0.0003 ms** × 30 层 = **0.010 ms** |
| GDN MoE AlltoAll | 1.356 | 12.5% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=72·topk=8, H=2048, D+C=1,179,648+2,359,296B, intra on bw=800,000,000,000B/s  → 单次 **0.0452 ms** × 30 层 = **1.356 ms** |
| GDN MoE Compute | 0.079 | 0.7% | `generation_gdn_moe` (query_moe, memory): MoE tok=4608·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0026 ms** × 30 层 = **0.079 ms** |
| GDN Router + Norm | 0.023 | 0.2% | `generation_gdn_router_gemm` (query_gemm, memory): GEMM 72×256×2048 (float16)  → 单次 **0.0004 ms** × 30 层 = **0.012 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory): mem-op 1,179,648B  → 单次 **0.0003 ms** × 30 层 = **0.010 ms** |
| GDN Shared Expert | 0.014 | 0.1% | `generation_gdn_shared_up_gemm` (query_gemm, memory): GEMM 72×512×2048 (nvfp4)  → 单次 **0.0002 ms** × 30 层 = **0.006 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory): GEMM 72×2048×512 (nvfp4)  → 单次 **0.0002 ms** × 30 层 = **0.006 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory): mem-op 147,456B  → 单次 **0.0000 ms** × 30 层 = **0.001 ms** |
| Full Attn Compute | 6.998 | 64.4% | `generation_attention` (query_generation_attention, memory): attn b=72 s=32176 n=16/n_kv=2 h=256  → 单次 **0.6962 ms** × 10 层 = **6.962 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 72×5120×2048 (nvfp4)  → 单次 **0.0018 ms** × 10 层 = **0.018 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 72×2048×4096 (nvfp4)  → 单次 **0.0015 ms** × 10 层 = **0.015 ms**<br>`generation_full_attn_norm` (query_mem_op, memory): mem-op 1,179,648B  → 单次 **0.0003 ms** × 10 层 = **0.003 ms** |
| Full MoE AlltoAll | 0.452 | 4.2% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=72·topk=8, H=2048, D+C=1,179,648+2,359,296B, intra on bw=800,000,000,000B/s  → 单次 **0.0452 ms** × 10 层 = **0.452 ms** |
| Full MoE Compute | 0.026 | 0.2% | `generation_full_moe` (query_moe, memory): MoE tok=4608·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0026 ms** × 10 层 = **0.026 ms** |
| Full Router + Norm | 0.008 | 0.1% | `generation_full_router_gemm` (query_gemm, memory): GEMM 72×256×2048 (float16)  → 单次 **0.0004 ms** × 10 层 = **0.004 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory): mem-op 1,179,648B  → 单次 **0.0003 ms** × 10 层 = **0.003 ms** |
| Full Shared Expert | 0.005 | 0.0% | `generation_full_shared_up_gemm` (query_gemm, memory): GEMM 72×512×2048 (nvfp4)  → 单次 **0.0002 ms** × 10 层 = **0.002 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory): GEMM 72×2048×512 (nvfp4)  → 单次 **0.0002 ms** × 10 层 = **0.002 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory): mem-op 147,456B  → 单次 **0.0000 ms** × 10 层 = **0.000 ms** |
| Logits + Other | 0.310 | 2.9% | `generation_logits_gemm` (query_gemm, memory): GEMM 72×248320×2048 (float16)  → 单次 **0.3098 ms** × 1 层 = **0.310 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 294,912B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| **总计** | **10.867** | **100%** | |

> 通信合计:1.81 ms(16.6%)  — 计算合计:9.06 ms(83.4%)  — 通信/计算 = 0.20×

## ISL=32000, `h20` (SOL), BS=105, TPOT=15.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 2.500 | 16.6% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=105, s=None  → 单次 **0.0542 ms** × 30 层 = **1.627 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, compute): GEMM 105×14336×2048 (fp8)  → 单次 **0.0208 ms** × 30 层 = **0.625 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, compute): GEMM 105×2048×4096 (fp8)  → 单次 **0.0060 ms** × 30 层 = **0.179 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=105, s=None  → 单次 **0.0019 ms** × 30 层 = **0.057 ms**<br>`generation_gdn_norm` (query_mem_op, memory): mem-op 1,720,320B  → 单次 **0.0004 ms** × 30 层 = **0.013 ms** |
| GDN MoE AlltoAll | 1.605 | 10.7% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=105·topk=8, H=2048, D+C=1,720,320+3,440,640B, intra on bw=450,000,000,000B/s  → 单次 **0.0535 ms** × 30 层 = **1.605 ms** |
| GDN MoE Compute | 0.771 | 5.1% | `generation_gdn_moe` (query_moe, memory): MoE tok=840·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0257 ms** × 30 层 = **0.771 ms** |
| GDN Router + Norm | 0.035 | 0.2% | `generation_gdn_router_gemm` (query_gemm, compute): GEMM 105×256×2048 (float16)  → 单次 **0.0007 ms** × 30 层 = **0.022 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory): mem-op 1,720,320B  → 单次 **0.0004 ms** × 30 层 = **0.013 ms** |
| GDN Shared Expert | 0.046 | 0.3% | `generation_gdn_shared_up_gemm` (query_gemm, compute): GEMM 105×512×2048 (fp8)  → 单次 **0.0007 ms** × 30 层 = **0.022 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, compute): GEMM 105×2048×512 (fp8)  → 单次 **0.0007 ms** × 30 层 = **0.022 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory): mem-op 215,040B  → 单次 **0.0001 ms** × 30 层 = **0.002 ms** |
| Full Attn Compute | 8.557 | 56.8% | `generation_attention` (query_generation_attention, memory): attn b=105 s=32176 n=16/n_kv=2 h=256  → 单次 **0.8419 ms** × 10 层 = **8.419 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 105×5120×2048 (fp8)  → 单次 **0.0074 ms** × 10 层 = **0.074 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 105×2048×4096 (fp8)  → 单次 **0.0060 ms** × 10 层 = **0.060 ms**<br>`generation_full_attn_norm` (query_mem_op, memory): mem-op 1,720,320B  → 单次 **0.0004 ms** × 10 层 = **0.004 ms** |
| Full MoE AlltoAll | 0.535 | 3.6% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=105·topk=8, H=2048, D+C=1,720,320+3,440,640B, intra on bw=450,000,000,000B/s  → 单次 **0.0535 ms** × 10 层 = **0.535 ms** |
| Full MoE Compute | 0.257 | 1.7% | `generation_full_moe` (query_moe, memory): MoE tok=840·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0257 ms** × 10 层 = **0.257 ms** |
| Full Router + Norm | 0.012 | 0.1% | `generation_full_router_gemm` (query_gemm, compute): GEMM 105×256×2048 (float16)  → 单次 **0.0007 ms** × 10 层 = **0.007 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory): mem-op 1,720,320B  → 单次 **0.0004 ms** × 10 层 = **0.004 ms** |
| Full Shared Expert | 0.015 | 0.1% | `generation_full_shared_up_gemm` (query_gemm, compute): GEMM 105×512×2048 (fp8)  → 单次 **0.0007 ms** × 10 层 = **0.007 ms**<br>`generation_full_shared_down_gemm` (query_gemm, compute): GEMM 105×2048×512 (fp8)  → 单次 **0.0007 ms** × 10 层 = **0.007 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory): mem-op 215,040B  → 单次 **0.0001 ms** × 10 层 = **0.001 ms** |
| Logits + Other | 0.722 | 4.8% | `generation_logits_gemm` (query_gemm, compute): GEMM 105×248320×2048 (float16)  → 单次 **0.7216 ms** × 1 层 = **0.722 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 430,080B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| **总计** | **15.054** | **100%** | |

> 通信合计:2.14 ms(14.2%)  — 计算合计:12.91 ms(85.8%)  — 通信/计算 = 0.17×

## ISL=32000, `ppu_m530` (SOL), BS=46, TPOT=10.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1.542 | 14.8% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=46, s=None  → 单次 **0.0406 ms** × 30 层 = **1.218 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, memory): GEMM 46×14336×2048 (nvfp4)  → 单次 **0.0071 ms** × 30 层 = **0.212 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, memory): GEMM 46×2048×4096 (nvfp4)  → 单次 **0.0020 ms** × 30 层 = **0.061 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=46, s=None  → 单次 **0.0014 ms** × 30 层 = **0.042 ms**<br>`generation_gdn_norm` (query_mem_op, memory): mem-op 753,664B  → 单次 **0.0003 ms** × 30 层 = **0.009 ms** |
| GDN MoE AlltoAll | 1.399 | 13.5% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=46·topk=8, H=2048, D+C=753,664+1,507,328B, intra on bw=400,000,000,000B/s  → 单次 **0.0466 ms** × 30 层 = **1.399 ms** |
| GDN MoE Compute | 0.103 | 1.0% | `generation_gdn_moe` (query_moe, memory): MoE tok=2944·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0034 ms** × 30 层 = **0.103 ms** |
| GDN Router + Norm | 0.025 | 0.2% | `generation_gdn_router_gemm` (query_gemm, memory): GEMM 46×256×2048 (float16)  → 单次 **0.0005 ms** × 30 层 = **0.016 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory): mem-op 753,664B  → 单次 **0.0003 ms** × 30 层 = **0.009 ms** |
| GDN Shared Expert | 0.018 | 0.2% | `generation_gdn_shared_up_gemm` (query_gemm, memory): GEMM 46×512×2048 (nvfp4)  → 单次 **0.0003 ms** × 30 层 = **0.008 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory): GEMM 46×2048×512 (nvfp4)  → 单次 **0.0003 ms** × 30 层 = **0.008 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory): mem-op 94,208B  → 单次 **0.0000 ms** × 30 层 = **0.001 ms** |
| Full Attn Compute | 6.350 | 61.1% | `generation_attention` (query_generation_attention, memory): attn b=46 s=32176 n=16/n_kv=2 h=256  → 单次 **0.6301 ms** × 10 层 = **6.301 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 46×5120×2048 (nvfp4)  → 单次 **0.0025 ms** × 10 层 = **0.025 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 46×2048×4096 (nvfp4)  → 单次 **0.0020 ms** × 10 层 = **0.020 ms**<br>`generation_full_attn_norm` (query_mem_op, memory): mem-op 753,664B  → 单次 **0.0003 ms** × 10 层 = **0.003 ms** |
| Full MoE AlltoAll | 0.466 | 4.5% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=46·topk=8, H=2048, D+C=753,664+1,507,328B, intra on bw=400,000,000,000B/s  → 单次 **0.0466 ms** × 10 层 = **0.466 ms** |
| Full MoE Compute | 0.034 | 0.3% | `generation_full_moe` (query_moe, memory): MoE tok=2944·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0034 ms** × 10 层 = **0.034 ms** |
| Full Router + Norm | 0.008 | 0.1% | `generation_full_router_gemm` (query_gemm, memory): GEMM 46×256×2048 (float16)  → 单次 **0.0005 ms** × 10 层 = **0.005 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory): mem-op 753,664B  → 单次 **0.0003 ms** × 10 层 = **0.003 ms** |
| Full Shared Expert | 0.006 | 0.1% | `generation_full_shared_up_gemm` (query_gemm, memory): GEMM 46×512×2048 (nvfp4)  → 单次 **0.0003 ms** × 10 层 = **0.003 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory): GEMM 46×2048×512 (nvfp4)  → 单次 **0.0003 ms** × 10 层 = **0.003 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory): mem-op 94,208B  → 单次 **0.0000 ms** × 10 层 = **0.000 ms** |
| Logits + Other | 0.433 | 4.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 46×248320×2048 (float16)  → 单次 **0.4334 ms** × 1 层 = **0.433 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 188,416B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| **总计** | **10.386** | **100%** | |

> 通信合计:1.87 ms(18.0%)  — 计算合计:8.52 ms(82.0%)  — 通信/计算 = 0.22×

## ISL=32000, `ppu_m890p` (SOL), BS=111, TPOT=15.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 2.362 | 15.2% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=111, s=None  → 单次 **0.0691 ms** × 30 层 = **2.074 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, memory): GEMM 111×14336×2048 (nvfp4)  → 单次 **0.0052 ms** × 30 层 = **0.155 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=111, s=None  → 单次 **0.0024 ms** × 30 层 = **0.072 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, memory): GEMM 111×2048×4096 (nvfp4)  → 单次 **0.0015 ms** × 30 层 = **0.045 ms**<br>`generation_gdn_norm` (query_mem_op, memory): mem-op 1,818,624B  → 单次 **0.0005 ms** × 30 层 = **0.016 ms** |
| GDN MoE AlltoAll | 1.441 | 9.3% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=111·topk=8, H=2048, D+C=1,818,624+3,637,248B, intra on bw=800,000,000,000B/s  → 单次 **0.0480 ms** × 30 层 = **1.441 ms** |
| GDN MoE Compute | 0.101 | 0.6% | `generation_gdn_moe` (query_moe, compute): MoE tok=7104·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0034 ms** × 30 层 = **0.101 ms** |
| GDN Router + Norm | 0.030 | 0.2% | `generation_gdn_ffn_norm` (query_mem_op, memory): mem-op 1,818,624B  → 单次 **0.0005 ms** × 30 层 = **0.016 ms**<br>`generation_gdn_router_gemm` (query_gemm, memory): GEMM 111×256×2048 (float16)  → 单次 **0.0005 ms** × 30 层 = **0.014 ms** |
| GDN Shared Expert | 0.015 | 0.1% | `generation_gdn_shared_up_gemm` (query_gemm, memory): GEMM 111×512×2048 (nvfp4)  → 单次 **0.0002 ms** × 30 层 = **0.007 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory): GEMM 111×2048×512 (nvfp4)  → 单次 **0.0002 ms** × 30 层 = **0.007 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory): mem-op 227,328B  → 单次 **0.0001 ms** × 30 层 = **0.002 ms** |
| Full Attn Compute | 10.771 | 69.2% | `generation_attention` (query_generation_attention, memory): attn b=111 s=32176 n=16/n_kv=2 h=256  → 单次 **1.0732 ms** × 10 层 = **10.732 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 111×5120×2048 (nvfp4)  → 单次 **0.0019 ms** × 10 层 = **0.019 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 111×2048×4096 (nvfp4)  → 单次 **0.0015 ms** × 10 层 = **0.015 ms**<br>`generation_full_attn_norm` (query_mem_op, memory): mem-op 1,818,624B  → 单次 **0.0005 ms** × 10 层 = **0.005 ms** |
| Full MoE AlltoAll | 0.480 | 3.1% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=111·topk=8, H=2048, D+C=1,818,624+3,637,248B, intra on bw=800,000,000,000B/s  → 单次 **0.0480 ms** × 10 层 = **0.480 ms** |
| Full MoE Compute | 0.034 | 0.2% | `generation_full_moe` (query_moe, compute): MoE tok=7104·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0034 ms** × 10 层 = **0.034 ms** |
| Full Router + Norm | 0.010 | 0.1% | `generation_full_ffn_norm` (query_mem_op, memory): mem-op 1,818,624B  → 单次 **0.0005 ms** × 10 层 = **0.005 ms**<br>`generation_full_router_gemm` (query_gemm, memory): GEMM 111×256×2048 (float16)  → 单次 **0.0005 ms** × 10 层 = **0.005 ms** |
| Full Shared Expert | 0.005 | 0.0% | `generation_full_shared_up_gemm` (query_gemm, memory): GEMM 111×512×2048 (nvfp4)  → 单次 **0.0002 ms** × 10 层 = **0.002 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory): GEMM 111×2048×512 (nvfp4)  → 单次 **0.0002 ms** × 10 层 = **0.002 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory): mem-op 227,328B  → 单次 **0.0001 ms** × 10 层 = **0.001 ms** |
| Logits + Other | 0.316 | 2.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 111×248320×2048 (float16)  → 单次 **0.3155 ms** × 1 层 = **0.316 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 454,656B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| **总计** | **15.565** | **100%** | |

> 通信合计:1.92 ms(12.3%)  — 计算合计:13.64 ms(87.7%)  — 通信/计算 = 0.14×

## ISL=64000, `h20` (SOL), BS=52, TPOT=12.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1.238 | 9.6% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=52, s=None  → 单次 **0.0269 ms** × 30 层 = **0.806 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, compute): GEMM 52×14336×2048 (fp8)  → 单次 **0.0103 ms** × 30 层 = **0.309 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, compute): GEMM 52×2048×4096 (fp8)  → 单次 **0.0029 ms** × 30 层 = **0.088 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=52, s=None  → 单次 **0.0009 ms** × 30 层 = **0.028 ms**<br>`generation_gdn_norm` (query_mem_op, memory): mem-op 851,968B  → 单次 **0.0002 ms** × 30 层 = **0.006 ms** |
| GDN MoE AlltoAll | 1.400 | 10.8% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=52·topk=8, H=2048, D+C=851,968+1,703,936B, intra on bw=450,000,000,000B/s  → 单次 **0.0467 ms** × 30 层 = **1.400 ms** |
| GDN MoE Compute | 0.754 | 5.8% | `generation_gdn_moe` (query_moe, memory): MoE tok=416·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0251 ms** × 30 层 = **0.754 ms** |
| GDN Router + Norm | 0.017 | 0.1% | `generation_gdn_router_gemm` (query_gemm, compute): GEMM 52×256×2048 (float16)  → 单次 **0.0004 ms** × 30 层 = **0.011 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory): mem-op 851,968B  → 单次 **0.0002 ms** × 30 层 = **0.006 ms** |
| GDN Shared Expert | 0.023 | 0.2% | `generation_gdn_shared_up_gemm` (query_gemm, compute): GEMM 52×512×2048 (fp8)  → 单次 **0.0004 ms** × 30 层 = **0.011 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, compute): GEMM 52×2048×512 (fp8)  → 单次 **0.0004 ms** × 30 层 = **0.011 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory): mem-op 106,496B  → 单次 **0.0000 ms** × 30 层 = **0.001 ms** |
| Full Attn Compute | 8.394 | 65.0% | `generation_attention` (query_generation_attention, memory): attn b=52 s=64176 n=16/n_kv=2 h=256  → 单次 **0.8325 ms** × 10 层 = **8.325 ms**<br>`generation_qkv_gemm` (query_gemm, compute): GEMM 52×5120×2048 (fp8)  → 单次 **0.0037 ms** × 10 层 = **0.037 ms**<br>`generation_proj_gemm` (query_gemm, compute): GEMM 52×2048×4096 (fp8)  → 单次 **0.0029 ms** × 10 层 = **0.029 ms**<br>`generation_full_attn_norm` (query_mem_op, memory): mem-op 851,968B  → 单次 **0.0002 ms** × 10 层 = **0.002 ms** |
| Full MoE AlltoAll | 0.467 | 3.6% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=52·topk=8, H=2048, D+C=851,968+1,703,936B, intra on bw=450,000,000,000B/s  → 单次 **0.0467 ms** × 10 层 = **0.467 ms** |
| Full MoE Compute | 0.251 | 1.9% | `generation_full_moe` (query_moe, memory): MoE tok=416·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0251 ms** × 10 层 = **0.251 ms** |
| Full Router + Norm | 0.006 | 0.0% | `generation_full_router_gemm` (query_gemm, compute): GEMM 52×256×2048 (float16)  → 单次 **0.0004 ms** × 10 层 = **0.004 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory): mem-op 851,968B  → 单次 **0.0002 ms** × 10 层 = **0.002 ms** |
| Full Shared Expert | 0.008 | 0.1% | `generation_full_shared_up_gemm` (query_gemm, compute): GEMM 52×512×2048 (fp8)  → 单次 **0.0004 ms** × 10 层 = **0.004 ms**<br>`generation_full_shared_down_gemm` (query_gemm, compute): GEMM 52×2048×512 (fp8)  → 单次 **0.0004 ms** × 10 层 = **0.004 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory): mem-op 106,496B  → 单次 **0.0000 ms** × 10 层 = **0.000 ms** |
| Logits + Other | 0.357 | 2.8% | `generation_logits_gemm` (query_gemm, compute): GEMM 52×248320×2048 (float16)  → 单次 **0.3574 ms** × 1 层 = **0.357 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 212,992B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| **总计** | **12.915** | **100%** | |

> 通信合计:1.87 ms(14.5%)  — 计算合计:11.05 ms(85.5%)  — 通信/计算 = 0.17×

## ISL=64000, `ppu_m890p` (SOL), BS=55, TPOT=14.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1.265 | 9.0% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=55, s=None  → 单次 **0.0343 ms** × 30 层 = **1.028 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, memory): GEMM 55×14336×2048 (nvfp4)  → 单次 **0.0050 ms** × 30 层 = **0.150 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, memory): GEMM 55×2048×4096 (nvfp4)  → 单次 **0.0014 ms** × 30 层 = **0.043 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=55, s=None  → 单次 **0.0012 ms** × 30 层 = **0.036 ms**<br>`generation_gdn_norm` (query_mem_op, memory): mem-op 901,120B  → 单次 **0.0003 ms** × 30 层 = **0.008 ms** |
| GDN MoE AlltoAll | 1.319 | 9.3% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=55·topk=8, H=2048, D+C=901,120+1,802,240B, intra on bw=800,000,000,000B/s  → 单次 **0.0440 ms** × 30 层 = **1.319 ms** |
| GDN MoE Compute | 0.075 | 0.5% | `generation_gdn_moe` (query_moe, memory): MoE tok=3520·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0025 ms** × 30 层 = **0.075 ms** |
| GDN Router + Norm | 0.019 | 0.1% | `generation_gdn_router_gemm` (query_gemm, memory): GEMM 55×256×2048 (float16)  → 单次 **0.0004 ms** × 30 层 = **0.011 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory): mem-op 901,120B  → 单次 **0.0003 ms** × 30 层 = **0.008 ms** |
| GDN Shared Expert | 0.013 | 0.1% | `generation_gdn_shared_up_gemm` (query_gemm, memory): GEMM 55×512×2048 (nvfp4)  → 单次 **0.0002 ms** × 30 层 = **0.006 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory): GEMM 55×2048×512 (nvfp4)  → 单次 **0.0002 ms** × 30 层 = **0.006 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory): mem-op 112,640B  → 单次 **0.0000 ms** × 30 层 = **0.001 ms** |
| Full Attn Compute | 10.654 | 75.4% | `generation_attention` (query_generation_attention, memory): attn b=55 s=64176 n=16/n_kv=2 h=256  → 单次 **1.0619 ms** × 10 层 = **10.619 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 55×5120×2048 (nvfp4)  → 单次 **0.0018 ms** × 10 层 = **0.018 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 55×2048×4096 (nvfp4)  → 单次 **0.0014 ms** × 10 层 = **0.014 ms**<br>`generation_full_attn_norm` (query_mem_op, memory): mem-op 901,120B  → 单次 **0.0003 ms** × 10 层 = **0.003 ms** |
| Full MoE AlltoAll | 0.440 | 3.1% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=55·topk=8, H=2048, D+C=901,120+1,802,240B, intra on bw=800,000,000,000B/s  → 单次 **0.0440 ms** × 10 层 = **0.440 ms** |
| Full MoE Compute | 0.025 | 0.2% | `generation_full_moe` (query_moe, memory): MoE tok=3520·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0025 ms** × 10 层 = **0.025 ms** |
| Full Router + Norm | 0.006 | 0.0% | `generation_full_router_gemm` (query_gemm, memory): GEMM 55×256×2048 (float16)  → 单次 **0.0004 ms** × 10 层 = **0.004 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory): mem-op 901,120B  → 单次 **0.0003 ms** × 10 层 = **0.003 ms** |
| Full Shared Expert | 0.004 | 0.0% | `generation_full_shared_up_gemm` (query_gemm, memory): GEMM 55×512×2048 (nvfp4)  → 单次 **0.0002 ms** × 10 层 = **0.002 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory): GEMM 55×2048×512 (nvfp4)  → 单次 **0.0002 ms** × 10 层 = **0.002 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory): mem-op 112,640B  → 单次 **0.0000 ms** × 10 层 = **0.000 ms** |
| Logits + Other | 0.307 | 2.2% | `generation_logits_gemm` (query_gemm, memory): GEMM 55×248320×2048 (float16)  → 单次 **0.3073 ms** × 1 层 = **0.307 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 225,280B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| **总计** | **14.128** | **100%** | |

> 通信合计:1.76 ms(12.5%)  — 计算合计:12.37 ms(87.5%)  — 通信/计算 = 0.14×

## ISL=64000, `b300_sxm` (SOL), BS=113, TPOT=12.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1.021 | 8.1% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=113, s=None  → 单次 **0.0299 ms** × 30 层 = **0.897 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, memory): GEMM 113×14336×2048 (nvfp4)  → 单次 **0.0022 ms** × 30 层 = **0.066 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=113, s=None  → 单次 **0.0010 ms** × 30 层 = **0.031 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, memory): GEMM 113×2048×4096 (nvfp4)  → 单次 **0.0006 ms** × 30 层 = **0.019 ms**<br>`generation_gdn_norm` (query_mem_op, memory): mem-op 1,851,392B  → 单次 **0.0002 ms** × 30 层 = **0.007 ms** |
| GDN MoE AlltoAll | 1.418 | 11.2% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=113·topk=8, H=2048, D+C=1,851,392+3,702,784B, intra on bw=900,000,000,000B/s  → 单次 **0.0473 ms** × 30 层 = **1.418 ms** |
| GDN MoE Compute | 0.223 | 1.8% | `generation_gdn_moe` (query_moe, memory): MoE tok=904·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0074 ms** × 30 层 = **0.223 ms** |
| GDN Router + Norm | 0.013 | 0.1% | `generation_gdn_ffn_norm` (query_mem_op, memory): mem-op 1,851,392B  → 单次 **0.0002 ms** × 30 层 = **0.007 ms**<br>`generation_gdn_router_gemm` (query_gemm, memory): GEMM 113×256×2048 (float16)  → 单次 **0.0002 ms** × 30 层 = **0.006 ms** |
| GDN Shared Expert | 0.007 | 0.1% | `generation_gdn_shared_up_gemm` (query_gemm, memory): GEMM 113×512×2048 (nvfp4)  → 单次 **0.0001 ms** × 30 层 = **0.003 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory): GEMM 113×2048×512 (nvfp4)  → 单次 **0.0001 ms** × 30 层 = **0.003 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory): mem-op 231,424B  → 单次 **0.0000 ms** × 30 层 = **0.001 ms** |
| Full Attn Compute | 9.289 | 73.4% | `generation_attention` (query_generation_attention, memory): attn b=113 s=64176 n=16/n_kv=2 h=256  → 单次 **0.9272 ms** × 10 层 = **9.272 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 113×5120×2048 (nvfp4)  → 单次 **0.0008 ms** × 10 层 = **0.008 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 113×2048×4096 (nvfp4)  → 单次 **0.0006 ms** × 10 层 = **0.006 ms**<br>`generation_full_attn_norm` (query_mem_op, memory): mem-op 1,851,392B  → 单次 **0.0002 ms** × 10 层 = **0.002 ms** |
| Full MoE AlltoAll | 0.473 | 3.7% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=113·topk=8, H=2048, D+C=1,851,392+3,702,784B, intra on bw=900,000,000,000B/s  → 单次 **0.0473 ms** × 10 层 = **0.473 ms** |
| Full MoE Compute | 0.074 | 0.6% | `generation_full_moe` (query_moe, memory): MoE tok=904·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0074 ms** × 10 层 = **0.074 ms** |
| Full Router + Norm | 0.004 | 0.0% | `generation_full_ffn_norm` (query_mem_op, memory): mem-op 1,851,392B  → 单次 **0.0002 ms** × 10 层 = **0.002 ms**<br>`generation_full_router_gemm` (query_gemm, memory): GEMM 113×256×2048 (float16)  → 单次 **0.0002 ms** × 10 层 = **0.002 ms** |
| Full Shared Expert | 0.002 | 0.0% | `generation_full_shared_up_gemm` (query_gemm, memory): GEMM 113×512×2048 (nvfp4)  → 单次 **0.0001 ms** × 10 层 = **0.001 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory): GEMM 113×2048×512 (nvfp4)  → 单次 **0.0001 ms** × 10 层 = **0.001 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory): mem-op 231,424B  → 单次 **0.0000 ms** × 10 层 = **0.000 ms** |
| Logits + Other | 0.134 | 1.1% | `generation_logits_gemm` (query_gemm, memory): GEMM 113×248320×2048 (float16)  → 单次 **0.1342 ms** × 1 层 = **0.134 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 462,848B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| **总计** | **12.657** | **100%** | |

> 通信合计:1.89 ms(14.9%)  — 计算合计:10.77 ms(85.1%)  — 通信/计算 = 0.18×

## ISL=64000, `ppu_m530` (SOL), BS=23, TPOT=9.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 0.904 | 9.4% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=23, s=None  → 单次 **0.0203 ms** × 30 层 = **0.609 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, memory): GEMM 23×14336×2048 (nvfp4)  → 单次 **0.0070 ms** × 30 层 = **0.209 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, memory): GEMM 23×2048×4096 (nvfp4)  → 单次 **0.0020 ms** × 30 层 = **0.060 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=23, s=None  → 单次 **0.0007 ms** × 30 层 = **0.021 ms**<br>`generation_gdn_norm` (query_mem_op, memory): mem-op 376,832B  → 单次 **0.0002 ms** × 30 层 = **0.005 ms** |
| GDN MoE AlltoAll | 1.300 | 13.6% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=23·topk=8, H=2048, D+C=376,832+753,664B, intra on bw=400,000,000,000B/s  → 单次 **0.0433 ms** × 30 层 = **1.300 ms** |
| GDN MoE Compute | 0.096 | 1.0% | `generation_gdn_moe` (query_moe, memory): MoE tok=1472·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0032 ms** × 30 层 = **0.096 ms** |
| GDN Router + Norm | 0.019 | 0.2% | `generation_gdn_router_gemm` (query_gemm, memory): GEMM 23×256×2048 (float16)  → 单次 **0.0005 ms** × 30 层 = **0.014 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory): mem-op 376,832B  → 单次 **0.0002 ms** × 30 层 = **0.005 ms** |
| GDN Shared Expert | 0.016 | 0.2% | `generation_gdn_shared_up_gemm` (query_gemm, memory): GEMM 23×512×2048 (nvfp4)  → 单次 **0.0003 ms** × 30 层 = **0.008 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory): GEMM 23×2048×512 (nvfp4)  → 单次 **0.0003 ms** × 30 层 = **0.008 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory): mem-op 47,104B  → 单次 **0.0000 ms** × 30 层 = **0.001 ms** |
| Full Attn Compute | 6.337 | 66.2% | `generation_attention` (query_generation_attention, memory): attn b=23 s=64176 n=16/n_kv=2 h=256  → 单次 **0.6291 ms** × 10 层 = **6.291 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 23×5120×2048 (nvfp4)  → 单次 **0.0025 ms** × 10 层 = **0.025 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 23×2048×4096 (nvfp4)  → 单次 **0.0020 ms** × 10 层 = **0.020 ms**<br>`generation_full_attn_norm` (query_mem_op, memory): mem-op 376,832B  → 单次 **0.0002 ms** × 10 层 = **0.002 ms** |
| Full MoE AlltoAll | 0.433 | 4.5% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=23·topk=8, H=2048, D+C=376,832+753,664B, intra on bw=400,000,000,000B/s  → 单次 **0.0433 ms** × 10 层 = **0.433 ms** |
| Full MoE Compute | 0.032 | 0.3% | `generation_full_moe` (query_moe, memory): MoE tok=1472·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0032 ms** × 10 层 = **0.032 ms** |
| Full Router + Norm | 0.006 | 0.1% | `generation_full_router_gemm` (query_gemm, memory): GEMM 23×256×2048 (float16)  → 单次 **0.0005 ms** × 10 层 = **0.005 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory): mem-op 376,832B  → 单次 **0.0002 ms** × 10 层 = **0.002 ms** |
| Full Shared Expert | 0.005 | 0.1% | `generation_full_shared_up_gemm` (query_gemm, memory): GEMM 23×512×2048 (nvfp4)  → 单次 **0.0003 ms** × 10 层 = **0.003 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory): GEMM 23×2048×512 (nvfp4)  → 单次 **0.0003 ms** × 10 层 = **0.003 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory): mem-op 47,104B  → 单次 **0.0000 ms** × 10 层 = **0.000 ms** |
| Logits + Other | 0.429 | 4.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 23×248320×2048 (float16)  → 单次 **0.4286 ms** × 1 层 = **0.429 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 94,208B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **9.577** | **100%** | |

> 通信合计:1.73 ms(18.1%)  — 计算合计:7.84 ms(81.9%)  — 通信/计算 = 0.22×

## ISL=64000, `ppu_m890l` (SOL), BS=36, TPOT=10.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 0.893 | 8.9% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=36, s=None  → 单次 **0.0224 ms** × 30 层 = **0.673 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, memory): GEMM 36×14336×2048 (nvfp4)  → 单次 **0.0050 ms** × 30 层 = **0.149 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, memory): GEMM 36×2048×4096 (nvfp4)  → 单次 **0.0014 ms** × 30 层 = **0.043 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=36, s=None  → 单次 **0.0008 ms** × 30 层 = **0.023 ms**<br>`generation_gdn_norm` (query_mem_op, memory): mem-op 589,824B  → 单次 **0.0002 ms** × 30 层 = **0.005 ms** |
| GDN MoE AlltoAll | 1.278 | 12.8% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=36·topk=8, H=2048, D+C=589,824+1,179,648B, intra on bw=800,000,000,000B/s  → 单次 **0.0426 ms** × 30 层 = **1.278 ms** |
| GDN MoE Compute | 0.071 | 0.7% | `generation_gdn_moe` (query_moe, memory): MoE tok=2304·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0024 ms** × 30 层 = **0.071 ms** |
| GDN Router + Norm | 0.016 | 0.2% | `generation_gdn_router_gemm` (query_gemm, memory): GEMM 36×256×2048 (float16)  → 单次 **0.0004 ms** × 30 层 = **0.011 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory): mem-op 589,824B  → 单次 **0.0002 ms** × 30 层 = **0.005 ms** |
| GDN Shared Expert | 0.012 | 0.1% | `generation_gdn_shared_up_gemm` (query_gemm, memory): GEMM 36×512×2048 (nvfp4)  → 单次 **0.0002 ms** × 30 层 = **0.006 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory): GEMM 36×2048×512 (nvfp4)  → 单次 **0.0002 ms** × 30 层 = **0.006 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory): mem-op 73,728B  → 单次 **0.0000 ms** × 30 层 = **0.001 ms** |
| Full Attn Compute | 6.984 | 69.7% | `generation_attention` (query_generation_attention, memory): attn b=36 s=64176 n=16/n_kv=2 h=256  → 单次 **0.6950 ms** × 10 层 = **6.950 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 36×5120×2048 (nvfp4)  → 单次 **0.0018 ms** × 10 层 = **0.018 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 36×2048×4096 (nvfp4)  → 单次 **0.0014 ms** × 10 层 = **0.014 ms**<br>`generation_full_attn_norm` (query_mem_op, memory): mem-op 589,824B  → 单次 **0.0002 ms** × 10 层 = **0.002 ms** |
| Full MoE AlltoAll | 0.426 | 4.3% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=36·topk=8, H=2048, D+C=589,824+1,179,648B, intra on bw=800,000,000,000B/s  → 单次 **0.0426 ms** × 10 层 = **0.426 ms** |
| Full MoE Compute | 0.024 | 0.2% | `generation_full_moe` (query_moe, memory): MoE tok=2304·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0024 ms** × 10 层 = **0.024 ms** |
| Full Router + Norm | 0.005 | 0.1% | `generation_full_router_gemm` (query_gemm, memory): GEMM 36×256×2048 (float16)  → 单次 **0.0004 ms** × 10 层 = **0.004 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory): mem-op 589,824B  → 单次 **0.0002 ms** × 10 层 = **0.002 ms** |
| Full Shared Expert | 0.004 | 0.0% | `generation_full_shared_up_gemm` (query_gemm, memory): GEMM 36×512×2048 (nvfp4)  → 单次 **0.0002 ms** × 10 层 = **0.002 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory): GEMM 36×2048×512 (nvfp4)  → 单次 **0.0002 ms** × 10 层 = **0.002 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory): mem-op 73,728B  → 单次 **0.0000 ms** × 10 层 = **0.000 ms** |
| Logits + Other | 0.304 | 3.0% | `generation_logits_gemm` (query_gemm, memory): GEMM 36×248320×2048 (float16)  → 单次 **0.3045 ms** × 1 层 = **0.304 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 147,456B  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **10.017** | **100%** | |

> 通信合计:1.70 ms(17.0%)  — 计算合计:8.31 ms(83.0%)  — 通信/计算 = 0.21×

## ISL=4000, `ppu_m890p` (EMPIRICAL), BS=853, TPOT=45.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 18.492 | 40.5% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=853, s=None  → 单次 **0.5313 ms** × 30 层 = **15.938 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 853×14336×2048 (nvfp4)  → 单次 **0.0427 ms** × 30 层 = **1.282 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=853, s=None  → 单次 **0.0185 ms** × 30 层 = **0.555 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 853×2048×4096 (nvfp4)  → 单次 **0.0158 ms** × 30 层 = **0.473 ms**<br>`generation_gdn_norm` (query_mem_op, memory, empirical ÷0.51): mem-op 13,975,552B  → 单次 **0.0081 ms** × 30 层 = **0.244 ms** |
| GDN MoE AlltoAll | 6.099 | 13.4% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=853·topk=8, H=2048, D+C=13,975,552+27,951,104B, intra on bw=800,000,000,000B/s  → 单次 **0.2033 ms** × 30 层 = **6.099 ms** |
| GDN MoE Compute | 1.120 | 2.5% | `generation_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=54592·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0373 ms** × 30 层 = **1.120 ms** |
| GDN Router + Norm | 0.475 | 1.0% | `generation_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.51): mem-op 13,975,552B  → 单次 **0.0081 ms** × 30 层 = **0.244 ms**<br>`generation_gdn_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 853×256×2048 (float16)  → 单次 **0.0077 ms** × 30 层 = **0.231 ms** |
| GDN Shared Expert | 0.490 | 1.1% | `generation_gdn_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 853×512×2048 (nvfp4)  → 单次 **0.0063 ms** × 30 层 = **0.190 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 853×2048×512 (nvfp4)  → 单次 **0.0063 ms** × 30 层 = **0.190 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.14): mem-op 1,746,944B  → 单次 **0.0036 ms** × 30 层 = **0.109 ms** |
| Full Attn Compute | 13.601 | 29.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=853 s=4176 n=16/n_kv=2 h=256  → 单次 **1.3178 ms** × 10 层 = **13.178 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 853×5120×2048 (nvfp4)  → 单次 **0.0185 ms** × 10 层 = **0.185 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 853×2048×4096 (nvfp4)  → 单次 **0.0158 ms** × 10 层 = **0.158 ms**<br>`generation_full_attn_norm` (query_mem_op, memory, empirical ÷0.51): mem-op 13,975,552B  → 单次 **0.0081 ms** × 10 层 = **0.081 ms** |
| Full MoE AlltoAll | 2.033 | 4.5% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=853·topk=8, H=2048, D+C=13,975,552+27,951,104B, intra on bw=800,000,000,000B/s  → 单次 **0.2033 ms** × 10 层 = **2.033 ms** |
| Full MoE Compute | 0.373 | 0.8% | `generation_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=54592·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0373 ms** × 10 层 = **0.373 ms** |
| Full Router + Norm | 0.158 | 0.3% | `generation_full_ffn_norm` (query_mem_op, memory, empirical ÷0.51): mem-op 13,975,552B  → 单次 **0.0081 ms** × 10 层 = **0.081 ms**<br>`generation_full_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 853×256×2048 (float16)  → 单次 **0.0077 ms** × 10 层 = **0.077 ms** |
| Full Shared Expert | 0.163 | 0.4% | `generation_full_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 853×512×2048 (nvfp4)  → 单次 **0.0063 ms** × 10 层 = **0.063 ms**<br>`generation_full_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 853×2048×512 (nvfp4)  → 单次 **0.0063 ms** × 10 层 = **0.063 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory, empirical ÷0.14): mem-op 1,746,944B  → 单次 **0.0036 ms** × 10 层 = **0.036 ms** |
| Logits + Other | 2.618 | 5.7% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 853×248320×2048 (float16)  → 单次 **2.6133 ms** × 1 层 = **2.613 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.24): mem-op 3,493,888B  → 单次 **0.0043 ms** × 1 层 = **0.004 ms** |
| **总计** | **45.624** | **100%** | |

> 通信合计:8.13 ms(17.8%)  — 计算合计:37.49 ms(82.2%)  — 通信/计算 = 0.22×

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=1740, TPOT=42.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 15.198 | 36.2% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=1740, s=None  → 单次 **0.4606 ms** × 30 层 = **13.818 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=1740, s=None  → 单次 **0.0160 ms** × 30 层 = **0.481 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1740×14336×2048 (nvfp4)  → 单次 **0.0147 ms** × 30 层 = **0.442 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1740×2048×4096 (nvfp4)  → 单次 **0.0078 ms** × 30 层 = **0.233 ms**<br>`generation_gdn_norm` (query_mem_op, memory, empirical ÷0.48): mem-op 28,508,160B  → 单次 **0.0075 ms** × 30 层 = **0.224 ms** |
| GDN MoE AlltoAll | 9.108 | 21.7% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1740·topk=8, H=2048, D+C=28,508,160+57,016,320B, intra on bw=900,000,000,000B/s  → 单次 **0.3036 ms** × 30 层 = **9.108 ms** |
| GDN MoE Compute | 0.622 | 1.5% | `generation_gdn_moe` (query_moe, memory, empirical ÷0.8): MoE tok=13920·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0207 ms** × 30 层 = **0.622 ms** |
| GDN Router + Norm | 0.416 | 1.0% | `generation_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.48): mem-op 28,508,160B  → 单次 **0.0075 ms** × 30 层 = **0.224 ms**<br>`generation_gdn_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1740×256×2048 (float16)  → 单次 **0.0064 ms** × 30 层 = **0.192 ms** |
| GDN Shared Expert | 0.436 | 1.0% | `generation_gdn_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1740×512×2048 (nvfp4)  → 单次 **0.0055 ms** × 30 层 = **0.165 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1740×2048×512 (nvfp4)  → 单次 **0.0055 ms** × 30 层 = **0.165 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.13): mem-op 3,563,520B  → 单次 **0.0036 ms** × 30 层 = **0.107 ms** |
| Full Attn Compute | 11.661 | 27.8% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=1740 s=4176 n=16/n_kv=2 h=256  → 单次 **1.1424 ms** × 10 层 = **11.424 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1740×5120×2048 (nvfp4)  → 单次 **0.0085 ms** × 10 层 = **0.085 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1740×2048×4096 (nvfp4)  → 单次 **0.0078 ms** × 10 层 = **0.078 ms**<br>`generation_full_attn_norm` (query_mem_op, memory, empirical ÷0.48): mem-op 28,508,160B  → 单次 **0.0075 ms** × 10 层 = **0.075 ms** |
| Full MoE AlltoAll | 3.036 | 7.2% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=1740·topk=8, H=2048, D+C=28,508,160+57,016,320B, intra on bw=900,000,000,000B/s  → 单次 **0.3036 ms** × 10 层 = **3.036 ms** |
| Full MoE Compute | 0.207 | 0.5% | `generation_full_moe` (query_moe, memory, empirical ÷0.8): MoE tok=13920·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0207 ms** × 10 层 = **0.207 ms** |
| Full Router + Norm | 0.139 | 0.3% | `generation_full_ffn_norm` (query_mem_op, memory, empirical ÷0.48): mem-op 28,508,160B  → 单次 **0.0075 ms** × 10 层 = **0.075 ms**<br>`generation_full_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1740×256×2048 (float16)  → 单次 **0.0064 ms** × 10 层 = **0.064 ms** |
| Full Shared Expert | 0.145 | 0.3% | `generation_full_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1740×512×2048 (nvfp4)  → 单次 **0.0055 ms** × 10 层 = **0.055 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1740×2048×512 (nvfp4)  → 单次 **0.0055 ms** × 10 层 = **0.055 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory, empirical ÷0.13): mem-op 3,563,520B  → 单次 **0.0036 ms** × 10 层 = **0.036 ms** |
| Logits + Other | 0.987 | 2.4% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 1740×248320×2048 (float16)  → 单次 **0.9832 ms** × 1 层 = **0.983 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.22): mem-op 7,127,040B  → 单次 **0.0041 ms** × 1 层 = **0.004 ms** |
| **总计** | **41.955** | **100%** | |

> 通信合计:12.14 ms(28.9%)  — 计算合计:29.81 ms(71.1%)  — 通信/计算 = 0.41×

## ISL=4000, `ppu_m890l` (EMPIRICAL), BS=554, TPOT=31.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 12.226 | 38.7% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=554, s=None  → 单次 **0.3450 ms** × 30 层 = **10.351 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 554×14336×2048 (nvfp4)  → 单次 **0.0315 ms** × 30 层 = **0.946 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 554×2048×4096 (nvfp4)  → 单次 **0.0126 ms** × 30 层 = **0.378 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=554, s=None  → 单次 **0.0120 ms** × 30 层 = **0.360 ms**<br>`generation_gdn_norm` (query_mem_op, memory, empirical ÷0.42): mem-op 9,076,736B  → 单次 **0.0063 ms** × 30 层 = **0.190 ms** |
| GDN MoE AlltoAll | 4.803 | 15.2% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=554·topk=8, H=2048, D+C=9,076,736+18,153,472B, intra on bw=800,000,000,000B/s  → 单次 **0.1601 ms** × 30 层 = **4.803 ms** |
| GDN MoE Compute | 0.833 | 2.6% | `generation_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=35456·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0278 ms** × 30 层 = **0.833 ms** |
| GDN Router + Norm | 0.397 | 1.3% | `generation_gdn_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 554×256×2048 (float16)  → 单次 **0.0069 ms** × 30 层 = **0.207 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.42): mem-op 9,076,736B  → 单次 **0.0063 ms** × 30 层 = **0.190 ms** |
| GDN Shared Expert | 0.459 | 1.5% | `generation_gdn_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 554×512×2048 (nvfp4)  → 单次 **0.0059 ms** × 30 层 = **0.178 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 554×2048×512 (nvfp4)  → 单次 **0.0059 ms** × 30 层 = **0.178 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.098): mem-op 1,134,592B  → 单次 **0.0034 ms** × 30 层 = **0.103 ms** |
| Full Attn Compute | 8.892 | 28.1% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=554 s=4176 n=16/n_kv=2 h=256  → 单次 **0.8558 ms** × 10 层 = **8.558 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 554×5120×2048 (nvfp4)  → 单次 **0.0145 ms** × 10 层 = **0.145 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 554×2048×4096 (nvfp4)  → 单次 **0.0126 ms** × 10 层 = **0.126 ms**<br>`generation_full_attn_norm` (query_mem_op, memory, empirical ÷0.42): mem-op 9,076,736B  → 单次 **0.0063 ms** × 10 层 = **0.063 ms** |
| Full MoE AlltoAll | 1.601 | 5.1% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=554·topk=8, H=2048, D+C=9,076,736+18,153,472B, intra on bw=800,000,000,000B/s  → 单次 **0.1601 ms** × 10 层 = **1.601 ms** |
| Full MoE Compute | 0.278 | 0.9% | `generation_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=35456·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0278 ms** × 10 层 = **0.278 ms** |
| Full Router + Norm | 0.132 | 0.4% | `generation_full_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 554×256×2048 (float16)  → 单次 **0.0069 ms** × 10 层 = **0.069 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory, empirical ÷0.42): mem-op 9,076,736B  → 单次 **0.0063 ms** × 10 层 = **0.063 ms** |
| Full Shared Expert | 0.153 | 0.5% | `generation_full_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 554×512×2048 (nvfp4)  → 单次 **0.0059 ms** × 10 层 = **0.059 ms**<br>`generation_full_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 554×2048×512 (nvfp4)  → 单次 **0.0059 ms** × 10 层 = **0.059 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory, empirical ÷0.098): mem-op 1,134,592B  → 单次 **0.0034 ms** × 10 层 = **0.034 ms** |
| Logits + Other | 1.843 | 5.8% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 554×248320×2048 (float16)  → 单次 **1.8390 ms** × 1 层 = **1.839 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.17): mem-op 2,269,184B  → 单次 **0.0038 ms** × 1 层 = **0.004 ms** |
| **总计** | **31.617** | **100%** | |

> 通信合计:6.40 ms(20.3%)  — 计算合计:25.21 ms(79.7%)  — 通信/计算 = 0.25×

## ISL=4000, `ppu_m530` (EMPIRICAL), BS=354, TPOT=30.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 11.198 | 36.6% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=354, s=None  → 单次 **0.3124 ms** × 30 层 = **9.371 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 354×14336×2048 (nvfp4)  → 单次 **0.0315 ms** × 30 层 = **0.944 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 354×2048×4096 (nvfp4)  → 单次 **0.0126 ms** × 30 层 = **0.377 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=354, s=None  → 单次 **0.0109 ms** × 30 层 = **0.326 ms**<br>`generation_gdn_norm` (query_mem_op, memory, empirical ÷0.4): mem-op 5,799,936B  → 单次 **0.0060 ms** × 30 层 = **0.181 ms** |
| GDN MoE AlltoAll | 5.471 | 17.9% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=354·topk=8, H=2048, D+C=5,799,936+11,599,872B, intra on bw=400,000,000,000B/s  → 单次 **0.1824 ms** × 30 层 = **5.471 ms** |
| GDN MoE Compute | 0.830 | 2.7% | `generation_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=22656·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0277 ms** × 30 层 = **0.830 ms** |
| GDN Router + Norm | 0.387 | 1.3% | `generation_gdn_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 354×256×2048 (float16)  → 单次 **0.0069 ms** × 30 层 = **0.207 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.4): mem-op 5,799,936B  → 单次 **0.0060 ms** × 30 层 = **0.181 ms** |
| GDN Shared Expert | 0.458 | 1.5% | `generation_gdn_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 354×512×2048 (nvfp4)  → 单次 **0.0059 ms** × 30 层 = **0.178 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 354×2048×512 (nvfp4)  → 单次 **0.0059 ms** × 30 层 = **0.178 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.089): mem-op 724,992B  → 单次 **0.0034 ms** × 30 层 = **0.101 ms** |
| Full Attn Compute | 8.078 | 26.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=354 s=4176 n=16/n_kv=2 h=256  → 单次 **0.7747 ms** × 10 层 = **7.747 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 354×5120×2048 (nvfp4)  → 单次 **0.0144 ms** × 10 层 = **0.144 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 354×2048×4096 (nvfp4)  → 单次 **0.0126 ms** × 10 层 = **0.126 ms**<br>`generation_full_attn_norm` (query_mem_op, memory, empirical ÷0.4): mem-op 5,799,936B  → 单次 **0.0060 ms** × 10 层 = **0.060 ms** |
| Full MoE AlltoAll | 1.824 | 6.0% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=354·topk=8, H=2048, D+C=5,799,936+11,599,872B, intra on bw=400,000,000,000B/s  → 单次 **0.1824 ms** × 10 层 = **1.824 ms** |
| Full MoE Compute | 0.277 | 0.9% | `generation_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=22656·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0277 ms** × 10 层 = **0.277 ms** |
| Full Router + Norm | 0.129 | 0.4% | `generation_full_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 354×256×2048 (float16)  → 单次 **0.0069 ms** × 10 层 = **0.069 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory, empirical ÷0.4): mem-op 5,799,936B  → 单次 **0.0060 ms** × 10 层 = **0.060 ms** |
| Full Shared Expert | 0.153 | 0.5% | `generation_full_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 354×512×2048 (nvfp4)  → 单次 **0.0059 ms** × 10 层 = **0.059 ms**<br>`generation_full_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 354×2048×512 (nvfp4)  → 单次 **0.0059 ms** × 10 层 = **0.059 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory, empirical ÷0.089): mem-op 724,992B  → 单次 **0.0034 ms** × 10 层 = **0.034 ms** |
| Logits + Other | 1.833 | 6.0% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 354×248320×2048 (float16)  → 单次 **1.8296 ms** × 1 层 = **1.830 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.16): mem-op 1,449,984B  → 单次 **0.0038 ms** × 1 层 = **0.004 ms** |
| **总计** | **30.637** | **100%** | |

> 通信合计:7.29 ms(23.8%)  — 计算合计:23.34 ms(76.2%)  — 通信/计算 = 0.31×

## ISL=4000, `h20` (EMPIRICAL), BS=662, TPOT=50.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 17.286 | 34.6% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=662, s=None  → 单次 **0.3419 ms** × 30 层 = **10.258 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 662×14336×2048 (fp8)  → 单次 **0.1642 ms** × 30 层 = **4.925 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 662×2048×4096 (fp8)  → 单次 **0.0519 ms** × 30 层 = **1.557 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=662, s=None  → 单次 **0.0119 ms** × 30 层 = **0.357 ms**<br>`generation_gdn_norm` (query_mem_op, memory, empirical ÷0.42): mem-op 10,846,208B  → 单次 **0.0063 ms** × 30 层 = **0.189 ms** |
| GDN MoE AlltoAll | 7.504 | 15.0% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=662·topk=8, H=2048, D+C=10,846,208+21,692,416B, intra on bw=450,000,000,000B/s  → 单次 **0.2501 ms** × 30 层 = **7.504 ms** |
| GDN MoE Compute | 4.221 | 8.5% | `generation_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=5296·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.1407 ms** × 30 层 = **4.221 ms** |
| GDN Router + Norm | 0.515 | 1.0% | `generation_gdn_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 662×256×2048 (float16)  → 单次 **0.0109 ms** × 30 层 = **0.326 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.42): mem-op 10,846,208B  → 单次 **0.0063 ms** × 30 层 = **0.189 ms** |
| GDN Shared Expert | 0.754 | 1.5% | `generation_gdn_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 662×512×2048 (fp8)  → 单次 **0.0109 ms** × 30 层 = **0.326 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 662×2048×512 (fp8)  → 单次 **0.0109 ms** × 30 层 = **0.326 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.097): mem-op 1,355,776B  → 单次 **0.0034 ms** × 30 层 = **0.102 ms** |
| Full Attn Compute | 9.649 | 19.3% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=662 s=4176 n=16/n_kv=2 h=256  → 单次 **0.8481 ms** × 10 层 = **8.481 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 662×5120×2048 (fp8)  → 单次 **0.0586 ms** × 10 层 = **0.586 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 662×2048×4096 (fp8)  → 单次 **0.0519 ms** × 10 层 = **0.519 ms**<br>`generation_full_attn_norm` (query_mem_op, memory, empirical ÷0.42): mem-op 10,846,208B  → 单次 **0.0063 ms** × 10 层 = **0.063 ms** |
| Full MoE AlltoAll | 2.501 | 5.0% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=662·topk=8, H=2048, D+C=10,846,208+21,692,416B, intra on bw=450,000,000,000B/s  → 单次 **0.2501 ms** × 10 层 = **2.501 ms** |
| Full MoE Compute | 1.407 | 2.8% | `generation_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=5296·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.1407 ms** × 10 层 = **1.407 ms** |
| Full Router + Norm | 0.172 | 0.3% | `generation_full_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 662×256×2048 (float16)  → 单次 **0.0109 ms** × 10 层 = **0.109 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory, empirical ÷0.42): mem-op 10,846,208B  → 单次 **0.0063 ms** × 10 层 = **0.063 ms** |
| Full Shared Expert | 0.251 | 0.5% | `generation_full_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 662×512×2048 (fp8)  → 单次 **0.0109 ms** × 10 层 = **0.109 ms**<br>`generation_full_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 662×2048×512 (fp8)  → 单次 **0.0109 ms** × 10 层 = **0.109 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory, empirical ÷0.097): mem-op 1,355,776B  → 单次 **0.0034 ms** × 10 层 = **0.034 ms** |
| Logits + Other | 5.691 | 11.4% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 662×248320×2048 (float16)  → 单次 **5.6869 ms** × 1 层 = **5.687 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.17): mem-op 2,711,552B  → 单次 **0.0038 ms** × 1 层 = **0.004 ms** |
| **总计** | **49.952** | **100%** | |

> 通信合计:10.01 ms(20.0%)  — 计算合计:39.95 ms(80.0%)  — 通信/计算 = 0.25×

## ISL=32000, `ppu_m890p` (EMPIRICAL), BS=111, TPOT=21.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 2.806 | 12.8% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=111, s=None  → 单次 **0.0691 ms** × 30 层 = **2.074 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 111×14336×2048 (nvfp4)  → 单次 **0.0114 ms** × 30 层 = **0.343 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 111×2048×4096 (nvfp4)  → 单次 **0.0069 ms** × 30 层 = **0.206 ms**<br>`generation_gdn_norm` (query_mem_op, memory, empirical ÷0.15): mem-op 1,818,624B  → 单次 **0.0037 ms** × 30 层 = **0.110 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=111, s=None  → 单次 **0.0024 ms** × 30 层 = **0.072 ms** |
| GDN MoE AlltoAll | 2.881 | 13.1% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=111·topk=8, H=2048, D+C=1,818,624+3,637,248B, intra on bw=800,000,000,000B/s  → 单次 **0.0960 ms** × 30 层 = **2.881 ms** |
| GDN MoE Compute | 0.276 | 1.3% | `generation_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=7104·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0092 ms** × 30 层 = **0.276 ms** |
| GDN Router + Norm | 0.277 | 1.3% | `generation_gdn_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 111×256×2048 (float16)  → 单次 **0.0056 ms** × 30 层 = **0.167 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.15): mem-op 1,818,624B  → 单次 **0.0037 ms** × 30 层 = **0.110 ms** |
| GDN Shared Expert | 0.409 | 1.9% | `generation_gdn_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 111×512×2048 (nvfp4)  → 单次 **0.0053 ms** × 30 层 = **0.158 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 111×2048×512 (nvfp4)  → 单次 **0.0053 ms** × 30 层 = **0.158 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.022): mem-op 227,328B  → 单次 **0.0031 ms** × 30 层 = **0.093 ms** |
| Full Attn Compute | 13.594 | 62.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=111 s=32176 n=16/n_kv=2 h=256  → 单次 **1.3415 ms** × 10 层 = **13.415 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 111×5120×2048 (nvfp4)  → 单次 **0.0073 ms** × 10 层 = **0.073 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 111×2048×4096 (nvfp4)  → 单次 **0.0069 ms** × 10 层 = **0.069 ms**<br>`generation_full_attn_norm` (query_mem_op, memory, empirical ÷0.15): mem-op 1,818,624B  → 单次 **0.0037 ms** × 10 层 = **0.037 ms** |
| Full MoE AlltoAll | 0.960 | 4.4% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=111·topk=8, H=2048, D+C=1,818,624+3,637,248B, intra on bw=800,000,000,000B/s  → 单次 **0.0960 ms** × 10 层 = **0.960 ms** |
| Full MoE Compute | 0.092 | 0.4% | `generation_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=7104·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0092 ms** × 10 层 = **0.092 ms** |
| Full Router + Norm | 0.092 | 0.4% | `generation_full_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 111×256×2048 (float16)  → 单次 **0.0056 ms** × 10 层 = **0.056 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory, empirical ÷0.15): mem-op 1,818,624B  → 单次 **0.0037 ms** × 10 层 = **0.037 ms** |
| Full Shared Expert | 0.136 | 0.6% | `generation_full_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 111×512×2048 (nvfp4)  → 单次 **0.0053 ms** × 10 层 = **0.053 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 111×2048×512 (nvfp4)  → 单次 **0.0053 ms** × 10 层 = **0.053 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory, empirical ÷0.022): mem-op 227,328B  → 单次 **0.0031 ms** × 10 层 = **0.031 ms** |
| Logits + Other | 0.398 | 1.8% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 111×248320×2048 (float16)  → 单次 **0.3944 ms** × 1 层 = **0.394 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.042): mem-op 454,656B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| **总计** | **21.923** | **100%** | |

> 通信合计:3.84 ms(17.5%)  — 计算合计:18.08 ms(82.5%)  — 通信/计算 = 0.21×

## ISL=32000, `ppu_m890l` (EMPIRICAL), BS=72, TPOT=16.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 2.039 | 12.6% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=72, s=None  → 单次 **0.0448 ms** × 30 层 = **1.345 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 72×14336×2048 (nvfp4)  → 单次 **0.0113 ms** × 30 层 = **0.339 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 72×2048×4096 (nvfp4)  → 单次 **0.0068 ms** × 30 层 = **0.205 ms**<br>`generation_gdn_norm` (query_mem_op, memory, empirical ÷0.1): mem-op 1,179,648B  → 单次 **0.0034 ms** × 30 层 = **0.103 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=72, s=None  → 单次 **0.0016 ms** × 30 层 = **0.047 ms** |
| GDN MoE AlltoAll | 2.712 | 16.8% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=72·topk=8, H=2048, D+C=1,179,648+2,359,296B, intra on bw=800,000,000,000B/s  → 单次 **0.0904 ms** × 30 层 = **2.712 ms** |
| GDN MoE Compute | 0.248 | 1.5% | `generation_gdn_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4608·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0083 ms** × 30 层 = **0.248 ms** |
| GDN Router + Norm | 0.268 | 1.7% | `generation_gdn_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 72×256×2048 (float16)  → 单次 **0.0055 ms** × 30 层 = **0.165 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.1): mem-op 1,179,648B  → 单次 **0.0034 ms** × 30 层 = **0.103 ms** |
| GDN Shared Expert | 0.407 | 2.5% | `generation_gdn_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 72×512×2048 (nvfp4)  → 单次 **0.0053 ms** × 30 层 = **0.158 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 72×2048×512 (nvfp4)  → 单次 **0.0053 ms** × 30 层 = **0.158 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.014): mem-op 147,456B  → 单次 **0.0031 ms** × 30 层 = **0.092 ms** |
| Full Attn Compute | 8.877 | 55.0% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=72 s=32176 n=16/n_kv=2 h=256  → 单次 **0.8702 ms** × 10 层 = **8.702 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 72×5120×2048 (nvfp4)  → 单次 **0.0073 ms** × 10 层 = **0.073 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 72×2048×4096 (nvfp4)  → 单次 **0.0068 ms** × 10 层 = **0.068 ms**<br>`generation_full_attn_norm` (query_mem_op, memory, empirical ÷0.1): mem-op 1,179,648B  → 单次 **0.0034 ms** × 10 层 = **0.034 ms** |
| Full MoE AlltoAll | 0.904 | 5.6% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=72·topk=8, H=2048, D+C=1,179,648+2,359,296B, intra on bw=800,000,000,000B/s  → 单次 **0.0904 ms** × 10 层 = **0.904 ms** |
| Full MoE Compute | 0.083 | 0.5% | `generation_full_moe` (query_moe, memory, empirical ÷0.8): MoE tok=4608·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0083 ms** × 10 层 = **0.083 ms** |
| Full Router + Norm | 0.089 | 0.6% | `generation_full_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 72×256×2048 (float16)  → 单次 **0.0055 ms** × 10 层 = **0.055 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory, empirical ÷0.1): mem-op 1,179,648B  → 单次 **0.0034 ms** × 10 层 = **0.034 ms** |
| Full Shared Expert | 0.136 | 0.8% | `generation_full_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 72×512×2048 (nvfp4)  → 单次 **0.0053 ms** × 10 层 = **0.053 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 72×2048×512 (nvfp4)  → 单次 **0.0053 ms** × 10 层 = **0.053 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory, empirical ÷0.014): mem-op 147,456B  → 单次 **0.0031 ms** × 10 层 = **0.031 ms** |
| Logits + Other | 0.390 | 2.4% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 72×248320×2048 (float16)  → 单次 **0.3872 ms** × 1 层 = **0.387 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.028): mem-op 294,912B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| **总计** | **16.154** | **100%** | |

> 通信合计:3.62 ms(22.4%)  — 计算合计:12.54 ms(77.6%)  — 通信/计算 = 0.29×

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=227, TPOT=20.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 2.386 | 11.8% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=227, s=None  → 单次 **0.0601 ms** × 30 层 = **1.803 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 227×14336×2048 (nvfp4)  → 单次 **0.0079 ms** × 30 层 = **0.237 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 227×2048×4096 (nvfp4)  → 单次 **0.0059 ms** × 30 层 = **0.176 ms**<br>`generation_gdn_norm` (query_mem_op, memory, empirical ÷0.13): mem-op 3,719,168B  → 单次 **0.0036 ms** × 30 层 = **0.107 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=227, s=None  → 单次 **0.0021 ms** × 30 层 = **0.063 ms** |
| GDN MoE AlltoAll | 3.275 | 16.2% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=227·topk=8, H=2048, D+C=3,719,168+7,438,336B, intra on bw=900,000,000,000B/s  → 单次 **0.1092 ms** × 30 层 = **3.275 ms** |
| GDN MoE Compute | 0.442 | 2.2% | `generation_gdn_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1816·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0147 ms** × 30 层 = **0.442 ms** |
| GDN Router + Norm | 0.267 | 1.3% | `generation_gdn_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 227×256×2048 (float16)  → 单次 **0.0053 ms** × 30 层 = **0.160 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.13): mem-op 3,719,168B  → 单次 **0.0036 ms** × 30 层 = **0.107 ms** |
| GDN Shared Expert | 0.401 | 2.0% | `generation_gdn_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 227×512×2048 (nvfp4)  → 单次 **0.0051 ms** × 30 层 = **0.154 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 227×2048×512 (nvfp4)  → 单次 **0.0051 ms** × 30 层 = **0.154 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.019): mem-op 464,896B  → 单次 **0.0031 ms** × 30 层 = **0.092 ms** |
| Full Attn Compute | 11.815 | 58.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=227 s=32176 n=16/n_kv=2 h=256  → 单次 **1.1660 ms** × 10 层 = **11.660 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 227×5120×2048 (nvfp4)  → 单次 **0.0061 ms** × 10 层 = **0.061 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 227×2048×4096 (nvfp4)  → 单次 **0.0059 ms** × 10 层 = **0.059 ms**<br>`generation_full_attn_norm` (query_mem_op, memory, empirical ÷0.13): mem-op 3,719,168B  → 单次 **0.0036 ms** × 10 层 = **0.036 ms** |
| Full MoE AlltoAll | 1.092 | 5.4% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=227·topk=8, H=2048, D+C=3,719,168+7,438,336B, intra on bw=900,000,000,000B/s  → 单次 **0.1092 ms** × 10 层 = **1.092 ms** |
| Full MoE Compute | 0.147 | 0.7% | `generation_full_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1816·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0147 ms** × 10 层 = **0.147 ms** |
| Full Router + Norm | 0.089 | 0.4% | `generation_full_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 227×256×2048 (float16)  → 单次 **0.0053 ms** × 10 层 = **0.053 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory, empirical ÷0.13): mem-op 3,719,168B  → 单次 **0.0036 ms** × 10 层 = **0.036 ms** |
| Full Shared Expert | 0.134 | 0.7% | `generation_full_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 227×512×2048 (nvfp4)  → 单次 **0.0051 ms** × 10 层 = **0.051 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 227×2048×512 (nvfp4)  → 单次 **0.0051 ms** × 10 层 = **0.051 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory, empirical ÷0.019): mem-op 464,896B  → 单次 **0.0031 ms** × 10 层 = **0.031 ms** |
| Logits + Other | 0.180 | 0.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 227×248320×2048 (float16)  → 单次 **0.1767 ms** × 1 层 = **0.177 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.037): mem-op 929,792B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| **总计** | **20.228** | **100%** | |

> 通信合计:4.37 ms(21.6%)  — 计算合计:15.86 ms(78.4%)  — 通信/计算 = 0.28×

## ISL=32000, `h20` (EMPIRICAL), BS=105, TPOT=21.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 3.094 | 14.3% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=105, s=None  → 单次 **0.0542 ms** × 30 层 = **1.627 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 105×14336×2048 (fp8)  → 单次 **0.0310 ms** × 30 层 = **0.931 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 105×2048×4096 (fp8)  → 单次 **0.0124 ms** × 30 层 = **0.373 ms**<br>`generation_gdn_norm` (query_mem_op, memory, empirical ÷0.12): mem-op 1,720,320B  → 单次 **0.0035 ms** × 30 层 = **0.106 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=105, s=None  → 单次 **0.0019 ms** × 30 层 = **0.057 ms** |
| GDN MoE AlltoAll | 3.210 | 14.9% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=105·topk=8, H=2048, D+C=1,720,320+3,440,640B, intra on bw=450,000,000,000B/s  → 单次 **0.1070 ms** × 30 层 = **3.210 ms** |
| GDN MoE Compute | 1.114 | 5.2% | `generation_gdn_moe` (query_moe, memory, empirical ÷0.8): MoE tok=840·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0371 ms** × 30 层 = **1.114 ms** |
| GDN Router + Norm | 0.284 | 1.3% | `generation_gdn_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 105×256×2048 (float16)  → 单次 **0.0059 ms** × 30 层 = **0.178 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.12): mem-op 1,720,320B  → 单次 **0.0035 ms** × 30 层 = **0.106 ms** |
| GDN Shared Expert | 0.448 | 2.1% | `generation_gdn_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 105×512×2048 (fp8)  → 单次 **0.0059 ms** × 30 层 = **0.178 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 105×2048×512 (fp8)  → 单次 **0.0059 ms** × 30 层 = **0.178 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.017): mem-op 215,040B  → 单次 **0.0031 ms** × 30 层 = **0.092 ms** |
| Full Attn Compute | 10.826 | 50.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=105 s=32176 n=16/n_kv=2 h=256  → 单次 **1.0524 ms** × 10 层 = **10.524 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 105×5120×2048 (fp8)  → 单次 **0.0143 ms** × 10 层 = **0.143 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 105×2048×4096 (fp8)  → 单次 **0.0124 ms** × 10 层 = **0.124 ms**<br>`generation_full_attn_norm` (query_mem_op, memory, empirical ÷0.12): mem-op 1,720,320B  → 单次 **0.0035 ms** × 10 层 = **0.035 ms** |
| Full MoE AlltoAll | 1.070 | 5.0% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=105·topk=8, H=2048, D+C=1,720,320+3,440,640B, intra on bw=450,000,000,000B/s  → 单次 **0.1070 ms** × 10 层 = **1.070 ms** |
| Full MoE Compute | 0.371 | 1.7% | `generation_full_moe` (query_moe, memory, empirical ÷0.8): MoE tok=840·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0371 ms** × 10 层 = **0.371 ms** |
| Full Router + Norm | 0.095 | 0.4% | `generation_full_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 105×256×2048 (float16)  → 单次 **0.0059 ms** × 10 层 = **0.059 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory, empirical ÷0.12): mem-op 1,720,320B  → 单次 **0.0035 ms** × 10 层 = **0.035 ms** |
| Full Shared Expert | 0.149 | 0.7% | `generation_full_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 105×512×2048 (fp8)  → 单次 **0.0059 ms** × 10 层 = **0.059 ms**<br>`generation_full_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 105×2048×512 (fp8)  → 单次 **0.0059 ms** × 10 层 = **0.059 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory, empirical ÷0.017): mem-op 215,040B  → 单次 **0.0031 ms** × 10 层 = **0.031 ms** |
| Logits + Other | 0.905 | 4.2% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 105×248320×2048 (float16)  → 单次 **0.9020 ms** × 1 层 = **0.902 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.034): mem-op 430,080B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| **总计** | **21.565** | **100%** | |

> 通信合计:4.28 ms(19.8%)  — 计算合计:17.29 ms(80.2%)  — 通信/计算 = 0.25×

## ISL=32000, `ppu_m530` (EMPIRICAL), BS=46, TPOT=15.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 2.003 | 12.8% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=46, s=None  → 单次 **0.0406 ms** × 30 层 = **1.218 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 46×14336×2048 (nvfp4)  → 单次 **0.0138 ms** × 30 层 = **0.415 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 46×2048×4096 (nvfp4)  → 单次 **0.0075 ms** × 30 层 = **0.226 ms**<br>`generation_gdn_norm` (query_mem_op, memory, empirical ÷0.093): mem-op 753,664B  → 单次 **0.0034 ms** × 30 层 = **0.102 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=46, s=None  → 单次 **0.0014 ms** × 30 层 = **0.042 ms** |
| GDN MoE AlltoAll | 2.799 | 17.9% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=46·topk=8, H=2048, D+C=753,664+1,507,328B, intra on bw=400,000,000,000B/s  → 单次 **0.0933 ms** × 30 层 = **2.799 ms** |
| GDN MoE Compute | 0.279 | 1.8% | `generation_gdn_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2944·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0093 ms** × 30 层 = **0.279 ms** |
| GDN Router + Norm | 0.271 | 1.7% | `generation_gdn_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 46×256×2048 (float16)  → 单次 **0.0057 ms** × 30 层 = **0.170 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.093): mem-op 753,664B  → 单次 **0.0034 ms** × 30 层 = **0.102 ms** |
| GDN Shared Expert | 0.412 | 2.6% | `generation_gdn_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 46×512×2048 (nvfp4)  → 单次 **0.0053 ms** × 30 层 = **0.160 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 46×2048×512 (nvfp4)  → 单次 **0.0053 ms** × 30 层 = **0.160 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.013): mem-op 94,208B  → 单次 **0.0030 ms** × 30 层 = **0.091 ms** |
| Full Attn Compute | 8.067 | 51.6% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=46 s=32176 n=16/n_kv=2 h=256  → 单次 **0.7876 ms** × 10 层 = **7.876 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 46×5120×2048 (nvfp4)  → 单次 **0.0082 ms** × 10 层 = **0.082 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 46×2048×4096 (nvfp4)  → 单次 **0.0075 ms** × 10 层 = **0.075 ms**<br>`generation_full_attn_norm` (query_mem_op, memory, empirical ÷0.093): mem-op 753,664B  → 单次 **0.0034 ms** × 10 层 = **0.034 ms** |
| Full MoE AlltoAll | 0.933 | 6.0% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=46·topk=8, H=2048, D+C=753,664+1,507,328B, intra on bw=400,000,000,000B/s  → 单次 **0.0933 ms** × 10 层 = **0.933 ms** |
| Full MoE Compute | 0.093 | 0.6% | `generation_full_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2944·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0093 ms** × 10 层 = **0.093 ms** |
| Full Router + Norm | 0.090 | 0.6% | `generation_full_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 46×256×2048 (float16)  → 单次 **0.0057 ms** × 10 层 = **0.057 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory, empirical ÷0.093): mem-op 753,664B  → 单次 **0.0034 ms** × 10 层 = **0.034 ms** |
| Full Shared Expert | 0.137 | 0.9% | `generation_full_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 46×512×2048 (nvfp4)  → 单次 **0.0053 ms** × 10 层 = **0.053 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 46×2048×512 (nvfp4)  → 单次 **0.0053 ms** × 10 层 = **0.053 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory, empirical ÷0.013): mem-op 94,208B  → 单次 **0.0030 ms** × 10 层 = **0.030 ms** |
| Logits + Other | 0.545 | 3.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 46×248320×2048 (float16)  → 单次 **0.5417 ms** × 1 层 = **0.542 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.025): mem-op 188,416B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| **总计** | **15.630** | **100%** | |

> 通信合计:3.73 ms(23.9%)  — 计算合计:11.90 ms(76.1%)  — 通信/计算 = 0.31×

## ISL=64000, `h20` (EMPIRICAL), BS=52, TPOT=18.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1.729 | 9.1% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=52, s=None  → 单次 **0.0269 ms** × 30 层 = **0.806 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 52×14336×2048 (fp8)  → 单次 **0.0179 ms** × 30 层 = **0.537 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 52×2048×4096 (fp8)  → 单次 **0.0087 ms** × 30 层 = **0.261 ms**<br>`generation_gdn_norm` (query_mem_op, memory, empirical ÷0.064): mem-op 851,968B  → 单次 **0.0033 ms** × 30 层 = **0.098 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=52, s=None  → 单次 **0.0009 ms** × 30 层 = **0.028 ms** |
| GDN MoE AlltoAll | 2.801 | 14.8% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=52·topk=8, H=2048, D+C=851,968+1,703,936B, intra on bw=450,000,000,000B/s  → 单次 **0.0934 ms** × 30 层 = **2.801 ms** |
| GDN MoE Compute | 1.092 | 5.8% | `generation_gdn_moe` (query_moe, memory, empirical ÷0.8): MoE tok=416·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0364 ms** × 30 层 = **1.092 ms** |
| GDN Router + Norm | 0.262 | 1.4% | `generation_gdn_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 52×256×2048 (float16)  → 单次 **0.0055 ms** × 30 层 = **0.164 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.064): mem-op 851,968B  → 单次 **0.0033 ms** × 30 层 = **0.098 ms** |
| GDN Shared Expert | 0.419 | 2.2% | `generation_gdn_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 52×512×2048 (fp8)  → 单次 **0.0055 ms** × 30 层 = **0.164 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 52×2048×512 (fp8)  → 单次 **0.0055 ms** × 30 层 = **0.164 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.0086): mem-op 106,496B  → 单次 **0.0030 ms** × 30 层 = **0.091 ms** |
| Full Attn Compute | 10.622 | 56.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=52 s=64176 n=16/n_kv=2 h=256  → 单次 **1.0407 ms** × 10 层 = **10.407 ms**<br>`generation_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 52×5120×2048 (fp8)  → 单次 **0.0096 ms** × 10 层 = **0.096 ms**<br>`generation_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 52×2048×4096 (fp8)  → 单次 **0.0087 ms** × 10 层 = **0.087 ms**<br>`generation_full_attn_norm` (query_mem_op, memory, empirical ÷0.064): mem-op 851,968B  → 单次 **0.0033 ms** × 10 层 = **0.033 ms** |
| Full MoE AlltoAll | 0.934 | 4.9% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=52·topk=8, H=2048, D+C=851,968+1,703,936B, intra on bw=450,000,000,000B/s  → 单次 **0.0934 ms** × 10 层 = **0.934 ms** |
| Full MoE Compute | 0.364 | 1.9% | `generation_full_moe` (query_moe, memory, empirical ÷0.8): MoE tok=416·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0364 ms** × 10 层 = **0.364 ms** |
| Full Router + Norm | 0.087 | 0.5% | `generation_full_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 52×256×2048 (float16)  → 单次 **0.0055 ms** × 10 层 = **0.055 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory, empirical ÷0.064): mem-op 851,968B  → 单次 **0.0033 ms** × 10 层 = **0.033 ms** |
| Full Shared Expert | 0.140 | 0.7% | `generation_full_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 52×512×2048 (fp8)  → 单次 **0.0055 ms** × 10 层 = **0.055 ms**<br>`generation_full_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 52×2048×512 (fp8)  → 单次 **0.0055 ms** × 10 层 = **0.055 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory, empirical ÷0.0086): mem-op 106,496B  → 单次 **0.0030 ms** × 10 层 = **0.030 ms** |
| Logits + Other | 0.450 | 2.4% | `generation_logits_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 52×248320×2048 (float16)  → 单次 **0.4467 ms** × 1 层 = **0.447 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.017): mem-op 212,992B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| **总计** | **18.899** | **100%** | |

> 通信合计:3.73 ms(19.8%)  — 计算合计:15.16 ms(80.2%)  — 通信/计算 = 0.25×

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=113, TPOT=18.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1.434 | 7.7% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=113, s=None  → 单次 **0.0299 ms** × 30 层 = **0.897 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 113×14336×2048 (nvfp4)  → 单次 **0.0077 ms** × 30 层 = **0.232 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 113×2048×4096 (nvfp4)  → 单次 **0.0058 ms** × 30 层 = **0.174 ms**<br>`generation_gdn_norm` (query_mem_op, memory, empirical ÷0.07): mem-op 1,851,392B  → 单次 **0.0033 ms** × 30 层 = **0.099 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=113, s=None  → 单次 **0.0010 ms** × 30 层 = **0.031 ms** |
| GDN MoE AlltoAll | 2.836 | 15.3% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=113·topk=8, H=2048, D+C=1,851,392+3,702,784B, intra on bw=900,000,000,000B/s  → 单次 **0.0945 ms** × 30 层 = **2.836 ms** |
| GDN MoE Compute | 0.429 | 2.3% | `generation_gdn_moe` (query_moe, memory, empirical ÷0.8): MoE tok=904·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0143 ms** × 30 层 = **0.429 ms** |
| GDN Router + Norm | 0.256 | 1.4% | `generation_gdn_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 113×256×2048 (float16)  → 单次 **0.0052 ms** × 30 层 = **0.157 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.07): mem-op 1,851,392B  → 单次 **0.0033 ms** × 30 层 = **0.099 ms** |
| GDN Shared Expert | 0.398 | 2.1% | `generation_gdn_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 113×512×2048 (nvfp4)  → 单次 **0.0051 ms** × 30 层 = **0.154 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 113×2048×512 (nvfp4)  → 单次 **0.0051 ms** × 30 层 = **0.154 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.0095): mem-op 231,424B  → 单次 **0.0030 ms** × 30 层 = **0.091 ms** |
| Full Attn Compute | 11.741 | 63.2% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=113 s=64176 n=16/n_kv=2 h=256  → 单次 **1.1590 ms** × 10 层 = **11.590 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 113×5120×2048 (nvfp4)  → 单次 **0.0060 ms** × 10 层 = **0.060 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 113×2048×4096 (nvfp4)  → 单次 **0.0058 ms** × 10 层 = **0.058 ms**<br>`generation_full_attn_norm` (query_mem_op, memory, empirical ÷0.07): mem-op 1,851,392B  → 单次 **0.0033 ms** × 10 层 = **0.033 ms** |
| Full MoE AlltoAll | 0.945 | 5.1% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=113·topk=8, H=2048, D+C=1,851,392+3,702,784B, intra on bw=900,000,000,000B/s  → 单次 **0.0945 ms** × 10 层 = **0.945 ms** |
| Full MoE Compute | 0.143 | 0.8% | `generation_full_moe` (query_moe, memory, empirical ÷0.8): MoE tok=904·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.0143 ms** × 10 层 = **0.143 ms** |
| Full Router + Norm | 0.085 | 0.5% | `generation_full_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 113×256×2048 (float16)  → 单次 **0.0052 ms** × 10 层 = **0.052 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory, empirical ÷0.07): mem-op 1,851,392B  → 单次 **0.0033 ms** × 10 层 = **0.033 ms** |
| Full Shared Expert | 0.133 | 0.7% | `generation_full_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 113×512×2048 (nvfp4)  → 单次 **0.0051 ms** × 10 层 = **0.051 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 113×2048×512 (nvfp4)  → 单次 **0.0051 ms** × 10 层 = **0.051 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory, empirical ÷0.0095): mem-op 231,424B  → 单次 **0.0030 ms** × 10 层 = **0.030 ms** |
| Logits + Other | 0.171 | 0.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 113×248320×2048 (float16)  → 单次 **0.1678 ms** × 1 层 = **0.168 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.019): mem-op 462,848B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| **总计** | **18.570** | **100%** | |

> 通信合计:3.78 ms(20.4%)  — 计算合计:14.79 ms(79.6%)  — 通信/计算 = 0.26×

## ISL=64000, `ppu_m890l` (EMPIRICAL), BS=36, TPOT=15.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1.332 | 8.8% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=36, s=None  → 单次 **0.0224 ms** × 30 层 = **0.673 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×14336×2048 (nvfp4)  → 单次 **0.0112 ms** × 30 层 = **0.336 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×2048×4096 (nvfp4)  → 单次 **0.0068 ms** × 30 层 = **0.203 ms**<br>`generation_gdn_norm` (query_mem_op, memory, empirical ÷0.054): mem-op 589,824B  → 单次 **0.0032 ms** × 30 层 = **0.097 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=36, s=None  → 单次 **0.0008 ms** × 30 层 = **0.023 ms** |
| GDN MoE AlltoAll | 2.556 | 16.8% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=36·topk=8, H=2048, D+C=589,824+1,179,648B, intra on bw=800,000,000,000B/s  → 单次 **0.0852 ms** × 30 层 = **2.556 ms** |
| GDN MoE Compute | 0.238 | 1.6% | `generation_gdn_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2304·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0079 ms** × 30 层 = **0.238 ms** |
| GDN Router + Norm | 0.260 | 1.7% | `generation_gdn_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×256×2048 (float16)  → 单次 **0.0054 ms** × 30 层 = **0.163 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.054): mem-op 589,824B  → 单次 **0.0032 ms** × 30 层 = **0.097 ms** |
| GDN Shared Expert | 0.405 | 2.7% | `generation_gdn_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×512×2048 (nvfp4)  → 单次 **0.0052 ms** × 30 层 = **0.157 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×2048×512 (nvfp4)  → 单次 **0.0052 ms** × 30 层 = **0.157 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.0072): mem-op 73,728B  → 单次 **0.0030 ms** × 30 层 = **0.091 ms** |
| Full Attn Compute | 8.860 | 58.3% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=36 s=64176 n=16/n_kv=2 h=256  → 单次 **0.8688 ms** × 10 层 = **8.688 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×5120×2048 (nvfp4)  → 单次 **0.0072 ms** × 10 层 = **0.072 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×2048×4096 (nvfp4)  → 单次 **0.0068 ms** × 10 层 = **0.068 ms**<br>`generation_full_attn_norm` (query_mem_op, memory, empirical ÷0.054): mem-op 589,824B  → 单次 **0.0032 ms** × 10 层 = **0.032 ms** |
| Full MoE AlltoAll | 0.852 | 5.6% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=36·topk=8, H=2048, D+C=589,824+1,179,648B, intra on bw=800,000,000,000B/s  → 单次 **0.0852 ms** × 10 层 = **0.852 ms** |
| Full MoE Compute | 0.079 | 0.5% | `generation_full_moe` (query_moe, memory, empirical ÷0.8): MoE tok=2304·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0079 ms** × 10 层 = **0.079 ms** |
| Full Router + Norm | 0.087 | 0.6% | `generation_full_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×256×2048 (float16)  → 单次 **0.0054 ms** × 10 层 = **0.054 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory, empirical ÷0.054): mem-op 589,824B  → 单次 **0.0032 ms** × 10 层 = **0.032 ms** |
| Full Shared Expert | 0.135 | 0.9% | `generation_full_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×512×2048 (nvfp4)  → 单次 **0.0052 ms** × 10 层 = **0.052 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×2048×512 (nvfp4)  → 单次 **0.0052 ms** × 10 层 = **0.052 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory, empirical ÷0.0072): mem-op 73,728B  → 单次 **0.0030 ms** × 10 层 = **0.030 ms** |
| Logits + Other | 0.384 | 2.5% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×248320×2048 (float16)  → 单次 **0.3806 ms** × 1 层 = **0.381 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.014): mem-op 147,456B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| **总计** | **15.188** | **100%** | |

> 通信合计:3.41 ms(22.4%)  — 计算合计:11.78 ms(77.6%)  — 通信/计算 = 0.29×

## ISL=64000, `ppu_m530` (EMPIRICAL), BS=23, TPOT=14.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1.362 | 9.3% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=23, s=None  → 单次 **0.0203 ms** × 30 层 = **0.609 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×14336×2048 (nvfp4)  → 单次 **0.0137 ms** × 30 层 = **0.411 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×2048×4096 (nvfp4)  → 单次 **0.0075 ms** × 30 层 = **0.225 ms**<br>`generation_gdn_norm` (query_mem_op, memory, empirical ÷0.049): mem-op 376,832B  → 单次 **0.0032 ms** × 30 层 = **0.096 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=23, s=None  → 单次 **0.0007 ms** × 30 层 = **0.021 ms** |
| GDN MoE AlltoAll | 2.599 | 17.7% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=23·topk=8, H=2048, D+C=376,832+753,664B, intra on bw=400,000,000,000B/s  → 单次 **0.0866 ms** × 30 层 = **2.599 ms** |
| GDN MoE Compute | 0.270 | 1.8% | `generation_gdn_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1472·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0090 ms** × 30 层 = **0.270 ms** |
| GDN Router + Norm | 0.264 | 1.8% | `generation_gdn_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×256×2048 (float16)  → 单次 **0.0056 ms** × 30 层 = **0.168 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.049): mem-op 376,832B  → 单次 **0.0032 ms** × 30 层 = **0.096 ms** |
| GDN Shared Expert | 0.410 | 2.8% | `generation_gdn_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×512×2048 (nvfp4)  → 单次 **0.0053 ms** × 30 层 = **0.160 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×2048×512 (nvfp4)  → 单次 **0.0053 ms** × 30 层 = **0.160 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.0065): mem-op 47,104B  → 单次 **0.0030 ms** × 30 层 = **0.091 ms** |
| Full Attn Compute | 8.052 | 54.9% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=23 s=64176 n=16/n_kv=2 h=256  → 单次 **0.7863 ms** × 10 层 = **7.863 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×5120×2048 (nvfp4)  → 单次 **0.0081 ms** × 10 层 = **0.081 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×2048×4096 (nvfp4)  → 单次 **0.0075 ms** × 10 层 = **0.075 ms**<br>`generation_full_attn_norm` (query_mem_op, memory, empirical ÷0.049): mem-op 376,832B  → 单次 **0.0032 ms** × 10 层 = **0.032 ms** |
| Full MoE AlltoAll | 0.866 | 5.9% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=23·topk=8, H=2048, D+C=376,832+753,664B, intra on bw=400,000,000,000B/s  → 单次 **0.0866 ms** × 10 层 = **0.866 ms** |
| Full MoE Compute | 0.090 | 0.6% | `generation_full_moe` (query_moe, memory, empirical ÷0.8): MoE tok=1472·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0090 ms** × 10 层 = **0.090 ms** |
| Full Router + Norm | 0.088 | 0.6% | `generation_full_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×256×2048 (float16)  → 单次 **0.0056 ms** × 10 层 = **0.056 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory, empirical ÷0.049): mem-op 376,832B  → 单次 **0.0032 ms** × 10 层 = **0.032 ms** |
| Full Shared Expert | 0.137 | 0.9% | `generation_full_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×512×2048 (nvfp4)  → 单次 **0.0053 ms** × 10 层 = **0.053 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×2048×512 (nvfp4)  → 单次 **0.0053 ms** × 10 层 = **0.053 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory, empirical ÷0.0065): mem-op 47,104B  → 单次 **0.0030 ms** × 10 层 = **0.030 ms** |
| Logits + Other | 0.539 | 3.7% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 23×248320×2048 (float16)  → 单次 **0.5357 ms** × 1 层 = **0.536 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.013): mem-op 94,208B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| **总计** | **14.677** | **100%** | |

> 通信合计:3.47 ms(23.6%)  — 计算合计:11.21 ms(76.4%)  — 通信/计算 = 0.31×

## ISL=64000, `ppu_m890p` (EMPIRICAL), BS=55, TPOT=20.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1.705 | 8.4% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=55, s=None  → 单次 **0.0343 ms** × 30 层 = **1.028 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 55×14336×2048 (nvfp4)  → 单次 **0.0113 ms** × 30 层 = **0.338 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 55×2048×4096 (nvfp4)  → 单次 **0.0068 ms** × 30 层 = **0.204 ms**<br>`generation_gdn_norm` (query_mem_op, memory, empirical ÷0.08): mem-op 901,120B  → 单次 **0.0033 ms** × 30 层 = **0.100 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=55, s=None  → 单次 **0.0012 ms** × 30 层 = **0.036 ms** |
| GDN MoE AlltoAll | 2.639 | 13.0% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=55·topk=8, H=2048, D+C=901,120+1,802,240B, intra on bw=800,000,000,000B/s  → 单次 **0.0880 ms** × 30 层 = **2.639 ms** |
| GDN MoE Compute | 0.243 | 1.2% | `generation_gdn_moe` (query_moe, memory, empirical ÷0.8): MoE tok=3520·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0081 ms** × 30 层 = **0.243 ms** |
| GDN Router + Norm | 0.264 | 1.3% | `generation_gdn_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 55×256×2048 (float16)  → 单次 **0.0055 ms** × 30 层 = **0.164 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.08): mem-op 901,120B  → 单次 **0.0033 ms** × 30 层 = **0.100 ms** |
| GDN Shared Expert | 0.406 | 2.0% | `generation_gdn_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 55×512×2048 (nvfp4)  → 单次 **0.0052 ms** × 30 层 = **0.157 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 55×2048×512 (nvfp4)  → 单次 **0.0052 ms** × 30 层 = **0.157 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.011): mem-op 112,640B  → 单次 **0.0030 ms** × 30 层 = **0.091 ms** |
| Full Attn Compute | 13.447 | 66.3% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=55 s=64176 n=16/n_kv=2 h=256  → 单次 **1.3273 ms** × 10 层 = **13.273 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 55×5120×2048 (nvfp4)  → 单次 **0.0072 ms** × 10 层 = **0.072 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 55×2048×4096 (nvfp4)  → 单次 **0.0068 ms** × 10 层 = **0.068 ms**<br>`generation_full_attn_norm` (query_mem_op, memory, empirical ÷0.08): mem-op 901,120B  → 单次 **0.0033 ms** × 10 层 = **0.033 ms** |
| Full MoE AlltoAll | 0.880 | 4.3% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=55·topk=8, H=2048, D+C=901,120+1,802,240B, intra on bw=800,000,000,000B/s  → 单次 **0.0880 ms** × 10 层 = **0.880 ms** |
| Full MoE Compute | 0.081 | 0.4% | `generation_full_moe` (query_moe, memory, empirical ÷0.8): MoE tok=3520·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **0.0081 ms** × 10 层 = **0.081 ms** |
| Full Router + Norm | 0.088 | 0.4% | `generation_full_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 55×256×2048 (float16)  → 单次 **0.0055 ms** × 10 层 = **0.055 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory, empirical ÷0.08): mem-op 901,120B  → 单次 **0.0033 ms** × 10 层 = **0.033 ms** |
| Full Shared Expert | 0.135 | 0.7% | `generation_full_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 55×512×2048 (nvfp4)  → 单次 **0.0052 ms** × 10 层 = **0.052 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 55×2048×512 (nvfp4)  → 单次 **0.0052 ms** × 10 层 = **0.052 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory, empirical ÷0.011): mem-op 112,640B  → 单次 **0.0030 ms** × 10 层 = **0.030 ms** |
| Logits + Other | 0.387 | 1.9% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 55×248320×2048 (float16)  → 单次 **0.3841 ms** × 1 层 = **0.384 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.021): mem-op 225,280B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| **总计** | **20.276** | **100%** | |

> 通信合计:3.52 ms(17.4%)  — 计算合计:16.76 ms(82.6%)  — 通信/计算 = 0.21×

## 通信 vs 计算汇总


**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 6.07 | 19.3% | 25.46 | 80.7% | 0.24× |
| 32000 | 2.18 | 15.6% | 11.81 | 84.4% | 0.18× |
| 64000 | 1.89 | 14.9% | 10.77 | 85.1% | 0.18× |

**`ppu_m530` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3.65 | 15.8% | 19.36 | 84.2% | 0.19× |
| 32000 | 1.87 | 18.0% | 8.52 | 82.0% | 0.22× |
| 64000 | 1.73 | 18.1% | 7.84 | 81.9% | 0.22× |

**`ppu_m890l` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3.20 | 13.2% | 21.06 | 86.8% | 0.15× |
| 32000 | 1.81 | 16.6% | 9.06 | 83.4% | 0.20× |
| 64000 | 1.70 | 17.0% | 8.31 | 83.0% | 0.21× |

**`ppu_m890p` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4.07 | 11.3% | 32.04 | 88.7% | 0.13× |
| 32000 | 1.92 | 12.3% | 13.64 | 87.7% | 0.14× |
| 64000 | 1.76 | 12.5% | 12.37 | 87.5% | 0.14× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 5.76 | 12.4% | 40.51 | 87.6% | 0.14× |
| 32000 | 2.14 | 14.2% | 12.91 | 85.8% | 0.17× |
| 64000 | 1.87 | 14.5% | 11.05 | 85.5% | 0.17× |

**`ppu_m890p` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 8.13 | 17.8% | 37.49 | 82.2% | 0.22× |
| 32000 | 3.84 | 17.5% | 18.08 | 82.5% | 0.21× |
| 64000 | 3.52 | 17.4% | 16.76 | 82.6% | 0.21× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 12.14 | 28.9% | 29.81 | 71.1% | 0.41× |
| 32000 | 4.37 | 21.6% | 15.86 | 78.4% | 0.28× |
| 64000 | 3.78 | 20.4% | 14.79 | 79.6% | 0.26× |

**`ppu_m890l` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 6.40 | 20.3% | 25.21 | 79.7% | 0.25× |
| 32000 | 3.62 | 22.4% | 12.54 | 77.6% | 0.29× |
| 64000 | 3.41 | 22.4% | 11.78 | 77.6% | 0.29× |

**`ppu_m530` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 7.29 | 23.8% | 23.34 | 76.2% | 0.31× |
| 32000 | 3.73 | 23.9% | 11.90 | 76.1% | 0.31× |
| 64000 | 3.47 | 23.6% | 11.21 | 76.4% | 0.31× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 10.01 | 20.0% | 39.95 | 80.0% | 0.25× |
| 32000 | 4.28 | 19.8% | 17.29 | 80.2% | 0.25× |
| 64000 | 3.73 | 19.8% | 15.16 | 80.2% | 0.25× |

# 系统对比总览

## 硬件规格对比

| 指标 | b300_sxm | ppu_m530 | ppu_m890l | ppu_m890p | h20 | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|
| HBM 容量 | 288 GiB | 64 GiB | 96 GiB | 144 GiB | 141 GiB | ppu_m530=0.22×, ppu_m890l=0.33×, ppu_m890p=0.50×, h20=0.49× |
| HBM 带宽 | 8.0 TB/s | 2.4 TB/s | 3.4 TB/s | 3.4 TB/s | 4.1 TB/s | ppu_m530=0.30×, ppu_m890l=0.42×, ppu_m890p=0.42×, h20=0.51× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 246 TFLOPS | 383 TFLOPS | 415 TFLOPS | 148 TFLOPS | ppu_m530=0.11×, ppu_m890l=0.17×, ppu_m890p=0.18×, h20=0.07× |
| FP8 TFLOPS | 4500 TFLOPS | 491 TFLOPS | 766 TFLOPS | 830 TFLOPS | 296 TFLOPS | ppu_m530=0.11×, ppu_m890l=0.17×, ppu_m890p=0.18×, h20=0.07× |
| FP4 TFLOPS | 13125 TFLOPS | 982 TFLOPS | 1532 TFLOPS | 1660 TFLOPS | — | ppu_m530=0.07×, ppu_m890l=0.12×, ppu_m890p=0.13×, h20=— |
| TDP | 1400 W | 450 W | 850 W | 1000 W | 400 W | ppu_m530=0.32×, ppu_m890l=0.61×, ppu_m890p=0.71×, h20=0.29× |
| SM 架构版本 | 103 | 0 | 0 | 0 | 90 | — |
| 每节点 GPU 数 | 8 | 64 | 64 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 400 GB/s | 800 GB/s | 800 GB/s | 450 GB/s | ppu_m530=0.44×, ppu_m890l=0.89×, ppu_m890p=0.89×, h20=0.50× |
| 节点间单 GPU 带宽 | 100 GB/s | 400 GB/s | 800 GB/s | 800 GB/s | 50 GB/s | ppu_m530=4.00×, ppu_m890l=8.00×, ppu_m890p=8.00×, h20=0.50× |
| 互联拓扑 | nvswitch | icn_switch | icn_switch | icn_switch | nvswitch | — |
| PCIe 带宽 | 128 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | ppu_m530=1.00×, ppu_m890l=1.00×, ppu_m890p=1.00×, h20=0.50× |

## 端到端对比

| 指标 | b300_sxm | ppu_m530 | ppu_m890l | ppu_m890p | h20 | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1740** | **354** | **554** | **853** | **809** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 13920 | 22656 | 35456 | 54592 | 6472 | — |
| 单 decode step 延时(= TPOT) | 31.529 ms | 23.010 ms | 24.263 ms | 36.106 ms | 46.268 ms | ppu_m530=0.73×, ppu_m890l=0.77×, ppu_m890p=1.15×, h20=1.47×  (越低越好) |
| tokens/s/gpu | 55186.599 | 15384.682 | 22832.715 | 23624.766 | 17485.042 | ppu_m530=0.28×, ppu_m890l=0.41×, ppu_m890p=0.43×, h20=0.32×  (越高越好) |
| Σ sol_math(SDK 口径) | 7.789 ms | 7.393 ms | 6.962 ms | 9.410 ms | 26.561 ms | ppu_m530=0.95×, ppu_m890l=0.89×, ppu_m890p=1.21×, h20=3.41×  (越低越好) |
| Σ sol_mem(SDK 口径) | 24.750 ms | 17.324 ms | 18.783 ms | 28.582 ms | 23.813 ms | ppu_m530=0.70×, ppu_m890l=0.76×, ppu_m890p=1.15×, h20=0.96×  (越低越好) |
| MFU | 24.70 % | 32.13 % | 28.69 % | 26.06 % | 57.41 % | ppu_m530=1.30×, ppu_m890l=1.16×, ppu_m890p=1.05×, h20=2.32×  (越高越好) |
| MBU | 78.49 % | 75.29 % | 77.41 % | 79.16 % | 51.47 % | ppu_m530=0.96×, ppu_m890l=0.99×, ppu_m890p=1.01×, h20=0.66×  (越高越好) |
| 显存合计 / 容量 | 288.0 / 288 GiB (✅) | 64.0 / 64 GiB (✅) | 96.0 / 96 GiB (✅) | 143.9 / 144 GiB (✅) | 140.9 / 141 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | b300_sxm | ppu_m530 | ppu_m890l | ppu_m890p | h20 |
|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=1740  TPOT=31.53ms  tok/s/gpu=55186.6 | max_bs=354  TPOT=23.01ms  tok/s/gpu=15384.7 | max_bs=554  TPOT=24.26ms  tok/s/gpu=22832.7 | max_bs=853  TPOT=36.11ms  tok/s/gpu=23624.8 | max_bs=809  TPOT=46.27ms  tok/s/gpu=17485.0 |

## 大类耗时对比

| 算子大类 | b300_sxm | ppu_m530 | ppu_m890l | ppu_m890p | h20 | 差值(vs b300_sxm) | 比率 |
|---|---|---|---|---|---|---|---|
| 线性 Attention(GDN/Mamba) | 14.299 ms | 9.697 ms | 10.712 ms | 16.493 ms | 12.972 ms | -4.602 ms | 0.68× |
| GEMM | 1.213 ms | 2.537 ms | 2.548 ms | 3.621 ms | 13.470 ms | +1.324 ms | 2.09× |
| Attention | 9.139 ms | 6.198 ms | 6.847 ms | 10.542 ms | 8.291 ms | -2.941 ms | 0.68× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.072 ms | 3.647 ms | 3.202 ms | 4.066 ms | 5.758 ms | -2.425 ms | 0.60× |
| MoE 计算 | 0.504 ms | 0.726 ms | 0.728 ms | 1.035 ms | 5.502 ms | +0.222 ms | 1.44× |
| Elementwise / Norm | 0.304 ms | 0.206 ms | 0.228 ms | 0.350 ms | 0.276 ms | -0.098 ms | 0.68× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`ppu_m530` 单卡吞吐(tokens/s/gpu)= **15384.7**,`b300_sxm` = **55186.6**,后者高 **3.59×**。问:为什么 `ppu_m530` 吞吐更低?

### 第一步:`ppu_m530` 的 max batch 受什么限制?

- **显存限制**:`ppu_m530` 在 bs=354 时已经占用 **64.0 / 64 GiB**,再加 batch 会 OOM。
  - weights = 2.93 GiB,KV cache = 56.72 GiB,占合计 93%
  - HBM 容量差异:`ppu_m530` = 64 GiB,`b300_sxm` = 288 GiB

### 第二步:在各自 max_bs 上,哪个 stage 占了 `ppu_m530` 的 TPOT?

| 算子大类 | `ppu_m530` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| 线性 Attention(GDN/Mamba) | 9.697  (42.1%) | 14.299  (45.3%) |
| Attention | 6.198  (26.9%) | 9.139  (29.0%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.647  (15.8%) | 6.072  (19.3%) |
| GEMM | 2.537  (11.0%) | 1.213  (3.8%) |
| MoE 计算 | 0.726  (3.2%) | 0.504  (1.6%) |

### 第三步:根因 —— 哪个硬件轴让 `ppu_m530` 受限?

- **线性 Attention(GDN/Mamba)**(`ppu_m530` 耗 **9.70 ms**,占 42%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ppu_m530` 此轴 = 8.000e+12,`b300_sxm` = 2.400e+12(差 **0.30×**)。  若 `ppu_m530` 拥有 `b300_sxm` 的 mem_bw,这段延时会降到 ≈ 32.32 ms(省 -22.63 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`ppu_m530` 耗 **6.20 ms**,占 27%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ppu_m530` 此轴 = 8.000e+12,`b300_sxm` = 2.400e+12(差 **0.30×**)。  若 `ppu_m530` 拥有 `b300_sxm` 的 mem_bw,这段延时会降到 ≈ 20.66 ms(省 -14.46 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`ppu_m530` 耗 **3.65 ms**,占 16%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `ppu_m530` 此轴 = 4.500e+15,`b300_sxm` = 4.910e+14(差 **0.11×**)。  若 `ppu_m530` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 33.42 ms(省 -29.78 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1740**
- **全局 batch**(DP=1 × per-DP):**1740**

### 在 max_bs=1740 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 31.529 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 31.72 |
| **tokens/s/gpu(单卡吞吐)** | **55186.6** |
| tokens/s(整集群 / 单 decode worker) | 441492.8 |
| seq/s(请求速率) | 2218.557 |
| seq/s/gpu | 277.3200 |

### 在 max_bs=1740 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.78 |
| KV cache         | 278.78 |
| 激活 activations | 0.20 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.96** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1740 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1740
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
| 单 decode step 延时(= TPOT) | **31.529 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 31.530 ms |
| TPOT(decode 平均每 token) | 31.529 ms |
| tokens/s/gpu | 55186.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.789 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.750 ms |
| MFU(Σ sol_math / 每步实测) | 24.70% |
| MBU(Σ sol_mem / 每步实测)  | 78.49% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.78 |
| KV cache          | 278.78 |
| 激活 activations  | 0.20 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.96** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| 线性 Attention(GDN/Mamba) | 14.299 | 45.3% | 16 |
| Attention | 9.139 | 29.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.072 | 19.3% | 16 |
| GEMM | 1.213 | 3.8% | 88 |
| MoE 计算 | 0.504 | 1.6% | 16 |
| Elementwise / Norm | 0.304 | 1.0% | 56 |
| **合计** | **31.530** | 100.0% | 200 |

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
| `tc_flops_fp8` | `4,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**354**
- **全局 batch**(DP=1 × per-DP):**354**

### 在 max_bs=354 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 23.010 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 43.46 |
| **tokens/s/gpu(单卡吞吐)** | **15384.7** |
| tokens/s(整集群 / 单 decode worker) | 984619.7 |
| seq/s(请求速率) | 4947.837 |
| seq/s/gpu | 77.3100 |

### 在 max_bs=354 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 56.72 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **63.95** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=354 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=354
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
| 单 decode step 延时(= TPOT) | **23.010 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 23.011 ms |
| TPOT(decode 平均每 token) | 23.010 ms |
| tokens/s/gpu | 15384.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.393 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 17.324 ms |
| MFU(Σ sol_math / 每步实测) | 32.13% |
| MBU(Σ sol_mem / 每步实测)  | 75.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 56.72 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.95** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| 线性 Attention(GDN/Mamba) | 9.697 | 42.1% | 16 |
| Attention | 6.198 | 26.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.647 | 15.8% | 16 |
| GEMM | 2.537 | 11.0% | 88 |
| MoE 计算 | 0.726 | 3.2% | 16 |
| Elementwise / Norm | 0.206 | 0.9% | 56 |
| **合计** | **23.011** | 100.0% | 200 |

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
| `tc_flops_fp8` | `491,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**554**
- **全局 batch**(DP=1 × per-DP):**554**

### 在 max_bs=554 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 24.263 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 41.21 |
| **tokens/s/gpu(单卡吞吐)** | **22832.7** |
| tokens/s(整集群 / 单 decode worker) | 1461293.7 |
| seq/s(请求速率) | 7343.185 |
| seq/s/gpu | 114.7370 |

### 在 max_bs=554 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 88.76 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.99** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=554 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=554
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
| 单 decode step 延时(= TPOT) | **24.263 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 24.264 ms |
| TPOT(decode 平均每 token) | 24.263 ms |
| tokens/s/gpu | 22832.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.962 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 18.783 ms |
| MFU(Σ sol_math / 每步实测) | 28.69% |
| MBU(Σ sol_mem / 每步实测)  | 77.41% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 88.76 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.99** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| 线性 Attention(GDN/Mamba) | 10.712 | 44.1% | 16 |
| Attention | 6.847 | 28.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.202 | 13.2% | 16 |
| GEMM | 2.548 | 10.5% | 88 |
| MoE 计算 | 0.728 | 3.0% | 16 |
| Elementwise / Norm | 0.228 | 0.9% | 56 |
| **合计** | **24.264** | 100.0% | 200 |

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
| `tc_flops_fp8` | `766,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**853**
- **全局 batch**(DP=1 × per-DP):**853**

### 在 max_bs=853 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 36.106 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 27.70 |
| **tokens/s/gpu(单卡吞吐)** | **23624.8** |
| tokens/s(整集群 / 单 decode worker) | 1511985.0 |
| seq/s(请求速率) | 7597.915 |
| seq/s/gpu | 118.7170 |

### 在 max_bs=853 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 136.67 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **143.90** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=853 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=853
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
| 单 decode step 延时(= TPOT) | **36.106 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 36.107 ms |
| TPOT(decode 平均每 token) | 36.106 ms |
| tokens/s/gpu | 23624.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9.410 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.582 ms |
| MFU(Σ sol_math / 每步实测) | 26.06% |
| MBU(Σ sol_mem / 每步实测)  | 79.16% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 136.67 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.90** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| 线性 Attention(GDN/Mamba) | 16.493 | 45.7% | 16 |
| Attention | 10.542 | 29.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.066 | 11.3% | 16 |
| GEMM | 3.621 | 10.0% | 88 |
| MoE 计算 | 1.035 | 2.9% | 16 |
| Elementwise / Norm | 0.350 | 1.0% | 56 |
| **合计** | **36.107** | 100.0% | 200 |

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
| `tc_flops_fp8` | `830,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**809**
- **全局 batch**(DP=1 × per-DP):**809**

### 在 max_bs=809 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 46.268 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.61 |
| **tokens/s/gpu(单卡吞吐)** | **17485.0** |
| tokens/s(整集群 / 单 decode worker) | 139880.3 |
| seq/s(请求速率) | 702.916 |
| seq/s/gpu | 87.8650 |

### 在 max_bs=809 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.99 |
| KV cache         | 129.62 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.91** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=809 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=809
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
| 单 decode step 延时(= TPOT) | **46.268 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 46.269 ms |
| TPOT(decode 平均每 token) | 46.268 ms |
| tokens/s/gpu | 17485.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 26.561 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 23.813 ms |
| MFU(Σ sol_math / 每步实测) | 57.41% |
| MBU(Σ sol_mem / 每步实测)  | 51.47% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.99 |
| KV cache          | 129.62 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.91** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 13.470 | 29.1% | 88 |
| 线性 Attention(GDN/Mamba) | 12.972 | 28.0% | 16 |
| Attention | 8.291 | 17.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5.758 | 12.4% | 16 |
| MoE 计算 | 5.502 | 11.9% | 16 |
| Elementwise / Norm | 0.276 | 0.6% | 56 |
| **合计** | **46.269** | 100.0% | 200 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | b300_sxm | ppu_m890l | h20 | ppu_m530 | ppu_m890p | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|
| HBM 容量 | 288 GiB | 96 GiB | 141 GiB | 64 GiB | 144 GiB | ppu_m890l=0.33×, h20=0.49×, ppu_m530=0.22×, ppu_m890p=0.50× |
| HBM 带宽 | 8.0 TB/s | 3.4 TB/s | 4.1 TB/s | 2.4 TB/s | 3.4 TB/s | ppu_m890l=0.42×, h20=0.51×, ppu_m530=0.30×, ppu_m890p=0.42× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 383 TFLOPS | 148 TFLOPS | 246 TFLOPS | 415 TFLOPS | ppu_m890l=0.17×, h20=0.07×, ppu_m530=0.11×, ppu_m890p=0.18× |
| FP8 TFLOPS | 4500 TFLOPS | 766 TFLOPS | 296 TFLOPS | 491 TFLOPS | 830 TFLOPS | ppu_m890l=0.17×, h20=0.07×, ppu_m530=0.11×, ppu_m890p=0.18× |
| FP4 TFLOPS | 13125 TFLOPS | 1532 TFLOPS | — | 982 TFLOPS | 1660 TFLOPS | ppu_m890l=0.12×, h20=—, ppu_m530=0.07×, ppu_m890p=0.13× |
| TDP | 1400 W | 850 W | 400 W | 450 W | 1000 W | ppu_m890l=0.61×, h20=0.29×, ppu_m530=0.32×, ppu_m890p=0.71× |
| SM 架构版本 | 103 | 0 | 90 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 64 | 8 | 64 | 64 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 800 GB/s | 450 GB/s | 400 GB/s | 800 GB/s | ppu_m890l=0.89×, h20=0.50×, ppu_m530=0.44×, ppu_m890p=0.89× |
| 节点间单 GPU 带宽 | 100 GB/s | 800 GB/s | 50 GB/s | 400 GB/s | 800 GB/s | ppu_m890l=8.00×, h20=0.50×, ppu_m530=4.00×, ppu_m890p=8.00× |
| 互联拓扑 | nvswitch | icn_switch | nvswitch | icn_switch | icn_switch | — |
| PCIe 带宽 | 128 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | ppu_m890l=1.00×, h20=0.50×, ppu_m530=1.00×, ppu_m890p=1.00× |

## 端到端对比

| 指标 | b300_sxm | ppu_m890l | h20 | ppu_m530 | ppu_m890p | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **227** | **72** | **105** | **46** | **111** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 1816 | 4608 | 840 | 2944 | 7104 | — |
| 单 decode step 延时(= TPOT) | 13.995 ms | 10.867 ms | 15.054 ms | 10.386 ms | 15.565 ms | ppu_m890l=0.78×, h20=1.08×, ppu_m530=0.74×, ppu_m890p=1.11×  (越低越好) |
| tokens/s/gpu | 16220.113 | 6625.788 | 6974.719 | 4429.205 | 7131.581 | ppu_m890l=0.41×, h20=0.43×, ppu_m530=0.27×, ppu_m890p=0.44×  (越高越好) |
| Σ sol_math(SDK 口径) | 2.639 ms | 2.728 ms | 6.467 ms | 2.783 ms | 3.230 ms | ppu_m890l=1.03×, h20=2.45×, ppu_m530=1.05×, ppu_m890p=1.22×  (越低越好) |
| Σ sol_mem(SDK 口径) | 11.812 ms | 9.059 ms | 11.811 ms | 8.520 ms | 13.626 ms | ppu_m890l=0.77×, h20=1.00×, ppu_m530=0.72×, ppu_m890p=1.15×  (越低越好) |
| MFU | 18.86 % | 25.11 % | 42.96 % | 26.79 % | 20.75 % | ppu_m890l=1.33×, h20=2.28×, ppu_m530=1.42×, ppu_m890p=1.10×  (越高越好) |
| MBU | 84.40 % | 83.36 % | 78.46 % | 82.03 % | 87.54 % | ppu_m890l=0.99×, h20=0.93×, ppu_m530=0.97×, ppu_m890p=1.04×  (越高越好) |
| 显存合计 / 容量 | 287.9 / 288 GiB (✅) | 95.7 / 96 GiB (✅) | 140.3 / 141 GiB (✅) | 63.7 / 64 GiB (✅) | 143.6 / 144 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | b300_sxm | ppu_m890l | h20 | ppu_m530 | ppu_m890p |
|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=227  TPOT=13.99ms  tok/s/gpu=16220.1 | max_bs=72  TPOT=10.87ms  tok/s/gpu=6625.8 | max_bs=105  TPOT=15.05ms  tok/s/gpu=6974.7 | max_bs=46  TPOT=10.39ms  tok/s/gpu=4429.2 | max_bs=111  TPOT=15.56ms  tok/s/gpu=7131.6 |

## 大类耗时对比

| 算子大类 | b300_sxm | ppu_m890l | h20 | ppu_m530 | ppu_m890p | 差值(vs b300_sxm) | 比率 |
|---|---|---|---|---|---|---|---|
| Attention | 9.328 ms | 6.962 ms | 8.419 ms | 6.301 ms | 10.732 ms | -2.366 ms | 0.75× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.183 ms | 1.808 ms | 2.140 ms | 1.866 ms | 1.921 ms | -0.375 ms | 0.83× |
| 线性 Attention(GDN/Mamba) | 1.865 ms | 1.392 ms | 1.684 ms | 1.260 ms | 2.146 ms | -0.473 ms | 0.75× |
| GEMM | 0.267 ms | 0.571 ms | 1.748 ms | 0.795 ms | 0.585 ms | +0.304 ms | 2.14× |
| MoE 计算 | 0.312 ms | 0.105 ms | 1.028 ms | 0.137 ms | 0.135 ms | -0.207 ms | 0.34× |
| Elementwise / Norm | 0.040 ms | 0.030 ms | 0.036 ms | 0.027 ms | 0.046 ms | -0.010 ms | 0.75× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`ppu_m890l` 单卡吞吐(tokens/s/gpu)= **6625.8**,`b300_sxm` = **16220.1**,后者高 **2.45×**。问:为什么 `ppu_m890l` 吞吐更低?

### 第一步:`ppu_m890l` 的 max batch 受什么限制?

- **显存限制**:`ppu_m890l` 在 bs=72 时已经占用 **95.7 / 96 GiB**,再加 batch 会 OOM。
  - weights = 2.93 GiB,KV cache = 88.44 GiB,占合计 96%
  - HBM 容量差异:`ppu_m890l` = 96 GiB,`b300_sxm` = 288 GiB

### 第二步:在各自 max_bs 上,哪个 stage 占了 `ppu_m890l` 的 TPOT?

| 算子大类 | `ppu_m890l` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| Attention | 6.962  (64.1%) | 9.328  (66.7%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.808  (16.6%) | 2.183  (15.6%) |
| 线性 Attention(GDN/Mamba) | 1.392  (12.8%) | 1.865  (13.3%) |
| GEMM | 0.571  (5.3%) | 0.267  (1.9%) |

### 第三步:根因 —— 哪个硬件轴让 `ppu_m890l` 受限?

- **Attention**(`ppu_m890l` 耗 **6.96 ms**,占 64%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ppu_m890l` 此轴 = 8.000e+12,`b300_sxm` = 3.400e+12(差 **0.42×**)。  若 `ppu_m890l` 拥有 `b300_sxm` 的 mem_bw,这段延时会降到 ≈ 16.38 ms(省 -9.42 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`ppu_m890l` 耗 **1.81 ms**,占 17%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `ppu_m890l` 此轴 = 4.500e+15,`b300_sxm` = 7.660e+14(差 **0.17×**)。  若 `ppu_m890l` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 10.62 ms(省 -8.81 ms),TPOT 放松后 max batch 才能拉大。
- **线性 Attention(GDN/Mamba)**(`ppu_m890l` 耗 **1.39 ms**,占 13%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ppu_m890l` 此轴 = 8.000e+12,`b300_sxm` = 3.400e+12(差 **0.42×**)。  若 `ppu_m890l` 拥有 `b300_sxm` 的 mem_bw,这段延时会降到 ≈ 3.28 ms(省 -1.88 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**227**
- **全局 batch**(DP=1 × per-DP):**227**

### 在 max_bs=227 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 13.995 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 71.45 |
| **tokens/s/gpu(单卡吞吐)** | **16220.1** |
| tokens/s(整集群 / 单 decode worker) | 129760.9 |
| seq/s(请求速率) | 652.065 |
| seq/s/gpu | 81.5080 |

### 在 max_bs=227 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.78 |
| KV cache         | 278.83 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.91** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=227 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=227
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
| 单 decode step 延时(= TPOT) | **13.995 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 13.995 ms |
| TPOT(decode 平均每 token) | 13.995 ms |
| tokens/s/gpu | 16220.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.639 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.812 ms |
| MFU(Σ sol_math / 每步实测) | 18.86% |
| MBU(Σ sol_mem / 每步实测)  | 84.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.78 |
| KV cache          | 278.83 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.91** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 9.328 | 66.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.183 | 15.6% | 16 |
| 线性 Attention(GDN/Mamba) | 1.865 | 13.3% | 16 |
| MoE 计算 | 0.312 | 2.2% | 16 |
| GEMM | 0.267 | 1.9% | 88 |
| Elementwise / Norm | 0.040 | 0.3% | 56 |
| **合计** | **13.995** | 100.0% | 200 |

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
| `tc_flops_fp8` | `4,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**72**
- **全局 batch**(DP=1 × per-DP):**72**

### 在 max_bs=72 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 10.867 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 92.03 |
| **tokens/s/gpu(单卡吞吐)** | **6625.8** |
| tokens/s(整集群 / 单 decode worker) | 424050.4 |
| seq/s(请求速率) | 2130.907 |
| seq/s/gpu | 33.2950 |

### 在 max_bs=72 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 88.44 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.67** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=72 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=72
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
| 单 decode step 延时(= TPOT) | **10.867 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 10.867 ms |
| TPOT(decode 平均每 token) | 10.867 ms |
| tokens/s/gpu | 6625.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.728 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.059 ms |
| MFU(Σ sol_math / 每步实测) | 25.11% |
| MBU(Σ sol_mem / 每步实测)  | 83.36% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 88.44 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.67** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 6.962 | 64.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.808 | 16.6% | 16 |
| 线性 Attention(GDN/Mamba) | 1.392 | 12.8% | 16 |
| GEMM | 0.571 | 5.3% | 88 |
| MoE 计算 | 0.105 | 1.0% | 16 |
| Elementwise / Norm | 0.030 | 0.3% | 56 |
| **合计** | **10.867** | 100.0% | 200 |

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
| `tc_flops_fp8` | `766,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**105**
- **全局 batch**(DP=1 × per-DP):**105**

### 在 max_bs=105 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 15.054 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 66.43 |
| **tokens/s/gpu(单卡吞吐)** | **6974.7** |
| tokens/s(整集群 / 单 decode worker) | 55797.8 |
| seq/s(请求速率) | 280.391 |
| seq/s/gpu | 35.0490 |

### 在 max_bs=105 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.99 |
| KV cache         | 128.97 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.27** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=105 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=105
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
| 单 decode step 延时(= TPOT) | **15.054 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.054 ms |
| TPOT(decode 平均每 token) | 15.054 ms |
| tokens/s/gpu | 6974.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.467 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.811 ms |
| MFU(Σ sol_math / 每步实测) | 42.96% |
| MBU(Σ sol_mem / 每步实测)  | 78.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.99 |
| KV cache          | 128.97 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.27** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8.419 | 55.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2.140 | 14.2% | 16 |
| GEMM | 1.748 | 11.6% | 88 |
| 线性 Attention(GDN/Mamba) | 1.684 | 11.2% | 16 |
| MoE 计算 | 1.028 | 6.8% | 16 |
| Elementwise / Norm | 0.036 | 0.2% | 56 |
| **合计** | **15.054** | 100.0% | 200 |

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


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**46**
- **全局 batch**(DP=1 × per-DP):**46**

### 在 max_bs=46 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 10.386 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 96.29 |
| **tokens/s/gpu(单卡吞吐)** | **4429.2** |
| tokens/s(整集群 / 单 decode worker) | 283469.1 |
| seq/s(请求速率) | 1424.468 |
| seq/s/gpu | 22.2570 |

### 在 max_bs=46 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 56.50 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **63.74** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=46 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=46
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
| 单 decode step 延时(= TPOT) | **10.386 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 10.386 ms |
| TPOT(decode 平均每 token) | 10.386 ms |
| tokens/s/gpu | 4429.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.783 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8.520 ms |
| MFU(Σ sol_math / 每步实测) | 26.79% |
| MBU(Σ sol_mem / 每步实测)  | 82.03% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 56.50 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.74** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 6.301 | 60.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.866 | 18.0% | 16 |
| 线性 Attention(GDN/Mamba) | 1.260 | 12.1% | 16 |
| GEMM | 0.795 | 7.7% | 88 |
| MoE 计算 | 0.137 | 1.3% | 16 |
| Elementwise / Norm | 0.027 | 0.3% | 56 |
| **合计** | **10.386** | 100.0% | 200 |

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
| `tc_flops_fp8` | `491,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**111**
- **全局 batch**(DP=1 × per-DP):**111**

### 在 max_bs=111 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 15.565 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 64.25 |
| **tokens/s/gpu(单卡吞吐)** | **7131.6** |
| tokens/s(整集群 / 单 decode worker) | 456421.2 |
| seq/s(请求速率) | 2293.574 |
| seq/s/gpu | 35.8370 |

### 在 max_bs=111 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 136.34 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **143.58** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=111 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=111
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
| 单 decode step 延时(= TPOT) | **15.565 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.565 ms |
| TPOT(decode 平均每 token) | 15.565 ms |
| tokens/s/gpu | 7131.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.230 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.626 ms |
| MFU(Σ sol_math / 每步实测) | 20.75% |
| MBU(Σ sol_mem / 每步实测)  | 87.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 136.34 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.58** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 10.732 | 69.0% | 8 |
| 线性 Attention(GDN/Mamba) | 2.146 | 13.8% | 16 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.921 | 12.3% | 16 |
| GEMM | 0.585 | 3.8% | 88 |
| MoE 计算 | 0.135 | 0.9% | 16 |
| Elementwise / Norm | 0.046 | 0.3% | 56 |
| **合计** | **15.565** | 100.0% | 200 |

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
| `tc_flops_fp8` | `830,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | ppu_m890p | b300_sxm | ppu_m530 | ppu_m890l | 对比(vs h20) |
|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 144 GiB | 288 GiB | 64 GiB | 96 GiB | ppu_m890p=1.02×, b300_sxm=2.04×, ppu_m530=0.45×, ppu_m890l=0.68× |
| HBM 带宽 | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 2.4 TB/s | 3.4 TB/s | ppu_m890p=0.83×, b300_sxm=1.95×, ppu_m530=0.59×, ppu_m890l=0.83× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 415 TFLOPS | 2250 TFLOPS | 246 TFLOPS | 383 TFLOPS | ppu_m890p=2.80×, b300_sxm=15.20×, ppu_m530=1.66×, ppu_m890l=2.59× |
| FP8 TFLOPS | 296 TFLOPS | 830 TFLOPS | 4500 TFLOPS | 491 TFLOPS | 766 TFLOPS | ppu_m890p=2.80×, b300_sxm=15.20×, ppu_m530=1.66×, ppu_m890l=2.59× |
| FP4 TFLOPS | — | 1660 TFLOPS | 13125 TFLOPS | 982 TFLOPS | 1532 TFLOPS | ppu_m890p=—, b300_sxm=—, ppu_m530=—, ppu_m890l=— |
| TDP | 400 W | 1000 W | 1400 W | 450 W | 850 W | ppu_m890p=2.50×, b300_sxm=3.50×, ppu_m530=1.12×, ppu_m890l=2.12× |
| SM 架构版本 | 90 | 0 | 103 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 64 | 8 | 64 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 800 GB/s | 900 GB/s | 400 GB/s | 800 GB/s | ppu_m890p=1.78×, b300_sxm=2.00×, ppu_m530=0.89×, ppu_m890l=1.78× |
| 节点间单 GPU 带宽 | 50 GB/s | 800 GB/s | 100 GB/s | 400 GB/s | 800 GB/s | ppu_m890p=16.00×, b300_sxm=2.00×, ppu_m530=8.00×, ppu_m890l=16.00× |
| 互联拓扑 | nvswitch | icn_switch | nvswitch | icn_switch | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | ppu_m890p=2.00×, b300_sxm=2.00×, ppu_m530=2.00×, ppu_m890l=2.00× |

## 端到端对比

| 指标 | h20 | ppu_m890p | b300_sxm | ppu_m530 | ppu_m890l | 对比(vs h20) |
|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **52** | **55** | **113** | **23** | **36** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 416 | 3520 | 904 | 1472 | 2304 | — |
| 单 decode step 延时(= TPOT) | 12.915 ms | 14.127 ms | 12.657 ms | 9.577 ms | 10.016 ms | ppu_m890p=1.09×, b300_sxm=0.98×, ppu_m530=0.74×, ppu_m890l=0.78×  (越低越好) |
| tokens/s/gpu | 4026.396 | 3893.123 | 8927.906 | 2401.499 | 3594.078 | ppu_m890p=0.97×, b300_sxm=2.22×, ppu_m530=0.60×, ppu_m890l=0.89×  (越高越好) |
| Σ sol_math(SDK 口径) | 4.931 ms | 2.755 ms | 2.249 ms | 2.437 ms | 2.410 ms | ppu_m890p=0.56×, b300_sxm=0.46×, ppu_m530=0.49×, ppu_m890l=0.49×  (越低越好) |
| Σ sol_mem(SDK 口径) | 10.804 ms | 12.369 ms | 10.767 ms | 7.844 ms | 8.312 ms | ppu_m890p=1.14×, b300_sxm=1.00×, ppu_m530=0.73×, ppu_m890l=0.77×  (越低越好) |
| MFU | 38.18 % | 19.50 % | 17.77 % | 25.44 % | 24.06 % | ppu_m890p=0.51×, b300_sxm=0.47×, ppu_m530=0.67×, ppu_m890l=0.63×  (越高越好) |
| MBU | 83.66 % | 87.55 % | 85.06 % | 81.91 % | 82.99 % | ppu_m890p=1.05×, b300_sxm=1.02×, ppu_m530=0.98×, ppu_m890l=0.99×  (越高越好) |
| 显存合计 / 容量 | 138.6 / 141 GiB (✅) | 141.9 / 144 GiB (✅) | 285.8 / 288 GiB (✅) | 63.6 / 64 GiB (✅) | 95.4 / 96 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | ppu_m890p | b300_sxm | ppu_m530 | ppu_m890l |
|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=52  TPOT=12.91ms  tok/s/gpu=4026.4 | max_bs=55  TPOT=14.13ms  tok/s/gpu=3893.1 | max_bs=113  TPOT=12.66ms  tok/s/gpu=8927.9 | max_bs=23  TPOT=9.58ms  tok/s/gpu=2401.5 | max_bs=36  TPOT=10.02ms  tok/s/gpu=3594.1 |

## 大类耗时对比

| 算子大类 | h20 | ppu_m890p | b300_sxm | ppu_m530 | ppu_m890l | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|
| Attention | 8.325 ms | 10.619 ms | 9.272 ms | 6.291 ms | 6.950 ms | +2.293 ms | 1.28× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.867 ms | 1.759 ms | 1.890 ms | 1.733 ms | 1.704 ms | -0.108 ms | 0.94× |
| 线性 Attention(GDN/Mamba) | 0.834 ms | 1.063 ms | 0.929 ms | 0.630 ms | 0.696 ms | +0.230 ms | 1.28× |
| MoE 计算 | 1.005 ms | 0.100 ms | 0.297 ms | 0.128 ms | 0.094 ms | -0.905 ms | 0.10× |
| GEMM | 0.866 ms | 0.564 ms | 0.249 ms | 0.783 ms | 0.557 ms | -0.302 ms | 0.65× |
| Elementwise / Norm | 0.018 ms | 0.023 ms | 0.020 ms | 0.013 ms | 0.015 ms | +0.005 ms | 1.28× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`ppu_m890p` 单卡吞吐(tokens/s/gpu)= **3893.1**,`h20` = **4026.4**,后者高 **1.03×**。问:为什么 `ppu_m890p` 吞吐更低?

### 第一步:`ppu_m890p` 的 max batch 受什么限制?

- **显存限制**:`ppu_m890p` 在 bs=55 时已经占用 **141.9 / 144 GiB**,再加 batch 会 OOM。
  - weights = 2.93 GiB,KV cache = 134.70 GiB,占合计 97%
  - HBM 容量差异:`ppu_m890p` = 144 GiB,`h20` = 141 GiB

### 第二步:在各自 max_bs 上,哪个 stage 占了 `ppu_m890p` 的 TPOT?

| 算子大类 | `ppu_m890p` ms(占比) | `h20` ms(占比) |
|---|---|---|
| Attention | 10.619  (75.2%) | 8.325  (64.5%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.759  (12.5%) | 1.867  (14.5%) |
| 线性 Attention(GDN/Mamba) | 1.063  (7.5%) | 0.834  (6.5%) |
| GEMM | 0.564  (4.0%) | 0.866  (6.7%) |

### 第三步:根因 —— 哪个硬件轴让 `ppu_m890p` 受限?

- **Attention**(`ppu_m890p` 耗 **10.62 ms**,占 75%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ppu_m890p` 此轴 = 4.100e+12,`h20` = 3.400e+12(差 **0.83×**)。  若 `ppu_m890p` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 12.80 ms(省 -2.19 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`ppu_m890p` 耗 **1.76 ms**,占 12%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `ppu_m890p` 此轴 = 2.960e+14,`h20` = 8.300e+14(差 **2.80×**)。  若 `ppu_m890p` 拥有 `h20` 的 tc_flops,这段延时会降到 ≈ 0.63 ms(省 1.13 ms),TPOT 放松后 max batch 才能拉大。
- **线性 Attention(GDN/Mamba)**(`ppu_m890p` 耗 **1.06 ms**,占 8%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ppu_m890p` 此轴 = 4.100e+12,`h20` = 3.400e+12(差 **0.83×**)。  若 `ppu_m890p` 拥有 `h20` 的 mem_bw,这段延时会降到 ≈ 1.28 ms(省 -0.22 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**52**
- **全局 batch**(DP=1 × per-DP):**52**

### 在 max_bs=52 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 12.915 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 77.43 |
| **tokens/s/gpu(单卡吞吐)** | **4026.4** |
| tokens/s(整集群 / 单 decode worker) | 32211.2 |
| seq/s(请求速率) | 161.865 |
| seq/s/gpu | 20.2330 |

### 在 max_bs=52 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.99 |
| KV cache         | 127.35 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **138.64** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=52 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=52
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
| 单 decode step 延时(= TPOT) | **12.915 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.915 ms |
| TPOT(decode 平均每 token) | 12.915 ms |
| tokens/s/gpu | 4026.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.931 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.804 ms |
| MFU(Σ sol_math / 每步实测) | 38.18% |
| MBU(Σ sol_mem / 每步实测)  | 83.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.99 |
| KV cache          | 127.35 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **138.64** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8.325 | 64.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.867 | 14.5% | 16 |
| MoE 计算 | 1.005 | 7.8% | 16 |
| GEMM | 0.866 | 6.7% | 88 |
| 线性 Attention(GDN/Mamba) | 0.834 | 6.5% | 16 |
| Elementwise / Norm | 0.018 | 0.1% | 56 |
| **合计** | **12.915** | 100.0% | 200 |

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


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**55**
- **全局 batch**(DP=1 × per-DP):**55**

### 在 max_bs=55 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 14.127 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 70.78 |
| **tokens/s/gpu(单卡吞吐)** | **3893.1** |
| tokens/s(整集群 / 单 decode worker) | 249159.9 |
| seq/s(请求速率) | 1252.060 |
| seq/s/gpu | 19.5630 |

### 在 max_bs=55 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 134.70 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **141.93** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=55 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=55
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
| 单 decode step 延时(= TPOT) | **14.127 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.128 ms |
| TPOT(decode 平均每 token) | 14.127 ms |
| tokens/s/gpu | 3893.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.755 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.369 ms |
| MFU(Σ sol_math / 每步实测) | 19.50% |
| MBU(Σ sol_mem / 每步实测)  | 87.55% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 134.70 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **141.93** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 10.619 | 75.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.759 | 12.5% | 16 |
| 线性 Attention(GDN/Mamba) | 1.063 | 7.5% | 16 |
| GEMM | 0.564 | 4.0% | 88 |
| MoE 计算 | 0.100 | 0.7% | 16 |
| Elementwise / Norm | 0.023 | 0.2% | 56 |
| **合计** | **14.128** | 100.0% | 200 |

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
| `tc_flops_fp8` | `830,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**113**
- **全局 batch**(DP=1 × per-DP):**113**

### 在 max_bs=113 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 12.657 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 79.01 |
| **tokens/s/gpu(单卡吞吐)** | **8927.9** |
| tokens/s(整集群 / 单 decode worker) | 71423.2 |
| seq/s(请求速率) | 358.911 |
| seq/s/gpu | 44.8640 |

### 在 max_bs=113 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.78 |
| KV cache         | 276.74 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **285.82** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=113 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=113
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
| 单 decode step 延时(= TPOT) | **12.657 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 12.657 ms |
| TPOT(decode 平均每 token) | 12.657 ms |
| tokens/s/gpu | 8927.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.249 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.767 ms |
| MFU(Σ sol_math / 每步实测) | 17.77% |
| MBU(Σ sol_mem / 每步实测)  | 85.06% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.78 |
| KV cache          | 276.74 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **285.82** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 9.272 | 73.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.890 | 14.9% | 16 |
| 线性 Attention(GDN/Mamba) | 0.929 | 7.3% | 16 |
| MoE 计算 | 0.297 | 2.3% | 16 |
| GEMM | 0.249 | 2.0% | 88 |
| Elementwise / Norm | 0.020 | 0.2% | 56 |
| **合计** | **12.657** | 100.0% | 200 |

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
| `tc_flops_fp8` | `4,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**23**
- **全局 batch**(DP=1 × per-DP):**23**

### 在 max_bs=23 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 9.577 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 104.41 |
| **tokens/s/gpu(单卡吞吐)** | **2401.5** |
| tokens/s(整集群 / 单 decode worker) | 153695.9 |
| seq/s(请求速率) | 772.341 |
| seq/s/gpu | 12.0680 |

### 在 max_bs=23 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 56.33 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **63.56** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=23 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=23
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
| 单 decode step 延时(= TPOT) | **9.577 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 9.577 ms |
| TPOT(decode 平均每 token) | 9.577 ms |
| tokens/s/gpu | 2401.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.437 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.844 ms |
| MFU(Σ sol_math / 每步实测) | 25.44% |
| MBU(Σ sol_mem / 每步实测)  | 81.91% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 56.33 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.56** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 6.291 | 65.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.733 | 18.1% | 16 |
| GEMM | 0.783 | 8.2% | 88 |
| 线性 Attention(GDN/Mamba) | 0.630 | 6.6% | 16 |
| MoE 计算 | 0.128 | 1.3% | 16 |
| Elementwise / Norm | 0.013 | 0.1% | 56 |
| **合计** | **9.577** | 100.0% | 200 |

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
| `tc_flops_fp8` | `491,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**36**
- **全局 batch**(DP=1 × per-DP):**36**

### 在 max_bs=36 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 10.016 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 99.83 |
| **tokens/s/gpu(单卡吞吐)** | **3594.1** |
| tokens/s(整集群 / 单 decode worker) | 230021.0 |
| seq/s(请求速率) | 1155.884 |
| seq/s/gpu | 18.0610 |

### 在 max_bs=36 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 88.17 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.40** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=36 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=36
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
| 单 decode step 延时(= TPOT) | **10.016 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 10.017 ms |
| TPOT(decode 平均每 token) | 10.016 ms |
| tokens/s/gpu | 3594.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.410 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8.312 ms |
| MFU(Σ sol_math / 每步实测) | 24.06% |
| MBU(Σ sol_mem / 每步实测)  | 82.99% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 88.17 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.40** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 6.950 | 69.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1.704 | 17.0% | 16 |
| 线性 Attention(GDN/Mamba) | 0.696 | 6.9% | 16 |
| GEMM | 0.557 | 5.6% | 88 |
| MoE 计算 | 0.094 | 0.9% | 16 |
| Elementwise / Norm | 0.015 | 0.1% | 56 |
| **合计** | **10.017** | 100.0% | 200 |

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
| `tc_flops_fp8` | `766,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | ppu_m890p | b300_sxm | ppu_m890l | ppu_m530 | h20 | 对比(vs ppu_m890p) |
|---|---|---|---|---|---|---|
| HBM 容量 | 144 GiB | 288 GiB | 96 GiB | 64 GiB | 141 GiB | b300_sxm=2.00×, ppu_m890l=0.67×, ppu_m530=0.44×, h20=0.98× |
| HBM 带宽 | 3.4 TB/s | 8.0 TB/s | 3.4 TB/s | 2.4 TB/s | 4.1 TB/s | b300_sxm=2.35×, ppu_m890l=1.00×, ppu_m530=0.71×, h20=1.21× |
| BF16/FP16 TFLOPS | 415 TFLOPS | 2250 TFLOPS | 383 TFLOPS | 246 TFLOPS | 148 TFLOPS | b300_sxm=5.42×, ppu_m890l=0.92×, ppu_m530=0.59×, h20=0.36× |
| FP8 TFLOPS | 830 TFLOPS | 4500 TFLOPS | 766 TFLOPS | 491 TFLOPS | 296 TFLOPS | b300_sxm=5.42×, ppu_m890l=0.92×, ppu_m530=0.59×, h20=0.36× |
| FP4 TFLOPS | 1660 TFLOPS | 13125 TFLOPS | 1532 TFLOPS | 982 TFLOPS | — | b300_sxm=7.91×, ppu_m890l=0.92×, ppu_m530=0.59×, h20=— |
| TDP | 1000 W | 1400 W | 850 W | 450 W | 400 W | b300_sxm=1.40×, ppu_m890l=0.85×, ppu_m530=0.45×, h20=0.40× |
| SM 架构版本 | 0 | 103 | 0 | 0 | 90 | — |
| 每节点 GPU 数 | 64 | 8 | 64 | 64 | 8 | — |
| 节点内单 GPU 带宽 | 800 GB/s | 900 GB/s | 800 GB/s | 400 GB/s | 450 GB/s | b300_sxm=1.12×, ppu_m890l=1.00×, ppu_m530=0.50×, h20=0.56× |
| 节点间单 GPU 带宽 | 800 GB/s | 100 GB/s | 800 GB/s | 400 GB/s | 50 GB/s | b300_sxm=0.12×, ppu_m890l=1.00×, ppu_m530=0.50×, h20=0.06× |
| 互联拓扑 | icn_switch | nvswitch | icn_switch | icn_switch | nvswitch | — |
| PCIe 带宽 | 128 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | b300_sxm=1.00×, ppu_m890l=1.00×, ppu_m530=1.00×, h20=0.50× |

## 端到端对比

| 指标 | ppu_m890p | b300_sxm | ppu_m890l | ppu_m530 | h20 | 对比(vs ppu_m890p) |
|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **853** | **1740** | **554** | **354** | **662** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 54592 | 13920 | 35456 | 22656 | 5296 | — |
| 单 decode step 延时(= TPOT) | 45.622 ms | 41.954 ms | 31.616 ms | 30.636 ms | 49.951 ms | b300_sxm=0.92×, ppu_m890l=0.69×, ppu_m530=0.67×, h20=1.09×  (越低越好) |
| tokens/s/gpu | 18697.068 | 41474.008 | 17522.967 | 11554.860 | 13253.003 | b300_sxm=2.22×, ppu_m890l=0.94×, ppu_m530=0.62×, h20=0.71×  (越高越好) |
| Σ sol_math(SDK 口径) | 9.410 ms | 7.789 ms | 6.962 ms | 7.393 ms | 22.025 ms | b300_sxm=0.83×, ppu_m890l=0.74×, ppu_m530=0.79×, h20=2.34×  (越低越好) |
| Σ sol_mem(SDK 口径) | 28.582 ms | 24.750 ms | 18.783 ms | 17.324 ms | 19.773 ms | b300_sxm=0.87×, ppu_m890l=0.66×, ppu_m530=0.61×, h20=0.69×  (越低越好) |
| MFU | 20.63 % | 18.57 % | 22.02 % | 24.13 % | 44.09 % | b300_sxm=0.90×, ppu_m890l=1.07×, ppu_m530=1.17×, h20=2.14×  (越高越好) |
| MBU | 62.65 % | 58.99 % | 59.41 % | 56.55 % | 39.58 % | b300_sxm=0.94×, ppu_m890l=0.95×, ppu_m530=0.90×, h20=0.63×  (越高越好) |
| 显存合计 / 容量 | 143.9 / 144 GiB (✅) | 288.0 / 288 GiB (✅) | 96.0 / 96 GiB (✅) | 64.0 / 64 GiB (✅) | 117.4 / 141 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | ppu_m890p | b300_sxm | ppu_m890l | ppu_m530 | h20 |
|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=853  TPOT=45.62ms  tok/s/gpu=18697.1 | max_bs=1740  TPOT=41.95ms  tok/s/gpu=41474.0 | max_bs=554  TPOT=31.62ms  tok/s/gpu=17523.0 | max_bs=354  TPOT=30.64ms  tok/s/gpu=11554.9 | max_bs=662  TPOT=49.95ms  tok/s/gpu=13253.0 |

## 大类耗时对比

| 算子大类 | ppu_m890p | b300_sxm | ppu_m890l | ppu_m530 | h20 | 差值(vs ppu_m890p) | 比率 |
|---|---|---|---|---|---|---|---|
| 线性 Attention(GDN/Mamba) | 16.493 ms | 14.299 ms | 10.712 ms | 9.697 ms | 10.615 ms | -2.195 ms | 0.87× |
| GEMM | 5.526 ms | 2.516 ms | 4.185 ms | 4.171 ms | 14.578 ms | -3.010 ms | 0.46× |
| Attention | 13.178 ms | 11.424 ms | 8.558 ms | 7.747 ms | 8.481 ms | -1.753 ms | 0.87× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.133 ms | 12.144 ms | 6.404 ms | 7.294 ms | 10.005 ms | +4.011 ms | 1.49× |
| MoE 计算 | 1.493 ms | 0.830 ms | 1.110 ms | 1.107 ms | 5.628 ms | -0.664 ms | 0.56× |
| Elementwise / Norm | 0.801 ms | 0.743 ms | 0.647 ms | 0.621 ms | 0.645 ms | -0.058 ms | 0.93× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`ppu_m890p` 单卡吞吐(tokens/s/gpu)= **18697.1**,`b300_sxm` = **41474.0**,后者高 **2.22×**。问:为什么 `ppu_m890p` 吞吐更低?

### 第一步:`ppu_m890p` 的 max batch 受什么限制?

- **显存限制**:`ppu_m890p` 在 bs=853 时已经占用 **143.9 / 144 GiB**,再加 batch 会 OOM。
  - weights = 2.93 GiB,KV cache = 136.67 GiB,占合计 97%
  - HBM 容量差异:`ppu_m890p` = 144 GiB,`b300_sxm` = 288 GiB

### 第二步:在各自 max_bs 上,哪个 stage 占了 `ppu_m890p` 的 TPOT?

| 算子大类 | `ppu_m890p` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| 线性 Attention(GDN/Mamba) | 16.493  (36.2%) | 14.299  (34.1%) |
| Attention | 13.178  (28.9%) | 11.424  (27.2%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.133  (17.8%) | 12.144  (28.9%) |
| GEMM | 5.526  (12.1%) | 2.516  (6.0%) |
| MoE 计算 | 1.493  (3.3%) | 0.830  (2.0%) |
| Elementwise / Norm | 0.801  (1.8%) | 0.743  (1.8%) |

### 第三步:根因 —— 哪个硬件轴让 `ppu_m890p` 受限?

- **线性 Attention(GDN/Mamba)**(`ppu_m890p` 耗 **16.49 ms**,占 36%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ppu_m890p` 此轴 = 3.400e+12,`b300_sxm` = 8.000e+12(差 **2.35×**)。  若 `ppu_m890p` 拥有 `b300_sxm` 的 mem_bw,这段延时会降到 ≈ 7.01 ms(省 9.48 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`ppu_m890p` 耗 **13.18 ms**,占 29%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ppu_m890p` 此轴 = 3.400e+12,`b300_sxm` = 8.000e+12(差 **2.35×**)。  若 `ppu_m890p` 拥有 `b300_sxm` 的 mem_bw,这段延时会降到 ≈ 5.60 ms(省 7.58 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`ppu_m890p` 耗 **8.13 ms**,占 18%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `ppu_m890p` 此轴 = 8.300e+14,`b300_sxm` = 4.500e+15(差 **5.42×**)。  若 `ppu_m890p` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 1.50 ms(省 6.63 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**853**
- **全局 batch**(DP=1 × per-DP):**853**

### 在 max_bs=853 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 45.622 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 21.92 |
| **tokens/s/gpu(单卡吞吐)** | **18697.1** |
| tokens/s(整集群 / 单 decode worker) | 1196612.4 |
| seq/s(请求速率) | 6013.127 |
| seq/s/gpu | 93.9550 |

### 在 max_bs=853 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 136.67 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **143.90** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=853 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=853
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
| 单 decode step 延时(= TPOT) | **45.622 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 45.624 ms |
| TPOT(decode 平均每 token) | 45.622 ms |
| tokens/s/gpu | 18697.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 9.410 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 28.582 ms |
| MFU(Σ sol_math / 每步实测) | 20.63% |
| MBU(Σ sol_mem / 每步实测)  | 62.65% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 136.67 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.90** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| 线性 Attention(GDN/Mamba) | 16.493 | 36.2% | 16 |
| Attention | 13.178 | 28.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 8.133 | 17.8% | 16 |
| GEMM | 5.526 | 12.1% | 88 |
| MoE 计算 | 1.493 | 3.3% | 16 |
| Elementwise / Norm | 0.801 | 1.8% | 56 |
| **合计** | **45.624** | 100.0% | 200 |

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
| `tc_flops_fp8` | `830,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.239844` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_norm/EMPIRICAL` | `0.50509` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_ffn_norm/EMPIRICAL` | `0.50509` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_shared_relu2/EMPIRICAL` | `0.141068` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_attn_norm/EMPIRICAL` | `0.50509` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_ffn_norm/EMPIRICAL` | `0.50509` | `final = sol_time / scale` |
| `query_gemm/generation_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_shared_relu2/EMPIRICAL` | `0.141068` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**1740**
- **全局 batch**(DP=1 × per-DP):**1740**

### 在 max_bs=1740 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 41.954 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.84 |
| **tokens/s/gpu(单卡吞吐)** | **41474.0** |
| tokens/s(整集群 / 单 decode worker) | 331792.1 |
| seq/s(请求速率) | 1667.297 |
| seq/s/gpu | 208.4120 |

### 在 max_bs=1740 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.78 |
| KV cache         | 278.78 |
| 激活 activations | 0.20 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.96** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1740 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=1740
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
| 单 decode step 延时(= TPOT) | **41.954 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 41.955 ms |
| TPOT(decode 平均每 token) | 41.954 ms |
| tokens/s/gpu | 41474.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.789 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.750 ms |
| MFU(Σ sol_math / 每步实测) | 18.57% |
| MBU(Σ sol_mem / 每步实测)  | 58.99% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.78 |
| KV cache          | 278.78 |
| 激活 activations  | 0.20 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.96** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| 线性 Attention(GDN/Mamba) | 14.299 | 34.1% | 16 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 12.144 | 28.9% | 16 |
| Attention | 11.424 | 27.2% | 8 |
| GEMM | 2.516 | 6.0% | 88 |
| MoE 计算 | 0.830 | 2.0% | 16 |
| Elementwise / Norm | 0.743 | 1.8% | 56 |
| **合计** | **41.955** | 100.0% | 200 |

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
| `tc_flops_fp8` | `4,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.216569` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_norm/EMPIRICAL` | `0.478042` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_ffn_norm/EMPIRICAL` | `0.478042` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_shared_relu2/EMPIRICAL` | `0.125236` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_attn_norm/EMPIRICAL` | `0.478042` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_ffn_norm/EMPIRICAL` | `0.478042` | `final = sol_time / scale` |
| `query_gemm/generation_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_shared_relu2/EMPIRICAL` | `0.125236` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**554**
- **全局 batch**(DP=1 × per-DP):**554**

### 在 max_bs=554 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 31.616 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 31.63 |
| **tokens/s/gpu(单卡吞吐)** | **17523.0** |
| tokens/s(整集群 / 单 decode worker) | 1121469.9 |
| seq/s(请求速率) | 5635.527 |
| seq/s/gpu | 88.0550 |

### 在 max_bs=554 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 88.76 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.99** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=554 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=554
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
| 单 decode step 延时(= TPOT) | **31.616 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 31.617 ms |
| TPOT(decode 平均每 token) | 31.616 ms |
| tokens/s/gpu | 17523.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.962 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 18.783 ms |
| MFU(Σ sol_math / 每步实测) | 22.02% |
| MBU(Σ sol_mem / 每步实测)  | 59.41% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 88.76 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.99** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| 线性 Attention(GDN/Mamba) | 10.712 | 33.9% | 16 |
| Attention | 8.558 | 27.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.404 | 20.3% | 16 |
| GEMM | 4.185 | 13.2% | 88 |
| MoE 计算 | 1.110 | 3.5% | 16 |
| Elementwise / Norm | 0.647 | 2.0% | 56 |
| **合计** | **31.617** | 100.0% | 200 |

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
| `tc_flops_fp8` | `766,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.174064` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_norm/EMPIRICAL` | `0.421274` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_ffn_norm/EMPIRICAL` | `0.421274` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_shared_relu2/EMPIRICAL` | `0.0976561` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_attn_norm/EMPIRICAL` | `0.421274` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_ffn_norm/EMPIRICAL` | `0.421274` | `final = sol_time / scale` |
| `query_gemm/generation_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_shared_relu2/EMPIRICAL` | `0.0976561` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**354**
- **全局 batch**(DP=1 × per-DP):**354**

### 在 max_bs=354 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 30.636 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 32.64 |
| **tokens/s/gpu(单卡吞吐)** | **11554.9** |
| tokens/s(整集群 / 单 decode worker) | 739511.0 |
| seq/s(请求速率) | 3716.136 |
| seq/s/gpu | 58.0650 |

### 在 max_bs=354 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 56.72 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **63.95** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=354 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=354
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
| 单 decode step 延时(= TPOT) | **30.636 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 30.637 ms |
| TPOT(decode 平均每 token) | 30.636 ms |
| tokens/s/gpu | 11554.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.393 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 17.324 ms |
| MFU(Σ sol_math / 每步实测) | 24.13% |
| MBU(Σ sol_mem / 每步实测)  | 56.55% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 56.72 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.95** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| 线性 Attention(GDN/Mamba) | 9.697 | 31.7% | 16 |
| Attention | 7.747 | 25.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.294 | 23.8% | 16 |
| GEMM | 4.171 | 13.6% | 88 |
| MoE 计算 | 1.107 | 3.6% | 16 |
| Elementwise / Norm | 0.621 | 2.0% | 56 |
| **合计** | **30.637** | 100.0% | 200 |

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
| `tc_flops_fp8` | `491,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.160886` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_norm/EMPIRICAL` | `0.401382` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_ffn_norm/EMPIRICAL` | `0.401382` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_shared_relu2/EMPIRICAL` | `0.0894363` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_attn_norm/EMPIRICAL` | `0.401382` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_ffn_norm/EMPIRICAL` | `0.401382` | `final = sol_time / scale` |
| `query_gemm/generation_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_shared_relu2/EMPIRICAL` | `0.0894363` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**662**
- **全局 batch**(DP=1 × per-DP):**662**

### 在 max_bs=662 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.951 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.02 |
| **tokens/s/gpu(单卡吞吐)** | **13253.0** |
| tokens/s(整集群 / 单 decode worker) | 106024.0 |
| seq/s(请求速率) | 532.784 |
| seq/s/gpu | 66.5980 |

### 在 max_bs=662 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.99 |
| KV cache         | 106.06 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **117.36** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=662 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=662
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
| 单 decode step 延时(= TPOT) | **49.951 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.952 ms |
| TPOT(decode 平均每 token) | 49.951 ms |
| tokens/s/gpu | 13253.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 22.025 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 19.773 ms |
| MFU(Σ sol_math / 每步实测) | 44.09% |
| MBU(Σ sol_mem / 每步实测)  | 39.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.99 |
| KV cache          | 106.06 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **117.36** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 14.578 | 29.2% | 88 |
| 线性 Attention(GDN/Mamba) | 10.615 | 21.2% | 16 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 10.005 | 20.0% | 16 |
| Attention | 8.481 | 17.0% | 8 |
| MoE 计算 | 5.628 | 11.3% | 16 |
| Elementwise / Norm | 0.645 | 1.3% | 56 |
| **合计** | **49.952** | 100.0% | 200 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.172827` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_norm/EMPIRICAL` | `0.419457` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_ffn_norm/EMPIRICAL` | `0.419457` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_shared_relu2/EMPIRICAL` | `0.0968777` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_attn_norm/EMPIRICAL` | `0.419457` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_ffn_norm/EMPIRICAL` | `0.419457` | `final = sol_time / scale` |
| `query_gemm/generation_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_shared_relu2/EMPIRICAL` | `0.0968777` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | ppu_m890p | ppu_m890l | b300_sxm | h20 | ppu_m530 | 对比(vs ppu_m890p) |
|---|---|---|---|---|---|---|
| HBM 容量 | 144 GiB | 96 GiB | 288 GiB | 141 GiB | 64 GiB | ppu_m890l=0.67×, b300_sxm=2.00×, h20=0.98×, ppu_m530=0.44× |
| HBM 带宽 | 3.4 TB/s | 3.4 TB/s | 8.0 TB/s | 4.1 TB/s | 2.4 TB/s | ppu_m890l=1.00×, b300_sxm=2.35×, h20=1.21×, ppu_m530=0.71× |
| BF16/FP16 TFLOPS | 415 TFLOPS | 383 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 246 TFLOPS | ppu_m890l=0.92×, b300_sxm=5.42×, h20=0.36×, ppu_m530=0.59× |
| FP8 TFLOPS | 830 TFLOPS | 766 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 491 TFLOPS | ppu_m890l=0.92×, b300_sxm=5.42×, h20=0.36×, ppu_m530=0.59× |
| FP4 TFLOPS | 1660 TFLOPS | 1532 TFLOPS | 13125 TFLOPS | — | 982 TFLOPS | ppu_m890l=0.92×, b300_sxm=7.91×, h20=—, ppu_m530=0.59× |
| TDP | 1000 W | 850 W | 1400 W | 400 W | 450 W | ppu_m890l=0.85×, b300_sxm=1.40×, h20=0.40×, ppu_m530=0.45× |
| SM 架构版本 | 0 | 0 | 103 | 90 | 0 | — |
| 每节点 GPU 数 | 64 | 64 | 8 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 800 GB/s | 800 GB/s | 900 GB/s | 450 GB/s | 400 GB/s | ppu_m890l=1.00×, b300_sxm=1.12×, h20=0.56×, ppu_m530=0.50× |
| 节点间单 GPU 带宽 | 800 GB/s | 800 GB/s | 100 GB/s | 50 GB/s | 400 GB/s | ppu_m890l=1.00×, b300_sxm=0.12×, h20=0.06×, ppu_m530=0.50× |
| 互联拓扑 | icn_switch | icn_switch | nvswitch | nvswitch | icn_switch | — |
| PCIe 带宽 | 128 GB/s | 128 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | ppu_m890l=1.00×, b300_sxm=1.00×, h20=0.50×, ppu_m530=1.00× |

## 端到端对比

| 指标 | ppu_m890p | ppu_m890l | b300_sxm | h20 | ppu_m530 | 对比(vs ppu_m890p) |
|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **111** | **72** | **227** | **105** | **46** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 7104 | 4608 | 1816 | 840 | 2944 | — |
| 单 decode step 延时(= TPOT) | 21.923 ms | 16.154 ms | 20.228 ms | 21.565 ms | 15.630 ms | ppu_m890l=0.74×, b300_sxm=0.92×, h20=0.98×, ppu_m530=0.71×  (越低越好) |
| tokens/s/gpu | 5063.210 | 4456.995 | 11222.117 | 4869.037 | 2943.151 | ppu_m890l=0.88×, b300_sxm=2.22×, h20=0.96×, ppu_m530=0.58×  (越高越好) |
| Σ sol_math(SDK 口径) | 3.230 ms | 2.728 ms | 2.639 ms | 6.467 ms | 2.783 ms | ppu_m890l=0.84×, b300_sxm=0.82×, h20=2.00×, ppu_m530=0.86×  (越低越好) |
| Σ sol_mem(SDK 口径) | 13.626 ms | 9.059 ms | 11.812 ms | 11.811 ms | 8.520 ms | ppu_m890l=0.66×, b300_sxm=0.87×, h20=0.87×, ppu_m530=0.63×  (越低越好) |
| MFU | 14.73 % | 16.89 % | 13.05 % | 29.99 % | 17.80 % | ppu_m890l=1.15×, b300_sxm=0.89×, h20=2.04×, ppu_m530=1.21×  (越高越好) |
| MBU | 62.15 % | 56.07 % | 58.39 % | 54.77 % | 54.51 % | ppu_m890l=0.90×, b300_sxm=0.94×, h20=0.88×, ppu_m530=0.88×  (越高越好) |
| 显存合计 / 容量 | 143.6 / 144 GiB (✅) | 95.7 / 96 GiB (✅) | 287.9 / 288 GiB (✅) | 140.3 / 141 GiB (✅) | 63.7 / 64 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | ppu_m890p | ppu_m890l | b300_sxm | h20 | ppu_m530 |
|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=111  TPOT=21.92ms  tok/s/gpu=5063.2 | max_bs=72  TPOT=16.15ms  tok/s/gpu=4457.0 | max_bs=227  TPOT=20.23ms  tok/s/gpu=11222.1 | max_bs=105  TPOT=21.57ms  tok/s/gpu=4869.0 | max_bs=46  TPOT=15.63ms  tok/s/gpu=2943.2 |

## 大类耗时对比

| 算子大类 | ppu_m890p | ppu_m890l | b300_sxm | h20 | ppu_m530 | 差值(vs ppu_m890p) | 比率 |
|---|---|---|---|---|---|---|---|
| Attention | 13.415 ms | 8.702 ms | 11.660 ms | 10.524 ms | 7.876 ms | -4.714 ms | 0.65× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.842 ms | 3.616 ms | 4.367 ms | 4.279 ms | 3.732 ms | -0.226 ms | 0.94× |
| GEMM | 1.731 ms | 1.713 ms | 1.333 ms | 3.185 ms | 1.993 ms | -0.018 ms | 0.99× |
| 线性 Attention(GDN/Mamba) | 2.146 ms | 1.392 ms | 1.865 ms | 1.684 ms | 1.260 ms | -0.754 ms | 0.65× |
| MoE 计算 | 0.368 ms | 0.331 ms | 0.590 ms | 1.485 ms | 0.372 ms | -0.037 ms | 0.90× |
| Elementwise / Norm | 0.420 ms | 0.400 ms | 0.413 ms | 0.408 ms | 0.396 ms | -0.020 ms | 0.95× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`ppu_m890l` 单卡吞吐(tokens/s/gpu)= **4457.0**,`ppu_m890p` = **5063.2**,后者高 **1.14×**。问:为什么 `ppu_m890l` 吞吐更低?

### 第一步:`ppu_m890l` 的 max batch 受什么限制?

- **显存限制**:`ppu_m890l` 在 bs=72 时已经占用 **95.7 / 96 GiB**,再加 batch 会 OOM。
  - weights = 2.93 GiB,KV cache = 88.44 GiB,占合计 96%
  - HBM 容量差异:`ppu_m890l` = 96 GiB,`ppu_m890p` = 144 GiB

### 第二步:在各自 max_bs 上,哪个 stage 占了 `ppu_m890l` 的 TPOT?

| 算子大类 | `ppu_m890l` ms(占比) | `ppu_m890p` ms(占比) |
|---|---|---|
| Attention | 8.702  (53.9%) | 13.415  (61.2%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.616  (22.4%) | 3.842  (17.5%) |
| GEMM | 1.713  (10.6%) | 1.731  (7.9%) |
| 线性 Attention(GDN/Mamba) | 1.392  (8.6%) | 2.146  (9.8%) |
| Elementwise / Norm | 0.400  (2.5%) | 0.420  (1.9%) |
| MoE 计算 | 0.331  (2.0%) | 0.368  (1.7%) |

### 第三步:根因 —— 哪个硬件轴让 `ppu_m890l` 受限?

- **Attention**(`ppu_m890l` 耗 **8.70 ms**,占 54%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ppu_m890l` 此轴 = 3.400e+12,`ppu_m890p` = 3.400e+12(差 **1.00×**)。  若 `ppu_m890l` 拥有 `ppu_m890p` 的 mem_bw,这段延时会降到 ≈ 8.70 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`ppu_m890l` 耗 **3.62 ms**,占 22%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `ppu_m890l` 此轴 = 8.300e+14,`ppu_m890p` = 7.660e+14(差 **0.92×**)。  若 `ppu_m890l` 拥有 `ppu_m890p` 的 tc_flops,这段延时会降到 ≈ 3.92 ms(省 -0.30 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`ppu_m890l` 耗 **1.71 ms**,占 11%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `ppu_m890l` 此轴 = 3.400e+12,`ppu_m890p` = 3.400e+12(差 **1.00×**)。  若 `ppu_m890l` 拥有 `ppu_m890p` 的 mem_bw,这段延时会降到 ≈ 1.71 ms(省 0.00 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**111**
- **全局 batch**(DP=1 × per-DP):**111**

### 在 max_bs=111 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 21.923 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 45.62 |
| **tokens/s/gpu(单卡吞吐)** | **5063.2** |
| tokens/s(整集群 / 单 decode worker) | 324045.4 |
| seq/s(请求速率) | 1628.369 |
| seq/s/gpu | 25.4430 |

### 在 max_bs=111 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 136.34 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **143.58** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=111 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=111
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
| 单 decode step 延时(= TPOT) | **21.923 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 21.923 ms |
| TPOT(decode 平均每 token) | 21.923 ms |
| tokens/s/gpu | 5063.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.230 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.626 ms |
| MFU(Σ sol_math / 每步实测) | 14.73% |
| MBU(Σ sol_mem / 每步实测)  | 62.15% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 136.34 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **143.58** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13.415 | 61.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.842 | 17.5% | 16 |
| 线性 Attention(GDN/Mamba) | 2.146 | 9.8% | 16 |
| GEMM | 1.731 | 7.9% | 88 |
| Elementwise / Norm | 0.420 | 1.9% | 56 |
| MoE 计算 | 0.368 | 1.7% | 16 |
| **合计** | **21.923** | 100.0% | 200 |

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
| `tc_flops_fp8` | `830,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0422216` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_norm/EMPIRICAL` | `0.145802` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_ffn_norm/EMPIRICAL` | `0.145802` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_shared_relu2/EMPIRICAL` | `0.021683` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_attn_norm/EMPIRICAL` | `0.145802` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_ffn_norm/EMPIRICAL` | `0.145802` | `final = sol_time / scale` |
| `query_gemm/generation_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_shared_relu2/EMPIRICAL` | `0.021683` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**72**
- **全局 batch**(DP=1 × per-DP):**72**

### 在 max_bs=72 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 16.154 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 61.90 |
| **tokens/s/gpu(单卡吞吐)** | **4457.0** |
| tokens/s(整集群 / 单 decode worker) | 285247.7 |
| seq/s(请求速率) | 1433.406 |
| seq/s/gpu | 22.3970 |

### 在 max_bs=72 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 88.44 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.67** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=72 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=72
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
| 单 decode step 延时(= TPOT) | **16.154 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.154 ms |
| TPOT(decode 平均每 token) | 16.154 ms |
| tokens/s/gpu | 4457.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.728 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 9.059 ms |
| MFU(Σ sol_math / 每步实测) | 16.89% |
| MBU(Σ sol_mem / 每步实测)  | 56.07% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 88.44 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.67** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8.702 | 53.9% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.616 | 22.4% | 16 |
| GEMM | 1.713 | 10.6% | 88 |
| 线性 Attention(GDN/Mamba) | 1.392 | 8.6% | 16 |
| Elementwise / Norm | 0.400 | 2.5% | 56 |
| MoE 计算 | 0.331 | 2.0% | 16 |
| **合计** | **16.154** | 100.0% | 200 |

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
| `tc_flops_fp8` | `766,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0279044` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_norm/EMPIRICAL` | `0.101044` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_ffn_norm/EMPIRICAL` | `0.101044` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_shared_relu2/EMPIRICAL` | `0.0141999` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_attn_norm/EMPIRICAL` | `0.101044` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_ffn_norm/EMPIRICAL` | `0.101044` | `final = sol_time / scale` |
| `query_gemm/generation_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_shared_relu2/EMPIRICAL` | `0.0141999` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**227**
- **全局 batch**(DP=1 × per-DP):**227**

### 在 max_bs=227 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 20.228 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 49.44 |
| **tokens/s/gpu(单卡吞吐)** | **11222.1** |
| tokens/s(整集群 / 单 decode worker) | 89776.9 |
| seq/s(请求速率) | 451.140 |
| seq/s/gpu | 56.3930 |

### 在 max_bs=227 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.78 |
| KV cache         | 278.83 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **287.91** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=227 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=227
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
| 单 decode step 延时(= TPOT) | **20.228 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 20.228 ms |
| TPOT(decode 平均每 token) | 20.228 ms |
| tokens/s/gpu | 11222.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.639 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.812 ms |
| MFU(Σ sol_math / 每步实测) | 13.05% |
| MBU(Σ sol_mem / 每步实测)  | 58.39% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.78 |
| KV cache          | 278.83 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **287.91** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 11.660 | 57.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.367 | 21.6% | 16 |
| 线性 Attention(GDN/Mamba) | 1.865 | 9.2% | 16 |
| GEMM | 1.333 | 6.6% | 88 |
| MoE 计算 | 0.590 | 2.9% | 16 |
| Elementwise / Norm | 0.413 | 2.0% | 56 |
| **合计** | **20.228** | 100.0% | 200 |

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
| `tc_flops_fp8` | `4,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0369519` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_norm/EMPIRICAL` | `0.129819` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_ffn_norm/EMPIRICAL` | `0.129819` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_shared_relu2/EMPIRICAL` | `0.0189127` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_attn_norm/EMPIRICAL` | `0.129819` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_ffn_norm/EMPIRICAL` | `0.129819` | `final = sol_time / scale` |
| `query_gemm/generation_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_shared_relu2/EMPIRICAL` | `0.0189127` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**105**
- **全局 batch**(DP=1 × per-DP):**105**

### 在 max_bs=105 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 21.565 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 46.37 |
| **tokens/s/gpu(单卡吞吐)** | **4869.0** |
| tokens/s(整集群 / 单 decode worker) | 38952.3 |
| seq/s(请求速率) | 195.740 |
| seq/s/gpu | 24.4680 |

### 在 max_bs=105 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.99 |
| KV cache         | 128.97 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **140.27** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=105 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=200, BS=105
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
| 单 decode step 延时(= TPOT) | **21.565 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 21.565 ms |
| TPOT(decode 平均每 token) | 21.565 ms |
| tokens/s/gpu | 4869.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 6.467 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 11.811 ms |
| MFU(Σ sol_math / 每步实测) | 29.99% |
| MBU(Σ sol_mem / 每步实测)  | 54.77% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.99 |
| KV cache          | 128.97 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **140.27** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 10.524 | 48.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.279 | 19.8% | 16 |
| GEMM | 3.185 | 14.8% | 88 |
| 线性 Attention(GDN/Mamba) | 1.684 | 7.8% | 16 |
| MoE 计算 | 1.485 | 6.9% | 16 |
| Elementwise / Norm | 0.408 | 1.9% | 56 |
| **合计** | **21.565** | 100.0% | 200 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0335016` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_norm/EMPIRICAL` | `0.11905` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_ffn_norm/EMPIRICAL` | `0.11905` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_shared_relu2/EMPIRICAL` | `0.017109` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_attn_norm/EMPIRICAL` | `0.11905` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_ffn_norm/EMPIRICAL` | `0.11905` | `final = sol_time / scale` |
| `query_gemm/generation_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_shared_relu2/EMPIRICAL` | `0.017109` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**46**
- **全局 batch**(DP=1 × per-DP):**46**

### 在 max_bs=46 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 15.630 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 63.98 |
| **tokens/s/gpu(单卡吞吐)** | **2943.2** |
| tokens/s(整集群 / 单 decode worker) | 188361.7 |
| seq/s(请求速率) | 946.541 |
| seq/s/gpu | 14.7900 |

### 在 max_bs=46 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 56.50 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **63.74** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=46 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=200, BS=46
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
| 单 decode step 延时(= TPOT) | **15.630 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.630 ms |
| TPOT(decode 平均每 token) | 15.630 ms |
| tokens/s/gpu | 2943.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.783 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8.520 ms |
| MFU(Σ sol_math / 每步实测) | 17.80% |
| MBU(Σ sol_mem / 每步实测)  | 54.51% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 56.50 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.74** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 7.876 | 50.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.732 | 23.9% | 16 |
| GEMM | 1.993 | 12.8% | 88 |
| 线性 Attention(GDN/Mamba) | 1.260 | 8.1% | 16 |
| Elementwise / Norm | 0.396 | 2.5% | 56 |
| MoE 计算 | 0.372 | 2.4% | 16 |
| **合计** | **15.630** | 100.0% | 200 |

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
| `tc_flops_fp8` | `491,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.02534` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_norm/EMPIRICAL` | `0.0925641` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_ffn_norm/EMPIRICAL` | `0.0925641` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_shared_relu2/EMPIRICAL` | `0.0128739` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_attn_norm/EMPIRICAL` | `0.0925641` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_ffn_norm/EMPIRICAL` | `0.0925641` | `final = sol_time / scale` |
| `query_gemm/generation_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_shared_relu2/EMPIRICAL` | `0.0128739` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b300_sxm | ppu_m890l | ppu_m530 | ppu_m890p | 对比(vs h20) |
|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 288 GiB | 96 GiB | 64 GiB | 144 GiB | b300_sxm=2.04×, ppu_m890l=0.68×, ppu_m530=0.45×, ppu_m890p=1.02× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 3.4 TB/s | 2.4 TB/s | 3.4 TB/s | b300_sxm=1.95×, ppu_m890l=0.83×, ppu_m530=0.59×, ppu_m890p=0.83× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 383 TFLOPS | 246 TFLOPS | 415 TFLOPS | b300_sxm=15.20×, ppu_m890l=2.59×, ppu_m530=1.66×, ppu_m890p=2.80× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 766 TFLOPS | 491 TFLOPS | 830 TFLOPS | b300_sxm=15.20×, ppu_m890l=2.59×, ppu_m530=1.66×, ppu_m890p=2.80× |
| FP4 TFLOPS | — | 13125 TFLOPS | 1532 TFLOPS | 982 TFLOPS | 1660 TFLOPS | b300_sxm=—, ppu_m890l=—, ppu_m530=—, ppu_m890p=— |
| TDP | 400 W | 1400 W | 850 W | 450 W | 1000 W | b300_sxm=3.50×, ppu_m890l=2.12×, ppu_m530=1.12×, ppu_m890p=2.50× |
| SM 架构版本 | 90 | 103 | 0 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 64 | 64 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 800 GB/s | 400 GB/s | 800 GB/s | b300_sxm=2.00×, ppu_m890l=1.78×, ppu_m530=0.89×, ppu_m890p=1.78× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 800 GB/s | 400 GB/s | 800 GB/s | b300_sxm=2.00×, ppu_m890l=16.00×, ppu_m530=8.00×, ppu_m890p=16.00× |
| 互联拓扑 | nvswitch | nvswitch | icn_switch | icn_switch | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | b300_sxm=2.00×, ppu_m890l=2.00×, ppu_m530=2.00×, ppu_m890p=2.00× |

## 端到端对比

| 指标 | h20 | b300_sxm | ppu_m890l | ppu_m530 | ppu_m890p | 对比(vs h20) |
|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **52** | **113** | **36** | **23** | **55** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 416 | 904 | 2304 | 1472 | 3520 | — |
| 单 decode step 延时(= TPOT) | 18.898 ms | 18.570 ms | 15.188 ms | 14.677 ms | 20.276 ms | b300_sxm=0.98×, ppu_m890l=0.80×, ppu_m530=0.78×, ppu_m890p=1.07×  (越低越好) |
| tokens/s/gpu | 2751.543 | 6085.135 | 2370.348 | 1567.085 | 2712.600 | b300_sxm=2.21×, ppu_m890l=0.86×, ppu_m530=0.57×, ppu_m890p=0.99×  (越高越好) |
| Σ sol_math(SDK 口径) | 4.931 ms | 2.249 ms | 2.410 ms | 2.437 ms | 2.755 ms | b300_sxm=0.46×, ppu_m890l=0.49×, ppu_m530=0.49×, ppu_m890p=0.56×  (越低越好) |
| Σ sol_mem(SDK 口径) | 10.804 ms | 10.767 ms | 8.312 ms | 7.844 ms | 12.369 ms | b300_sxm=1.00×, ppu_m890l=0.77×, ppu_m530=0.73×, ppu_m890p=1.14×  (越低越好) |
| MFU | 26.09 % | 12.11 % | 15.87 % | 16.60 % | 13.59 % | b300_sxm=0.46×, ppu_m890l=0.61×, ppu_m530=0.64×, ppu_m890p=0.52×  (越高越好) |
| MBU | 57.17 % | 57.98 % | 54.73 % | 53.45 % | 61.00 % | b300_sxm=1.01×, ppu_m890l=0.96×, ppu_m530=0.93×, ppu_m890p=1.07×  (越高越好) |
| 显存合计 / 容量 | 138.6 / 141 GiB (✅) | 285.8 / 288 GiB (✅) | 95.4 / 96 GiB (✅) | 63.6 / 64 GiB (✅) | 141.9 / 144 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | b300_sxm | ppu_m890l | ppu_m530 | ppu_m890p |
|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=52  TPOT=18.90ms  tok/s/gpu=2751.5 | max_bs=113  TPOT=18.57ms  tok/s/gpu=6085.1 | max_bs=36  TPOT=15.19ms  tok/s/gpu=2370.3 | max_bs=23  TPOT=14.68ms  tok/s/gpu=1567.1 | max_bs=55  TPOT=20.28ms  tok/s/gpu=2712.6 |

## 大类耗时对比

| 算子大类 | h20 | b300_sxm | ppu_m890l | ppu_m530 | ppu_m890p | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|
| Attention | 10.407 ms | 11.590 ms | 8.688 ms | 7.863 ms | 13.273 ms | +1.183 ms | 1.11× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.735 ms | 3.781 ms | 3.408 ms | 3.466 ms | 3.518 ms | +0.046 ms | 1.01× |
| GEMM | 2.082 ms | 1.311 ms | 1.697 ms | 1.978 ms | 1.705 ms | -0.771 ms | 0.63× |
| MoE 计算 | 1.456 ms | 0.572 ms | 0.318 ms | 0.360 ms | 0.325 ms | -0.884 ms | 0.39× |
| 线性 Attention(GDN/Mamba) | 0.834 ms | 0.929 ms | 0.696 ms | 0.630 ms | 1.063 ms | +0.095 ms | 1.11× |
| Elementwise / Norm | 0.385 ms | 0.388 ms | 0.381 ms | 0.380 ms | 0.391 ms | +0.003 ms | 1.01× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **2751.5**,`b300_sxm` = **6085.1**,后者高 **2.21×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- **显存限制**:`h20` 在 bs=52 时已经占用 **138.6 / 141 GiB**,再加 batch 会 OOM。
  - weights = 6.99 GiB,KV cache = 127.35 GiB,占合计 97%
  - HBM 容量差异:`h20` = 141 GiB,`b300_sxm` = 288 GiB

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| Attention | 10.407  (55.1%) | 11.590  (62.4%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.735  (19.8%) | 3.781  (20.4%) |
| GEMM | 2.082  (11.0%) | 1.311  (7.1%) |
| MoE 计算 | 1.456  (7.7%) | 0.572  (3.1%) |
| 线性 Attention(GDN/Mamba) | 0.834  (4.4%) | 0.929  (5.0%) |
| Elementwise / Norm | 0.385  (2.0%) | 0.388  (2.1%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **10.41 ms**,占 55%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`b300_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `b300_sxm` 的 mem_bw,这段延时会降到 ≈ 5.33 ms(省 5.07 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **3.73 ms**,占 20%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 0.25 ms(省 3.49 ms),TPOT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **2.08 ms**,占 11%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 0.14 ms(省 1.95 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**52**
- **全局 batch**(DP=1 × per-DP):**52**

### 在 max_bs=52 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 18.898 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 52.91 |
| **tokens/s/gpu(单卡吞吐)** | **2751.5** |
| tokens/s(整集群 / 单 decode worker) | 22012.3 |
| seq/s(请求速率) | 110.615 |
| seq/s/gpu | 13.8270 |

### 在 max_bs=52 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.99 |
| KV cache         | 127.35 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **138.64** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=52 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=52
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
| 单 decode step 延时(= TPOT) | **18.898 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 18.899 ms |
| TPOT(decode 平均每 token) | 18.898 ms |
| tokens/s/gpu | 2751.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.931 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.804 ms |
| MFU(Σ sol_math / 每步实测) | 26.09% |
| MBU(Σ sol_mem / 每步实测)  | 57.17% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.99 |
| KV cache          | 127.35 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **138.64** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 10.407 | 55.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.735 | 19.8% | 16 |
| GEMM | 2.082 | 11.0% | 88 |
| MoE 计算 | 1.456 | 7.7% | 16 |
| 线性 Attention(GDN/Mamba) | 0.834 | 4.4% | 16 |
| Elementwise / Norm | 0.385 | 2.0% | 56 |
| **合计** | **18.899** | 100.0% | 200 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0169495` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_norm/EMPIRICAL` | `0.0637464` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_ffn_norm/EMPIRICAL` | `0.0637464` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_shared_relu2/EMPIRICAL` | `0.00856551` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_attn_norm/EMPIRICAL` | `0.0637464` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_ffn_norm/EMPIRICAL` | `0.0637464` | `final = sol_time / scale` |
| `query_gemm/generation_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_shared_relu2/EMPIRICAL` | `0.00856551` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**113**
- **全局 batch**(DP=1 × per-DP):**113**

### 在 max_bs=113 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 18.570 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 53.85 |
| **tokens/s/gpu(单卡吞吐)** | **6085.1** |
| tokens/s(整集群 / 单 decode worker) | 48681.1 |
| seq/s(请求速率) | 244.629 |
| seq/s/gpu | 30.5790 |

### 在 max_bs=113 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.78 |
| KV cache         | 276.74 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **285.82** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=113 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=200, BS=113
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
| 单 decode step 延时(= TPOT) | **18.570 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 18.570 ms |
| TPOT(decode 平均每 token) | 18.570 ms |
| tokens/s/gpu | 6085.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.249 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 10.767 ms |
| MFU(Σ sol_math / 每步实测) | 12.11% |
| MBU(Σ sol_mem / 每步实测)  | 57.98% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.78 |
| KV cache          | 276.74 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **285.82** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 11.590 | 62.4% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.781 | 20.4% | 16 |
| GEMM | 1.311 | 7.1% | 88 |
| 线性 Attention(GDN/Mamba) | 0.929 | 5.0% | 16 |
| MoE 计算 | 0.572 | 3.1% | 16 |
| Elementwise / Norm | 0.388 | 2.1% | 56 |
| **合计** | **18.570** | 100.0% | 200 |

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
| `tc_flops_fp8` | `4,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0188314` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_norm/EMPIRICAL` | `0.070357` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_ffn_norm/EMPIRICAL` | `0.070357` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_shared_relu2/EMPIRICAL` | `0.00952782` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_attn_norm/EMPIRICAL` | `0.070357` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_ffn_norm/EMPIRICAL` | `0.070357` | `final = sol_time / scale` |
| `query_gemm/generation_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_shared_relu2/EMPIRICAL` | `0.00952782` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## 最大 batch 与吞吐:`ppu_m890l` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**36**
- **全局 batch**(DP=1 × per-DP):**36**

### 在 max_bs=36 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 15.188 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 65.84 |
| **tokens/s/gpu(单卡吞吐)** | **2370.3** |
| tokens/s(整集群 / 单 decode worker) | 151702.3 |
| seq/s(请求速率) | 762.323 |
| seq/s/gpu | 11.9110 |

### 在 max_bs=36 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 88.17 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **95.40** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=36 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=36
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
| 单 decode step 延时(= TPOT) | **15.188 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 15.188 ms |
| TPOT(decode 平均每 token) | 15.188 ms |
| tokens/s/gpu | 2370.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.410 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8.312 ms |
| MFU(Σ sol_math / 每步实测) | 15.87% |
| MBU(Σ sol_mem / 每步实测)  | 54.73% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 88.17 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **95.40** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8.688 | 57.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.408 | 22.4% | 16 |
| GEMM | 1.697 | 11.2% | 88 |
| 线性 Attention(GDN/Mamba) | 0.696 | 4.6% | 16 |
| Elementwise / Norm | 0.381 | 2.5% | 56 |
| MoE 计算 | 0.318 | 2.1% | 16 |
| **合计** | **15.188** | 100.0% | 200 |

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
| `tc_flops_fp8` | `766,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0141999` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_norm/EMPIRICAL` | `0.0539279` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_ffn_norm/EMPIRICAL` | `0.0539279` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_shared_relu2/EMPIRICAL` | `0.00716351` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_attn_norm/EMPIRICAL` | `0.0539279` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_ffn_norm/EMPIRICAL` | `0.0539279` | `final = sol_time / scale` |
| `query_gemm/generation_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_shared_relu2/EMPIRICAL` | `0.00716351` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## 最大 batch 与吞吐:`ppu_m530` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**23**
- **全局 batch**(DP=1 × per-DP):**23**

### 在 max_bs=23 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 14.677 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 68.13 |
| **tokens/s/gpu(单卡吞吐)** | **1567.1** |
| tokens/s(整集群 / 单 decode worker) | 100293.4 |
| seq/s(请求速率) | 503.987 |
| seq/s/gpu | 7.8750 |

### 在 max_bs=23 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 56.33 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **63.56** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=23 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=23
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
| 单 decode step 延时(= TPOT) | **14.677 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 14.677 ms |
| TPOT(decode 平均每 token) | 14.677 ms |
| tokens/s/gpu | 1567.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.437 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 7.844 ms |
| MFU(Σ sol_math / 每步实测) | 16.60% |
| MBU(Σ sol_mem / 每步实测)  | 53.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 56.33 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.56** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 7.863 | 53.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.466 | 23.6% | 16 |
| GEMM | 1.978 | 13.5% | 88 |
| 线性 Attention(GDN/Mamba) | 0.630 | 4.3% | 16 |
| Elementwise / Norm | 0.380 | 2.6% | 56 |
| MoE 计算 | 0.360 | 2.5% | 16 |
| **合计** | **14.677** | 100.0% | 200 |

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
| `tc_flops_fp8` | `491,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0128739` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_norm/EMPIRICAL` | `0.049124` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_ffn_norm/EMPIRICAL` | `0.049124` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_shared_relu2/EMPIRICAL` | `0.00648916` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_attn_norm/EMPIRICAL` | `0.049124` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_ffn_norm/EMPIRICAL` | `0.049124` | `final = sol_time / scale` |
| `query_gemm/generation_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_shared_relu2/EMPIRICAL` | `0.00648916` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## 最大 batch 与吞吐:`ppu_m890p` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**55**
- **全局 batch**(DP=1 × per-DP):**55**

### 在 max_bs=55 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 20.276 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 49.32 |
| **tokens/s/gpu(单卡吞吐)** | **2712.6** |
| tokens/s(整集群 / 单 decode worker) | 173606.4 |
| seq/s(请求速率) | 872.394 |
| seq/s/gpu | 13.6310 |

### 在 max_bs=55 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 134.70 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **141.93** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=55 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=200, BS=55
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
| 单 decode step 延时(= TPOT) | **20.276 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 20.276 ms |
| TPOT(decode 平均每 token) | 20.276 ms |
| tokens/s/gpu | 2712.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2.755 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 12.369 ms |
| MFU(Σ sol_math / 每步实测) | 13.59% |
| MBU(Σ sol_mem / 每步实测)  | 61.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 134.70 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **141.93** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 13.273 | 65.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.518 | 17.4% | 16 |
| GEMM | 1.705 | 8.4% | 88 |
| 线性 Attention(GDN/Mamba) | 1.063 | 5.2% | 16 |
| Elementwise / Norm | 0.391 | 1.9% | 56 |
| MoE 计算 | 0.325 | 1.6% | 16 |
| **合计** | **20.276** | 100.0% | 200 |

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
| `tc_flops_fp8` | `830,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0214929` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_norm/EMPIRICAL` | `0.0795593` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_ffn_norm/EMPIRICAL` | `0.0795593` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_shared_relu2/EMPIRICAL` | `0.0108928` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_attn_norm/EMPIRICAL` | `0.0795593` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_ffn_norm/EMPIRICAL` | `0.0795593` | `final = sol_time / scale` |
| `query_gemm/generation_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_shared_relu2/EMPIRICAL` | `0.0108928` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

