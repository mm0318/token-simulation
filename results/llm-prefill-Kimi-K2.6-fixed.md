# Prefill 拆解分析

```bash
python -m tools.prefill_breakdown.analyze --system gb200 b200_sxm h20 --model moonshotai/Kimi-K2.6 --best-parallel --wordy --quant best --db-mode sol empirical --ttft-slo 5 --isl 4000 32000 64000 --report results/llm-prefill-Kimi-K2.6-fixed.md
```
# 紧凑汇总

> **模型**:moonshotai/Kimi-K2.6  **量化**:`fp8`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k TTFT | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k TTFT | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k TTFT | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20` | `SOL` | 1/8/8 | 1 | 1.36s | **2946** | 91.4% | 1.00x | 1 | 25.99s | **1232** | 96.4% | 1.00x | 1 | 86.55s | **736** | 97.8% | 1.00x |
| `b200_sxm` | `SOL` | 1/8/8 | 20 | 2.17s | **36932** | 46.2% | 12.54x | 2 | 3.72s | **17192** | 74.9% | 13.95x | 1 | 6.00s | **10672** | 84.4% | 14.50x |
| `gb200` | `SOL` | 1/64/64 | 9 | 4.85s | **7426** | 8.4% | 2.52x | 1 | 5.20s | **6148** | 24.1% | 4.99x | 1 | 12.46s | **5138** | 36.6% | 6.98x |
| `gb200` | `EMPIRICAL` | 1/64/64 | 6 | 4.33s | **5549** | 6.2% | 2.52x | 1 | 7.26s | **4408** | 17.3% | 5.48x | 1 | 17.93s | **3570** | 25.4% | 7.69x |
| `h20` | `EMPIRICAL` | 1/8/8 | 1 | 1.82s | **2198** | 68.2% | 1.00x | 1 | 39.76s | **804** | 63.0% | 1.00x | 1 | 137.14s | **464** | 61.7% | 1.00x |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 20 | 2.95s | **27146** | 33.9% | 12.35x | 1 | 2.84s | **11276** | 49.2% | 14.02x | 1 | 9.46s | **6760** | 53.5% | 14.57x |

# 执行总结 (prefill)

> **模型**:moonshotai/Kimi-K2.6  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`fp8` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TTFT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TTFT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TTFT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20` | `SOL` | 1 | 1358.1 ms | **2946** | 1 | 25987.1 ms | **1232** | 1 | 86548.4 ms | **736** |
| `b200_sxm` | `SOL` | 20 | 2166.2 ms | **36932** | 2 | 3723.0 ms | **17192** | 1 | 5997.2 ms | **10672** |
| `gb200` | `SOL` | 9 | 4847.7 ms | **7426** | 1 | 5204.6 ms | **6148** | 1 | 12455.7 ms | **5138** |
| `gb200` | `EMPIRICAL` | 6 | 4325.2 ms | **5549** | 1 | 7259.2 ms | **4408** | 1 | 17928.8 ms | **3570** |
| `h20` | `EMPIRICAL` | 1 | 1819.8 ms | **2198** | 1 | 39760.1 ms | **804** | 1 | 137143.4 ms | **464** |
| `b200_sxm` | `EMPIRICAL` | 20 | 2947.0 ms | **27146** | 1 | 2837.7 ms | **11276** | 1 | 9464.8 ms | **6760** |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `h20` | `SOL` | 91.4% | 13.0% | 0% | 96.4% | 4.5% | 0% | 97.8% | 2.6% | 0% |
| `b200_sxm` | `SOL` | 46.2% | 62.6% | 0% | 74.9% | 29.2% | 0% | 84.4% | 18.1% | 0% |
| `gb200` | `SOL` | 8.4% | 93.4% | 0% | 24.1% | 77.3% | 0% | 36.6% | 64.6% | 0% |
| `gb200` | `EMPIRICAL` | 6.2% | 69.8% | 0% | 17.3% | 55.4% | 0% | 25.4% | 44.9% | 0% |
| `h20` | `EMPIRICAL` | 68.2% | 9.7% | 0% | 63.0% | 2.9% | 0% | 61.7% | 1.7% | 0% |
| `b200_sxm` | `EMPIRICAL` | 33.9% | 46.0% | 0% | 49.2% | 19.3% | 0% | 53.5% | 11.5% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `h20` (SOL) BS | `h20` (SOL) TTFT ms | `h20` (SOL) tok/s/gpu | `b200_sxm` (SOL) BS | `b200_sxm` (SOL) TTFT ms | `b200_sxm` (SOL) tok/s/gpu | `gb200` (SOL) BS | `gb200` (SOL) TTFT ms | `gb200` (SOL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TTFT ms | `gb200` (EMPIRICAL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TTFT ms | `h20` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TTFT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 1 | 1358.1 | **2946** | 20 | 2166.2 | **36932** | 9 | 4847.7 | **7426** | 6 | 4325.2 | **5549** | 1 | 1819.8 | **2198** | 20 | 2947.0 | **27146** |
| 32000 | 1 | 25987.1 | **1232** | 2 | 3723.0 | **17192** | 1 | 5204.6 | **6148** | 1 | 7259.2 | **4408** | 1 | 39760.1 | **804** | 1 | 2837.7 | **11276** |
| 64000 | 1 | 86548.4 | **736** | 1 | 5997.2 | **10672** | 1 | 12455.7 | **5138** | 1 | 17928.8 | **3570** | 1 | 137143.4 | **464** | 1 | 9464.8 | **6760** |
# 各 ISL 详细拆解

## ISL=4000, `h20` (SOL), BS=1, TTFT=1358.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 553.627 | 40.8% | `context_attention` (query_context_mla, compute): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **4.4281 ms** × 61 层 = **270.115 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 4000×7168×16384 (fp8)  → 单次 **3.1741 ms** × 61 层 = **193.618 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 4000×24576×1536 (fp8)  → 单次 **1.0202 ms** × 61 层 = **62.234 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 4000×32768×512 (fp8)  → 单次 **0.4534 ms** × 61 层 = **27.660 ms** |
| Logits + Other | 0.587 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.5730 ms** × 1 层 = **0.573 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 57,344,000B  → 单次 **0.0140 ms** × 1 层 = **0.014 ms** |
| * Elementwise / Norm | 7.557 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0559 ms** × 61 层 = **3.413 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 229,376,000B  → 单次 **0.0559 ms** × 61 层 = **3.413 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 49,152,000B  → 单次 **0.0120 ms** × 61 层 = **0.731 ms** |
| * GEMM | 106.641 | 7.9% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 4000×4096×7168 (fp8)  → 单次 **0.7935 ms** × 61 层 = **48.405 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 4000×2112×7168 (fp8)  → 单次 **0.4092 ms** × 61 层 = **24.959 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 4000×7168×2048 (fp8)  → 单次 **0.3968 ms** × 61 层 = **24.202 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 4000×384×7168 (float16)  → 单次 **0.1488 ms** × 61 层 = **9.076 ms** |
| * MoE Communication | 108.826 | 8.0% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **0.8920 ms** × 61 层 = **54.413 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **0.8920 ms** × 61 层 = **54.413 ms** |
| * MoE Compute | 580.854 | 42.8% | `context_moe` (query_moe, compute): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **9.5222 ms** × 61 层 = **580.854 ms** |
| **总计** | **1358.092** | **100%** | |

> 通信合计:108.83 ms(8.0%)  — 计算合计:1249.27 ms(92.0%)  — 通信/计算 = 0.09×

## ISL=4000, `b200_sxm` (SOL), BS=20, TTFT=2166.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 541.839 | 25.0% | `context_attention` (query_context_mla, compute): attn b=20 s=4000 n=?/n_kv=? h=?  → 单次 **5.8254 ms** × 61 层 = **355.351 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 80000×7168×16384 (nvfp4)  → 单次 **2.0878 ms** × 61 层 = **127.358 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 80000×24576×1536 (nvfp4)  → 单次 **0.6711 ms** × 61 层 = **40.936 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 80000×32768×512 (nvfp4)  → 单次 **0.2983 ms** × 61 层 = **18.194 ms** |
| Logits + Other | 0.438 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 20×163840×7168 (float16)  → 单次 **0.2945 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 1,146,880,000B  → 单次 **0.1434 ms** × 1 层 = **0.143 ms** |
| * Elementwise / Norm | 77.455 | 3.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 4,587,520,000B  → 单次 **0.5734 ms** × 61 层 = **34.980 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 4,587,520,000B  → 单次 **0.5734 ms** × 61 层 = **34.980 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 983,040,000B  → 单次 **0.1229 ms** × 61 层 = **7.496 ms** |
| * GEMM | 76.116 | 3.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 80000×4096×7168 (nvfp4)  → 单次 **0.5220 ms** × 61 层 = **31.839 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 80000×2112×7168 (nvfp4)  → 单次 **0.2691 ms** × 61 层 = **16.417 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 80000×7168×2048 (nvfp4)  → 单次 **0.2610 ms** × 61 层 = **15.920 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 80000×384×7168 (float16)  → 单次 **0.1957 ms** × 61 层 = **11.940 ms** |
| * MoE Communication | 1088.262 | 50.2% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 9,175,040,000B on bw=900,000,000,000B/s  → 单次 **8.9202 ms** × 61 层 = **544.131 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 9,175,040,000B on bw=900,000,000,000B/s  → 单次 **8.9202 ms** × 61 层 = **544.131 ms** |
| * MoE Compute | 382.073 | 17.6% | `context_moe` (query_moe, compute): MoE tok=640000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **6.2635 ms** × 61 层 = **382.073 ms** |
| **总计** | **2166.183** | **100%** | |

> 通信合计:1088.26 ms(50.2%)  — 计算合计:1077.92 ms(49.8%)  — 通信/计算 = 1.01×

## ISL=4000, `gb200` (SOL), BS=9, TTFT=4847.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 219.445 | 4.5% | `context_attention` (query_context_mla, compute): attn b=9 s=4000 n=?/n_kv=? h=?  → 单次 **2.3593 ms** × 61 层 = **143.917 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 36000×7168×16384 (nvfp4)  → 单次 **0.8456 ms** × 61 层 = **51.580 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 36000×24576×1536 (nvfp4)  → 单次 **0.2718 ms** × 61 层 = **16.579 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 36000×32768×512 (nvfp4)  → 单次 **0.1208 ms** × 61 层 = **7.369 ms** |
| Logits + Other | 0.358 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 9×163840×7168 (float16)  → 单次 **0.2940 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 516,096,000B  → 单次 **0.0645 ms** × 1 层 = **0.065 ms** |
| * Elementwise / Norm | 34.855 | 0.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 2,064,384,000B  → 单次 **0.2580 ms** × 61 层 = **15.741 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 2,064,384,000B  → 单次 **0.2580 ms** × 61 层 = **15.741 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 442,368,000B  → 单次 **0.0553 ms** × 61 层 = **3.373 ms** |
| * GEMM | 30.827 | 0.6% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 36000×4096×7168 (nvfp4)  → 单次 **0.2114 ms** × 61 层 = **12.895 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 36000×2112×7168 (nvfp4)  → 单次 **0.1090 ms** × 61 层 = **6.649 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 36000×7168×2048 (nvfp4)  → 单次 **0.1057 ms** × 61 层 = **6.447 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 36000×384×7168 (float16)  → 单次 **0.0793 ms** × 61 层 = **4.836 ms** |
| * MoE Communication | 4407.460 | 90.9% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 33,030,144,000B on bw=900,000,000,000B/s  → 单次 **36.1267 ms** × 61 层 = **2203.730 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 33,030,144,000B on bw=900,000,000,000B/s  → 单次 **36.1267 ms** × 61 层 = **2203.730 ms** |
| * MoE Compute | 154.740 | 3.2% | `context_moe` (query_moe, compute): MoE tok=2304000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **2.5367 ms** × 61 层 = **154.740 ms** |
| **总计** | **4847.685** | **100%** | |

> 通信合计:4407.46 ms(90.9%)  — 计算合计:440.22 ms(9.1%)  — 通信/计算 = 10.01×

## ISL=32000, `b200_sxm` (SOL), BS=2, TTFT=3723.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 2423.435 | 65.1% | `context_attention` (query_context_mla, compute): attn b=2 s=32000 n=?/n_kv=? h=?  → 单次 **37.2827 ms** × 61 层 = **2274.245 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (nvfp4)  → 单次 **1.6703 ms** × 61 层 = **101.886 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (nvfp4)  → 单次 **0.5369 ms** × 61 层 = **32.749 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (nvfp4)  → 单次 **0.2386 ms** × 61 层 = **14.555 ms** |
| Logits + Other | 0.408 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 2×163840×7168 (float16)  → 单次 **0.2937 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 61.964 | 1.7% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 60.893 | 1.6% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.4176 ms** × 61 层 = **25.472 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.2153 ms** × 61 层 = **13.134 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.2088 ms** × 61 层 = **12.736 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.1566 ms** × 61 层 = **9.552 ms** |
| * MoE Communication | 870.609 | 23.4% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms** |
| * MoE Compute | 305.659 | 8.2% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **5.0108 ms** × 61 层 = **305.659 ms** |
| **总计** | **3722.969** | **100%** | |

> 通信合计:870.61 ms(23.4%)  — 计算合计:2852.36 ms(76.6%)  — 通信/计算 = 0.31×

## ISL=32000, `h20` (SOL), BS=1, TTFT=25987.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 19555.432 | 75.3% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **283.3989 ms** × 61 层 = **17287.334 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (fp8)  → 单次 **25.3925 ms** × 61 层 = **1548.945 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (fp8)  → 单次 **8.1619 ms** × 61 层 = **497.875 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 32000×32768×512 (fp8)  → 单次 **3.6275 ms** × 61 层 = **221.278 ms** |
| Logits + Other | 0.685 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.5730 ms** × 1 层 = **0.573 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.1119 ms** × 1 层 = **0.112 ms** |
| * Elementwise / Norm | 60.453 | 0.2% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.4476 ms** × 61 层 = **27.301 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.4476 ms** × 61 层 = **27.301 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0959 ms** × 61 层 = **5.850 ms** |
| * GEMM | 853.130 | 3.3% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (fp8)  → 单次 **6.3481 ms** × 61 层 = **387.236 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (fp8)  → 单次 **3.2733 ms** × 61 层 = **199.669 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (fp8)  → 单次 **3.1741 ms** × 61 层 = **193.618 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **1.1903 ms** × 61 层 = **72.607 ms** |
| * MoE Communication | 870.609 | 3.4% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms** |
| * MoE Compute | 4646.835 | 17.9% | `context_moe` (query_moe, compute): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **76.1776 ms** × 61 层 = **4646.835 ms** |
| **总计** | **25987.145** | **100%** | |

> 通信合计:870.61 ms(3.4%)  — 计算合计:25116.54 ms(96.6%)  — 通信/计算 = 0.03×

## ISL=32000, `gb200` (SOL), BS=1, TTFT=5204.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1090.546 | 21.0% | `context_attention` (query_context_mla, compute): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **16.7772 ms** × 61 层 = **1023.410 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 32000×7168×16384 (nvfp4)  → 单次 **0.7516 ms** × 61 层 = **45.849 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 32000×24576×1536 (nvfp4)  → 单次 **0.2416 ms** × 61 层 = **14.737 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.1074 ms** × 61 层 = **6.550 ms** |
| Logits + Other | 0.351 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.2936 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 458,752,000B  → 单次 **0.0573 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 30.982 | 0.6% | `context_add_norm_1` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.2294 ms** × 61 层 = **13.992 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.0492 ms** × 61 层 = **2.998 ms** |
| * GEMM | 27.402 | 0.5% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.1879 ms** × 61 层 = **11.462 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.0969 ms** × 61 层 = **5.910 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.0940 ms** × 61 层 = **5.731 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 32000×384×7168 (float16)  → 单次 **0.0705 ms** × 61 层 = **4.298 ms** |
| * MoE Communication | 3917.742 | 75.3% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **32.1126 ms** × 61 层 = **1958.871 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **32.1126 ms** × 61 层 = **1958.871 ms** |
| * MoE Compute | 137.546 | 2.6% | `context_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **2.2549 ms** × 61 层 = **137.546 ms** |
| **总计** | **5204.569** | **100%** | |

> 通信合计:3917.74 ms(75.3%)  — 计算合计:1286.83 ms(24.7%)  — 通信/计算 = 3.04×

## ISL=64000, `gb200` (SOL), BS=1, TTFT=12455.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4227.912 | 33.9% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **67.1089 ms** × 61 层 = **4093.641 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (nvfp4)  → 单次 **1.5032 ms** × 61 层 = **91.698 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (nvfp4)  → 单次 **0.4832 ms** × 61 层 = **29.474 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (nvfp4)  → 单次 **0.2147 ms** × 61 层 = **13.100 ms** |
| Logits + Other | 0.408 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.2936 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 61.964 | 0.5% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 54.804 | 0.4% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.3758 ms** × 61 层 = **22.924 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.1938 ms** × 61 层 = **11.820 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.1879 ms** × 61 层 = **11.462 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.1409 ms** × 61 层 = **8.597 ms** |
| * MoE Communication | 7835.484 | 62.9% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **64.2253 ms** × 61 层 = **3917.742 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **64.2253 ms** × 61 层 = **3917.742 ms** |
| * MoE Compute | 275.093 | 2.2% | `context_moe` (query_moe, compute): MoE tok=4096000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **4.5097 ms** × 61 层 = **275.093 ms** |
| **总计** | **12455.665** | **100%** | |

> 通信合计:7835.48 ms(62.9%)  — 计算合计:4620.18 ms(37.1%)  — 通信/计算 = 1.70×

## ISL=64000, `b200_sxm` (SOL), BS=1, TTFT=5997.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 4697.680 | 78.3% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **74.5654 ms** × 61 层 = **4548.490 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (nvfp4)  → 单次 **1.6703 ms** × 61 层 = **101.886 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (nvfp4)  → 单次 **0.5369 ms** × 61 层 = **32.749 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (nvfp4)  → 单次 **0.2386 ms** × 61 层 = **14.555 ms** |
| Logits + Other | 0.408 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.2936 ms** × 1 层 = **0.294 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.1147 ms** × 1 层 = **0.115 ms** |
| * Elementwise / Norm | 61.964 | 1.0% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.4588 ms** × 61 层 = **27.984 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.0983 ms** × 61 层 = **5.997 ms** |
| * GEMM | 60.893 | 1.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.4176 ms** × 61 层 = **25.472 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.2153 ms** × 61 层 = **13.134 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.2088 ms** × 61 层 = **12.736 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **0.1566 ms** × 61 层 = **9.552 ms** |
| * MoE Communication | 870.609 | 14.5% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **7.1361 ms** × 61 层 = **435.305 ms** |
| * MoE Compute | 305.659 | 5.1% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **5.0108 ms** × 61 层 = **305.659 ms** |
| **总计** | **5997.214** | **100%** | |

> 通信合计:870.61 ms(14.5%)  — 计算合计:5126.60 ms(85.5%)  — 通信/计算 = 0.17×

## ISL=64000, `h20` (SOL), BS=1, TTFT=86548.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 73685.533 | 85.1% | `context_attention` (query_context_mla, compute): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **1133.5957 ms** × 61 层 = **69149.336 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×7168×16384 (fp8)  → 单次 **50.7851 ms** × 61 层 = **3097.890 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute): GEMM 64000×24576×1536 (fp8)  → 单次 **16.3238 ms** × 61 层 = **995.750 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute): GEMM 64000×32768×512 (fp8)  → 单次 **7.2550 ms** × 61 层 = **442.556 ms** |
| Logits + Other | 0.797 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×163840×7168 (float16)  → 单次 **0.5730 ms** × 1 层 = **0.573 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2238 ms** × 1 层 = **0.224 ms** |
| * Elementwise / Norm | 120.906 | 0.1% | `context_add_norm_1` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.8951 ms** × 61 层 = **54.603 ms**<br>`context_add_norm_2` (query_mem_op, memory): mem-op 3,670,016,000B  → 单次 **0.8951 ms** × 61 层 = **54.603 ms**<br>`context_shared_act_gate` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.1918 ms** × 61 层 = **11.701 ms** |
| * GEMM | 1706.260 | 2.0% | `context_shared_gate_up_gemm` (query_gemm, compute): GEMM 64000×4096×7168 (fp8)  → 单次 **12.6963 ms** × 61 层 = **774.473 ms**<br>`context_downscale_gemm` (query_gemm, compute): GEMM 64000×2112×7168 (fp8)  → 单次 **6.5465 ms** × 61 层 = **399.337 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute): GEMM 64000×7168×2048 (fp8)  → 单次 **6.3481 ms** × 61 层 = **387.236 ms**<br>`context_router_gemm` (query_gemm, compute): GEMM 64000×384×7168 (float16)  → 单次 **2.3806 ms** × 61 层 = **145.214 ms** |
| * MoE Communication | 1741.219 | 2.0% | `context_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **14.2723 ms** × 61 层 = **870.609 ms**<br>`context_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **14.2723 ms** × 61 层 = **870.609 ms** |
| * MoE Compute | 9293.671 | 10.7% | `context_moe` (query_moe, compute): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **152.3553 ms** × 61 层 = **9293.671 ms** |
| **总计** | **86548.385** | **100%** | |

> 通信合计:1741.22 ms(2.0%)  — 计算合计:84807.17 ms(98.0%)  — 通信/计算 = 0.02×

## ISL=4000, `gb200` (EMPIRICAL), BS=6, TTFT=4325.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 222.848 | 5.2% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=6 s=4000 n=?/n_kv=? h=?  → 单次 **2.6214 ms** × 61 层 = **159.908 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×7168×16384 (nvfp4)  → 单次 **0.7046 ms** × 61 层 = **42.983 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×24576×1536 (nvfp4)  → 单次 **0.2265 ms** × 61 层 = **13.816 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×32768×512 (nvfp4)  → 单次 **0.1007 ms** × 61 层 = **6.140 ms** |
| Logits + Other | 0.424 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 6×163840×7168 (float16)  → 单次 **0.3673 ms** × 1 层 = **0.367 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 344,064,000B  → 单次 **0.0568 ms** × 1 层 = **0.057 ms** |
| * Elementwise / Norm | 29.595 | 0.7% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,376,256,000B  → 单次 **0.2180 ms** × 61 层 = **13.300 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,376,256,000B  → 单次 **0.2180 ms** × 61 层 = **13.300 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.75): mem-op 294,912,000B  → 单次 **0.0491 ms** × 61 层 = **2.994 ms** |
| * GEMM | 25.689 | 0.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×4096×7168 (nvfp4)  → 单次 **0.1762 ms** × 61 层 = **10.746 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×2112×7168 (nvfp4)  → 单次 **0.0908 ms** × 61 层 = **5.541 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×7168×2048 (nvfp4)  → 单次 **0.0881 ms** × 61 层 = **5.373 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 24000×384×7168 (float16)  → 单次 **0.0661 ms** × 61 层 = **4.030 ms** |
| * MoE Communication | 3917.742 | 90.6% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 22,020,096,000B on bw=900,000,000,000B/s  → 单次 **32.1126 ms** × 61 层 = **1958.871 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 22,020,096,000B on bw=900,000,000,000B/s  → 单次 **32.1126 ms** × 61 层 = **1958.871 ms** |
| * MoE Compute | 128.950 | 3.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1536000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **2.1139 ms** × 61 层 = **128.950 ms** |
| **总计** | **4325.247** | **100%** | |

> 通信合计:3917.74 ms(90.6%)  — 计算合计:407.51 ms(9.4%)  — 通信/计算 = 9.61×

## ISL=4000, `h20` (EMPIRICAL), BS=1, TTFT=1819.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 804.581 | 44.2% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=4000 n=?/n_kv=? h=?  → 单次 **7.3802 ms** × 61 层 = **450.191 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×16384 (fp8)  → 单次 **3.9676 ms** × 61 层 = **242.023 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×24576×1536 (fp8)  → 单次 **1.2753 ms** × 61 层 = **77.793 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×32768×512 (fp8)  → 单次 **0.5668 ms** × 61 层 = **34.575 ms** |
| Logits + Other | 0.737 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.7162 ms** × 1 层 = **0.716 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.68): mem-op 57,344,000B  → 单次 **0.0205 ms** × 1 层 = **0.020 ms** |
| * Elementwise / Norm | 9.995 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0729 ms** × 61 层 = **4.449 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.77): mem-op 229,376,000B  → 单次 **0.0729 ms** × 61 层 = **4.449 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.67): mem-op 49,152,000B  → 单次 **0.0180 ms** × 61 层 = **1.097 ms** |
| * GEMM | 133.302 | 7.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×4096×7168 (fp8)  → 单次 **0.9919 ms** × 61 层 = **60.506 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×2112×7168 (fp8)  → 单次 **0.5114 ms** × 61 层 = **31.198 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×7168×2048 (fp8)  → 单次 **0.4959 ms** × 61 层 = **30.253 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 4000×384×7168 (float16)  → 单次 **0.1860 ms** × 61 层 = **11.345 ms** |
| * MoE Communication | 145.102 | 8.0% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **1.1894 ms** × 61 层 = **72.551 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 458,752,000B on bw=450,000,000,000B/s  → 单次 **1.1894 ms** × 61 层 = **72.551 ms** |
| * MoE Compute | 726.068 | 39.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=32000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **11.9028 ms** × 61 层 = **726.068 ms** |
| **总计** | **1819.784** | **100%** | |

> 通信合计:145.10 ms(8.0%)  — 计算合计:1674.68 ms(92.0%)  — 通信/计算 = 0.09×

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=20, TTFT=2947.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 825.361 | 28.0% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=20 s=4000 n=?/n_kv=? h=?  → 单次 **9.7090 ms** × 61 层 = **592.251 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×7168×16384 (nvfp4)  → 单次 **2.6098 ms** × 61 层 = **159.197 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×24576×1536 (nvfp4)  → 单次 **0.8389 ms** × 61 层 = **51.171 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×32768×512 (nvfp4)  → 单次 **0.3728 ms** × 61 层 = **22.742 ms** |
| Logits + Other | 0.550 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 20×163840×7168 (float16)  → 单次 **0.3681 ms** × 1 层 = **0.368 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,146,880,000B  → 单次 **0.1822 ms** × 1 层 = **0.182 ms** |
| * Elementwise / Norm | 97.368 | 3.3% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 4,587,520,000B  → 单次 **0.7198 ms** × 61 层 = **43.908 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 4,587,520,000B  → 单次 **0.7198 ms** × 61 层 = **43.908 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 983,040,000B  → 单次 **0.1566 ms** × 61 层 = **9.553 ms** |
| * GEMM | 95.145 | 3.2% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×4096×7168 (nvfp4)  → 单次 **0.6524 ms** × 61 层 = **39.799 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×2112×7168 (nvfp4)  → 单次 **0.3364 ms** × 61 层 = **20.522 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×7168×2048 (nvfp4)  → 单次 **0.3262 ms** × 61 层 = **19.900 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 80000×384×7168 (float16)  → 单次 **0.2447 ms** × 61 层 = **14.925 ms** |
| * MoE Communication | 1451.016 | 49.2% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 9,175,040,000B on bw=900,000,000,000B/s  → 单次 **11.8936 ms** × 61 层 = **725.508 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 9,175,040,000B on bw=900,000,000,000B/s  → 单次 **11.8936 ms** × 61 层 = **725.508 ms** |
| * MoE Compute | 477.591 | 16.2% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=640000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **7.8294 ms** × 61 层 = **477.591 ms** |
| **总计** | **2947.032** | **100%** | |

> 通信合计:1451.02 ms(49.2%)  — 计算合计:1496.02 ms(50.8%)  — 通信/计算 = 0.97×

## ISL=32000, `b200_sxm` (EMPIRICAL), BS=1, TTFT=2837.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1988.448 | 70.1% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **31.0689 ms** × 61 层 = **1895.204 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (nvfp4)  → 单次 **1.0439 ms** × 61 层 = **63.679 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (nvfp4)  → 单次 **0.3355 ms** × 61 层 = **20.468 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.1491 ms** × 61 层 = **9.097 ms** |
| Logits + Other | 0.442 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.3671 ms** × 1 层 = **0.367 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 39.277 | 1.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 38.058 | 1.3% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.2610 ms** × 61 层 = **15.920 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1346 ms** × 61 层 = **8.209 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.1305 ms** × 61 层 = **7.960 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.0979 ms** × 61 层 = **5.970 ms** |
| * MoE Communication | 580.406 | 20.5% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 3,670,016,000B on bw=900,000,000,000B/s  → 单次 **4.7574 ms** × 61 层 = **290.203 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 3,670,016,000B on bw=900,000,000,000B/s  → 单次 **4.7574 ms** × 61 层 = **290.203 ms** |
| * MoE Compute | 191.037 | 6.7% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **3.1317 ms** × 61 层 = **191.037 ms** |
| **总计** | **2837.667** | **100%** | |

> 通信合计:580.41 ms(20.5%)  — 计算合计:2257.26 ms(79.5%)  — 通信/计算 = 0.26×

## ISL=32000, `h20` (EMPIRICAL), BS=1, TTFT=39760.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31647.346 | 79.6% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **472.3315 ms** × 61 层 = **28812.223 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (fp8)  → 单次 **31.7407 ms** × 61 层 = **1936.181 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (fp8)  → 单次 **10.2024 ms** × 61 层 = **622.344 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (fp8)  → 单次 **4.5344 ms** × 61 层 = **276.597 ms** |
| Logits + Other | 0.859 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.7162 ms** × 1 层 = **0.716 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 458,752,000B  → 单次 **0.1429 ms** × 1 层 = **0.143 ms** |
| * Elementwise / Norm | 76.115 | 0.2% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.5625 ms** × 61 层 = **34.310 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 1,835,008,000B  → 单次 **0.5625 ms** × 61 层 = **34.310 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 61 层 = **7.496 ms** |
| * GEMM | 1066.412 | 2.7% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (fp8)  → 单次 **7.9352 ms** × 61 层 = **484.045 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (fp8)  → 单次 **4.0916 ms** × 61 层 = **249.586 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (fp8)  → 单次 **3.9676 ms** × 61 层 = **242.023 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **1.4878 ms** × 61 层 = **90.759 ms** |
| * MoE Communication | 1160.812 | 2.9% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 3,670,016,000B on bw=450,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms** |
| * MoE Compute | 5808.544 | 14.6% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=256000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **95.2220 ms** × 61 层 = **5808.544 ms** |
| **总计** | **39760.090** | **100%** | |

> 通信合计:1160.81 ms(2.9%)  — 计算合计:38599.28 ms(97.1%)  — 通信/计算 = 0.03×

## ISL=32000, `gb200` (EMPIRICAL), BS=1, TTFT=7259.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 1789.603 | 24.7% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=32000 n=?/n_kv=? h=?  → 单次 **27.9620 ms** × 61 层 = **1705.684 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×16384 (nvfp4)  → 单次 **0.9395 ms** × 61 层 = **57.311 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×24576×1536 (nvfp4)  → 单次 **0.3020 ms** × 61 层 = **18.421 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×32768×512 (nvfp4)  → 单次 **0.1342 ms** × 61 层 = **8.187 ms** |
| Logits + Other | 0.442 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.3671 ms** × 1 层 = **0.367 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 458,752,000B  → 单次 **0.0747 ms** × 1 层 = **0.075 ms** |
| * Elementwise / Norm | 39.277 | 0.5% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,835,008,000B  → 单次 **0.2897 ms** × 61 层 = **17.673 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 393,216,000B  → 单次 **0.0644 ms** × 61 层 = **3.931 ms** |
| * GEMM | 34.252 | 0.5% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×4096×7168 (nvfp4)  → 单次 **0.2349 ms** × 61 层 = **14.328 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×2112×7168 (nvfp4)  → 单次 **0.1211 ms** × 61 层 = **7.388 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×7168×2048 (nvfp4)  → 单次 **0.1174 ms** × 61 层 = **7.164 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 32000×384×7168 (float16)  → 单次 **0.0881 ms** × 61 层 = **5.373 ms** |
| * MoE Communication | 5223.656 | 72.0% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **42.8169 ms** × 61 层 = **2611.828 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 29,360,128,000B on bw=900,000,000,000B/s  → 单次 **42.8169 ms** × 61 层 = **2611.828 ms** |
| * MoE Compute | 171.933 | 2.4% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **2.8186 ms** × 61 层 = **171.933 ms** |
| **总计** | **7259.163** | **100%** | |

> 通信合计:5223.66 ms(72.0%)  — 计算合计:2035.51 ms(28.0%)  — 通信/计算 = 2.57×

## ISL=64000, `h20` (EMPIRICAL), BS=1, TTFT=137143.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 120919.139 | 88.2% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **1889.3261 ms** × 61 层 = **115248.894 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (fp8)  → 单次 **63.4814 ms** × 61 层 = **3872.363 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (fp8)  → 单次 **20.4047 ms** × 61 层 = **1244.688 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (fp8)  → 单次 **9.0688 ms** × 61 层 = **553.195 ms** |
| Logits + Other | 0.999 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.7162 ms** × 1 层 = **0.716 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 917,504,000B  → 单次 **0.2827 ms** × 1 层 = **0.283 ms** |
| * Elementwise / Norm | 151.681 | 0.1% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.1219 ms** × 61 层 = **68.436 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **1.1219 ms** × 61 层 = **68.436 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2428 ms** × 61 层 = **14.809 ms** |
| * GEMM | 2132.825 | 1.6% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (fp8)  → 单次 **15.8703 ms** × 61 层 = **968.091 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (fp8)  → 单次 **8.1831 ms** × 61 层 = **499.172 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (fp8)  → 单次 **7.9352 ms** × 61 层 = **484.045 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **2.9757 ms** × 61 层 = **181.517 ms** |
| * MoE Communication | 2321.625 | 1.7% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **19.0297 ms** × 61 层 = **1160.812 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 7,340,032,000B on bw=450,000,000,000B/s  → 单次 **19.0297 ms** × 61 层 = **1160.812 ms** |
| * MoE Compute | 11617.088 | 8.5% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **190.4441 ms** × 61 层 = **11617.088 ms** |
| **总计** | **137143.358** | **100%** | |

> 通信合计:2321.62 ms(1.7%)  — 计算合计:134821.73 ms(98.3%)  — 通信/计算 = 0.02×

## ISL=64000, `b200_sxm` (EMPIRICAL), BS=1, TTFT=9464.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 7767.304 | 82.1% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **124.2757 ms** × 61 层 = **7580.816 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (nvfp4)  → 单次 **2.0878 ms** × 61 层 = **127.358 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (nvfp4)  → 单次 **0.6711 ms** × 61 层 = **40.936 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (nvfp4)  → 单次 **0.2983 ms** × 61 层 = **18.194 ms** |
| Logits + Other | 0.513 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.3671 ms** × 1 层 = **0.367 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 78.004 | 0.8% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.5764 ms** × 61 层 = **35.163 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.5764 ms** × 61 层 = **35.163 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 61 层 = **7.679 ms** |
| * GEMM | 76.116 | 0.8% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.5220 ms** × 61 层 = **31.839 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.2691 ms** × 61 层 = **16.417 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.2610 ms** × 61 层 = **15.920 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.1957 ms** × 61 层 = **11.940 ms** |
| * MoE Communication | 1160.812 | 12.3% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 8-way, 7,340,032,000B on bw=900,000,000,000B/s  → 单次 **9.5149 ms** × 61 层 = **580.406 ms** |
| * MoE Compute | 382.073 | 4.0% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **6.2635 ms** × 61 层 = **382.073 ms** |
| **总计** | **9464.824** | **100%** | |

> 通信合计:1160.81 ms(12.3%)  — 计算合计:8304.01 ms(87.7%)  — 通信/计算 = 0.14×

## ISL=64000, `gb200` (EMPIRICAL), BS=1, TTFT=17928.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 6990.574 | 39.0% | `context_attention` (query_context_mla, compute, empirical ÷0.6): attn b=1 s=64000 n=?/n_kv=? h=?  → 单次 **111.8481 ms** × 61 层 = **6822.735 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×16384 (nvfp4)  → 单次 **1.8790 ms** × 61 层 = **114.622 ms**<br>`context_q_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×24576×1536 (nvfp4)  → 单次 **0.6040 ms** × 61 层 = **36.843 ms**<br>`context_kv_b_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×32768×512 (nvfp4)  → 单次 **0.2684 ms** × 61 层 = **16.375 ms** |
| Logits + Other | 0.513 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×163840×7168 (float16)  → 单次 **0.3671 ms** × 1 层 = **0.367 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 917,504,000B  → 单次 **0.1464 ms** × 1 层 = **0.146 ms** |
| * Elementwise / Norm | 78.004 | 0.4% | `context_add_norm_1` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.5764 ms** × 61 层 = **35.163 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.8): mem-op 3,670,016,000B  → 单次 **0.5764 ms** × 61 层 = **35.163 ms**<br>`context_shared_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 786,432,000B  → 单次 **0.1259 ms** × 61 层 = **7.679 ms** |
| * GEMM | 68.505 | 0.4% | `context_shared_gate_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×4096×7168 (nvfp4)  → 单次 **0.4698 ms** × 61 层 = **28.655 ms**<br>`context_downscale_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2112×7168 (nvfp4)  → 单次 **0.2422 ms** × 61 层 = **14.775 ms**<br>`context_shared_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×7168×2048 (nvfp4)  → 单次 **0.2349 ms** × 61 层 = **14.328 ms**<br>`context_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×384×7168 (float16)  → 单次 **0.1762 ms** × 61 层 = **10.746 ms** |
| * MoE Communication | 10447.312 | 58.3% | `context_moe_pre_dispatch` (query_nccl, memory, empirical ÷0.75): all_gather 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **85.6337 ms** × 61 层 = **5223.656 ms**<br>`context_moe_post_dispatch` (query_nccl, memory, empirical ÷0.75): reduce_scatter 64-way, 58,720,256,000B on bw=900,000,000,000B/s  → 单次 **85.6337 ms** × 61 层 = **5223.656 ms** |
| * MoE Compute | 343.866 | 1.9% | `context_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4096000·topk=8, H=7168, I=2048, E=384/EP=64  → 单次 **5.6371 ms** × 61 层 = **343.866 ms** |
| **总计** | **17928.774** | **100%** | |

> 通信合计:10447.31 ms(58.3%)  — 计算合计:7481.46 ms(41.7%)  — 通信/计算 = 1.40×

## 通信 vs 计算汇总


**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 108.83 | 8.0% | 1249.27 | 92.0% | 0.09× |
| 32000 | 870.61 | 3.4% | 25116.54 | 96.6% | 0.03× |
| 64000 | 1741.22 | 2.0% | 84807.17 | 98.0% | 0.02× |

**`b200_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1088.26 | 50.2% | 1077.92 | 49.8% | 1.01× |
| 32000 | 870.61 | 23.4% | 2852.36 | 76.6% | 0.31× |
| 64000 | 870.61 | 14.5% | 5126.60 | 85.5% | 0.17× |

**`gb200` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 4407.46 | 90.9% | 440.22 | 9.1% | 10.01× |
| 32000 | 3917.74 | 75.3% | 1286.83 | 24.7% | 3.04× |
| 64000 | 7835.48 | 62.9% | 4620.18 | 37.1% | 1.70× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 3917.74 | 90.6% | 407.51 | 9.4% | 9.61× |
| 32000 | 5223.66 | 72.0% | 2035.51 | 28.0% | 2.57× |
| 64000 | 10447.31 | 58.3% | 7481.46 | 41.7% | 1.40× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 145.10 | 8.0% | 1674.68 | 92.0% | 0.09× |
| 32000 | 1160.81 | 2.9% | 38599.28 | 97.1% | 0.03× |
| 64000 | 2321.62 | 1.7% | 134821.73 | 98.3% | 0.02× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1451.02 | 49.2% | 1496.02 | 50.8% | 0.97× |
| 32000 | 580.41 | 20.5% | 2257.26 | 79.5% | 0.26× |
| 64000 | 1160.81 | 12.3% | 8304.01 | 87.7% | 0.14× |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b200_sxm | gb200 | 对比(vs h20) |
|---|---|---|---|---|
| HBM 容量 | 141 GiB | 180 GiB | 185 GiB | b200_sxm=1.28×, gb200=1.31× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | b200_sxm=1.95×, gb200=1.95× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | b200_sxm=15.20×, gb200=16.89× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | b200_sxm=15.20×, gb200=16.89× |
| FP4 TFLOPS | — | 9000 TFLOPS | 10000 TFLOPS | b200_sxm=—, gb200=— |
| TDP | 400 W | 1000 W | 1200 W | b200_sxm=2.50×, gb200=3.00× |
| SM 架构版本 | 90 | 100 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 900 GB/s | b200_sxm=2.00×, gb200=2.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 900 GB/s | b200_sxm=2.00×, gb200=18.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | b200_sxm=2.00×, gb200=1.00× |

## 端到端对比

| 指标 | h20 | b200_sxm | gb200 | 对比(vs h20) |
|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **20** | **9** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 8 | 160 | 576 | — |
| TTFT | 1358.092 ms | 2166.183 ms | 4847.685 ms | b200_sxm=1.60×, gb200=3.57×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | b200_sxm=—, gb200=—  (越低越好) |
| tokens/s/gpu | 0.736 | 9.233 | 1.857 | b200_sxm=12.54×, gb200=2.52×  (越高越好) |
| Σ sol_math(SDK 口径) | 1241.138 ms | 1000.049 ms | 405.020 ms | b200_sxm=0.81×, gb200=0.33×  (越低越好) |
| Σ sol_mem(SDK 口径) | 176.611 ms | 1355.314 ms | 4525.417 ms | b200_sxm=7.67×, gb200=25.62×  (越低越好) |
| MFU | 91.39 % | 46.17 % | 8.35 % | b200_sxm=0.51×, gb200=0.09×  (越高越好) |
| MBU | 13.00 % | 62.57 % | 93.35 % | b200_sxm=4.81×, gb200=7.18×  (越高越好) |
| 显存合计 / 容量 | 146.9 / 141 GiB (❌ OOM) | 179.8 / 180 GiB (✅) | 67.9 / 185 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | b200_sxm | gb200 |
|---|---|---|---|
| SLO 下最大 batch / 实测 | — | max_bs=20  TPOT=2166.18ms  tok/s/gpu=295452.0 | max_bs=9  TPOT=4847.69ms  tok/s/gpu=475280.0 |

## 大类耗时对比

| 算子大类 | h20 | b200_sxm | gb200 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 108.826 ms | 1088.262 ms | 4407.460 ms | +979.436 ms | 10.00× |
| MoE 计算 | 580.854 ms | 382.073 ms | 154.740 ms | -198.781 ms | 0.66× |
| GEMM | 390.726 ms | 262.899 ms | 106.649 ms | -127.828 ms | 0.67× |
| Attention | 270.115 ms | 355.351 ms | 143.917 ms | +85.236 ms | 1.32× |
| Elementwise / Norm | 7.571 ms | 77.599 ms | 34.919 ms | +70.028 ms | 10.25× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.7**,`b200_sxm` = **9.2**,后者高 **12.54×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 580.854  (42.8%) | 382.073  (17.6%) |
| GEMM | 390.726  (28.8%) | 262.899  (12.1%) |
| Attention | 270.115  (19.9%) | 355.351  (16.4%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 108.826  (8.0%) | 1088.262  (50.2%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **580.85 ms**,占 43%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 38.21 ms(省 542.65 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **390.73 ms**,占 29%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 25.70 ms(省 365.03 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **270.11 ms**,占 20%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 17.77 ms(省 252.35 ms),TTFT 放松后 max batch 才能拉大。

> ⚠️ **`h20` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`moonshotai/Kimi-K2.6`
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
| TTFT(单请求 prefill) | 1358.092 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1241.138 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 176.611 ms |
| MFU(Σ sol_math / 每步实测) | 91.39% |
| MBU(Σ sol_mem / 每步实测)  | 13.00% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.91** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 580.854 | 42.8% | 1 |
| GEMM | 390.726 | 28.8% | 8 |
| Attention | 270.115 | 19.9% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 108.826 | 8.0% | 2 |
| Elementwise / Norm | 7.571 | 0.6% | 4 |
| **合计** | **1358.092** | 100.0% | 16 |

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


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**20**

### 在 max_bs=20 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2166.183 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **295452.0** |
| prefill tokens/s(单 prefill worker) | 295452.0 |
| seq/s(请求速率) | 73.863 |
| seq/s/gpu | 9.2330 |
| tokens/s/gpu(SDK 口径,仅首 token) | 9.233 |

### 在 max_bs=20 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 2.62 |
| 激活 activations | 93.35 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.80** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=20 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=20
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
| TTFT(单请求 prefill) | 2166.183 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 9.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1000.049 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1355.314 ms |
| MFU(Σ sol_math / 每步实测) | 46.17% |
| MBU(Σ sol_mem / 每步实测)  | 62.57% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.62 |
| 激活 activations  | 93.35 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.80** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1088.262 | 50.2% | 2 |
| MoE 计算 | 382.073 | 17.6% | 1 |
| Attention | 355.351 | 16.4% | 1 |
| GEMM | 262.899 | 12.1% | 8 |
| Elementwise / Norm | 77.599 | 3.6% | 4 |
| **合计** | **2166.183** | 100.0% | 16 |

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


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4847.685 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **475280.0** |
| prefill tokens/s(单 prefill worker) | 475280.0 |
| seq/s(请求速率) | 118.820 |
| seq/s/gpu | 1.8570 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.857 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 1.18 |
| 激活 activations | 42.01 |
| NCCL / 其他       | 4.20 |
| **合计**          | **67.91** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=9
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
| TTFT(单请求 prefill) | 4847.685 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 405.020 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4525.417 ms |
| MFU(Σ sol_math / 每步实测) | 8.35% |
| MBU(Σ sol_mem / 每步实测)  | 93.35% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 1.18 |
| 激活 activations  | 42.01 |
| NCCL / 其他        | 4.20 |
| **合计**           | **67.91** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4407.460 | 90.9% | 2 |
| MoE 计算 | 154.740 | 3.2% | 1 |
| Attention | 143.917 | 3.0% | 1 |
| GEMM | 106.649 | 2.2% | 8 |
| Elementwise / Norm | 34.919 | 0.7% | 4 |
| **合计** | **4847.685** | 100.0% | 16 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | b200_sxm | h20 | gb200 | 对比(vs b200_sxm) |
|---|---|---|---|---|
| HBM 容量 | 180 GiB | 141 GiB | 185 GiB | h20=0.78×, gb200=1.03× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | h20=0.51×, gb200=1.00× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 2500 TFLOPS | h20=0.07×, gb200=1.11× |
| FP8 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 5000 TFLOPS | h20=0.07×, gb200=1.11× |
| FP4 TFLOPS | 9000 TFLOPS | — | 10000 TFLOPS | h20=—, gb200=1.11× |
| TDP | 1000 W | 400 W | 1200 W | h20=0.40×, gb200=1.20× |
| SM 架构版本 | 100 | 90 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 900 GB/s | h20=0.50×, gb200=1.00× |
| 节点间单 GPU 带宽 | 100 GB/s | 50 GB/s | 900 GB/s | h20=0.50×, gb200=9.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 64 GB/s | h20=0.50×, gb200=0.50× |

## 端到端对比

| 指标 | b200_sxm | h20 | gb200 | 对比(vs b200_sxm) |
|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **2** | **1** | **1** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 16 | 8 | 64 | — |
| TTFT | 3722.969 ms | 25987.145 ms | 5204.569 ms | h20=6.98×, gb200=1.40×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, gb200=—  (越低越好) |
| tokens/s/gpu | 0.537 | 0.038 | 0.192 | h20=0.07×, gb200=0.36×  (越高越好) |
| Σ sol_math(SDK 口径) | 2789.989 ms | 25055.413 ms | 1255.495 ms | h20=8.98×, gb200=0.45×  (越低越好) |
| Σ sol_mem(SDK 口径) | 1086.330 ms | 1164.075 ms | 4022.866 ms | h20=1.07×, gb200=3.70×  (越低越好) |
| MFU | 74.94 % | 96.41 % | 24.12 % | h20=1.29×, gb200=0.32×  (越高越好) |
| MBU | 29.18 % | 4.48 % | 77.29 % | h20=0.15×, gb200=2.65×  (越高越好) |
| 显存合计 / 容量 | 160.6 / 180 GiB (✅) | 180.5 / 141 GiB (❌ OOM) | 63.1 / 185 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | b200_sxm | h20 | gb200 |
|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=2  TPOT=3722.97ms  tok/s/gpu=137536.0 | — | — |

## 大类耗时对比

| 算子大类 | b200_sxm | h20 | gb200 | 差值(vs b200_sxm) | 比率 |
|---|---|---|---|---|---|
| Attention | 2274.245 ms | 17287.334 ms | 1023.410 ms | +15013.089 ms | 7.60× |
| MoE 计算 | 305.659 ms | 4646.835 ms | 137.546 ms | +4341.177 ms | 15.20× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 ms | 870.609 ms | 3917.742 ms | 0.000 ms | 1.00× |
| GEMM | 210.377 ms | 3121.801 ms | 94.831 ms | +2911.424 ms | 14.84× |
| Elementwise / Norm | 62.079 ms | 60.565 ms | 31.039 ms | -1.514 ms | 0.98× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`b200_sxm` = **0.5**,后者高 **14.13×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| Attention | 17287.334  (66.5%) | 2274.245  (61.1%) |
| MoE 计算 | 4646.835  (17.9%) | 305.659  (8.2%) |
| GEMM | 3121.801  (12.0%) | 210.377  (5.7%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609  (3.4%) | 870.609  (23.4%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **17287.33 ms**,占 67%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 262814.20 ms(省 -245526.87 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **4646.84 ms**,占 18%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 70644.46 ms(省 -65997.62 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **3121.80 ms**,占 12%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 47459.81 ms(省 -44338.01 ms),TTFT 放松后 max batch 才能拉大。

> ⚠️ **`h20` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3722.969 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **137536.0** |
| prefill tokens/s(单 prefill worker) | 137536.0 |
| seq/s(请求速率) | 4.298 |
| seq/s/gpu | 0.5370 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.537 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 2.09 |
| 激活 activations | 74.68 |
| NCCL / 其他       | 4.20 |
| **合计**          | **160.60** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 3722.969 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2789.989 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1086.330 ms |
| MFU(Σ sol_math / 每步实测) | 74.94% |
| MBU(Σ sol_mem / 每步实测)  | 29.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.60** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 2274.245 | 61.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 | 23.4% | 2 |
| MoE 计算 | 305.659 | 8.2% | 1 |
| GEMM | 210.377 | 5.7% | 8 |
| Elementwise / Norm | 62.079 | 1.7% | 4 |
| **合计** | **3722.969** | 100.0% | 16 |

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


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`moonshotai/Kimi-K2.6`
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
| TTFT(单请求 prefill) | 25987.145 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 25055.413 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1164.075 ms |
| MFU(Σ sol_math / 每步实测) | 96.41% |
| MBU(Σ sol_mem / 每步实测)  | 4.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 17287.334 | 66.5% | 1 |
| MoE 计算 | 4646.835 | 17.9% | 1 |
| GEMM | 3121.801 | 12.0% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 | 3.4% | 2 |
| Elementwise / Norm | 60.565 | 0.2% | 4 |
| **合计** | **25987.145** | 100.0% | 16 |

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


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`moonshotai/Kimi-K2.6`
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
| TTFT(单请求 prefill) | 5204.569 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1255.495 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4022.866 ms |
| MFU(Σ sol_math / 每步实测) | 24.12% |
| MBU(Σ sol_mem / 每步实测)  | 77.29% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.11** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3917.742 | 75.3% | 2 |
| Attention | 1023.410 | 19.7% | 1 |
| MoE 计算 | 137.546 | 2.6% | 1 |
| GEMM | 94.831 | 1.8% | 8 |
| Elementwise / Norm | 31.039 | 0.6% | 4 |
| **合计** | **5204.569** | 100.0% | 16 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | gb200 | b200_sxm | h20 | 对比(vs gb200) |
|---|---|---|---|---|
| HBM 容量 | 185 GiB | 180 GiB | 141 GiB | b200_sxm=0.97×, h20=0.76× |
| HBM 带宽 | 8.0 TB/s | 8.0 TB/s | 4.1 TB/s | b200_sxm=1.00×, h20=0.51× |
| BF16/FP16 TFLOPS | 2500 TFLOPS | 2250 TFLOPS | 148 TFLOPS | b200_sxm=0.90×, h20=0.06× |
| FP8 TFLOPS | 5000 TFLOPS | 4500 TFLOPS | 296 TFLOPS | b200_sxm=0.90×, h20=0.06× |
| FP4 TFLOPS | 10000 TFLOPS | 9000 TFLOPS | — | b200_sxm=0.90×, h20=— |
| TDP | 1200 W | 1000 W | 400 W | b200_sxm=0.83×, h20=0.33× |
| SM 架构版本 | 100 | 100 | 90 | — |
| 每节点 GPU 数 | 4 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 900 GB/s | 450 GB/s | b200_sxm=1.00×, h20=0.50× |
| 节点间单 GPU 带宽 | 900 GB/s | 100 GB/s | 50 GB/s | b200_sxm=0.11×, h20=0.06× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | b200_sxm=2.00×, h20=1.00× |

## 端到端对比

| 指标 | gb200 | b200_sxm | h20 | 对比(vs gb200) |
|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `nvfp4` | `fp8` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 64 | 8 | 8 | — |
| TTFT | 12455.665 ms | 5997.214 ms | 86548.385 ms | b200_sxm=0.48×, h20=6.95×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | b200_sxm=—, h20=—  (越低越好) |
| tokens/s/gpu | 0.080 | 0.167 | 0.012 | b200_sxm=2.09×, h20=0.15×  (越高越好) |
| Σ sol_math(SDK 口径) | 4557.809 ms | 5064.233 ms | 84685.479 ms | b200_sxm=1.11×, h20=18.58×  (越低越好) |
| Σ sol_mem(SDK 口径) | 8043.271 ms | 1086.330 ms | 2292.605 ms | b200_sxm=0.14×, h20=0.29×  (越低越好) |
| MFU | 36.59 % | 84.44 % | 97.85 % | b200_sxm=2.31×, h20=2.67×  (越高越好) |
| MBU | 64.58 % | 18.11 % | 2.65 % | b200_sxm=0.28×, h20=0.04×  (越高越好) |
| 显存合计 / 容量 | 101.5 / 185 GiB (✅) | 160.6 / 180 GiB (✅) | 218.9 / 141 GiB (❌ OOM) | — |

## 大类耗时对比

| 算子大类 | gb200 | b200_sxm | h20 | 差值(vs gb200) | 比率 |
|---|---|---|---|---|---|
| Attention | 4093.641 ms | 4548.490 ms | 69149.336 ms | +454.849 ms | 1.11× |
| MoE 计算 | 275.093 ms | 305.659 ms | 9293.671 ms | +30.566 ms | 1.11× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7835.484 ms | 870.609 ms | 1741.219 ms | -6964.875 ms | 0.11× |
| GEMM | 189.369 ms | 210.377 ms | 6243.029 ms | +21.008 ms | 1.11× |
| Elementwise / Norm | 62.079 ms | 62.079 ms | 121.130 ms | 0.000 ms | 1.00× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`gb200` 单卡吞吐(tokens/s/gpu)= **0.1**,`b200_sxm` = **0.2**,后者高 **2.09×**。问:为什么 `gb200` 吞吐更低?

### 第一步:`gb200` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `gb200` 的 TTFT?

| 算子大类 | `gb200` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7835.484  (62.9%) | 870.609  (14.5%) |
| Attention | 4093.641  (32.9%) | 4548.490  (75.8%) |
| MoE 计算 | 275.093  (2.2%) | 305.659  (5.1%) |
| GEMM | 189.369  (1.5%) | 210.377  (3.5%) |

### 第三步:根因 —— 哪个硬件轴让 `gb200` 受限?

- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`gb200` 耗 **7835.48 ms**,占 63%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `gb200` 此轴 = 8.000e+12,`b200_sxm` = 8.000e+12(差 **1.00×**)。  若 `gb200` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 7835.48 ms(省 0.00 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`gb200` 耗 **4093.64 ms**,占 33%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `gb200` 此轴 = 5.000e+15,`b200_sxm` = 4.500e+15(差 **0.90×**)。  若 `gb200` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 4548.49 ms(省 -454.85 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`moonshotai/Kimi-K2.6`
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
| TTFT(单请求 prefill) | 12455.665 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4557.809 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8043.271 ms |
| MFU(Σ sol_math / 每步实测) | 36.59% |
| MBU(Σ sol_mem / 每步实测)  | 64.58% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.50** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7835.484 | 62.9% | 2 |
| Attention | 4093.641 | 32.9% | 1 |
| MoE 计算 | 275.093 | 2.2% | 1 |
| GEMM | 189.369 | 1.5% | 8 |
| Elementwise / Norm | 62.079 | 0.5% | 4 |
| **合计** | **12455.665** | 100.0% | 16 |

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


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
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
| TTFT(单请求 prefill) | 5997.214 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5064.233 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1086.330 ms |
| MFU(Σ sol_math / 每步实测) | 84.44% |
| MBU(Σ sol_mem / 每步实测)  | 18.11% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.60** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 4548.490 | 75.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 870.609 | 14.5% | 2 |
| MoE 计算 | 305.659 | 5.1% | 1 |
| GEMM | 210.377 | 3.5% | 8 |
| Elementwise / Norm | 62.079 | 1.0% | 4 |
| **合计** | **5997.214** | 100.0% | 16 |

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


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`moonshotai/Kimi-K2.6`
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
| TTFT(单请求 prefill) | 86548.385 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 84685.479 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2292.605 ms |
| MFU(Σ sol_math / 每步实测) | 97.85% |
| MBU(Σ sol_mem / 每步实测)  | 2.65% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 69149.336 | 79.9% | 1 |
| MoE 计算 | 9293.671 | 10.7% | 1 |
| GEMM | 6243.029 | 7.2% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1741.219 | 2.0% | 2 |
| Elementwise / Norm | 121.130 | 0.1% | 4 |
| **合计** | **86548.385** | 100.0% | 16 |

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

# 系统对比总览

## 硬件规格对比

| 指标 | gb200 | h20 | b200_sxm | 对比(vs gb200) |
|---|---|---|---|---|
| HBM 容量 | 185 GiB | 141 GiB | 180 GiB | h20=0.76×, b200_sxm=0.97× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | h20=0.51×, b200_sxm=1.00× |
| BF16/FP16 TFLOPS | 2500 TFLOPS | 148 TFLOPS | 2250 TFLOPS | h20=0.06×, b200_sxm=0.90× |
| FP8 TFLOPS | 5000 TFLOPS | 296 TFLOPS | 4500 TFLOPS | h20=0.06×, b200_sxm=0.90× |
| FP4 TFLOPS | 10000 TFLOPS | — | 9000 TFLOPS | h20=—, b200_sxm=0.90× |
| TDP | 1200 W | 400 W | 1000 W | h20=0.33×, b200_sxm=0.83× |
| SM 架构版本 | 100 | 90 | 100 | — |
| 每节点 GPU 数 | 4 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 900 GB/s | h20=0.50×, b200_sxm=1.00× |
| 节点间单 GPU 带宽 | 900 GB/s | 50 GB/s | 100 GB/s | h20=0.06×, b200_sxm=0.11× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | 128 GB/s | h20=1.00×, b200_sxm=2.00× |

## 端到端对比

| 指标 | gb200 | h20 | b200_sxm | 对比(vs gb200) |
|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **6** | **1** | **20** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 384 | 8 | 160 | — |
| TTFT | 4325.247 ms | 1819.784 ms | 2947.032 ms | h20=0.42×, b200_sxm=0.68×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, b200_sxm=—  (越低越好) |
| tokens/s/gpu | 1.387 | 0.550 | 6.786 | h20=0.40×, b200_sxm=4.89×  (越高越好) |
| Σ sol_math(SDK 口径) | 270.013 ms | 1241.138 ms | 1000.049 ms | h20=4.60×, b200_sxm=3.70×  (越低越好) |
| Σ sol_mem(SDK 口径) | 3017.765 ms | 176.611 ms | 1355.314 ms | h20=0.06×, b200_sxm=0.45×  (越低越好) |
| MFU | 6.24 % | 68.20 % | 33.93 % | h20=10.93×, b200_sxm=5.44×  (越高越好) |
| MBU | 69.77 % | 9.71 % | 45.99 % | h20=0.14×, b200_sxm=0.66×  (越高越好) |
| 显存合计 / 容量 | 53.5 / 185 GiB (✅) | 146.9 / 141 GiB (❌ OOM) | 179.8 / 180 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | gb200 | h20 | b200_sxm |
|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=6  TPOT=4325.25ms  tok/s/gpu=355124.0 | — | max_bs=20  TPOT=2947.03ms  tok/s/gpu=217168.0 |

## 大类耗时对比

| 算子大类 | gb200 | h20 | b200_sxm | 差值(vs gb200) | 比率 |
|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3917.742 ms | 145.102 ms | 1451.016 ms | -3772.641 ms | 0.04× |
| MoE 计算 | 128.950 ms | 726.068 ms | 477.591 ms | +597.118 ms | 5.63× |
| Attention | 159.908 ms | 450.191 ms | 592.251 ms | +290.283 ms | 2.82× |
| GEMM | 88.996 ms | 488.408 ms | 328.623 ms | +399.412 ms | 5.49× |
| Elementwise / Norm | 29.652 ms | 10.015 ms | 97.550 ms | -19.636 ms | 0.34× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.6**,`gb200` = **1.4**,后者高 **2.52×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `gb200` ms(占比) |
|---|---|---|
| MoE 计算 | 726.068  (39.9%) | 128.950  (3.0%) |
| GEMM | 488.408  (26.8%) | 88.996  (2.1%) |
| Attention | 450.191  (24.7%) | 159.908  (3.7%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 145.102  (8.0%) | 3917.742  (90.6%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **726.07 ms**,占 40%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 5.000e+15,`gb200` = 2.960e+14(差 **0.06×**)。  若 `h20` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 12264.66 ms(省 -11538.59 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **488.41 ms**,占 27%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 5.000e+15,`gb200` = 2.960e+14(差 **0.06×**)。  若 `h20` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 8250.14 ms(省 -7761.73 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **450.19 ms**,占 25%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 5.000e+15,`gb200` = 2.960e+14(差 **0.06×**)。  若 `h20` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 7604.58 ms(省 -7154.39 ms),TTFT 放松后 max batch 才能拉大。

> ⚠️ **`h20` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**6**

### 在 max_bs=6 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4325.247 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **355124.0** |
| prefill tokens/s(单 prefill worker) | 355124.0 |
| seq/s(请求速率) | 88.781 |
| seq/s/gpu | 1.3870 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.387 |

### 在 max_bs=6 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 20.52 |
| KV cache         | 0.79 |
| 激活 activations | 28.01 |
| NCCL / 其他       | 4.20 |
| **合计**          | **53.51** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=6 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=6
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
| TTFT(单请求 prefill) | 4325.247 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 270.013 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 3017.765 ms |
| MFU(Σ sol_math / 每步实测) | 6.24% |
| MBU(Σ sol_mem / 每步实测)  | 69.77% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 0.79 |
| 激活 activations  | 28.01 |
| NCCL / 其他        | 4.20 |
| **合计**           | **53.51** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3917.742 | 90.6% | 2 |
| Attention | 159.908 | 3.7% | 1 |
| MoE 计算 | 128.950 | 3.0% | 1 |
| GEMM | 88.996 | 2.1% | 8 |
| Elementwise / Norm | 29.652 | 0.7% | 4 |
| **合计** | **4325.247** | 100.0% | 16 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.757717` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.788993` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.788993` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.7511` | `final = sol_time / scale` |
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
- **模型**:`moonshotai/Kimi-K2.6`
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
| TTFT(单请求 prefill) | 1819.784 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1241.138 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 176.611 ms |
| MFU(Σ sol_math / 每步实测) | 68.20% |
| MBU(Σ sol_mem / 每步实测)  | 9.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 0.13 |
| 激活 activations  | 4.67 |
| NCCL / 其他        | 4.20 |
| **合计**           | **146.91** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 726.068 | 39.9% | 1 |
| GEMM | 488.408 | 26.8% | 8 |
| Attention | 450.191 | 24.7% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 145.102 | 8.0% | 2 |
| Elementwise / Norm | 10.015 | 0.6% | 4 |
| **合计** | **1819.784** | 100.0% | 16 |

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
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.767093` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.767093` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.666558` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**20**

### 在 max_bs=20 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2947.032 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **217168.0** |
| prefill tokens/s(单 prefill worker) | 217168.0 |
| seq/s(请求速率) | 54.292 |
| seq/s/gpu | 6.7860 |
| tokens/s/gpu(SDK 口径,仅首 token) | 6.786 |

### 在 max_bs=20 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 2.62 |
| 激活 activations | 93.35 |
| NCCL / 其他       | 4.20 |
| **合计**          | **179.80** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=20 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=20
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
| TTFT(单请求 prefill) | 2947.032 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 6.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1000.049 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1355.314 ms |
| MFU(Σ sol_math / 每步实测) | 33.93% |
| MBU(Σ sol_mem / 每步实测)  | 45.99% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.62 |
| 激活 activations  | 93.35 |
| NCCL / 其他        | 4.20 |
| **合计**           | **179.80** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1451.016 | 49.2% | 2 |
| Attention | 592.251 | 20.1% | 1 |
| MoE 计算 | 477.591 | 16.2% | 1 |
| GEMM | 328.623 | 11.2% | 8 |
| Elementwise / Norm | 97.550 | 3.3% | 4 |
| **合计** | **2947.032** | 100.0% | 16 |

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
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786828` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.796666` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.796666` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.784674` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | b200_sxm | h20 | gb200 | 对比(vs b200_sxm) |
|---|---|---|---|---|
| HBM 容量 | 180 GiB | 141 GiB | 185 GiB | h20=0.78×, gb200=1.03× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 8.0 TB/s | h20=0.51×, gb200=1.00× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 2500 TFLOPS | h20=0.07×, gb200=1.11× |
| FP8 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 5000 TFLOPS | h20=0.07×, gb200=1.11× |
| FP4 TFLOPS | 9000 TFLOPS | — | 10000 TFLOPS | h20=—, gb200=1.11× |
| TDP | 1000 W | 400 W | 1200 W | h20=0.40×, gb200=1.20× |
| SM 架构版本 | 100 | 90 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 900 GB/s | h20=0.50×, gb200=1.00× |
| 节点间单 GPU 带宽 | 100 GB/s | 50 GB/s | 900 GB/s | h20=0.50×, gb200=9.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 64 GB/s | h20=0.50×, gb200=0.50× |

## 端到端对比

| 指标 | b200_sxm | h20 | gb200 | 对比(vs b200_sxm) |
|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 8 | 8 | 64 | — |
| TTFT | 2837.667 ms | 39760.090 ms | 7259.163 ms | h20=14.01×, gb200=2.56×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, gb200=—  (越低越好) |
| tokens/s/gpu | 0.352 | 0.025 | 0.138 | h20=0.07×, gb200=0.39×  (越高越好) |
| Σ sol_math(SDK 口径) | 1394.994 ms | 25055.413 ms | 1255.495 ms | h20=17.96×, gb200=0.90×  (越低越好) |
| Σ sol_mem(SDK 口径) | 548.362 ms | 1164.075 ms | 4022.866 ms | h20=2.12×, gb200=7.34×  (越低越好) |
| MFU | 49.16 % | 63.02 % | 17.30 % | h20=1.28×, gb200=0.35×  (越高越好) |
| MBU | 19.32 % | 2.93 % | 55.42 % | h20=0.15×, gb200=2.87×  (越高越好) |
| 显存合计 / 容量 | 122.2 / 180 GiB (✅) | 180.5 / 141 GiB (❌ OOM) | 63.1 / 185 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | b200_sxm | h20 | gb200 |
|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=1  TPOT=2837.67ms  tok/s/gpu=90208.0 | — | — |

## 大类耗时对比

| 算子大类 | b200_sxm | h20 | gb200 | 差值(vs b200_sxm) | 比率 |
|---|---|---|---|---|---|
| Attention | 1895.204 ms | 28812.223 ms | 1705.684 ms | +26917.019 ms | 15.20× |
| MoE 计算 | 191.037 ms | 5808.544 ms | 171.933 ms | +5617.508 ms | 30.41× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 580.406 ms | 1160.812 ms | 5223.656 ms | +580.406 ms | 2.00× |
| GEMM | 131.669 ms | 3902.251 ms | 118.539 ms | +3770.582 ms | 29.64× |
| Elementwise / Norm | 39.351 ms | 76.258 ms | 39.351 ms | +36.907 ms | 1.94× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`b200_sxm` = **0.4**,后者高 **14.08×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| Attention | 28812.223  (72.5%) | 1895.204  (66.8%) |
| MoE 计算 | 5808.544  (14.6%) | 191.037  (6.7%) |
| GEMM | 3902.251  (9.8%) | 131.669  (4.6%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812  (2.9%) | 580.406  (20.5%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **28812.22 ms**,占 72%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 438023.67 ms(省 -409211.44 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **5808.54 ms**,占 15%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 88305.57 ms(省 -82497.03 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **3902.25 ms**,占 10%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b200_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 59324.77 ms(省 -55422.52 ms),TTFT 放松后 max batch 才能拉大。

> ⚠️ **`h20` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2837.667 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **90208.0** |
| prefill tokens/s(单 prefill worker) | 90208.0 |
| seq/s(请求速率) | 2.819 |
| seq/s/gpu | 0.3520 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.352 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 79.63 |
| KV cache         | 1.05 |
| 激活 activations | 37.34 |
| NCCL / 其他       | 4.20 |
| **合计**          | **122.22** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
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
| TTFT(单请求 prefill) | 2837.667 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1394.994 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 548.362 ms |
| MFU(Σ sol_math / 每步实测) | 49.16% |
| MBU(Σ sol_mem / 每步实测)  | 19.32% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **122.22** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 1895.204 | 66.8% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 580.406 | 20.5% | 2 |
| MoE 计算 | 191.037 | 6.7% | 1 |
| GEMM | 131.669 | 4.6% | 8 |
| Elementwise / Norm | 39.351 | 1.4% | 4 |
| **合计** | **2837.667** | 100.0% | 16 |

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
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`moonshotai/Kimi-K2.6`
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
| TTFT(单请求 prefill) | 39760.090 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 25055.413 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1164.075 ms |
| MFU(Σ sol_math / 每步实测) | 63.02% |
| MBU(Σ sol_mem / 每步实测)  | 2.93% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **180.50** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 28812.223 | 72.5% | 1 |
| MoE 计算 | 5808.544 | 14.6% | 1 |
| GEMM | 3902.251 | 9.8% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812 | 2.9% | 2 |
| Elementwise / Norm | 76.258 | 0.2% | 4 |
| **合计** | **39760.090** | 100.0% | 16 |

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
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795733` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795733` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.780469` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`moonshotai/Kimi-K2.6`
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
| TTFT(单请求 prefill) | 7259.163 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1255.495 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 4022.866 ms |
| MFU(Σ sol_math / 每步实测) | 17.30% |
| MBU(Σ sol_mem / 每步实测)  | 55.42% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 1.05 |
| 激活 activations  | 37.34 |
| NCCL / 其他        | 4.20 |
| **合计**           | **63.11** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 5223.656 | 72.0% | 2 |
| Attention | 1705.684 | 23.5% | 1 |
| MoE 计算 | 171.933 | 2.4% | 1 |
| GEMM | 118.539 | 1.6% | 8 |
| Elementwise / Norm | 39.351 | 0.5% | 4 |
| **合计** | **7259.163** | 100.0% | 16 |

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
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.791716` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.762756` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b200_sxm | gb200 | 对比(vs h20) |
|---|---|---|---|---|
| HBM 容量 | 141 GiB | 180 GiB | 185 GiB | b200_sxm=1.28×, gb200=1.31× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 8.0 TB/s | b200_sxm=1.95×, gb200=1.95× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 2500 TFLOPS | b200_sxm=15.20×, gb200=16.89× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 5000 TFLOPS | b200_sxm=15.20×, gb200=16.89× |
| FP4 TFLOPS | — | 9000 TFLOPS | 10000 TFLOPS | b200_sxm=—, gb200=— |
| TDP | 400 W | 1000 W | 1200 W | b200_sxm=2.50×, gb200=3.00× |
| SM 架构版本 | 90 | 100 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 900 GB/s | b200_sxm=2.00×, gb200=2.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 900 GB/s | b200_sxm=2.00×, gb200=18.00× |
| 互联拓扑 | nvswitch | nvswitch | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 64 GB/s | b200_sxm=2.00×, gb200=1.00× |

## 端到端对比

| 指标 | h20 | b200_sxm | gb200 | 对比(vs h20) |
|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **1** | **1** | **1** | — |
| global batch(DP×per-DP) | 8 | 8 | 64 | — |
| TTFT | 137143.358 ms | 9464.824 ms | 17928.774 ms | b200_sxm=0.07×, gb200=0.13×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | b200_sxm=—, gb200=—  (越低越好) |
| tokens/s/gpu | 0.007 | 0.106 | 0.056 | b200_sxm=15.14×, gb200=8.00×  (越高越好) |
| Σ sol_math(SDK 口径) | 84685.479 ms | 5064.233 ms | 4557.809 ms | b200_sxm=0.06×, gb200=0.05×  (越低越好) |
| Σ sol_mem(SDK 口径) | 2292.605 ms | 1086.330 ms | 8043.271 ms | b200_sxm=0.47×, gb200=3.51×  (越低越好) |
| MFU | 61.75 % | 53.51 % | 25.42 % | b200_sxm=0.87×, gb200=0.41×  (越高越好) |
| MBU | 1.67 % | 11.48 % | 44.86 % | b200_sxm=6.87×, gb200=26.84×  (越高越好) |
| 显存合计 / 容量 | 218.9 / 141 GiB (❌ OOM) | 160.6 / 180 GiB (✅) | 101.5 / 185 GiB (✅) | — |

## 大类耗时对比

| 算子大类 | h20 | b200_sxm | gb200 | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|
| Attention | 115248.894 ms | 7580.816 ms | 6822.735 ms | -107668.078 ms | 0.07× |
| MoE 计算 | 11617.088 ms | 382.073 ms | 343.866 ms | -11235.015 ms | 0.03× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2321.625 ms | 1160.812 ms | 10447.312 ms | -1160.812 ms | 0.50× |
| GEMM | 7803.787 ms | 262.971 ms | 236.711 ms | -7540.815 ms | 0.03× |
| Elementwise / Norm | 151.964 ms | 78.151 ms | 78.151 ms | -73.813 ms | 0.51× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.0**,`b200_sxm` = **0.1**,后者高 **15.14×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- limit_reason = `None`

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| Attention | 115248.894  (84.0%) | 7580.816  (80.1%) |
| MoE 计算 | 11617.088  (8.5%) | 382.073  (4.0%) |
| GEMM | 7803.787  (5.7%) | 262.971  (2.8%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2321.625  (1.7%) | 1160.812  (12.3%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **Attention**(`h20` 耗 **115248.89 ms**,占 84%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 7580.82 ms(省 107668.08 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **11617.09 ms**,占 8%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 764.15 ms(省 10852.94 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`h20` 耗 **7803.79 ms**,占 6%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 513.32 ms(省 7290.47 ms),TTFT 放松后 max batch 才能拉大。

> ⚠️ **`h20` 上 OOM**,另一个系统装得下 —— 通常源于 HBM 容量差异,对比表的 HBM 容量 行直接解释。


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`h20`
- **模型**:`moonshotai/Kimi-K2.6`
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
| TTFT(单请求 prefill) | 137143.358 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 84685.479 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 2292.605 ms |
| MFU(Σ sol_math / 每步实测) | 61.75% |
| MBU(Σ sol_mem / 每步实测)  | 1.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **218.89** / 141.0  (❌ OOM(超了)) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 115248.894 | 84.0% | 1 |
| MoE 计算 | 11617.088 | 8.5% | 1 |
| GEMM | 7803.787 | 5.7% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2321.625 | 1.7% | 2 |
| Elementwise / Norm | 151.964 | 0.1% | 4 |
| **合计** | **137143.358** | 100.0% | 16 |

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
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.797861` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.797861` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.790114` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## TTFT SLO 扫描:`b200_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`b200_sxm`
- **模型**:`moonshotai/Kimi-K2.6`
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
| TTFT(单请求 prefill) | 9464.824 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 5064.233 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1086.330 ms |
| MFU(Σ sol_math / 每步实测) | 53.51% |
| MBU(Σ sol_mem / 每步实测)  | 11.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 79.63 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **160.60** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 7580.816 | 80.1% | 1 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1160.812 | 12.3% | 2 |
| MoE 计算 | 382.073 | 4.0% | 1 |
| GEMM | 262.971 | 2.8% | 8 |
| Elementwise / Norm | 78.151 | 0.8% | 4 |
| **合计** | **9464.824** | 100.0% | 16 |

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
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795837` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795837` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `gb200` 详细拆解

## TTFT SLO 扫描:`gb200` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

**没有任何 batch size 能同时满足 OOM 和 TTFT SLO**。
TTFT SLO = 5000 ms 可能过紧,或者 batch=1 已经 OOM。

## 配置

- **系统**:`gb200`
- **模型**:`moonshotai/Kimi-K2.6`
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
| TTFT(单请求 prefill) | 17928.774 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4557.809 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 8043.271 ms |
| MFU(Σ sol_math / 每步实测) | 25.42% |
| MBU(Σ sol_mem / 每步实测)  | 44.86% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 20.52 |
| KV cache          | 2.09 |
| 激活 activations  | 74.68 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.50** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 10447.312 | 58.3% | 2 |
| Attention | 6822.735 | 38.1% | 1 |
| MoE 计算 | 343.866 | 1.9% | 1 |
| GEMM | 236.711 | 1.3% | 8 |
| Elementwise / Norm | 78.151 | 0.4% | 4 |
| **合计** | **17928.774** | 100.0% | 16 |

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
| `query_mem_op/context_add_norm_1/EMPIRICAL` | `0.795837` | `final = sol_time / scale` |
| `query_gemm/context_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_q_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_kv_b_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_mla/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_add_norm_2/EMPIRICAL` | `0.795837` | `final = sol_time / scale` |
| `query_gemm/context_shared_gate_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_shared_act_gate/EMPIRICAL` | `0.780934` | `final = sol_time / scale` |
| `query_gemm/context_shared_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_pre_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_moe/context_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_nccl/context_moe_post_dispatch/EMPIRICAL` | `0.75` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

