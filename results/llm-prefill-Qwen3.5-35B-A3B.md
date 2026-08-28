# Prefill 拆解分析

```bash
python -m tools.prefill_breakdown.analyze --system h20 b300_sxm ppu_m890p ppu_m890l ppu_m530 --model Qwen/Qwen3.5-35B-A3B --best-parallel --wordy --quant best --db-mode sol empirical --ttft-slo 5 --isl 4000 32000 64000 --report results/llm-prefill-Qwen3.5-35B-A3B.md
```
# 紧凑汇总

> **模型**:Qwen/Qwen3.5-35B-A3B  **量化**:`nvfp4`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k TTFT | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k TTFT | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k TTFT | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ppu_m890l` | `SOL` | 1/64/64 | 64 | 2.08s | **123230** | 80.4% | 2.97x | 14 | 4.98s | **90044** | 82.6% | 2.87x | 5 | 4.65s | **68829** | 84.6% | 2.80x |
| `h20` | `SOL` | 1/8/8 | 51 | 4.92s | **41488** | 94.6% | 1.00x | 4 | 4.08s | **31392** | 95.1% | 1.00x | 1 | 2.61s | **24560** | 95.6% | 1.00x |
| `ppu_m890p` | `SOL` | 1/64/64 | 64 | 2.00s | **127703** | 79.7% | 3.08x | 14 | 4.74s | **94423** | 81.9% | 3.01x | 5 | 4.40s | **72729** | 83.9% | 2.96x |
| `b300_sxm` | `SOL` | 1/8/8 | 64 | 945ms | **270971** | 81.9% | 6.53x | 37 | 4.97s | **238292** | 82.7% | 7.59x | 16 | 4.89s | **209248** | 83.6% | 8.52x |
| `ppu_m530` | `SOL` | 1/64/64 | 64 | 3.51s | **72942** | 83.6% | 1.76x | 8 | 4.70s | **54411** | 85.3% | 1.73x | 3 | 4.55s | **42161** | 86.9% | 1.72x |
| `h20` | `EMPIRICAL` | 1/8/8 | 36 | 4.93s | **29220** | 67.0% | 1.00x | 3 | 4.53s | **21212** | 66.2% | 1.00x | 1 | 3.96s | **16152** | 65.4% | 1.00x |
| `b300_sxm` | `EMPIRICAL` | 1/8/8 | 64 | 1.65s | **154897** | 46.8% | 5.30x | 21 | 4.91s | **137000** | 47.4% | 6.46x | 9 | 4.76s | **120912** | 48.0% | 7.49x |
| `ppu_m530` | `EMPIRICAL` | 1/64/64 | 58 | 4.96s | **46817** | 53.8% | 1.60x | 5 | 4.66s | **34308** | 54.5% | 1.62x | 2 | 4.87s | **26281** | 55.1% | 1.63x |
| `ppu_m890p` | `EMPIRICAL` | 1/64/64 | 64 | 3.03s | **84424** | 52.9% | 2.89x | 9 | 4.74s | **60798** | 53.7% | 2.87x | 3 | 4.17s | **46049** | 54.5% | 2.85x |
| `ppu_m890l` | `EMPIRICAL` | 1/64/64 | 64 | 3.13s | **81874** | 53.6% | 2.80x | 9 | 4.95s | **58134** | 54.4% | 2.74x | 3 | 4.40s | **43650** | 55.1% | 2.70x |

# 执行总结 (prefill)

> **模型**:Qwen/Qwen3.5-35B-A3B  **并行**:TP=1 DP=64 EP=64 MoE-TP=1  **量化 baseline**:`nvfp4` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TTFT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TTFT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TTFT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ppu_m890l` | `SOL` | 64 | 2077.4 ms | **123230** | 14 | 4975.4 ms | **90044** | 5 | 4649.2 ms | **68829** |
| `h20` | `SOL` | 51 | 4917.1 ms | **41488** | 4 | 4077.3 ms | **31392** | 1 | 2605.9 ms | **24560** |
| `ppu_m890p` | `SOL` | 64 | 2004.7 ms | **127703** | 14 | 4744.6 ms | **94423** | 5 | 4399.9 ms | **72729** |
| `b300_sxm` | `SOL` | 64 | 944.8 ms | **270971** | 37 | 4968.7 ms | **238292** | 16 | 4893.8 ms | **209248** |
| `ppu_m530` | `SOL` | 64 | 3509.7 ms | **72942** | 8 | 4705.0 ms | **54411** | 3 | 4554.0 ms | **42161** |
| `h20` | `EMPIRICAL` | 36 | 4928.0 ms | **29220** | 3 | 4525.9 ms | **21212** | 1 | 3962.7 ms | **16152** |
| `b300_sxm` | `EMPIRICAL` | 64 | 1652.7 ms | **154897** | 21 | 4905.1 ms | **137000** | 9 | 4763.8 ms | **120912** |
| `ppu_m530` | `EMPIRICAL` | 58 | 4955.5 ms | **46817** | 5 | 4663.7 ms | **34308** | 2 | 4870.4 ms | **26281** |
| `ppu_m890p` | `EMPIRICAL` | 64 | 3032.3 ms | **84424** | 9 | 4737.0 ms | **60798** | 3 | 4169.5 ms | **46049** |
| `ppu_m890l` | `EMPIRICAL` | 64 | 3126.8 ms | **81874** | 9 | 4954.1 ms | **58134** | 3 | 4398.6 ms | **43650** |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ppu_m890l` | `SOL` | 80.4% | 26.5% | 37% | 82.6% | 23.5% | 33% | 84.6% | 20.8% | 29% |
| `h20` | `SOL` | 94.6% | 8.7% | 22% | 95.1% | 7.8% | 20% | 95.6% | 7.1% | 18% |
| `ppu_m890p` | `SOL` | 79.7% | 27.4% | 38% | 81.9% | 24.4% | 34% | 83.9% | 21.7% | 30% |
| `b300_sxm` | `SOL` | 81.9% | 24.2% | 71% | 82.7% | 23.1% | 68% | 83.6% | 22.0% | 64% |
| `ppu_m530` | `SOL` | 83.6% | 22.1% | 44% | 85.3% | 19.8% | 39% | 86.9% | 17.7% | 35% |
| `h20` | `EMPIRICAL` | 67.0% | 6.1% | 31% | 66.2% | 5.4% | 28% | 65.4% | 4.8% | 24% |
| `b300_sxm` | `EMPIRICAL` | 46.8% | 13.8% | 81% | 47.4% | 13.2% | 77% | 48.0% | 12.6% | 74% |
| `ppu_m530` | `EMPIRICAL` | 53.8% | 14.2% | 56% | 54.5% | 12.6% | 50% | 55.1% | 11.2% | 44% |
| `ppu_m890p` | `EMPIRICAL` | 52.9% | 18.2% | 51% | 53.7% | 16.0% | 45% | 54.5% | 14.1% | 39% |
| `ppu_m890l` | `EMPIRICAL` | 53.6% | 17.7% | 49% | 54.4% | 15.5% | 43% | 55.1% | 13.5% | 38% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `ppu_m890l` (SOL) BS | `ppu_m890l` (SOL) TTFT ms | `ppu_m890l` (SOL) tok/s/gpu | `h20` (SOL) BS | `h20` (SOL) TTFT ms | `h20` (SOL) tok/s/gpu | `ppu_m890p` (SOL) BS | `ppu_m890p` (SOL) TTFT ms | `ppu_m890p` (SOL) tok/s/gpu | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TTFT ms | `b300_sxm` (SOL) tok/s/gpu | `ppu_m530` (SOL) BS | `ppu_m530` (SOL) TTFT ms | `ppu_m530` (SOL) tok/s/gpu | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TTFT ms | `h20` (EMPIRICAL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TTFT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu | `ppu_m530` (EMPIRICAL) BS | `ppu_m530` (EMPIRICAL) TTFT ms | `ppu_m530` (EMPIRICAL) tok/s/gpu | `ppu_m890p` (EMPIRICAL) BS | `ppu_m890p` (EMPIRICAL) TTFT ms | `ppu_m890p` (EMPIRICAL) tok/s/gpu | `ppu_m890l` (EMPIRICAL) BS | `ppu_m890l` (EMPIRICAL) TTFT ms | `ppu_m890l` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4000 | 64 | 2077.4 | **123230** | 51 | 4917.1 | **41488** | 64 | 2004.7 | **127703** | 64 | 944.8 | **270971** | 64 | 3509.7 | **72942** | 36 | 4928.0 | **29220** | 64 | 1652.7 | **154897** | 58 | 4955.5 | **46817** | 64 | 3032.3 | **84424** | 64 | 3126.8 | **81874** |
| 32000 | 14 | 4975.4 | **90044** | 4 | 4077.3 | **31392** | 14 | 4744.6 | **94423** | 37 | 4968.7 | **238292** | 8 | 4705.0 | **54411** | 3 | 4525.9 | **21212** | 21 | 4905.1 | **137000** | 5 | 4663.7 | **34308** | 9 | 4737.0 | **60798** | 9 | 4954.1 | **58134** |
| 64000 | 5 | 4649.2 | **68829** | 1 | 2605.9 | **24560** | 5 | 4399.9 | **72729** | 16 | 4893.8 | **209248** | 3 | 4554.0 | **42161** | 1 | 3962.7 | **16152** | 9 | 4763.8 | **120912** | 2 | 4870.4 | **26281** | 3 | 4169.5 | **46049** | 3 | 4398.6 | **43650** |
# 各 ISL 详细拆解

## ISL=4000, `ppu_m890l` (SOL), BS=64, TTFT=2077.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 702.890 | 35.1% | `context_gdn_in_proj_gemm` (query_gemm, compute): GEMM 256000×14336×2048 (nvfp4)  → 单次 **9.8123 ms** × 30 层 = **294.368 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=64, s=4000  → 单次 **5.5513 ms** × 30 层 = **166.539 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=64, s=4000  → 单次 **4.0290 ms** × 30 层 = **120.870 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute): GEMM 256000×2048×4096 (nvfp4)  → 单次 **2.8035 ms** × 30 层 = **84.105 ms**<br>`context_gdn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **1.2336 ms** × 30 层 = **37.009 ms** |
| GDN MoE AlltoAll | 555.728 | 27.7% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=2048, D+C=4,194,304,000+8,388,608,000B, intra on bw=800,000,000,000B/s  → 单次 **18.5243 ms** × 30 层 = **555.728 ms** |
| GDN MoE Compute | 252.315 | 12.6% | `context_gdn_moe` (query_moe, compute): MoE tok=16384000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **8.4105 ms** × 30 层 = **252.315 ms** |
| GDN Router + Norm | 58.035 | 2.9% | `context_gdn_ffn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **1.2336 ms** × 30 层 = **37.009 ms**<br>`context_gdn_router_gemm` (query_gemm, compute): GEMM 256000×256×2048 (float16)  → 单次 **0.7009 ms** × 30 层 = **21.026 ms** |
| GDN Shared Expert | 25.652 | 1.3% | `context_gdn_shared_up_gemm` (query_gemm, compute): GEMM 256000×512×2048 (nvfp4)  → 单次 **0.3504 ms** × 30 层 = **10.513 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute): GEMM 256000×2048×512 (nvfp4)  → 单次 **0.3504 ms** × 30 层 = **10.513 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.1542 ms** × 30 层 = **4.626 ms** |
| Full Attn Compute | 111.919 | 5.6% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **3.6504 ms** × 10 层 = **36.504 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 256000×5120×2048 (nvfp4)  → 单次 **3.5044 ms** × 10 层 = **35.044 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×2048×4096 (nvfp4)  → 单次 **2.8035 ms** × 10 层 = **28.035 ms**<br>`context_full_attn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **1.2336 ms** × 10 层 = **12.336 ms** |
| Full MoE AlltoAll | 185.243 | 9.2% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=2048, D+C=4,194,304,000+8,388,608,000B, intra on bw=800,000,000,000B/s  → 单次 **18.5243 ms** × 10 层 = **185.243 ms** |
| Full MoE Compute | 84.105 | 4.2% | `context_full_moe` (query_moe, compute): MoE tok=16384000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **8.4105 ms** × 10 层 = **84.105 ms** |
| Full Router + Norm | 19.345 | 1.0% | `context_full_ffn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **1.2336 ms** × 10 层 = **12.336 ms**<br>`context_full_router_gemm` (query_gemm, compute): GEMM 256000×256×2048 (float16)  → 单次 **0.7009 ms** × 10 层 = **7.009 ms** |
| Full Shared Expert | 8.551 | 0.4% | `context_full_shared_up_gemm` (query_gemm, compute): GEMM 256000×512×2048 (nvfp4)  → 单次 **0.3504 ms** × 10 层 = **3.504 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute): GEMM 256000×2048×512 (nvfp4)  → 单次 **0.3504 ms** × 10 层 = **3.504 ms**<br>`context_full_shared_relu2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.1542 ms** × 10 层 = **1.542 ms** |
| Logits + Other | 0.617 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 64×248320×2048 (float16)  → 单次 **0.3086 ms** × 1 层 = **0.309 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.3084 ms** × 1 层 = **0.308 ms** |
| **总计** | **2004.401** | **100%** | |

> 通信合计:740.97 ms(37.0%)  — 计算合计:1263.43 ms(63.0%)  — 通信/计算 = 0.59×

## ISL=4000, `h20` (SOL), BS=51, TTFT=4917.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1775.344 | 37.2% | `context_gdn_in_proj_gemm` (query_gemm, compute): GEMM 204000×14336×2048 (fp8)  → 单次 **40.4694 ms** × 30 层 = **1214.081 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute): GEMM 204000×2048×4096 (fp8)  → 单次 **11.5627 ms** × 30 层 = **346.880 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=51, s=4000  → 单次 **3.6684 ms** × 30 层 = **110.053 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=51, s=4000  → 单次 **2.6625 ms** × 30 层 = **79.874 ms**<br>`context_gdn_norm` (query_mem_op, memory): mem-op 3,342,336,000B  → 单次 **0.8152 ms** × 30 层 = **24.456 ms** |
| GDN MoE AlltoAll | 787.032 | 16.5% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=204000·topk=8, H=2048, D+C=3,342,336,000+6,684,672,000B, intra on bw=450,000,000,000B/s  → 单次 **26.2344 ms** × 30 层 = **787.032 ms** |
| GDN MoE Compute | 1040.641 | 21.8% | `context_gdn_moe` (query_moe, compute): MoE tok=1632000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **34.6880 ms** × 30 层 = **1040.641 ms** |
| GDN Router + Norm | 67.816 | 1.4% | `context_gdn_router_gemm` (query_gemm, compute): GEMM 204000×256×2048 (float16)  → 单次 **1.4453 ms** × 30 层 = **43.360 ms**<br>`context_gdn_ffn_norm` (query_mem_op, memory): mem-op 3,342,336,000B  → 单次 **0.8152 ms** × 30 层 = **24.456 ms** |
| GDN Shared Expert | 89.777 | 1.9% | `context_gdn_shared_up_gemm` (query_gemm, compute): GEMM 204000×512×2048 (fp8)  → 单次 **1.4453 ms** × 30 层 = **43.360 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute): GEMM 204000×2048×512 (fp8)  → 单次 **1.4453 ms** × 30 层 = **43.360 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory): mem-op 417,792,000B  → 单次 **0.1019 ms** × 30 层 = **3.057 ms** |
| Full Attn Compute | 343.590 | 7.2% | `context_qkv_gemm` (query_gemm, compute): GEMM 204000×5120×2048 (fp8)  → 单次 **14.4533 ms** × 10 层 = **144.533 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 204000×2048×4096 (fp8)  → 单次 **11.5627 ms** × 10 层 = **115.627 ms**<br>`context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **7.5278 ms** × 10 层 = **75.278 ms**<br>`context_full_attn_norm` (query_mem_op, memory): mem-op 3,342,336,000B  → 单次 **0.8152 ms** × 10 层 = **8.152 ms** |
| Full MoE AlltoAll | 262.344 | 5.5% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=204000·topk=8, H=2048, D+C=3,342,336,000+6,684,672,000B, intra on bw=450,000,000,000B/s  → 单次 **26.2344 ms** × 10 层 = **262.344 ms** |
| Full MoE Compute | 346.880 | 7.3% | `context_full_moe` (query_moe, compute): MoE tok=1632000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **34.6880 ms** × 10 层 = **346.880 ms** |
| Full Router + Norm | 22.605 | 0.5% | `context_full_router_gemm` (query_gemm, compute): GEMM 204000×256×2048 (float16)  → 单次 **1.4453 ms** × 10 层 = **14.453 ms**<br>`context_full_ffn_norm` (query_mem_op, memory): mem-op 3,342,336,000B  → 单次 **0.8152 ms** × 10 层 = **8.152 ms** |
| Full Shared Expert | 29.926 | 0.6% | `context_full_shared_up_gemm` (query_gemm, compute): GEMM 204000×512×2048 (fp8)  → 单次 **1.4453 ms** × 10 层 = **14.453 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute): GEMM 204000×2048×512 (fp8)  → 单次 **1.4453 ms** × 10 层 = **14.453 ms**<br>`context_full_shared_relu2` (query_mem_op, memory): mem-op 417,792,000B  → 单次 **0.1019 ms** × 10 层 = **1.019 ms** |
| Logits + Other | 0.554 | 0.0% | `context_logits_gemm` (query_gemm, compute): GEMM 51×248320×2048 (float16)  → 单次 **0.3505 ms** × 1 层 = **0.350 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 835,584,000B  → 单次 **0.2038 ms** × 1 层 = **0.204 ms** |
| **总计** | **4766.509** | **100%** | |

> 通信合计:1049.38 ms(22.0%)  — 计算合计:3717.13 ms(78.0%)  — 通信/计算 = 0.28×

## ISL=4000, `ppu_m890p` (SOL), BS=64, TTFT=2004.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 673.707 | 34.8% | `context_gdn_in_proj_gemm` (query_gemm, compute): GEMM 256000×14336×2048 (nvfp4)  → 单次 **9.0557 ms** × 30 层 = **271.670 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=64, s=4000  → 单次 **5.5513 ms** × 30 层 = **166.539 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=64, s=4000  → 单次 **4.0290 ms** × 30 层 = **120.870 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute): GEMM 256000×2048×4096 (nvfp4)  → 单次 **2.5873 ms** × 30 层 = **77.620 ms**<br>`context_gdn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **1.2336 ms** × 30 层 = **37.009 ms** |
| GDN MoE AlltoAll | 555.728 | 28.7% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=2048, D+C=4,194,304,000+8,388,608,000B, intra on bw=800,000,000,000B/s  → 单次 **18.5243 ms** × 30 层 = **555.728 ms** |
| GDN MoE Compute | 232.860 | 12.0% | `context_gdn_moe` (query_moe, compute): MoE tok=16384000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **7.7620 ms** × 30 层 = **232.860 ms** |
| GDN Router + Norm | 56.414 | 2.9% | `context_gdn_ffn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **1.2336 ms** × 30 层 = **37.009 ms**<br>`context_gdn_router_gemm` (query_gemm, compute): GEMM 256000×256×2048 (float16)  → 单次 **0.6468 ms** × 30 层 = **19.405 ms** |
| GDN Shared Expert | 24.031 | 1.2% | `context_gdn_shared_up_gemm` (query_gemm, compute): GEMM 256000×512×2048 (nvfp4)  → 单次 **0.3234 ms** × 30 层 = **9.702 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute): GEMM 256000×2048×512 (nvfp4)  → 单次 **0.3234 ms** × 30 层 = **9.702 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.1542 ms** × 30 层 = **4.626 ms** |
| Full Attn Compute | 104.240 | 5.4% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **3.3689 ms** × 10 层 = **33.689 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 256000×5120×2048 (nvfp4)  → 单次 **3.2342 ms** × 10 层 = **32.342 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×2048×4096 (nvfp4)  → 单次 **2.5873 ms** × 10 层 = **25.873 ms**<br>`context_full_attn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **1.2336 ms** × 10 层 = **12.336 ms** |
| Full MoE AlltoAll | 185.243 | 9.6% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=2048, D+C=4,194,304,000+8,388,608,000B, intra on bw=800,000,000,000B/s  → 单次 **18.5243 ms** × 10 层 = **185.243 ms** |
| Full MoE Compute | 77.620 | 4.0% | `context_full_moe` (query_moe, compute): MoE tok=16384000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **7.7620 ms** × 10 层 = **77.620 ms** |
| Full Router + Norm | 18.805 | 1.0% | `context_full_ffn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **1.2336 ms** × 10 层 = **12.336 ms**<br>`context_full_router_gemm` (query_gemm, compute): GEMM 256000×256×2048 (float16)  → 单次 **0.6468 ms** × 10 层 = **6.468 ms** |
| Full Shared Expert | 8.010 | 0.4% | `context_full_shared_up_gemm` (query_gemm, compute): GEMM 256000×512×2048 (nvfp4)  → 单次 **0.3234 ms** × 10 层 = **3.234 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute): GEMM 256000×2048×512 (nvfp4)  → 单次 **0.3234 ms** × 10 层 = **3.234 ms**<br>`context_full_shared_relu2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.1542 ms** × 10 层 = **1.542 ms** |
| Logits + Other | 0.617 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 64×248320×2048 (float16)  → 单次 **0.3086 ms** × 1 层 = **0.309 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.3084 ms** × 1 层 = **0.308 ms** |
| **总计** | **1937.274** | **100%** | |

> 通信合计:740.97 ms(38.2%)  — 计算合计:1196.30 ms(61.8%)  — 通信/计算 = 0.62×

## ISL=4000, `b300_sxm` (SOL), BS=64, TTFT=944.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 182.054 | 19.5% | `context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=64, s=4000  → 单次 **2.3593 ms** × 30 层 = **70.779 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=64, s=4000  → 单次 **1.7123 ms** × 30 层 = **51.370 ms**<br>`context_gdn_in_proj_gemm` (query_gemm, compute): GEMM 256000×14336×2048 (nvfp4)  → 单次 **1.1453 ms** × 30 层 = **34.360 ms**<br>`context_gdn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 30 层 = **15.729 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute): GEMM 256000×2048×4096 (nvfp4)  → 单次 **0.3272 ms** × 30 层 = **9.817 ms** |
| GDN MoE AlltoAll | 494.048 | 53.0% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=2048, D+C=4,194,304,000+8,388,608,000B, intra on bw=900,000,000,000B/s  → 单次 **16.4683 ms** × 30 层 = **494.048 ms** |
| GDN MoE Compute | 29.451 | 3.2% | `context_gdn_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.9817 ms** × 30 层 = **29.451 ms** |
| GDN Router + Norm | 20.156 | 2.2% | `context_gdn_ffn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 30 层 = **15.729 ms**<br>`context_gdn_router_gemm` (query_gemm, memory): GEMM 256000×256×2048 (float16)  → 单次 **0.1476 ms** × 30 层 = **4.428 ms** |
| GDN Shared Expert | 4.735 | 0.5% | `context_gdn_shared_relu2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.0655 ms** × 30 层 = **1.966 ms**<br>`context_gdn_shared_up_gemm` (query_gemm, memory): GEMM 256000×512×2048 (nvfp4)  → 单次 **0.0462 ms** × 30 层 = **1.385 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, memory): GEMM 256000×2048×512 (nvfp4)  → 单次 **0.0462 ms** × 30 层 = **1.385 ms** |
| Full Attn Compute | 18.819 | 2.0% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **0.6214 ms** × 10 层 = **6.214 ms**<br>`context_full_attn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 10 层 = **5.243 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 256000×5120×2048 (nvfp4)  → 单次 **0.4090 ms** × 10 层 = **4.090 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×2048×4096 (nvfp4)  → 单次 **0.3272 ms** × 10 层 = **3.272 ms** |
| Full MoE AlltoAll | 164.683 | 17.7% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=2048, D+C=4,194,304,000+8,388,608,000B, intra on bw=900,000,000,000B/s  → 单次 **16.4683 ms** × 10 层 = **164.683 ms** |
| Full MoE Compute | 9.817 | 1.1% | `context_full_moe` (query_moe, compute): MoE tok=2048000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **0.9817 ms** × 10 层 = **9.817 ms** |
| Full Router + Norm | 6.719 | 0.7% | `context_full_ffn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 10 层 = **5.243 ms**<br>`context_full_router_gemm` (query_gemm, memory): GEMM 256000×256×2048 (float16)  → 单次 **0.1476 ms** × 10 层 = **1.476 ms** |
| Full Shared Expert | 1.578 | 0.2% | `context_full_shared_relu2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.0655 ms** × 10 层 = **0.655 ms**<br>`context_full_shared_up_gemm` (query_gemm, memory): GEMM 256000×512×2048 (nvfp4)  → 单次 **0.0462 ms** × 10 层 = **0.462 ms**<br>`context_full_shared_down_gemm` (query_gemm, memory): GEMM 256000×2048×512 (nvfp4)  → 单次 **0.0462 ms** × 10 层 = **0.462 ms** |
| Logits + Other | 0.262 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 64×248320×2048 (float16)  → 单次 **0.1311 ms** × 1 层 = **0.131 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.1311 ms** × 1 层 = **0.131 ms** |
| **总计** | **932.323** | **100%** | |

> 通信合计:658.73 ms(70.7%)  — 计算合计:273.59 ms(29.3%)  — 通信/计算 = 2.41×

## ISL=4000, `ppu_m530` (SOL), BS=64, TTFT=3509.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1050.040 | 30.9% | `context_gdn_in_proj_gemm` (query_gemm, compute): GEMM 256000×14336×2048 (nvfp4)  → 单次 **15.3079 ms** × 30 层 = **459.238 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=64, s=4000  → 单次 **7.8643 ms** × 30 层 = **235.930 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=64, s=4000  → 单次 **5.7077 ms** × 30 层 = **171.232 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute): GEMM 256000×2048×4096 (nvfp4)  → 单次 **4.3737 ms** × 30 层 = **131.211 ms**<br>`context_gdn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **1.7476 ms** × 30 层 = **52.429 ms** |
| GDN MoE AlltoAll | 1110.857 | 32.7% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=2048, D+C=4,194,304,000+8,388,608,000B, intra on bw=400,000,000,000B/s  → 单次 **37.0286 ms** × 30 层 = **1110.857 ms** |
| GDN MoE Compute | 393.632 | 11.6% | `context_gdn_moe` (query_moe, compute): MoE tok=16384000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **13.1211 ms** × 30 层 = **393.632 ms** |
| GDN Router + Norm | 85.165 | 2.5% | `context_gdn_ffn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **1.7476 ms** × 30 层 = **52.429 ms**<br>`context_gdn_router_gemm` (query_gemm, compute): GEMM 256000×256×2048 (float16)  → 单次 **1.0912 ms** × 30 层 = **32.736 ms** |
| GDN Shared Expert | 39.356 | 1.2% | `context_gdn_shared_up_gemm` (query_gemm, compute): GEMM 256000×512×2048 (nvfp4)  → 单次 **0.5467 ms** × 30 层 = **16.401 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute): GEMM 256000×2048×512 (nvfp4)  → 单次 **0.5467 ms** × 30 层 = **16.401 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.2185 ms** × 30 层 = **6.554 ms** |
| Full Attn Compute | 172.834 | 5.1% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **5.6949 ms** × 10 层 = **56.949 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 256000×5120×2048 (nvfp4)  → 单次 **5.4671 ms** × 10 层 = **54.671 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×2048×4096 (nvfp4)  → 单次 **4.3737 ms** × 10 层 = **43.737 ms**<br>`context_full_attn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **1.7476 ms** × 10 层 = **17.476 ms** |
| Full MoE AlltoAll | 370.286 | 10.9% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=2048, D+C=4,194,304,000+8,388,608,000B, intra on bw=400,000,000,000B/s  → 单次 **37.0286 ms** × 10 层 = **370.286 ms** |
| Full MoE Compute | 131.211 | 3.9% | `context_full_moe` (query_moe, compute): MoE tok=16384000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **13.1211 ms** × 10 层 = **131.211 ms** |
| Full Router + Norm | 28.388 | 0.8% | `context_full_ffn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **1.7476 ms** × 10 层 = **17.476 ms**<br>`context_full_router_gemm` (query_gemm, compute): GEMM 256000×256×2048 (float16)  → 单次 **1.0912 ms** × 10 层 = **10.912 ms** |
| Full Shared Expert | 13.119 | 0.4% | `context_full_shared_up_gemm` (query_gemm, compute): GEMM 256000×512×2048 (nvfp4)  → 单次 **0.5467 ms** × 10 层 = **5.467 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute): GEMM 256000×2048×512 (nvfp4)  → 单次 **0.5467 ms** × 10 层 = **5.467 ms**<br>`context_full_shared_relu2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.2185 ms** × 10 层 = **2.185 ms** |
| Logits + Other | 0.874 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 64×248320×2048 (float16)  → 单次 **0.4372 ms** × 1 层 = **0.437 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.4369 ms** × 1 层 = **0.437 ms** |
| **总计** | **3395.761** | **100%** | |

> 通信合计:1481.14 ms(43.6%)  — 计算合计:1914.62 ms(56.4%)  — 通信/计算 = 0.77×

## ISL=32000, `b300_sxm` (SOL), BS=37, TTFT=4968.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 841.127 | 18.7% | `context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=37, s=32000  → 单次 **10.9117 ms** × 30 层 = **327.352 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=37, s=32000  → 单次 **7.8904 ms** × 30 层 = **236.712 ms**<br>`context_gdn_in_proj_gemm` (query_gemm, compute): GEMM 1184000×14336×2048 (nvfp4)  → 单次 **5.2971 ms** × 30 层 = **158.914 ms**<br>`context_gdn_norm` (query_mem_op, memory): mem-op 19,398,656,000B  → 单次 **2.4248 ms** × 30 层 = **72.745 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute): GEMM 1184000×2048×4096 (nvfp4)  → 单次 **1.5135 ms** × 30 层 = **45.404 ms** |
| GDN MoE AlltoAll | 2282.795 | 50.6% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=1184000·topk=8, H=2048, D+C=19,398,656,000+38,797,312,000B, intra on bw=900,000,000,000B/s  → 单次 **76.0932 ms** × 30 层 = **2282.795 ms** |
| GDN MoE Compute | 136.212 | 3.0% | `context_gdn_moe` (query_moe, compute): MoE tok=9472000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **4.5404 ms** × 30 层 = **136.212 ms** |
| GDN Router + Norm | 93.208 | 2.1% | `context_gdn_ffn_norm` (query_mem_op, memory): mem-op 19,398,656,000B  → 单次 **2.4248 ms** × 30 层 = **72.745 ms**<br>`context_gdn_router_gemm` (query_gemm, memory): GEMM 1184000×256×2048 (float16)  → 单次 **0.6821 ms** × 30 层 = **20.463 ms** |
| GDN Shared Expert | 21.885 | 0.5% | `context_gdn_shared_relu2` (query_mem_op, memory): mem-op 2,424,832,000B  → 单次 **0.3031 ms** × 30 层 = **9.093 ms**<br>`context_gdn_shared_up_gemm` (query_gemm, memory): GEMM 1184000×512×2048 (nvfp4)  → 单次 **0.2132 ms** × 30 层 = **6.396 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, memory): GEMM 1184000×2048×512 (nvfp4)  → 单次 **0.2132 ms** × 30 层 = **6.396 ms** |
| Full Attn Compute | 288.211 | 6.4% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **22.9910 ms** × 10 层 = **229.910 ms**<br>`context_full_attn_norm` (query_mem_op, memory): mem-op 19,398,656,000B  → 单次 **2.4248 ms** × 10 层 = **24.248 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 1184000×5120×2048 (nvfp4)  → 单次 **1.8918 ms** × 10 层 = **18.918 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 1184000×2048×4096 (nvfp4)  → 单次 **1.5135 ms** × 10 层 = **15.135 ms** |
| Full MoE AlltoAll | 760.932 | 16.9% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=1184000·topk=8, H=2048, D+C=19,398,656,000+38,797,312,000B, intra on bw=900,000,000,000B/s  → 单次 **76.0932 ms** × 10 层 = **760.932 ms** |
| Full MoE Compute | 45.404 | 1.0% | `context_full_moe` (query_moe, compute): MoE tok=9472000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **4.5404 ms** × 10 层 = **45.404 ms** |
| Full Router + Norm | 31.069 | 0.7% | `context_full_ffn_norm` (query_mem_op, memory): mem-op 19,398,656,000B  → 单次 **2.4248 ms** × 10 层 = **24.248 ms**<br>`context_full_router_gemm` (query_gemm, memory): GEMM 1184000×256×2048 (float16)  → 单次 **0.6821 ms** × 10 层 = **6.821 ms** |
| Full Shared Expert | 7.295 | 0.2% | `context_full_shared_relu2` (query_mem_op, memory): mem-op 2,424,832,000B  → 单次 **0.3031 ms** × 10 层 = **3.031 ms**<br>`context_full_shared_up_gemm` (query_gemm, memory): GEMM 1184000×512×2048 (nvfp4)  → 单次 **0.2132 ms** × 10 层 = **2.132 ms**<br>`context_full_shared_down_gemm` (query_gemm, memory): GEMM 1184000×2048×512 (nvfp4)  → 单次 **0.2132 ms** × 10 层 = **2.132 ms** |
| Logits + Other | 0.736 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 4,849,664,000B  → 单次 **0.6062 ms** × 1 层 = **0.606 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 37×248320×2048 (float16)  → 单次 **0.1295 ms** × 1 层 = **0.129 ms** |
| **总计** | **4508.874** | **100%** | |

> 通信合计:3043.73 ms(67.5%)  — 计算合计:1465.15 ms(32.5%)  — 通信/计算 = 2.08×

## ISL=32000, `h20` (SOL), BS=4, TTFT=4077.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1113.757 | 33.5% | `context_gdn_in_proj_gemm` (query_gemm, compute): GEMM 128000×14336×2048 (fp8)  → 单次 **25.3925 ms** × 30 层 = **761.776 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute): GEMM 128000×2048×4096 (fp8)  → 单次 **7.2550 ms** × 30 层 = **217.650 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=4, s=32000  → 单次 **2.3018 ms** × 30 层 = **69.053 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=4, s=32000  → 单次 **1.6644 ms** × 30 层 = **49.933 ms**<br>`context_gdn_norm` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.5115 ms** × 30 层 = **15.345 ms** |
| GDN MoE AlltoAll | 494.048 | 14.9% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=2048, D+C=2,097,152,000+4,194,304,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4683 ms** × 30 层 = **494.048 ms** |
| GDN MoE Compute | 652.951 | 19.7% | `context_gdn_moe` (query_moe, compute): MoE tok=1024000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **21.7650 ms** × 30 层 = **652.951 ms** |
| GDN Router + Norm | 42.551 | 1.3% | `context_gdn_router_gemm` (query_gemm, compute): GEMM 128000×256×2048 (float16)  → 单次 **0.9069 ms** × 30 层 = **27.206 ms**<br>`context_gdn_ffn_norm` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.5115 ms** × 30 层 = **15.345 ms** |
| GDN Shared Expert | 56.331 | 1.7% | `context_gdn_shared_up_gemm` (query_gemm, compute): GEMM 128000×512×2048 (fp8)  → 单次 **0.9069 ms** × 30 层 = **27.206 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute): GEMM 128000×2048×512 (fp8)  → 单次 **0.9069 ms** × 30 层 = **27.206 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.0639 ms** × 30 层 = **1.918 ms** |
| Full Attn Compute | 546.218 | 16.4% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **37.7865 ms** × 10 层 = **377.865 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 128000×5120×2048 (fp8)  → 单次 **9.0688 ms** × 10 层 = **90.688 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 128000×2048×4096 (fp8)  → 单次 **7.2550 ms** × 10 层 = **72.550 ms**<br>`context_full_attn_norm` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.5115 ms** × 10 层 = **5.115 ms** |
| Full MoE AlltoAll | 164.683 | 5.0% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=128000·topk=8, H=2048, D+C=2,097,152,000+4,194,304,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4683 ms** × 10 层 = **164.683 ms** |
| Full MoE Compute | 217.650 | 6.6% | `context_full_moe` (query_moe, compute): MoE tok=1024000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **21.7650 ms** × 10 层 = **217.650 ms** |
| Full Router + Norm | 14.184 | 0.4% | `context_full_router_gemm` (query_gemm, compute): GEMM 128000×256×2048 (float16)  → 单次 **0.9069 ms** × 10 层 = **9.069 ms**<br>`context_full_ffn_norm` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.5115 ms** × 10 层 = **5.115 ms** |
| Full Shared Expert | 18.777 | 0.6% | `context_full_shared_up_gemm` (query_gemm, compute): GEMM 128000×512×2048 (fp8)  → 单次 **0.9069 ms** × 10 层 = **9.069 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute): GEMM 128000×2048×512 (fp8)  → 单次 **0.9069 ms** × 10 层 = **9.069 ms**<br>`context_full_shared_relu2` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.0639 ms** × 10 层 = **0.639 ms** |
| Logits + Other | 0.376 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 4×248320×2048 (float16)  → 单次 **0.2486 ms** × 1 层 = **0.249 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.1279 ms** × 1 层 = **0.128 ms** |
| **总计** | **3321.526** | **100%** | |

> 通信合计:658.73 ms(19.8%)  — 计算合计:2662.80 ms(80.2%)  — 通信/计算 = 0.25×

## ISL=32000, `ppu_m530` (SOL), BS=8, TTFT=4705.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1049.410 | 27.7% | `context_gdn_in_proj_gemm` (query_gemm, compute): GEMM 256000×14336×2048 (nvfp4)  → 单次 **15.3079 ms** × 30 层 = **459.238 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=8, s=32000  → 单次 **7.8643 ms** × 30 层 = **235.930 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=8, s=32000  → 单次 **5.6868 ms** × 30 层 = **170.603 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute): GEMM 256000×2048×4096 (nvfp4)  → 单次 **4.3737 ms** × 30 层 = **131.211 ms**<br>`context_gdn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **1.7476 ms** × 30 层 = **52.429 ms** |
| GDN MoE AlltoAll | 1110.857 | 29.3% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=2048, D+C=4,194,304,000+8,388,608,000B, intra on bw=400,000,000,000B/s  → 单次 **37.0286 ms** × 30 层 = **1110.857 ms** |
| GDN MoE Compute | 393.632 | 10.4% | `context_gdn_moe` (query_moe, compute): MoE tok=16384000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **13.1211 ms** × 30 层 = **393.632 ms** |
| GDN Router + Norm | 85.165 | 2.2% | `context_gdn_ffn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **1.7476 ms** × 30 层 = **52.429 ms**<br>`context_gdn_router_gemm` (query_gemm, compute): GEMM 256000×256×2048 (float16)  → 单次 **1.0912 ms** × 30 层 = **32.736 ms** |
| GDN Shared Expert | 39.356 | 1.0% | `context_gdn_shared_up_gemm` (query_gemm, compute): GEMM 256000×512×2048 (nvfp4)  → 单次 **0.5467 ms** × 30 层 = **16.401 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute): GEMM 256000×2048×512 (nvfp4)  → 单次 **0.5467 ms** × 30 层 = **16.401 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.2185 ms** × 30 层 = **6.554 ms** |
| Full Attn Compute | 571.477 | 15.1% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **45.5593 ms** × 10 层 = **455.593 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 256000×5120×2048 (nvfp4)  → 单次 **5.4671 ms** × 10 层 = **54.671 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 256000×2048×4096 (nvfp4)  → 单次 **4.3737 ms** × 10 层 = **43.737 ms**<br>`context_full_attn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **1.7476 ms** × 10 层 = **17.476 ms** |
| Full MoE AlltoAll | 370.286 | 9.8% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=256000·topk=8, H=2048, D+C=4,194,304,000+8,388,608,000B, intra on bw=400,000,000,000B/s  → 单次 **37.0286 ms** × 10 层 = **370.286 ms** |
| Full MoE Compute | 131.211 | 3.5% | `context_full_moe` (query_moe, compute): MoE tok=16384000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **13.1211 ms** × 10 层 = **131.211 ms** |
| Full Router + Norm | 28.388 | 0.7% | `context_full_ffn_norm` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **1.7476 ms** × 10 层 = **17.476 ms**<br>`context_full_router_gemm` (query_gemm, compute): GEMM 256000×256×2048 (float16)  → 单次 **1.0912 ms** × 10 层 = **10.912 ms** |
| Full Shared Expert | 13.119 | 0.3% | `context_full_shared_up_gemm` (query_gemm, compute): GEMM 256000×512×2048 (nvfp4)  → 单次 **0.5467 ms** × 10 层 = **5.467 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute): GEMM 256000×2048×512 (nvfp4)  → 单次 **0.5467 ms** × 10 层 = **5.467 ms**<br>`context_full_shared_relu2` (query_mem_op, memory): mem-op 524,288,000B  → 单次 **0.2185 ms** × 10 层 = **2.185 ms** |
| Logits + Other | 0.862 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.4369 ms** × 1 层 = **0.437 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 8×248320×2048 (float16)  → 单次 **0.4255 ms** × 1 层 = **0.425 ms** |
| **总计** | **3793.764** | **100%** | |

> 通信合计:1481.14 ms(39.0%)  — 计算合计:2312.62 ms(61.0%)  — 通信/计算 = 0.64×

## ISL=32000, `ppu_m890p` (SOL), BS=14, TTFT=4744.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1178.209 | 31.0% | `context_gdn_in_proj_gemm` (query_gemm, compute): GEMM 448000×14336×2048 (nvfp4)  → 单次 **15.8474 ms** × 30 层 = **475.422 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=14, s=32000  → 单次 **9.7147 ms** × 30 层 = **291.442 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=14, s=32000  → 单次 **7.0248 ms** × 30 层 = **210.745 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute): GEMM 448000×2048×4096 (nvfp4)  → 单次 **4.5278 ms** × 30 层 = **135.835 ms**<br>`context_gdn_norm` (query_mem_op, memory): mem-op 7,340,032,000B  → 单次 **2.1588 ms** × 30 层 = **64.765 ms** |
| GDN MoE AlltoAll | 972.075 | 25.6% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=448000·topk=8, H=2048, D+C=7,340,032,000+14,680,064,000B, intra on bw=800,000,000,000B/s  → 单次 **32.4025 ms** × 30 层 = **972.075 ms** |
| GDN MoE Compute | 407.504 | 10.7% | `context_gdn_moe` (query_moe, compute): MoE tok=28672000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **13.5835 ms** × 30 层 = **407.504 ms** |
| GDN Router + Norm | 98.724 | 2.6% | `context_gdn_ffn_norm` (query_mem_op, memory): mem-op 7,340,032,000B  → 单次 **2.1588 ms** × 30 层 = **64.765 ms**<br>`context_gdn_router_gemm` (query_gemm, compute): GEMM 448000×256×2048 (float16)  → 单次 **1.1320 ms** × 30 层 = **33.959 ms** |
| GDN Shared Expert | 42.054 | 1.1% | `context_gdn_shared_up_gemm` (query_gemm, compute): GEMM 448000×512×2048 (nvfp4)  → 单次 **0.5660 ms** × 30 层 = **16.979 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute): GEMM 448000×2048×512 (nvfp4)  → 单次 **0.5660 ms** × 30 层 = **16.979 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2699 ms** × 30 层 = **8.096 ms** |
| Full Attn Compute | 595.113 | 15.7% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **47.1649 ms** × 10 层 = **471.649 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 448000×5120×2048 (nvfp4)  → 单次 **5.6598 ms** × 10 层 = **56.598 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 448000×2048×4096 (nvfp4)  → 单次 **4.5278 ms** × 10 层 = **45.278 ms**<br>`context_full_attn_norm` (query_mem_op, memory): mem-op 7,340,032,000B  → 单次 **2.1588 ms** × 10 层 = **21.588 ms** |
| Full MoE AlltoAll | 324.025 | 8.5% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=448000·topk=8, H=2048, D+C=7,340,032,000+14,680,064,000B, intra on bw=800,000,000,000B/s  → 单次 **32.4025 ms** × 10 层 = **324.025 ms** |
| Full MoE Compute | 135.835 | 3.6% | `context_full_moe` (query_moe, compute): MoE tok=28672000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **13.5835 ms** × 10 层 = **135.835 ms** |
| Full Router + Norm | 32.908 | 0.9% | `context_full_ffn_norm` (query_mem_op, memory): mem-op 7,340,032,000B  → 单次 **2.1588 ms** × 10 层 = **21.588 ms**<br>`context_full_router_gemm` (query_gemm, compute): GEMM 448000×256×2048 (float16)  → 单次 **1.1320 ms** × 10 层 = **11.320 ms** |
| Full Shared Expert | 14.018 | 0.4% | `context_full_shared_up_gemm` (query_gemm, compute): GEMM 448000×512×2048 (nvfp4)  → 单次 **0.5660 ms** × 10 层 = **5.660 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute): GEMM 448000×2048×512 (nvfp4)  → 单次 **0.5660 ms** × 10 层 = **5.660 ms**<br>`context_full_shared_relu2` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2699 ms** × 10 层 = **2.699 ms** |
| Logits + Other | 0.841 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5397 ms** × 1 层 = **0.540 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 14×248320×2048 (float16)  → 单次 **0.3012 ms** × 1 层 = **0.301 ms** |
| **总计** | **3801.306** | **100%** | |

> 通信合计:1296.10 ms(34.1%)  — 计算合计:2505.21 ms(65.9%)  — 通信/计算 = 0.52×

## ISL=32000, `ppu_m890l` (SOL), BS=14, TTFT=4975.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1229.280 | 31.1% | `context_gdn_in_proj_gemm` (query_gemm, compute): GEMM 448000×14336×2048 (nvfp4)  → 单次 **17.1715 ms** × 30 层 = **515.144 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=14, s=32000  → 单次 **9.7147 ms** × 30 层 = **291.442 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=14, s=32000  → 单次 **7.0248 ms** × 30 层 = **210.745 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute): GEMM 448000×2048×4096 (nvfp4)  → 单次 **4.9061 ms** × 30 层 = **147.184 ms**<br>`context_gdn_norm` (query_mem_op, memory): mem-op 7,340,032,000B  → 单次 **2.1588 ms** × 30 层 = **64.765 ms** |
| GDN MoE AlltoAll | 972.075 | 24.6% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=448000·topk=8, H=2048, D+C=7,340,032,000+14,680,064,000B, intra on bw=800,000,000,000B/s  → 单次 **32.4025 ms** × 30 层 = **972.075 ms** |
| GDN MoE Compute | 441.552 | 11.2% | `context_gdn_moe` (query_moe, compute): MoE tok=28672000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **14.7184 ms** × 30 层 = **441.552 ms** |
| GDN Router + Norm | 101.561 | 2.6% | `context_gdn_ffn_norm` (query_mem_op, memory): mem-op 7,340,032,000B  → 单次 **2.1588 ms** × 30 层 = **64.765 ms**<br>`context_gdn_router_gemm` (query_gemm, compute): GEMM 448000×256×2048 (float16)  → 单次 **1.2265 ms** × 30 层 = **36.796 ms** |
| GDN Shared Expert | 44.892 | 1.1% | `context_gdn_shared_up_gemm` (query_gemm, compute): GEMM 448000×512×2048 (nvfp4)  → 单次 **0.6133 ms** × 30 层 = **18.398 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute): GEMM 448000×2048×512 (nvfp4)  → 单次 **0.6133 ms** × 30 层 = **18.398 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2699 ms** × 30 层 = **8.096 ms** |
| Full Attn Compute | 643.032 | 16.3% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **51.1055 ms** × 10 层 = **511.055 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 448000×5120×2048 (nvfp4)  → 单次 **6.1327 ms** × 10 层 = **61.327 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 448000×2048×4096 (nvfp4)  → 单次 **4.9061 ms** × 10 层 = **49.061 ms**<br>`context_full_attn_norm` (query_mem_op, memory): mem-op 7,340,032,000B  → 单次 **2.1588 ms** × 10 层 = **21.588 ms** |
| Full MoE AlltoAll | 324.025 | 8.2% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=448000·topk=8, H=2048, D+C=7,340,032,000+14,680,064,000B, intra on bw=800,000,000,000B/s  → 单次 **32.4025 ms** × 10 层 = **324.025 ms** |
| Full MoE Compute | 147.184 | 3.7% | `context_full_moe` (query_moe, compute): MoE tok=28672000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **14.7184 ms** × 10 层 = **147.184 ms** |
| Full Router + Norm | 33.854 | 0.9% | `context_full_ffn_norm` (query_mem_op, memory): mem-op 7,340,032,000B  → 单次 **2.1588 ms** × 10 层 = **21.588 ms**<br>`context_full_router_gemm` (query_gemm, compute): GEMM 448000×256×2048 (float16)  → 单次 **1.2265 ms** × 10 层 = **12.265 ms** |
| Full Shared Expert | 14.964 | 0.4% | `context_full_shared_up_gemm` (query_gemm, compute): GEMM 448000×512×2048 (nvfp4)  → 单次 **0.6133 ms** × 10 层 = **6.133 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute): GEMM 448000×2048×512 (nvfp4)  → 单次 **0.6133 ms** × 10 层 = **6.133 ms**<br>`context_full_shared_relu2` (query_mem_op, memory): mem-op 917,504,000B  → 单次 **0.2699 ms** × 10 层 = **2.699 ms** |
| Logits + Other | 0.841 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,835,008,000B  → 单次 **0.5397 ms** × 1 层 = **0.540 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 14×248320×2048 (float16)  → 单次 **0.3012 ms** × 1 层 = **0.301 ms** |
| **总计** | **3953.259** | **100%** | |

> 通信合计:1296.10 ms(32.8%)  — 计算合计:2657.16 ms(67.2%)  — 通信/计算 = 0.49×

## ISL=64000, `b300_sxm` (SOL), BS=16, TTFT=4893.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 727.335 | 17.7% | `context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=16, s=64000  → 单次 **9.4372 ms** × 30 层 = **283.116 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=16, s=64000  → 单次 **6.8199 ms** × 30 层 = **204.598 ms**<br>`context_gdn_in_proj_gemm` (query_gemm, compute): GEMM 1024000×14336×2048 (nvfp4)  → 单次 **4.5813 ms** × 30 层 = **137.439 ms**<br>`context_gdn_norm` (query_mem_op, memory): mem-op 16,777,216,000B  → 单次 **2.0972 ms** × 30 层 = **62.915 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute): GEMM 1024000×2048×4096 (nvfp4)  → 单次 **1.3089 ms** × 30 层 = **39.268 ms** |
| GDN MoE AlltoAll | 1974.390 | 48.2% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=1024000·topk=8, H=2048, D+C=16,777,216,000+33,554,432,000B, intra on bw=900,000,000,000B/s  → 单次 **65.8130 ms** × 30 层 = **1974.390 ms** |
| GDN MoE Compute | 117.805 | 2.9% | `context_gdn_moe` (query_moe, compute): MoE tok=8192000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **3.9268 ms** × 30 层 = **117.805 ms** |
| GDN Router + Norm | 80.613 | 2.0% | `context_gdn_ffn_norm` (query_mem_op, memory): mem-op 16,777,216,000B  → 单次 **2.0972 ms** × 30 层 = **62.915 ms**<br>`context_gdn_router_gemm` (query_gemm, memory): GEMM 1024000×256×2048 (float16)  → 单次 **0.5900 ms** × 30 层 = **17.699 ms** |
| GDN Shared Expert | 18.928 | 0.5% | `context_gdn_shared_relu2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.2621 ms** × 30 层 = **7.864 ms**<br>`context_gdn_shared_up_gemm` (query_gemm, memory): GEMM 1024000×512×2048 (nvfp4)  → 单次 **0.1844 ms** × 30 层 = **5.532 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, memory): GEMM 1024000×2048×512 (nvfp4)  → 单次 **0.1844 ms** × 30 层 = **5.532 ms** |
| Full Attn Compute | 448.105 | 10.9% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **39.7682 ms** × 10 层 = **397.682 ms**<br>`context_full_attn_norm` (query_mem_op, memory): mem-op 16,777,216,000B  → 单次 **2.0972 ms** × 10 层 = **20.972 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 1024000×5120×2048 (nvfp4)  → 单次 **1.6362 ms** × 10 层 = **16.362 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 1024000×2048×4096 (nvfp4)  → 单次 **1.3089 ms** × 10 层 = **13.089 ms** |
| Full MoE AlltoAll | 658.130 | 16.1% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=1024000·topk=8, H=2048, D+C=16,777,216,000+33,554,432,000B, intra on bw=900,000,000,000B/s  → 单次 **65.8130 ms** × 10 层 = **658.130 ms** |
| Full MoE Compute | 39.268 | 1.0% | `context_full_moe` (query_moe, compute): MoE tok=8192000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **3.9268 ms** × 10 层 = **39.268 ms** |
| Full Router + Norm | 26.871 | 0.7% | `context_full_ffn_norm` (query_mem_op, memory): mem-op 16,777,216,000B  → 单次 **2.0972 ms** × 10 层 = **20.972 ms**<br>`context_full_router_gemm` (query_gemm, memory): GEMM 1024000×256×2048 (float16)  → 单次 **0.5900 ms** × 10 层 = **5.900 ms** |
| Full Shared Expert | 6.309 | 0.2% | `context_full_shared_relu2` (query_mem_op, memory): mem-op 2,097,152,000B  → 单次 **0.2621 ms** × 10 层 = **2.621 ms**<br>`context_full_shared_up_gemm` (query_gemm, memory): GEMM 1024000×512×2048 (nvfp4)  → 单次 **0.1844 ms** × 10 层 = **1.844 ms**<br>`context_full_shared_down_gemm` (query_gemm, memory): GEMM 1024000×2048×512 (nvfp4)  → 单次 **0.1844 ms** × 10 层 = **1.844 ms** |
| Logits + Other | 0.652 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 4,194,304,000B  → 单次 **0.5243 ms** × 1 层 = **0.524 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 16×248320×2048 (float16)  → 单次 **0.1281 ms** × 1 层 = **0.128 ms** |
| **总计** | **4098.408** | **100%** | |

> 通信合计:2632.52 ms(64.2%)  — 计算合计:1465.89 ms(35.8%)  — 通信/计算 = 1.80×

## ISL=64000, `ppu_m890l` (SOL), BS=5, TTFT=4649.2 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 877.965 | 27.5% | `context_gdn_in_proj_gemm` (query_gemm, compute): GEMM 320000×14336×2048 (nvfp4)  → 单次 **12.2653 ms** × 30 层 = **367.960 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=5, s=64000  → 单次 **6.9391 ms** × 30 层 = **208.173 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=5, s=64000  → 单次 **5.0147 ms** × 30 层 = **150.440 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute): GEMM 320000×2048×4096 (nvfp4)  → 单次 **3.5044 ms** × 30 层 = **105.131 ms**<br>`context_gdn_norm` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **1.5420 ms** × 30 层 = **46.261 ms** |
| GDN MoE AlltoAll | 694.511 | 21.8% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=320000·topk=8, H=2048, D+C=5,242,880,000+10,485,760,000B, intra on bw=800,000,000,000B/s  → 单次 **23.1504 ms** × 30 层 = **694.511 ms** |
| GDN MoE Compute | 315.394 | 9.9% | `context_gdn_moe` (query_moe, compute): MoE tok=20480000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **10.5131 ms** × 30 层 = **315.394 ms** |
| GDN Router + Norm | 72.544 | 2.3% | `context_gdn_ffn_norm` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **1.5420 ms** × 30 层 = **46.261 ms**<br>`context_gdn_router_gemm` (query_gemm, compute): GEMM 320000×256×2048 (float16)  → 单次 **0.8761 ms** × 30 层 = **26.283 ms** |
| GDN Shared Expert | 32.065 | 1.0% | `context_gdn_shared_up_gemm` (query_gemm, compute): GEMM 320000×512×2048 (nvfp4)  → 单次 **0.4380 ms** × 30 层 = **13.141 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute): GEMM 320000×2048×512 (nvfp4)  → 单次 **0.4380 ms** × 30 层 = **13.141 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.1928 ms** × 30 层 = **5.783 ms** |
| Full Attn Compute | 824.348 | 25.8% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **73.0079 ms** × 10 层 = **730.079 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 320000×5120×2048 (nvfp4)  → 单次 **4.3805 ms** × 10 层 = **43.805 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 320000×2048×4096 (nvfp4)  → 单次 **3.5044 ms** × 10 层 = **35.044 ms**<br>`context_full_attn_norm` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **1.5420 ms** × 10 层 = **15.420 ms** |
| Full MoE AlltoAll | 231.504 | 7.3% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=320000·topk=8, H=2048, D+C=5,242,880,000+10,485,760,000B, intra on bw=800,000,000,000B/s  → 单次 **23.1504 ms** × 10 层 = **231.504 ms** |
| Full MoE Compute | 105.131 | 3.3% | `context_full_moe` (query_moe, compute): MoE tok=20480000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **10.5131 ms** × 10 层 = **105.131 ms** |
| Full Router + Norm | 24.181 | 0.8% | `context_full_ffn_norm` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **1.5420 ms** × 10 层 = **15.420 ms**<br>`context_full_router_gemm` (query_gemm, compute): GEMM 320000×256×2048 (float16)  → 单次 **0.8761 ms** × 10 层 = **8.761 ms** |
| Full Shared Expert | 10.688 | 0.3% | `context_full_shared_up_gemm` (query_gemm, compute): GEMM 320000×512×2048 (nvfp4)  → 单次 **0.4380 ms** × 10 层 = **4.380 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute): GEMM 320000×2048×512 (nvfp4)  → 单次 **0.4380 ms** × 10 层 = **4.380 ms**<br>`context_full_shared_relu2` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.1928 ms** × 10 层 = **1.928 ms** |
| Logits + Other | 0.685 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.3855 ms** × 1 层 = **0.386 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 5×248320×2048 (float16)  → 单次 **0.2999 ms** × 1 层 = **0.300 ms** |
| **总计** | **3189.016** | **100%** | |

> 通信合计:926.01 ms(29.0%)  — 计算合计:2263.00 ms(71.0%)  — 通信/计算 = 0.41×

## ISL=64000, `h20` (SOL), BS=1, TTFT=2605.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 556.863 | 30.1% | `context_gdn_in_proj_gemm` (query_gemm, compute): GEMM 64000×14336×2048 (fp8)  → 单次 **12.6963 ms** × 30 层 = **380.888 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute): GEMM 64000×2048×4096 (fp8)  → 单次 **3.6275 ms** × 30 层 = **108.825 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=1, s=64000  → 单次 **1.1509 ms** × 30 层 = **34.526 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=1, s=64000  → 单次 **0.8317 ms** × 30 层 = **24.951 ms**<br>`context_gdn_norm` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.2558 ms** × 30 层 = **7.673 ms** |
| GDN MoE AlltoAll | 247.324 | 13.4% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=2048, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **8.2441 ms** × 30 层 = **247.324 ms** |
| GDN MoE Compute | 326.476 | 17.6% | `context_gdn_moe` (query_moe, compute): MoE tok=512000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **10.8825 ms** × 30 层 = **326.476 ms** |
| GDN Router + Norm | 21.276 | 1.1% | `context_gdn_router_gemm` (query_gemm, compute): GEMM 64000×256×2048 (float16)  → 单次 **0.4534 ms** × 30 层 = **13.603 ms**<br>`context_gdn_ffn_norm` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.2558 ms** × 30 层 = **7.673 ms** |
| GDN Shared Expert | 28.165 | 1.5% | `context_gdn_shared_up_gemm` (query_gemm, compute): GEMM 64000×512×2048 (fp8)  → 单次 **0.4534 ms** × 30 层 = **13.603 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute): GEMM 64000×2048×512 (fp8)  → 单次 **0.4534 ms** × 30 层 = **13.603 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory): mem-op 131,072,000B  → 单次 **0.0320 ms** × 30 层 = **0.959 ms** |
| Full Attn Compute | 462.042 | 25.0% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **37.7865 ms** × 10 层 = **377.865 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 64000×5120×2048 (fp8)  → 单次 **4.5344 ms** × 10 层 = **45.344 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 64000×2048×4096 (fp8)  → 单次 **3.6275 ms** × 10 层 = **36.275 ms**<br>`context_full_attn_norm` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.2558 ms** × 10 层 = **2.558 ms** |
| Full MoE AlltoAll | 82.441 | 4.5% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=64000·topk=8, H=2048, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **8.2441 ms** × 10 层 = **82.441 ms** |
| Full MoE Compute | 108.825 | 5.9% | `context_full_moe` (query_moe, compute): MoE tok=512000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **10.8825 ms** × 10 层 = **108.825 ms** |
| Full Router + Norm | 7.092 | 0.4% | `context_full_router_gemm` (query_gemm, compute): GEMM 64000×256×2048 (float16)  → 单次 **0.4534 ms** × 10 层 = **4.534 ms**<br>`context_full_ffn_norm` (query_mem_op, memory): mem-op 1,048,576,000B  → 单次 **0.2558 ms** × 10 层 = **2.558 ms** |
| Full Shared Expert | 9.388 | 0.5% | `context_full_shared_up_gemm` (query_gemm, compute): GEMM 64000×512×2048 (fp8)  → 单次 **0.4534 ms** × 10 层 = **4.534 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute): GEMM 64000×2048×512 (fp8)  → 单次 **0.4534 ms** × 10 层 = **4.534 ms**<br>`context_full_shared_relu2` (query_mem_op, memory): mem-op 131,072,000B  → 单次 **0.0320 ms** × 10 层 = **0.320 ms** |
| Logits + Other | 0.312 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 1×248320×2048 (float16)  → 单次 **0.2482 ms** × 1 层 = **0.248 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 262,144,000B  → 单次 **0.0639 ms** × 1 层 = **0.064 ms** |
| **总计** | **1850.204** | **100%** | |

> 通信合计:329.77 ms(17.8%)  — 计算合计:1520.44 ms(82.2%)  — 通信/计算 = 0.22×

## ISL=64000, `ppu_m890p` (SOL), BS=5, TTFT=4399.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 841.486 | 27.6% | `context_gdn_in_proj_gemm` (query_gemm, compute): GEMM 320000×14336×2048 (nvfp4)  → 单次 **11.3196 ms** × 30 层 = **339.587 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=5, s=64000  → 单次 **6.9391 ms** × 30 层 = **208.173 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=5, s=64000  → 单次 **5.0147 ms** × 30 层 = **150.440 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute): GEMM 320000×2048×4096 (nvfp4)  → 单次 **3.2342 ms** × 30 层 = **97.025 ms**<br>`context_gdn_norm` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **1.5420 ms** × 30 层 = **46.261 ms** |
| GDN MoE AlltoAll | 694.511 | 22.8% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=320000·topk=8, H=2048, D+C=5,242,880,000+10,485,760,000B, intra on bw=800,000,000,000B/s  → 单次 **23.1504 ms** × 30 层 = **694.511 ms** |
| GDN MoE Compute | 291.075 | 9.5% | `context_gdn_moe` (query_moe, compute): MoE tok=20480000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **9.7025 ms** × 30 层 = **291.075 ms** |
| GDN Router + Norm | 70.517 | 2.3% | `context_gdn_ffn_norm` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **1.5420 ms** × 30 层 = **46.261 ms**<br>`context_gdn_router_gemm` (query_gemm, compute): GEMM 320000×256×2048 (float16)  → 单次 **0.8085 ms** × 30 层 = **24.256 ms** |
| GDN Shared Expert | 30.039 | 1.0% | `context_gdn_shared_up_gemm` (query_gemm, compute): GEMM 320000×512×2048 (nvfp4)  → 单次 **0.4043 ms** × 30 层 = **12.128 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute): GEMM 320000×2048×512 (nvfp4)  → 单次 **0.4043 ms** × 30 层 = **12.128 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.1928 ms** × 30 层 = **5.783 ms** |
| Full Attn Compute | 761.973 | 25.0% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **67.3784 ms** × 10 层 = **673.784 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 320000×5120×2048 (nvfp4)  → 单次 **4.0427 ms** × 10 层 = **40.427 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 320000×2048×4096 (nvfp4)  → 单次 **3.2342 ms** × 10 层 = **32.342 ms**<br>`context_full_attn_norm` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **1.5420 ms** × 10 层 = **15.420 ms** |
| Full MoE AlltoAll | 231.504 | 7.6% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=320000·topk=8, H=2048, D+C=5,242,880,000+10,485,760,000B, intra on bw=800,000,000,000B/s  → 单次 **23.1504 ms** × 10 层 = **231.504 ms** |
| Full MoE Compute | 97.025 | 3.2% | `context_full_moe` (query_moe, compute): MoE tok=20480000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **9.7025 ms** × 10 层 = **97.025 ms** |
| Full Router + Norm | 23.506 | 0.8% | `context_full_ffn_norm` (query_mem_op, memory): mem-op 5,242,880,000B  → 单次 **1.5420 ms** × 10 层 = **15.420 ms**<br>`context_full_router_gemm` (query_gemm, compute): GEMM 320000×256×2048 (float16)  → 单次 **0.8085 ms** × 10 层 = **8.085 ms** |
| Full Shared Expert | 10.013 | 0.3% | `context_full_shared_up_gemm` (query_gemm, compute): GEMM 320000×512×2048 (nvfp4)  → 单次 **0.4043 ms** × 10 层 = **4.043 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute): GEMM 320000×2048×512 (nvfp4)  → 单次 **0.4043 ms** × 10 层 = **4.043 ms**<br>`context_full_shared_relu2` (query_mem_op, memory): mem-op 655,360,000B  → 单次 **0.1928 ms** × 10 层 = **1.928 ms** |
| Logits + Other | 0.685 | 0.0% | `context_embedding` (query_mem_op, memory): mem-op 1,310,720,000B  → 单次 **0.3855 ms** × 1 层 = **0.386 ms**<br>`context_logits_gemm` (query_gemm, memory): GEMM 5×248320×2048 (float16)  → 单次 **0.2999 ms** × 1 层 = **0.300 ms** |
| **总计** | **3052.332** | **100%** | |

> 通信合计:926.01 ms(30.3%)  — 计算合计:2126.32 ms(69.7%)  — 通信/计算 = 0.44×

## ISL=64000, `ppu_m530` (SOL), BS=3, TTFT=4554.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 786.979 | 24.7% | `context_gdn_in_proj_gemm` (query_gemm, compute): GEMM 192000×14336×2048 (nvfp4)  → 单次 **11.4809 ms** × 30 层 = **344.428 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=3, s=64000  → 单次 **5.8982 ms** × 30 层 = **176.947 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=3, s=64000  → 单次 **4.2625 ms** × 30 层 = **127.874 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute): GEMM 192000×2048×4096 (nvfp4)  → 单次 **3.2803 ms** × 30 层 = **98.408 ms**<br>`context_gdn_norm` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **1.3107 ms** × 30 层 = **39.322 ms** |
| GDN MoE AlltoAll | 833.293 | 26.1% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=192000·topk=8, H=2048, D+C=3,145,728,000+6,291,456,000B, intra on bw=400,000,000,000B/s  → 单次 **27.7764 ms** × 30 层 = **833.293 ms** |
| GDN MoE Compute | 295.224 | 9.3% | `context_gdn_moe` (query_moe, compute): MoE tok=12288000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **9.8408 ms** × 30 层 = **295.224 ms** |
| GDN Router + Norm | 63.874 | 2.0% | `context_gdn_ffn_norm` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **1.3107 ms** × 30 层 = **39.322 ms**<br>`context_gdn_router_gemm` (query_gemm, compute): GEMM 192000×256×2048 (float16)  → 单次 **0.8184 ms** × 30 层 = **24.552 ms** |
| GDN Shared Expert | 29.517 | 0.9% | `context_gdn_shared_up_gemm` (query_gemm, compute): GEMM 192000×512×2048 (nvfp4)  → 单次 **0.4100 ms** × 30 层 = **12.301 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute): GEMM 192000×2048×512 (nvfp4)  → 单次 **0.4100 ms** × 30 层 = **12.301 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1638 ms** × 30 层 = **4.915 ms** |
| Full Attn Compute | 770.303 | 24.2% | `context_attention` (query_mem_op, memory): mem-op 512B  → 单次 **68.3390 ms** × 10 层 = **683.390 ms**<br>`context_qkv_gemm` (query_gemm, compute): GEMM 192000×5120×2048 (nvfp4)  → 单次 **4.1003 ms** × 10 层 = **41.003 ms**<br>`context_proj_gemm` (query_gemm, compute): GEMM 192000×2048×4096 (nvfp4)  → 单次 **3.2803 ms** × 10 层 = **32.803 ms**<br>`context_full_attn_norm` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **1.3107 ms** × 10 层 = **13.107 ms** |
| Full MoE AlltoAll | 277.764 | 8.7% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute): MoE-AllToAll tok=192000·topk=8, H=2048, D+C=3,145,728,000+6,291,456,000B, intra on bw=400,000,000,000B/s  → 单次 **27.7764 ms** × 10 层 = **277.764 ms** |
| Full MoE Compute | 98.408 | 3.1% | `context_full_moe` (query_moe, compute): MoE tok=12288000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **9.8408 ms** × 10 层 = **98.408 ms** |
| Full Router + Norm | 21.291 | 0.7% | `context_full_ffn_norm` (query_mem_op, memory): mem-op 3,145,728,000B  → 单次 **1.3107 ms** × 10 层 = **13.107 ms**<br>`context_full_router_gemm` (query_gemm, compute): GEMM 192000×256×2048 (float16)  → 单次 **0.8184 ms** × 10 层 = **8.184 ms** |
| Full Shared Expert | 9.839 | 0.3% | `context_full_shared_up_gemm` (query_gemm, compute): GEMM 192000×512×2048 (nvfp4)  → 单次 **0.4100 ms** × 10 层 = **4.100 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute): GEMM 192000×2048×512 (nvfp4)  → 单次 **0.4100 ms** × 10 层 = **4.100 ms**<br>`context_full_shared_relu2` (query_mem_op, memory): mem-op 393,216,000B  → 单次 **0.1638 ms** × 10 层 = **1.638 ms** |
| Logits + Other | 0.752 | 0.0% | `context_logits_gemm` (query_gemm, memory): GEMM 3×248320×2048 (float16)  → 单次 **0.4244 ms** × 1 层 = **0.424 ms**<br>`context_embedding` (query_mem_op, memory): mem-op 786,432,000B  → 单次 **0.3277 ms** × 1 层 = **0.328 ms** |
| **总计** | **3187.245** | **100%** | |

> 通信合计:1111.06 ms(34.9%)  — 计算合计:2076.19 ms(65.1%)  — 通信/计算 = 0.54×

## ISL=4000, `h20` (EMPIRICAL), BS=36, TTFT=4928.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1533.053 | 32.3% | `context_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 144000×14336×2048 (fp8)  → 单次 **35.7083 ms** × 30 层 = **1071.248 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 144000×2048×4096 (fp8)  → 单次 **10.2024 ms** × 30 层 = **306.071 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=36, s=4000  → 单次 **2.5895 ms** × 30 层 = **77.684 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=36, s=4000  → 单次 **1.8794 ms** × 30 层 = **56.381 ms**<br>`context_gdn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 2,359,296,000B  → 单次 **0.7223 ms** × 30 层 = **21.669 ms** |
| GDN MoE AlltoAll | 1111.457 | 23.4% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=144000·topk=8, H=2048, D+C=2,359,296,000+4,718,592,000B, intra on bw=450,000,000,000B/s  → 单次 **37.0486 ms** × 30 层 = **1111.457 ms** |
| GDN MoE Compute | 918.212 | 19.3% | `context_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1152000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **30.6071 ms** × 30 层 = **918.212 ms** |
| GDN Router + Norm | 59.928 | 1.3% | `context_gdn_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 144000×256×2048 (float16)  → 单次 **1.2753 ms** × 30 层 = **38.259 ms**<br>`context_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 2,359,296,000B  → 单次 **0.7223 ms** × 30 层 = **21.669 ms** |
| GDN Shared Expert | 79.305 | 1.7% | `context_gdn_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 144000×512×2048 (fp8)  → 单次 **1.2753 ms** × 30 层 = **38.259 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 144000×2048×512 (fp8)  → 单次 **1.2753 ms** × 30 层 = **38.259 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.77): mem-op 294,912,000B  → 单次 **0.0929 ms** × 30 层 = **2.787 ms** |
| Full Attn Compute | 325.358 | 6.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 144000×5120×2048 (fp8)  → 单次 **12.7530 ms** × 10 层 = **127.530 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 144000×2048×4096 (fp8)  → 单次 **10.2024 ms** × 10 层 = **102.024 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.2e-05): mem-op 512B  → 单次 **8.8582 ms** × 10 层 = **88.582 ms**<br>`context_full_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 2,359,296,000B  → 单次 **0.7223 ms** × 10 层 = **7.223 ms** |
| Full MoE AlltoAll | 370.486 | 7.8% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=144000·topk=8, H=2048, D+C=2,359,296,000+4,718,592,000B, intra on bw=450,000,000,000B/s  → 单次 **37.0486 ms** × 10 层 = **370.486 ms** |
| Full MoE Compute | 306.071 | 6.4% | `context_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=1152000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **30.6071 ms** × 10 层 = **306.071 ms** |
| Full Router + Norm | 19.976 | 0.4% | `context_full_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 144000×256×2048 (float16)  → 单次 **1.2753 ms** × 10 层 = **12.753 ms**<br>`context_full_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 2,359,296,000B  → 单次 **0.7223 ms** × 10 层 = **7.223 ms** |
| Full Shared Expert | 26.435 | 0.6% | `context_full_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 144000×512×2048 (fp8)  → 单次 **1.2753 ms** × 10 层 = **12.753 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 144000×2048×512 (fp8)  → 单次 **1.2753 ms** × 10 层 = **12.753 ms**<br>`context_full_shared_relu2` (query_mem_op, memory, empirical ÷0.77): mem-op 294,912,000B  → 单次 **0.0929 ms** × 10 层 = **0.929 ms** |
| Logits + Other | 0.498 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 36×248320×2048 (float16)  → 单次 **0.3156 ms** × 1 层 = **0.316 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 589,824,000B  → 单次 **0.1828 ms** × 1 层 = **0.183 ms** |
| **总计** | **4750.780** | **100%** | |

> 通信合计:1481.94 ms(31.2%)  — 计算合计:3268.84 ms(68.8%)  — 通信/计算 = 0.45×

## ISL=4000, `b300_sxm` (EMPIRICAL), BS=64, TTFT=1652.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 197.120 | 12.1% | `context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=64, s=4000  → 单次 **2.3593 ms** × 30 层 = **70.779 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=64, s=4000  → 单次 **1.7123 ms** × 30 层 = **51.370 ms**<br>`context_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×14336×2048 (nvfp4)  → 单次 **1.4317 ms** × 30 层 = **42.950 ms**<br>`context_gdn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **0.6584 ms** × 30 层 = **19.751 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×2048×4096 (nvfp4)  → 单次 **0.4090 ms** × 30 层 = **12.271 ms** |
| GDN MoE AlltoAll | 988.095 | 60.5% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=256000·topk=8, H=2048, D+C=4,194,304,000+8,388,608,000B, intra on bw=900,000,000,000B/s  → 单次 **32.9365 ms** × 30 层 = **988.095 ms** |
| GDN MoE Compute | 36.814 | 2.3% | `context_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **1.2271 ms** × 30 层 = **36.814 ms** |
| GDN Router + Norm | 25.285 | 1.5% | `context_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **0.6584 ms** × 30 层 = **19.751 ms**<br>`context_gdn_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 256000×256×2048 (float16)  → 单次 **0.1845 ms** × 30 层 = **5.535 ms** |
| GDN Shared Expert | 6.009 | 0.4% | `context_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.77): mem-op 524,288,000B  → 单次 **0.0849 ms** × 30 层 = **2.548 ms**<br>`context_gdn_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 256000×512×2048 (nvfp4)  → 单次 **0.0577 ms** × 30 层 = **1.731 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 256000×2048×512 (nvfp4)  → 单次 **0.0577 ms** × 30 层 = **1.731 ms** |
| Full Attn Compute | 26.163 | 1.6% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **1.0376 ms** × 10 层 = **10.376 ms**<br>`context_full_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **0.6584 ms** × 10 层 = **6.584 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×5120×2048 (nvfp4)  → 单次 **0.5113 ms** × 10 层 = **5.113 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×2048×4096 (nvfp4)  → 单次 **0.4090 ms** × 10 层 = **4.090 ms** |
| Full MoE AlltoAll | 329.365 | 20.2% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=256000·topk=8, H=2048, D+C=4,194,304,000+8,388,608,000B, intra on bw=900,000,000,000B/s  → 单次 **32.9365 ms** × 10 层 = **329.365 ms** |
| Full MoE Compute | 12.271 | 0.8% | `context_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=2048000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **1.2271 ms** × 10 层 = **12.271 ms** |
| Full Router + Norm | 8.428 | 0.5% | `context_full_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **0.6584 ms** × 10 层 = **6.584 ms**<br>`context_full_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 256000×256×2048 (float16)  → 单次 **0.1845 ms** × 10 层 = **1.845 ms** |
| Full Shared Expert | 2.003 | 0.1% | `context_full_shared_relu2` (query_mem_op, memory, empirical ÷0.77): mem-op 524,288,000B  → 单次 **0.0849 ms** × 10 层 = **0.849 ms**<br>`context_full_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 256000×512×2048 (nvfp4)  → 单次 **0.0577 ms** × 10 层 = **0.577 ms**<br>`context_full_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 256000×2048×512 (nvfp4)  → 单次 **0.0577 ms** × 10 层 = **0.577 ms** |
| Logits + Other | 0.331 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.1668 ms** × 1 层 = **0.167 ms**<br>`context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×248320×2048 (float16)  → 单次 **0.1639 ms** × 1 层 = **0.164 ms** |
| **总计** | **1631.886** | **100%** | |

> 通信合计:1317.46 ms(80.7%)  — 计算合计:314.43 ms(19.3%)  — 通信/计算 = 4.19×

## ISL=4000, `ppu_m530` (EMPIRICAL), BS=58, TTFT=4955.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1097.340 | 22.9% | `context_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 232000×14336×2048 (nvfp4)  → 单次 **17.3410 ms** × 30 层 = **520.230 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=58, s=4000  → 单次 **7.1270 ms** × 30 层 = **213.811 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=58, s=4000  → 单次 **5.1726 ms** × 30 层 = **155.179 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 232000×2048×4096 (nvfp4)  → 单次 **4.9546 ms** × 30 层 = **148.637 ms**<br>`context_gdn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 3,801,088,000B  → 单次 **1.9827 ms** × 30 层 = **59.482 ms** |
| GDN MoE AlltoAll | 2013.541 | 42.1% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=232000·topk=8, H=2048, D+C=3,801,088,000+7,602,176,000B, intra on bw=400,000,000,000B/s  → 单次 **67.1180 ms** × 30 层 = **2013.541 ms** |
| GDN MoE Compute | 445.912 | 9.3% | `context_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=14848000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **14.8637 ms** × 30 层 = **445.912 ms** |
| GDN Router + Norm | 96.566 | 2.0% | `context_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 3,801,088,000B  → 单次 **1.9827 ms** × 30 层 = **59.482 ms**<br>`context_gdn_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 232000×256×2048 (float16)  → 单次 **1.2361 ms** × 30 层 = **37.084 ms** |
| GDN Shared Expert | 44.673 | 0.9% | `context_gdn_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 232000×512×2048 (nvfp4)  → 单次 **0.6193 ms** × 30 层 = **18.580 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 232000×2048×512 (nvfp4)  → 单次 **0.6193 ms** × 30 层 = **18.580 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.79): mem-op 475,136,000B  → 单次 **0.2505 ms** × 30 层 = **7.514 ms** |
| Full Attn Compute | 217.342 | 4.5% | `context_attention` (query_mem_op, memory, empirical ÷7.1e-05): mem-op 512B  → 单次 **8.6037 ms** × 10 层 = **86.037 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 232000×5120×2048 (nvfp4)  → 单次 **6.1932 ms** × 10 层 = **61.932 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 232000×2048×4096 (nvfp4)  → 单次 **4.9546 ms** × 10 层 = **49.546 ms**<br>`context_full_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 3,801,088,000B  → 单次 **1.9827 ms** × 10 层 = **19.827 ms** |
| Full MoE AlltoAll | 671.180 | 14.0% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=232000·topk=8, H=2048, D+C=3,801,088,000+7,602,176,000B, intra on bw=400,000,000,000B/s  → 单次 **67.1180 ms** × 10 层 = **671.180 ms** |
| Full MoE Compute | 148.637 | 3.1% | `context_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=14848000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **14.8637 ms** × 10 层 = **148.637 ms** |
| Full Router + Norm | 32.189 | 0.7% | `context_full_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 3,801,088,000B  → 单次 **1.9827 ms** × 10 层 = **19.827 ms**<br>`context_full_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 232000×256×2048 (float16)  → 单次 **1.2361 ms** × 10 层 = **12.361 ms** |
| Full Shared Expert | 14.891 | 0.3% | `context_full_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 232000×512×2048 (nvfp4)  → 单次 **0.6193 ms** × 10 层 = **6.193 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 232000×2048×512 (nvfp4)  → 单次 **0.6193 ms** × 10 层 = **6.193 ms**<br>`context_full_shared_relu2` (query_mem_op, memory, empirical ÷0.79): mem-op 475,136,000B  → 单次 **0.2505 ms** × 10 层 = **2.505 ms** |
| Logits + Other | 1.043 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 58×248320×2048 (float16)  → 单次 **0.5449 ms** × 1 层 = **0.545 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.8): mem-op 950,272,000B  → 单次 **0.4979 ms** × 1 层 = **0.498 ms** |
| **总计** | **4783.314** | **100%** | |

> 通信合计:2684.72 ms(56.1%)  — 计算合计:2098.59 ms(43.9%)  — 通信/计算 = 1.28×

## ISL=4000, `ppu_m890p` (EMPIRICAL), BS=64, TTFT=3032.3 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 770.371 | 26.4% | `context_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×14336×2048 (nvfp4)  → 单次 **11.3196 ms** × 30 层 = **339.587 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=64, s=4000  → 单次 **5.5513 ms** × 30 层 = **166.539 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=64, s=4000  → 单次 **4.0290 ms** × 30 层 = **120.870 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×2048×4096 (nvfp4)  → 单次 **3.2342 ms** × 30 层 = **97.025 ms**<br>`context_gdn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **1.5450 ms** × 30 层 = **46.351 ms** |
| GDN MoE AlltoAll | 1111.457 | 38.1% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=256000·topk=8, H=2048, D+C=4,194,304,000+8,388,608,000B, intra on bw=800,000,000,000B/s  → 单次 **37.0486 ms** × 30 层 = **1111.457 ms** |
| GDN MoE Compute | 291.075 | 10.0% | `context_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16384000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **9.7025 ms** × 30 层 = **291.075 ms** |
| GDN Router + Norm | 70.607 | 2.4% | `context_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **1.5450 ms** × 30 层 = **46.351 ms**<br>`context_gdn_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×256×2048 (float16)  → 单次 **0.8085 ms** × 30 层 = **24.256 ms** |
| GDN Shared Expert | 30.129 | 1.0% | `context_gdn_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×512×2048 (nvfp4)  → 单次 **0.4043 ms** × 30 层 = **12.128 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×2048×512 (nvfp4)  → 单次 **0.4043 ms** × 30 层 = **12.128 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1958 ms** × 30 层 = **5.873 ms** |
| Full Attn Compute | 144.388 | 4.9% | `context_attention` (query_mem_op, memory, empirical ÷5e-05): mem-op 512B  → 单次 **5.6169 ms** × 10 层 = **56.169 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×5120×2048 (nvfp4)  → 单次 **4.0427 ms** × 10 层 = **40.427 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×2048×4096 (nvfp4)  → 单次 **3.2342 ms** × 10 层 = **32.342 ms**<br>`context_full_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **1.5450 ms** × 10 层 = **15.450 ms** |
| Full MoE AlltoAll | 370.486 | 12.7% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=256000·topk=8, H=2048, D+C=4,194,304,000+8,388,608,000B, intra on bw=800,000,000,000B/s  → 单次 **37.0486 ms** × 10 层 = **370.486 ms** |
| Full MoE Compute | 97.025 | 3.3% | `context_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16384000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **9.7025 ms** × 10 层 = **97.025 ms** |
| Full Router + Norm | 23.536 | 0.8% | `context_full_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **1.5450 ms** × 10 层 = **15.450 ms**<br>`context_full_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×256×2048 (float16)  → 单次 **0.8085 ms** × 10 层 = **8.085 ms** |
| Full Shared Expert | 10.043 | 0.3% | `context_full_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×512×2048 (nvfp4)  → 单次 **0.4043 ms** × 10 层 = **4.043 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×2048×512 (nvfp4)  → 单次 **0.4043 ms** × 10 层 = **4.043 ms**<br>`context_full_shared_relu2` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1958 ms** × 10 层 = **1.958 ms** |
| Logits + Other | 0.774 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3885 ms** × 1 层 = **0.389 ms**<br>`context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×248320×2048 (float16)  → 单次 **0.3857 ms** × 1 层 = **0.386 ms** |
| **总计** | **2919.889** | **100%** | |

> 通信合计:1481.94 ms(50.8%)  — 计算合计:1437.95 ms(49.2%)  — 通信/计算 = 1.03×

## ISL=4000, `ppu_m890l` (EMPIRICAL), BS=64, TTFT=3126.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 806.850 | 26.9% | `context_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×14336×2048 (nvfp4)  → 单次 **12.2653 ms** × 30 层 = **367.960 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=64, s=4000  → 单次 **5.5513 ms** × 30 层 = **166.539 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=64, s=4000  → 单次 **4.0290 ms** × 30 层 = **120.870 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×2048×4096 (nvfp4)  → 单次 **3.5044 ms** × 30 层 = **105.131 ms**<br>`context_gdn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **1.5450 ms** × 30 层 = **46.351 ms** |
| GDN MoE AlltoAll | 1111.457 | 37.0% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=256000·topk=8, H=2048, D+C=4,194,304,000+8,388,608,000B, intra on bw=800,000,000,000B/s  → 单次 **37.0486 ms** × 30 层 = **1111.457 ms** |
| GDN MoE Compute | 315.394 | 10.5% | `context_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16384000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **10.5131 ms** × 30 层 = **315.394 ms** |
| GDN Router + Norm | 72.634 | 2.4% | `context_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **1.5450 ms** × 30 层 = **46.351 ms**<br>`context_gdn_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×256×2048 (float16)  → 单次 **0.8761 ms** × 30 层 = **26.283 ms** |
| GDN Shared Expert | 32.155 | 1.1% | `context_gdn_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×512×2048 (nvfp4)  → 单次 **0.4380 ms** × 30 层 = **13.141 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×2048×512 (nvfp4)  → 单次 **0.4380 ms** × 30 层 = **13.141 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1958 ms** × 30 层 = **5.873 ms** |
| Full Attn Compute | 155.159 | 5.2% | `context_attention` (query_mem_op, memory, empirical ÷5e-05): mem-op 512B  → 单次 **6.0860 ms** × 10 层 = **60.860 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×5120×2048 (nvfp4)  → 单次 **4.3805 ms** × 10 层 = **43.805 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×2048×4096 (nvfp4)  → 单次 **3.5044 ms** × 10 层 = **35.044 ms**<br>`context_full_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **1.5450 ms** × 10 层 = **15.450 ms** |
| Full MoE AlltoAll | 370.486 | 12.3% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=256000·topk=8, H=2048, D+C=4,194,304,000+8,388,608,000B, intra on bw=800,000,000,000B/s  → 单次 **37.0486 ms** × 10 层 = **370.486 ms** |
| Full MoE Compute | 105.131 | 3.5% | `context_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=16384000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **10.5131 ms** × 10 层 = **105.131 ms** |
| Full Router + Norm | 24.211 | 0.8% | `context_full_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,194,304,000B  → 单次 **1.5450 ms** × 10 层 = **15.450 ms**<br>`context_full_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×256×2048 (float16)  → 单次 **0.8761 ms** × 10 层 = **8.761 ms** |
| Full Shared Expert | 10.718 | 0.4% | `context_full_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×512×2048 (nvfp4)  → 单次 **0.4380 ms** × 10 层 = **4.380 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 256000×2048×512 (nvfp4)  → 单次 **0.4380 ms** × 10 层 = **4.380 ms**<br>`context_full_shared_relu2` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.1958 ms** × 10 层 = **1.958 ms** |
| Logits + Other | 0.774 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3885 ms** × 1 层 = **0.389 ms**<br>`context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×248320×2048 (float16)  → 单次 **0.3857 ms** × 1 层 = **0.386 ms** |
| **总计** | **3004.970** | **100%** | |

> 通信合计:1481.94 ms(49.3%)  — 计算合计:1523.03 ms(50.7%)  — 通信/计算 = 0.97×

## ISL=32000, `h20` (EMPIRICAL), BS=3, TTFT=4525.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1021.927 | 28.5% | `context_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×14336×2048 (fp8)  → 单次 **23.8055 ms** × 30 层 = **714.165 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×2048×4096 (fp8)  → 单次 **6.8016 ms** × 30 层 = **204.047 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=3, s=32000  → 单次 **1.7263 ms** × 30 层 = **51.789 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=3, s=32000  → 单次 **1.2483 ms** × 30 层 = **37.450 ms**<br>`context_gdn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.4825 ms** × 30 层 = **14.476 ms** |
| GDN MoE AlltoAll | 741.371 | 20.7% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=96000·topk=8, H=2048, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **24.7124 ms** × 30 层 = **741.371 ms** |
| GDN MoE Compute | 612.142 | 17.1% | `context_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=768000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **20.4047 ms** × 30 层 = **612.142 ms** |
| GDN Router + Norm | 39.982 | 1.1% | `context_gdn_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×256×2048 (float16)  → 单次 **0.8502 ms** × 30 层 = **25.506 ms**<br>`context_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.4825 ms** × 30 层 = **14.476 ms** |
| GDN Shared Expert | 52.900 | 1.5% | `context_gdn_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×512×2048 (fp8)  → 单次 **0.8502 ms** × 30 层 = **25.506 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×2048×512 (fp8)  → 单次 **0.8502 ms** × 30 层 = **25.506 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0629 ms** × 30 层 = **1.888 ms** |
| Full Attn Compute | 630.212 | 17.6% | `context_attention` (query_mem_op, memory, empirical ÷4.2e-05): mem-op 512B  → 单次 **47.2352 ms** × 10 层 = **472.352 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×5120×2048 (fp8)  → 单次 **8.5020 ms** × 10 层 = **85.020 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×2048×4096 (fp8)  → 单次 **6.8016 ms** × 10 层 = **68.016 ms**<br>`context_full_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.4825 ms** × 10 层 = **4.825 ms** |
| Full MoE AlltoAll | 247.124 | 6.9% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=96000·topk=8, H=2048, D+C=1,572,864,000+3,145,728,000B, intra on bw=450,000,000,000B/s  → 单次 **24.7124 ms** × 10 层 = **247.124 ms** |
| Full MoE Compute | 204.047 | 5.7% | `context_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=768000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **20.4047 ms** × 10 层 = **204.047 ms** |
| Full Router + Norm | 13.327 | 0.4% | `context_full_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×256×2048 (float16)  → 单次 **0.8502 ms** × 10 层 = **8.502 ms**<br>`context_full_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 1,572,864,000B  → 单次 **0.4825 ms** × 10 层 = **4.825 ms** |
| Full Shared Expert | 17.633 | 0.5% | `context_full_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×512×2048 (fp8)  → 单次 **0.8502 ms** × 10 层 = **8.502 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 96000×2048×512 (fp8)  → 单次 **0.8502 ms** × 10 层 = **8.502 ms**<br>`context_full_shared_relu2` (query_mem_op, memory, empirical ÷0.76): mem-op 196,608,000B  → 单次 **0.0629 ms** × 10 层 = **0.629 ms** |
| Logits + Other | 0.433 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×248320×2048 (float16)  → 单次 **0.3106 ms** × 1 层 = **0.311 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1229 ms** × 1 层 = **0.123 ms** |
| **总计** | **3581.100** | **100%** | |

> 通信合计:988.50 ms(27.6%)  — 计算合计:2592.60 ms(72.4%)  — 通信/计算 = 0.38×

## ISL=32000, `b300_sxm` (EMPIRICAL), BS=21, TTFT=4905.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 516.799 | 11.6% | `context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=21, s=32000  → 单次 **6.1932 ms** × 30 层 = **185.795 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=21, s=32000  → 单次 **4.4783 ms** × 30 层 = **134.350 ms**<br>`context_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 672000×14336×2048 (nvfp4)  → 单次 **3.7581 ms** × 30 层 = **112.743 ms**<br>`context_gdn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 11,010,048,000B  → 单次 **1.7233 ms** × 30 层 = **51.700 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 672000×2048×4096 (nvfp4)  → 单次 **1.0737 ms** × 30 层 = **32.212 ms** |
| GDN MoE AlltoAll | 2591.800 | 58.0% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=672000·topk=8, H=2048, D+C=11,010,048,000+22,020,096,000B, intra on bw=900,000,000,000B/s  → 单次 **86.3933 ms** × 30 层 = **2591.800 ms** |
| GDN MoE Compute | 96.637 | 2.2% | `context_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=5376000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **3.2212 ms** × 30 层 = **96.637 ms** |
| GDN Router + Norm | 66.220 | 1.5% | `context_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 11,010,048,000B  → 单次 **1.7233 ms** × 30 层 = **51.700 ms**<br>`context_gdn_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 672000×256×2048 (float16)  → 单次 **0.4840 ms** × 30 层 = **14.520 ms** |
| GDN Shared Expert | 15.619 | 0.3% | `context_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,376,256,000B  → 单次 **0.2180 ms** × 30 层 = **6.541 ms**<br>`context_gdn_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 672000×512×2048 (nvfp4)  → 单次 **0.1513 ms** × 30 层 = **4.539 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 672000×2048×512 (nvfp4)  → 单次 **0.1513 ms** × 30 层 = **4.539 ms** |
| Full Attn Compute | 258.895 | 5.8% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **21.7502 ms** × 10 层 = **217.502 ms**<br>`context_full_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 11,010,048,000B  → 单次 **1.7233 ms** × 10 层 = **17.233 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 672000×5120×2048 (nvfp4)  → 单次 **1.3422 ms** × 10 层 = **13.422 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 672000×2048×4096 (nvfp4)  → 单次 **1.0737 ms** × 10 层 = **10.737 ms** |
| Full MoE AlltoAll | 863.933 | 19.3% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=672000·topk=8, H=2048, D+C=11,010,048,000+22,020,096,000B, intra on bw=900,000,000,000B/s  → 单次 **86.3933 ms** × 10 层 = **863.933 ms** |
| Full MoE Compute | 32.212 | 0.7% | `context_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=5376000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **3.2212 ms** × 10 层 = **32.212 ms** |
| Full Router + Norm | 22.073 | 0.5% | `context_full_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 11,010,048,000B  → 单次 **1.7233 ms** × 10 层 = **17.233 ms**<br>`context_full_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 672000×256×2048 (float16)  → 单次 **0.4840 ms** × 10 层 = **4.840 ms** |
| Full Shared Expert | 5.206 | 0.1% | `context_full_shared_relu2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,376,256,000B  → 单次 **0.2180 ms** × 10 层 = **2.180 ms**<br>`context_full_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 672000×512×2048 (nvfp4)  → 单次 **0.1513 ms** × 10 层 = **1.513 ms**<br>`context_full_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 672000×2048×512 (nvfp4)  → 单次 **0.1513 ms** × 10 层 = **1.513 ms** |
| Logits + Other | 0.594 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 2,752,512,000B  → 单次 **0.4331 ms** × 1 层 = **0.433 ms**<br>`context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 21×248320×2048 (float16)  → 单次 **0.1606 ms** × 1 层 = **0.161 ms** |
| **总计** | **4469.988** | **100%** | |

> 通信合计:3455.73 ms(77.3%)  — 计算合计:1014.25 ms(22.7%)  — 通信/计算 = 3.41×

## ISL=32000, `ppu_m530` (EMPIRICAL), BS=5, TTFT=4663.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 756.421 | 20.4% | `context_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×14336×2048 (nvfp4)  → 单次 **11.9593 ms** × 30 层 = **358.780 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=5, s=32000  → 单次 **4.9152 ms** × 30 层 = **147.456 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=5, s=32000  → 单次 **3.5542 ms** × 30 层 = **106.627 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×2048×4096 (nvfp4)  → 单次 **3.4169 ms** × 30 层 = **102.508 ms**<br>`context_gdn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 2,621,440,000B  → 单次 **1.3683 ms** × 30 层 = **41.050 ms** |
| GDN MoE AlltoAll | 1389.021 | 37.4% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=160000·topk=8, H=2048, D+C=2,621,440,000+5,242,880,000B, intra on bw=400,000,000,000B/s  → 单次 **46.3007 ms** × 30 层 = **1389.021 ms** |
| GDN MoE Compute | 307.525 | 8.3% | `context_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=10240000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **10.2508 ms** × 30 层 = **307.525 ms** |
| GDN Router + Norm | 66.625 | 1.8% | `context_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 2,621,440,000B  → 单次 **1.3683 ms** × 30 层 = **41.050 ms**<br>`context_gdn_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×256×2048 (float16)  → 单次 **0.8525 ms** × 30 层 = **25.575 ms** |
| GDN Shared Expert | 30.837 | 0.8% | `context_gdn_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×512×2048 (nvfp4)  → 单次 **0.4271 ms** × 30 层 = **12.814 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×2048×512 (nvfp4)  → 单次 **0.4271 ms** × 30 层 = **12.814 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.79): mem-op 327,680,000B  → 单次 **0.1737 ms** × 30 层 = **5.210 ms** |
| Full Attn Compute | 565.161 | 15.2% | `context_attention` (query_mem_op, memory, empirical ÷7.1e-05): mem-op 512B  → 单次 **47.4596 ms** × 10 层 = **474.596 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×5120×2048 (nvfp4)  → 单次 **4.2712 ms** × 10 层 = **42.712 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×2048×4096 (nvfp4)  → 单次 **3.4169 ms** × 10 层 = **34.169 ms**<br>`context_full_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 2,621,440,000B  → 单次 **1.3683 ms** × 10 层 = **13.683 ms** |
| Full MoE AlltoAll | 463.007 | 12.5% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=160000·topk=8, H=2048, D+C=2,621,440,000+5,242,880,000B, intra on bw=400,000,000,000B/s  → 单次 **46.3007 ms** × 10 层 = **463.007 ms** |
| Full MoE Compute | 102.508 | 2.8% | `context_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=10240000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **10.2508 ms** × 10 层 = **102.508 ms** |
| Full Router + Norm | 22.208 | 0.6% | `context_full_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 2,621,440,000B  → 单次 **1.3683 ms** × 10 层 = **13.683 ms**<br>`context_full_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×256×2048 (float16)  → 单次 **0.8525 ms** × 10 层 = **8.525 ms** |
| Full Shared Expert | 10.279 | 0.3% | `context_full_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×512×2048 (nvfp4)  → 单次 **0.4271 ms** × 10 层 = **4.271 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 160000×2048×512 (nvfp4)  → 单次 **0.4271 ms** × 10 层 = **4.271 ms**<br>`context_full_shared_relu2` (query_mem_op, memory, empirical ÷0.79): mem-op 327,680,000B  → 单次 **0.1737 ms** × 10 层 = **1.737 ms** |
| Logits + Other | 0.875 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 5×248320×2048 (float16)  → 单次 **0.5311 ms** × 1 层 = **0.531 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 655,360,000B  → 单次 **0.3443 ms** × 1 层 = **0.344 ms** |
| **总计** | **3714.469** | **100%** | |

> 通信合计:1852.03 ms(49.9%)  — 计算合计:1862.44 ms(50.1%)  — 通信/计算 = 0.99×

## ISL=32000, `ppu_m890l` (EMPIRICAL), BS=9, TTFT=4954.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 907.196 | 23.5% | `context_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×14336×2048 (nvfp4)  → 单次 **13.7985 ms** × 30 层 = **413.955 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=9, s=32000  → 单次 **6.2452 ms** × 30 层 = **187.356 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=9, s=32000  → 单次 **4.5160 ms** × 30 层 = **135.479 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×2048×4096 (nvfp4)  → 单次 **3.9424 ms** × 30 层 = **118.273 ms**<br>`context_gdn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,718,592,000B  → 单次 **1.7378 ms** × 30 层 = **52.133 ms** |
| GDN MoE AlltoAll | 1250.239 | 32.4% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=288000·topk=8, H=2048, D+C=4,718,592,000+9,437,184,000B, intra on bw=800,000,000,000B/s  → 单次 **41.6746 ms** × 30 层 = **1250.239 ms** |
| GDN MoE Compute | 354.818 | 9.2% | `context_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=18432000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **11.8273 ms** × 30 层 = **354.818 ms** |
| GDN Router + Norm | 81.701 | 2.1% | `context_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,718,592,000B  → 单次 **1.7378 ms** × 30 层 = **52.133 ms**<br>`context_gdn_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×256×2048 (float16)  → 单次 **0.9856 ms** × 30 层 = **29.568 ms** |
| GDN Shared Expert | 36.164 | 0.9% | `context_gdn_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×512×2048 (nvfp4)  → 单次 **0.4928 ms** × 30 层 = **14.784 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×2048×512 (nvfp4)  → 单次 **0.4928 ms** × 30 层 = **14.784 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.79): mem-op 589,824,000B  → 单次 **0.2198 ms** × 30 层 = **6.595 ms** |
| Full Attn Compute | 653.662 | 16.9% | `context_attention` (query_mem_op, memory, empirical ÷5e-05): mem-op 512B  → 单次 **54.7579 ms** × 10 层 = **547.579 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×5120×2048 (nvfp4)  → 单次 **4.9280 ms** × 10 层 = **49.280 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×2048×4096 (nvfp4)  → 单次 **3.9424 ms** × 10 层 = **39.424 ms**<br>`context_full_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,718,592,000B  → 单次 **1.7378 ms** × 10 层 = **17.378 ms** |
| Full MoE AlltoAll | 416.746 | 10.8% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=288000·topk=8, H=2048, D+C=4,718,592,000+9,437,184,000B, intra on bw=800,000,000,000B/s  → 单次 **41.6746 ms** × 10 层 = **416.746 ms** |
| Full MoE Compute | 118.273 | 3.1% | `context_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=18432000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **11.8273 ms** × 10 层 = **118.273 ms** |
| Full Router + Norm | 27.234 | 0.7% | `context_full_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,718,592,000B  → 单次 **1.7378 ms** × 10 层 = **17.378 ms**<br>`context_full_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×256×2048 (float16)  → 单次 **0.9856 ms** × 10 层 = **9.856 ms** |
| Full Shared Expert | 12.055 | 0.3% | `context_full_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×512×2048 (nvfp4)  → 单次 **0.4928 ms** × 10 层 = **4.928 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×2048×512 (nvfp4)  → 单次 **0.4928 ms** × 10 层 = **4.928 ms**<br>`context_full_shared_relu2` (query_mem_op, memory, empirical ÷0.79): mem-op 589,824,000B  → 单次 **0.2198 ms** × 10 层 = **2.198 ms** |
| Logits + Other | 0.812 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.4367 ms** × 1 层 = **0.437 ms**<br>`context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×248320×2048 (float16)  → 单次 **0.3756 ms** × 1 层 = **0.376 ms** |
| **总计** | **3858.900** | **100%** | |

> 通信合计:1666.99 ms(43.2%)  — 计算合计:2191.91 ms(56.8%)  — 通信/计算 = 0.76×

## ISL=32000, `ppu_m890p` (EMPIRICAL), BS=9, TTFT=4737.0 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 866.157 | 23.2% | `context_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×14336×2048 (nvfp4)  → 单次 **12.7345 ms** × 30 层 = **382.035 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=9, s=32000  → 单次 **6.2452 ms** × 30 层 = **187.356 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=9, s=32000  → 单次 **4.5160 ms** × 30 层 = **135.479 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×2048×4096 (nvfp4)  → 单次 **3.6384 ms** × 30 层 = **109.153 ms**<br>`context_gdn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,718,592,000B  → 单次 **1.7378 ms** × 30 层 = **52.133 ms** |
| GDN MoE AlltoAll | 1250.239 | 33.6% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=288000·topk=8, H=2048, D+C=4,718,592,000+9,437,184,000B, intra on bw=800,000,000,000B/s  → 单次 **41.6746 ms** × 30 层 = **1250.239 ms** |
| GDN MoE Compute | 327.459 | 8.8% | `context_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=18432000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **10.9153 ms** × 30 层 = **327.459 ms** |
| GDN Router + Norm | 79.422 | 2.1% | `context_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,718,592,000B  → 单次 **1.7378 ms** × 30 层 = **52.133 ms**<br>`context_gdn_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×256×2048 (float16)  → 单次 **0.9096 ms** × 30 层 = **27.288 ms** |
| GDN Shared Expert | 33.884 | 0.9% | `context_gdn_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×512×2048 (nvfp4)  → 单次 **0.4548 ms** × 30 层 = **13.644 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×2048×512 (nvfp4)  → 单次 **0.4548 ms** × 30 层 = **13.644 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.79): mem-op 589,824,000B  → 单次 **0.2198 ms** × 30 层 = **6.595 ms** |
| Full Attn Compute | 604.600 | 16.2% | `context_attention` (query_mem_op, memory, empirical ÷5e-05): mem-op 512B  → 单次 **50.5358 ms** × 10 层 = **505.358 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×5120×2048 (nvfp4)  → 单次 **4.5480 ms** × 10 层 = **45.480 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×2048×4096 (nvfp4)  → 单次 **3.6384 ms** × 10 层 = **36.384 ms**<br>`context_full_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,718,592,000B  → 单次 **1.7378 ms** × 10 层 = **17.378 ms** |
| Full MoE AlltoAll | 416.746 | 11.2% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=288000·topk=8, H=2048, D+C=4,718,592,000+9,437,184,000B, intra on bw=800,000,000,000B/s  → 单次 **41.6746 ms** × 10 层 = **416.746 ms** |
| Full MoE Compute | 109.153 | 2.9% | `context_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=18432000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **10.9153 ms** × 10 层 = **109.153 ms** |
| Full Router + Norm | 26.474 | 0.7% | `context_full_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 4,718,592,000B  → 单次 **1.7378 ms** × 10 层 = **17.378 ms**<br>`context_full_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×256×2048 (float16)  → 单次 **0.9096 ms** × 10 层 = **9.096 ms** |
| Full Shared Expert | 11.295 | 0.3% | `context_full_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×512×2048 (nvfp4)  → 单次 **0.4548 ms** × 10 层 = **4.548 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 288000×2048×512 (nvfp4)  → 单次 **0.4548 ms** × 10 层 = **4.548 ms**<br>`context_full_shared_relu2` (query_mem_op, memory, empirical ÷0.79): mem-op 589,824,000B  → 单次 **0.2198 ms** × 10 层 = **2.198 ms** |
| Logits + Other | 0.812 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.4367 ms** × 1 层 = **0.437 ms**<br>`context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×248320×2048 (float16)  → 单次 **0.3756 ms** × 1 层 = **0.376 ms** |
| **总计** | **3726.240** | **100%** | |

> 通信合计:1666.99 ms(44.7%)  — 计算合计:2059.25 ms(55.3%)  — 通信/计算 = 0.81×

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=9, TTFT=4763.8 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 442.913 | 11.0% | `context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=9, s=64000  → 单次 **5.3084 ms** × 30 层 = **159.252 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=9, s=64000  → 单次 **3.8362 ms** × 30 层 = **115.086 ms**<br>`context_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 576000×14336×2048 (nvfp4)  → 单次 **3.2212 ms** × 30 层 = **96.637 ms**<br>`context_gdn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 9,437,184,000B  → 单次 **1.4776 ms** × 30 层 = **44.327 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 576000×2048×4096 (nvfp4)  → 单次 **0.9204 ms** × 30 层 = **27.611 ms** |
| GDN MoE AlltoAll | 2221.714 | 55.3% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=576000·topk=8, H=2048, D+C=9,437,184,000+18,874,368,000B, intra on bw=900,000,000,000B/s  → 单次 **74.0571 ms** × 30 层 = **2221.714 ms** |
| GDN MoE Compute | 82.832 | 2.1% | `context_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4608000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **2.7611 ms** × 30 层 = **82.832 ms** |
| GDN Router + Norm | 56.773 | 1.4% | `context_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 9,437,184,000B  → 单次 **1.4776 ms** × 30 层 = **44.327 ms**<br>`context_gdn_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 576000×256×2048 (float16)  → 单次 **0.4149 ms** × 30 层 = **12.447 ms** |
| GDN Shared Expert | 13.401 | 0.3% | `context_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.1873 ms** × 30 层 = **5.620 ms**<br>`context_gdn_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 576000×512×2048 (nvfp4)  → 单次 **0.1297 ms** × 30 层 = **3.891 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 576000×2048×512 (nvfp4)  → 单次 **0.1297 ms** × 30 层 = **3.891 ms** |
| Full Attn Compute | 408.331 | 10.2% | `context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **37.2847 ms** × 10 层 = **372.847 ms**<br>`context_full_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 9,437,184,000B  → 单次 **1.4776 ms** × 10 层 = **14.776 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 576000×5120×2048 (nvfp4)  → 单次 **1.1504 ms** × 10 层 = **11.504 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 576000×2048×4096 (nvfp4)  → 单次 **0.9204 ms** × 10 层 = **9.204 ms** |
| Full MoE AlltoAll | 740.571 | 18.4% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=576000·topk=8, H=2048, D+C=9,437,184,000+18,874,368,000B, intra on bw=900,000,000,000B/s  → 单次 **74.0571 ms** × 10 层 = **740.571 ms** |
| Full MoE Compute | 27.611 | 0.7% | `context_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=4608000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **2.7611 ms** × 10 层 = **27.611 ms** |
| Full Router + Norm | 18.924 | 0.5% | `context_full_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 9,437,184,000B  → 单次 **1.4776 ms** × 10 层 = **14.776 ms**<br>`context_full_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 576000×256×2048 (float16)  → 单次 **0.4149 ms** × 10 层 = **4.149 ms** |
| Full Shared Expert | 4.467 | 0.1% | `context_full_shared_relu2` (query_mem_op, memory, empirical ÷0.79): mem-op 1,179,648,000B  → 单次 **0.1873 ms** × 10 层 = **1.873 ms**<br>`context_full_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 576000×512×2048 (nvfp4)  → 单次 **0.1297 ms** × 10 层 = **1.297 ms**<br>`context_full_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 576000×2048×512 (nvfp4)  → 单次 **0.1297 ms** × 10 层 = **1.297 ms** |
| Logits + Other | 0.531 | 0.0% | `context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 2,359,296,000B  → 单次 **0.3716 ms** × 1 层 = **0.372 ms**<br>`context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 9×248320×2048 (float16)  → 单次 **0.1596 ms** × 1 层 = **0.160 ms** |
| **总计** | **4018.068** | **100%** | |

> 通信合计:2962.29 ms(73.7%)  — 计算合计:1055.78 ms(26.3%)  — 通信/计算 = 2.81×

## ISL=64000, `h20` (EMPIRICAL), BS=1, TTFT=3962.7 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 681.300 | 25.2% | `context_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×14336×2048 (fp8)  → 单次 **15.8703 ms** × 30 层 = **476.110 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2048×4096 (fp8)  → 单次 **4.5344 ms** × 30 层 = **136.031 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=1, s=64000  → 单次 **1.1509 ms** × 30 层 = **34.526 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=1, s=64000  → 单次 **0.8317 ms** × 30 层 = **24.951 ms**<br>`context_gdn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3227 ms** × 30 层 = **9.681 ms** |
| GDN MoE AlltoAll | 494.648 | 18.3% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=2048, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4883 ms** × 30 层 = **494.648 ms** |
| GDN MoE Compute | 408.094 | 15.1% | `context_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **13.6031 ms** × 30 层 = **408.094 ms** |
| GDN Router + Norm | 26.685 | 1.0% | `context_gdn_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×2048 (float16)  → 单次 **0.5668 ms** × 30 层 = **17.004 ms**<br>`context_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3227 ms** × 30 层 = **9.681 ms** |
| GDN Shared Expert | 35.297 | 1.3% | `context_gdn_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×512×2048 (fp8)  → 单次 **0.5668 ms** × 30 层 = **17.004 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2048×512 (fp8)  → 单次 **0.5668 ms** × 30 层 = **17.004 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.74): mem-op 131,072,000B  → 单次 **0.0430 ms** × 30 层 = **1.289 ms** |
| Full Attn Compute | 735.046 | 27.2% | `context_attention` (query_mem_op, memory, empirical ÷4.2e-05): mem-op 512B  → 单次 **62.9795 ms** × 10 层 = **629.795 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×5120×2048 (fp8)  → 单次 **5.6680 ms** × 10 层 = **56.680 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2048×4096 (fp8)  → 单次 **4.5344 ms** × 10 层 = **45.344 ms**<br>`context_full_attn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3227 ms** × 10 层 = **3.227 ms** |
| Full MoE AlltoAll | 164.883 | 6.1% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=64000·topk=8, H=2048, D+C=1,048,576,000+2,097,152,000B, intra on bw=450,000,000,000B/s  → 单次 **16.4883 ms** × 10 层 = **164.883 ms** |
| Full MoE Compute | 136.031 | 5.0% | `context_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=512000·topk=8, H=2048, I=512, E=256/EP=8  → 单次 **13.6031 ms** × 10 层 = **136.031 ms** |
| Full Router + Norm | 8.895 | 0.3% | `context_full_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×256×2048 (float16)  → 单次 **0.5668 ms** × 10 层 = **5.668 ms**<br>`context_full_ffn_norm` (query_mem_op, memory, empirical ÷0.79): mem-op 1,048,576,000B  → 单次 **0.3227 ms** × 10 层 = **3.227 ms** |
| Full Shared Expert | 11.766 | 0.4% | `context_full_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×512×2048 (fp8)  → 单次 **0.5668 ms** × 10 层 = **5.668 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 64000×2048×512 (fp8)  → 单次 **0.5668 ms** × 10 层 = **5.668 ms**<br>`context_full_shared_relu2` (query_mem_op, memory, empirical ÷0.74): mem-op 131,072,000B  → 单次 **0.0430 ms** × 10 层 = **0.430 ms** |
| Logits + Other | 0.393 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×248320×2048 (float16)  → 单次 **0.3102 ms** × 1 层 = **0.310 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.77): mem-op 262,144,000B  → 单次 **0.0829 ms** × 1 层 = **0.083 ms** |
| **总计** | **2703.036** | **100%** | |

> 通信合计:659.53 ms(24.4%)  — 计算合计:2043.51 ms(75.6%)  — 通信/计算 = 0.32×

## ISL=64000, `ppu_m890p` (EMPIRICAL), BS=3, TTFT=4169.5 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 577.412 | 20.5% | `context_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×14336×2048 (nvfp4)  → 单次 **8.4897 ms** × 30 层 = **254.690 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=3, s=64000  → 单次 **4.1635 ms** × 30 层 = **124.904 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=3, s=64000  → 单次 **3.0088 ms** × 30 层 = **90.264 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×2048×4096 (nvfp4)  → 单次 **2.4256 ms** × 30 层 = **72.769 ms**<br>`context_gdn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **1.1595 ms** × 30 层 = **34.786 ms** |
| GDN MoE AlltoAll | 833.893 | 29.6% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=192000·topk=8, H=2048, D+C=3,145,728,000+6,291,456,000B, intra on bw=800,000,000,000B/s  → 单次 **27.7964 ms** × 30 层 = **833.893 ms** |
| GDN MoE Compute | 218.306 | 7.7% | `context_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=12288000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **7.2769 ms** × 30 层 = **218.306 ms** |
| GDN Router + Norm | 52.978 | 1.9% | `context_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **1.1595 ms** × 30 层 = **34.786 ms**<br>`context_gdn_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×256×2048 (float16)  → 单次 **0.6064 ms** × 30 层 = **18.192 ms** |
| GDN Shared Expert | 22.619 | 0.8% | `context_gdn_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×512×2048 (nvfp4)  → 单次 **0.3032 ms** × 30 层 = **9.096 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×2048×512 (nvfp4)  → 单次 **0.3032 ms** × 30 层 = **9.096 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1476 ms** × 30 层 = **4.427 ms** |
| Full Attn Compute | 739.975 | 26.2% | `context_attention` (query_mem_op, memory, empirical ÷5e-05): mem-op 512B  → 单次 **67.3804 ms** × 10 层 = **673.804 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×5120×2048 (nvfp4)  → 单次 **3.0320 ms** × 10 层 = **30.320 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×2048×4096 (nvfp4)  → 单次 **2.4256 ms** × 10 层 = **24.256 ms**<br>`context_full_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **1.1595 ms** × 10 层 = **11.595 ms** |
| Full MoE AlltoAll | 277.964 | 9.9% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=192000·topk=8, H=2048, D+C=3,145,728,000+6,291,456,000B, intra on bw=800,000,000,000B/s  → 单次 **27.7964 ms** × 10 层 = **277.964 ms** |
| Full MoE Compute | 72.769 | 2.6% | `context_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=12288000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **7.2769 ms** × 10 层 = **72.769 ms** |
| Full Router + Norm | 17.659 | 0.6% | `context_full_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **1.1595 ms** × 10 层 = **11.595 ms**<br>`context_full_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×256×2048 (float16)  → 单次 **0.6064 ms** × 10 层 = **6.064 ms** |
| Full Shared Expert | 7.540 | 0.3% | `context_full_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×512×2048 (nvfp4)  → 单次 **0.3032 ms** × 10 层 = **3.032 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×2048×512 (nvfp4)  → 单次 **0.3032 ms** × 10 层 = **3.032 ms**<br>`context_full_shared_relu2` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1476 ms** × 10 层 = **1.476 ms** |
| Logits + Other | 0.667 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×248320×2048 (float16)  → 单次 **0.3745 ms** × 1 层 = **0.374 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2921 ms** × 1 层 = **0.292 ms** |
| **总计** | **2821.782** | **100%** | |

> 通信合计:1111.86 ms(39.4%)  — 计算合计:1709.92 ms(60.6%)  — 通信/计算 = 0.65×

## ISL=64000, `ppu_m530` (EMPIRICAL), BS=2, TTFT=4870.4 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 605.102 | 18.1% | `context_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×14336×2048 (nvfp4)  → 单次 **9.5675 ms** × 30 层 = **287.024 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=2, s=64000  → 单次 **3.9322 ms** × 30 层 = **117.965 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=2, s=64000  → 单次 **2.8416 ms** × 30 层 = **85.249 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×2048×4096 (nvfp4)  → 单次 **2.7336 ms** × 30 层 = **82.007 ms**<br>`context_gdn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **1.0953 ms** × 30 层 = **32.858 ms** |
| GDN MoE AlltoAll | 1111.457 | 33.2% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=2048, D+C=2,097,152,000+4,194,304,000B, intra on bw=400,000,000,000B/s  → 单次 **37.0486 ms** × 30 层 = **1111.457 ms** |
| GDN MoE Compute | 246.020 | 7.3% | `context_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=8192000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **8.2007 ms** × 30 层 = **246.020 ms** |
| GDN Router + Norm | 53.318 | 1.6% | `context_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **1.0953 ms** × 30 层 = **32.858 ms**<br>`context_gdn_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×256×2048 (float16)  → 单次 **0.6820 ms** × 30 层 = **20.460 ms** |
| GDN Shared Expert | 24.688 | 0.7% | `context_gdn_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×512×2048 (nvfp4)  → 单次 **0.3417 ms** × 30 层 = **10.251 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×2048×512 (nvfp4)  → 单次 **0.3417 ms** × 30 层 = **10.251 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.78): mem-op 262,144,000B  → 单次 **0.1395 ms** × 30 层 = **4.186 ms** |
| Full Attn Compute | 831.800 | 24.8% | `context_attention` (query_mem_op, memory, empirical ÷7.1e-05): mem-op 512B  → 单次 **75.9342 ms** × 10 层 = **759.342 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×5120×2048 (nvfp4)  → 单次 **3.4169 ms** × 10 层 = **34.169 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×2048×4096 (nvfp4)  → 单次 **2.7336 ms** × 10 层 = **27.336 ms**<br>`context_full_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **1.0953 ms** × 10 层 = **10.953 ms** |
| Full MoE AlltoAll | 370.486 | 11.1% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=128000·topk=8, H=2048, D+C=2,097,152,000+4,194,304,000B, intra on bw=400,000,000,000B/s  → 单次 **37.0486 ms** × 10 层 = **370.486 ms** |
| Full MoE Compute | 82.007 | 2.4% | `context_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=8192000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **8.2007 ms** × 10 层 = **82.007 ms** |
| Full Router + Norm | 17.773 | 0.5% | `context_full_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 2,097,152,000B  → 单次 **1.0953 ms** × 10 层 = **10.953 ms**<br>`context_full_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×256×2048 (float16)  → 单次 **0.6820 ms** × 10 层 = **6.820 ms** |
| Full Shared Expert | 8.229 | 0.2% | `context_full_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×512×2048 (nvfp4)  → 单次 **0.3417 ms** × 10 层 = **3.417 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 128000×2048×512 (nvfp4)  → 单次 **0.3417 ms** × 10 层 = **3.417 ms**<br>`context_full_shared_relu2` (query_mem_op, memory, empirical ÷0.78): mem-op 262,144,000B  → 单次 **0.1395 ms** × 10 层 = **1.395 ms** |
| Logits + Other | 0.806 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×248320×2048 (float16)  → 单次 **0.5303 ms** × 1 层 = **0.530 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 524,288,000B  → 单次 **0.2761 ms** × 1 层 = **0.276 ms** |
| **总计** | **3351.686** | **100%** | |

> 通信合计:1481.94 ms(44.2%)  — 计算合计:1869.74 ms(55.8%)  — 通信/计算 = 0.79×

## ISL=64000, `ppu_m890l` (EMPIRICAL), BS=3, TTFT=4398.6 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 604.772 | 20.6% | `context_gdn_in_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×14336×2048 (nvfp4)  → 单次 **9.1990 ms** × 30 层 = **275.970 ms**<br>`context_gdn_conv1d` (query_gdn, memory): causal_conv1d_fn bs=3, s=64000  → 单次 **4.1635 ms** × 30 层 = **124.904 ms**<br>`context_gdn_scan` (query_gdn, memory): chunk_gated_delta_rule bs=3, s=64000  → 单次 **3.0088 ms** × 30 层 = **90.264 ms**<br>`context_gdn_out_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×2048×4096 (nvfp4)  → 单次 **2.6283 ms** × 30 层 = **78.849 ms**<br>`context_gdn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **1.1595 ms** × 30 层 = **34.786 ms** |
| GDN MoE AlltoAll | 833.893 | 28.4% | `context_gdn_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=192000·topk=8, H=2048, D+C=3,145,728,000+6,291,456,000B, intra on bw=800,000,000,000B/s  → 单次 **27.7964 ms** × 30 层 = **833.893 ms** |
| GDN MoE Compute | 236.546 | 8.1% | `context_gdn_moe` (query_moe, compute, empirical ÷0.8): MoE tok=12288000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **7.8849 ms** × 30 层 = **236.546 ms** |
| GDN Router + Norm | 54.498 | 1.9% | `context_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **1.1595 ms** × 30 层 = **34.786 ms**<br>`context_gdn_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×256×2048 (float16)  → 单次 **0.6571 ms** × 30 层 = **19.712 ms** |
| GDN Shared Expert | 24.139 | 0.8% | `context_gdn_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×512×2048 (nvfp4)  → 单次 **0.3285 ms** × 30 层 = **9.856 ms**<br>`context_gdn_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×2048×512 (nvfp4)  → 单次 **0.3285 ms** × 30 层 = **9.856 ms**<br>`context_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1476 ms** × 30 层 = **4.427 ms** |
| Full Attn Compute | 800.831 | 27.3% | `context_attention` (query_mem_op, memory, empirical ÷5e-05): mem-op 512B  → 单次 **73.0099 ms** × 10 层 = **730.099 ms**<br>`context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×5120×2048 (nvfp4)  → 单次 **3.2854 ms** × 10 层 = **32.854 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×2048×4096 (nvfp4)  → 单次 **2.6283 ms** × 10 层 = **26.283 ms**<br>`context_full_attn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **1.1595 ms** × 10 层 = **11.595 ms** |
| Full MoE AlltoAll | 277.964 | 9.5% | `context_full_moe_pre_dispatch` (query_moe_alltoall_normal, compute, empirical ÷0.5): MoE-AllToAll tok=192000·topk=8, H=2048, D+C=3,145,728,000+6,291,456,000B, intra on bw=800,000,000,000B/s  → 单次 **27.7964 ms** × 10 层 = **277.964 ms** |
| Full MoE Compute | 78.849 | 2.7% | `context_full_moe` (query_moe, compute, empirical ÷0.8): MoE tok=12288000·topk=8, H=2048, I=512, E=256/EP=64  → 单次 **7.8849 ms** × 10 层 = **78.849 ms** |
| Full Router + Norm | 18.166 | 0.6% | `context_full_ffn_norm` (query_mem_op, memory, empirical ÷0.8): mem-op 3,145,728,000B  → 单次 **1.1595 ms** × 10 层 = **11.595 ms**<br>`context_full_router_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×256×2048 (float16)  → 单次 **0.6571 ms** × 10 层 = **6.571 ms** |
| Full Shared Expert | 8.046 | 0.3% | `context_full_shared_up_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×512×2048 (nvfp4)  → 单次 **0.3285 ms** × 10 层 = **3.285 ms**<br>`context_full_shared_down_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 192000×2048×512 (nvfp4)  → 单次 **0.3285 ms** × 10 层 = **3.285 ms**<br>`context_full_shared_relu2` (query_mem_op, memory, empirical ÷0.78): mem-op 393,216,000B  → 单次 **0.1476 ms** × 10 层 = **1.476 ms** |
| Logits + Other | 0.667 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 3×248320×2048 (float16)  → 单次 **0.3745 ms** × 1 层 = **0.374 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.79): mem-op 786,432,000B  → 单次 **0.2921 ms** × 1 层 = **0.292 ms** |
| **总计** | **2938.369** | **100%** | |

> 通信合计:1111.86 ms(37.8%)  — 计算合计:1826.51 ms(62.2%)  — 通信/计算 = 0.61×

## 通信 vs 计算汇总


**`ppu_m890l` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 740.97 | 37.0% | 1263.43 | 63.0% | 0.59× |
| 32000 | 1296.10 | 32.8% | 2657.16 | 67.2% | 0.49× |
| 64000 | 926.01 | 29.0% | 2263.00 | 71.0% | 0.41× |

**`h20` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1049.38 | 22.0% | 3717.13 | 78.0% | 0.28× |
| 32000 | 658.73 | 19.8% | 2662.80 | 80.2% | 0.25× |
| 64000 | 329.77 | 17.8% | 1520.44 | 82.2% | 0.22× |

**`ppu_m890p` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 740.97 | 38.2% | 1196.30 | 61.8% | 0.62× |
| 32000 | 1296.10 | 34.1% | 2505.21 | 65.9% | 0.52× |
| 64000 | 926.01 | 30.3% | 2126.32 | 69.7% | 0.44× |

**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 658.73 | 70.7% | 273.59 | 29.3% | 2.41× |
| 32000 | 3043.73 | 67.5% | 1465.15 | 32.5% | 2.08× |
| 64000 | 2632.52 | 64.2% | 1465.89 | 35.8% | 1.80× |

**`ppu_m530` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1481.14 | 43.6% | 1914.62 | 56.4% | 0.77× |
| 32000 | 1481.14 | 39.0% | 2312.62 | 61.0% | 0.64× |
| 64000 | 1111.06 | 34.9% | 2076.19 | 65.1% | 0.54× |

**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1481.94 | 31.2% | 3268.84 | 68.8% | 0.45× |
| 32000 | 988.50 | 27.6% | 2592.60 | 72.4% | 0.38× |
| 64000 | 659.53 | 24.4% | 2043.51 | 75.6% | 0.32× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1317.46 | 80.7% | 314.43 | 19.3% | 4.19× |
| 32000 | 3455.73 | 77.3% | 1014.25 | 22.7% | 3.41× |
| 64000 | 2962.29 | 73.7% | 1055.78 | 26.3% | 2.81× |

**`ppu_m530` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 2684.72 | 56.1% | 2098.59 | 43.9% | 1.28× |
| 32000 | 1852.03 | 49.9% | 1862.44 | 50.1% | 0.99× |
| 64000 | 1481.94 | 44.2% | 1869.74 | 55.8% | 0.79× |

**`ppu_m890p` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1481.94 | 50.8% | 1437.95 | 49.2% | 1.03× |
| 32000 | 1666.99 | 44.7% | 2059.25 | 55.3% | 0.81× |
| 64000 | 1111.86 | 39.4% | 1709.92 | 60.6% | 0.65× |

**`ppu_m890l` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 1481.94 | 49.3% | 1523.03 | 50.7% | 0.97× |
| 32000 | 1666.99 | 43.2% | 2191.91 | 56.8% | 0.76× |
| 64000 | 1111.86 | 37.8% | 1826.51 | 62.2% | 0.61× |

# 系统对比总览

## 硬件规格对比

| 指标 | ppu_m890l | h20 | ppu_m890p | b300_sxm | ppu_m530 | 对比(vs ppu_m890l) |
|---|---|---|---|---|---|---|
| HBM 容量 | 96 GiB | 141 GiB | 144 GiB | 288 GiB | 64 GiB | h20=1.47×, ppu_m890p=1.50×, b300_sxm=3.00×, ppu_m530=0.67× |
| HBM 带宽 | 3.4 TB/s | 4.1 TB/s | 3.4 TB/s | 8.0 TB/s | 2.4 TB/s | h20=1.21×, ppu_m890p=1.00×, b300_sxm=2.35×, ppu_m530=0.71× |
| BF16/FP16 TFLOPS | 383 TFLOPS | 148 TFLOPS | 415 TFLOPS | 2250 TFLOPS | 246 TFLOPS | h20=0.39×, ppu_m890p=1.08×, b300_sxm=5.87×, ppu_m530=0.64× |
| FP8 TFLOPS | 766 TFLOPS | 296 TFLOPS | 830 TFLOPS | 4500 TFLOPS | 491 TFLOPS | h20=0.39×, ppu_m890p=1.08×, b300_sxm=5.87×, ppu_m530=0.64× |
| FP4 TFLOPS | 1532 TFLOPS | — | 1660 TFLOPS | 13125 TFLOPS | 982 TFLOPS | h20=—, ppu_m890p=1.08×, b300_sxm=8.57×, ppu_m530=0.64× |
| TDP | 850 W | 400 W | 1000 W | 1400 W | 450 W | h20=0.47×, ppu_m890p=1.18×, b300_sxm=1.65×, ppu_m530=0.53× |
| SM 架构版本 | 0 | 90 | 0 | 103 | 0 | — |
| 每节点 GPU 数 | 64 | 8 | 64 | 8 | 64 | — |
| 节点内单 GPU 带宽 | 800 GB/s | 450 GB/s | 800 GB/s | 900 GB/s | 400 GB/s | h20=0.56×, ppu_m890p=1.00×, b300_sxm=1.12×, ppu_m530=0.50× |
| 节点间单 GPU 带宽 | 800 GB/s | 50 GB/s | 800 GB/s | 100 GB/s | 400 GB/s | h20=0.06×, ppu_m890p=1.00×, b300_sxm=0.12×, ppu_m530=0.50× |
| 互联拓扑 | icn_switch | nvswitch | icn_switch | nvswitch | icn_switch | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | h20=0.50×, ppu_m890p=1.00×, b300_sxm=1.00×, ppu_m530=1.00× |

## 端到端对比

| 指标 | ppu_m890l | h20 | ppu_m890p | b300_sxm | ppu_m530 | 对比(vs ppu_m890l) |
|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **64** | **51** | **64** | **64** | **64** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 4096 | 408 | 4096 | 512 | 4096 | — |
| TTFT | 2077.409 ms | 4917.065 ms | 2004.653 ms | 944.750 ms | 3509.659 ms | h20=2.37×, ppu_m890p=0.96×, b300_sxm=0.45×, ppu_m530=1.69×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, ppu_m890p=—, b300_sxm=—, ppu_m530=—  (越低越好) |
| tokens/s/gpu | 30.808 | 10.372 | 31.926 | 67.743 | 18.235 | h20=0.34×, ppu_m890p=1.04×, b300_sxm=2.20×, ppu_m530=0.59×  (越高越好) |
| Σ sol_math(SDK 口径) | 1611.687 ms | 4507.087 ms | 1544.548 ms | 763.825 ms | 2839.441 ms | h20=2.80×, ppu_m890p=0.96×, b300_sxm=0.47×, ppu_m530=1.76×  (越低越好) |
| Σ sol_mem(SDK 口径) | 530.724 ms | 413.183 ms | 530.724 ms | 225.806 ms | 751.859 ms | h20=0.78×, ppu_m890p=1.00×, b300_sxm=0.43×, ppu_m530=1.42×  (越低越好) |
| MFU | 80.41 % | 94.56 % | 79.73 % | 81.93 % | 83.62 % | h20=1.18×, ppu_m890p=0.99×, b300_sxm=1.02×, ppu_m530=1.04×  (越高越好) |
| MBU | 26.48 % | 8.67 % | 27.40 % | 24.22 % | 22.14 % | h20=0.33×, ppu_m890p=1.03×, b300_sxm=0.91×, ppu_m530=0.84×  (越高越好) |
| 显存合计 / 容量 | 46.1 / 96 GiB (✅) | 42.2 / 141 GiB (✅) | 46.1 / 144 GiB (✅) | 47.9 / 288 GiB (✅) | 46.1 / 64 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | ppu_m890l | h20 | ppu_m890p | b300_sxm | ppu_m530 |
|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=64  TPOT=2077.41ms  tok/s/gpu=7886748.0 | max_bs=51  TPOT=4917.06ms  tok/s/gpu=331904.0 | max_bs=64  TPOT=2004.65ms  tok/s/gpu=8172988.0 | max_bs=64  TPOT=944.75ms  tok/s/gpu=2167768.0 | max_bs=64  TPOT=3509.66ms  tok/s/gpu=4668260.0 |

## 大类耗时对比

| 算子大类 | ppu_m890l | h20 | ppu_m890p | b300_sxm | ppu_m530 | 差值(vs ppu_m890l) | 比率 |
|---|---|---|---|---|---|---|---|
| GEMM | 497.930 ms | 1994.912 ms | 459.560 ms | 61.267 ms | 776.679 ms | +1496.982 ms | 4.01× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 740.971 ms | 1049.376 ms | 740.971 ms | 658.730 ms | 1481.143 ms | +308.405 ms | 1.42× |
| MoE 计算 | 336.420 ms | 1387.521 ms | 310.480 ms | 39.268 ms | 524.843 ms | +1051.101 ms | 4.12× |
| 线性 Attention(GDN/Mamba) | 287.409 ms | 189.926 ms | 287.409 ms | 122.149 ms | 407.162 ms | -97.482 ms | 0.66× |
| Elementwise / Norm | 105.166 ms | 69.496 ms | 105.166 ms | 44.696 ms | 148.985 ms | -35.670 ms | 0.66× |
| Attention | 36.504 ms | 75.278 ms | 33.689 ms | 6.214 ms | 56.949 ms | +38.774 ms | 2.06× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **10.4**,`ppu_m890l` = **30.8**,后者高 **2.97×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- **TTFT SLO 限制**:在 bs=51 时 TTFT 已 = **4917.06 ms**,逼近 SLO,再加 batch 会超标。  此时显存只占 42.2 / 141 GiB,HBM 还有富余 → **瓶颈不在显存,而在延时**。

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `ppu_m890l` ms(占比) |
|---|---|---|
| GEMM | 1994.912  (41.9%) | 497.930  (24.8%) |
| MoE 计算 | 1387.521  (29.1%) | 336.420  (16.8%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1049.376  (22.0%) | 740.971  (37.0%) |
| 线性 Attention(GDN/Mamba) | 189.926  (4.0%) | 287.409  (14.3%) |
| Attention | 75.278  (1.6%) | 36.504  (1.8%) |
| Elementwise / Norm | 69.496  (1.5%) | 105.166  (5.2%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **GEMM**(`h20` 耗 **1994.91 ms**,占 42%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 7.660e+14,`ppu_m890l` = 2.960e+14(差 **0.39×**)。  若 `h20` 拥有 `ppu_m890l` 的 tc_flops,这段延时会降到 ≈ 5162.51 ms(省 -3167.60 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **1387.52 ms**,占 29%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 7.660e+14,`ppu_m890l` = 2.960e+14(差 **0.39×**)。  若 `h20` 拥有 `ppu_m890l` 的 tc_flops,这段延时会降到 ≈ 3590.68 ms(省 -2203.16 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **1049.38 ms**,占 22%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 7.660e+14,`ppu_m890l` = 2.960e+14(差 **0.39×**)。  若 `h20` 拥有 `ppu_m890l` 的 tc_flops,这段延时会降到 ≈ 2715.61 ms(省 -1666.24 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2077.409 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **7886748.0** |
| prefill tokens/s(单 prefill worker) | 7886748.0 |
| seq/s(请求速率) | 1971.687 |
| seq/s/gpu | 30.8080 |
| tokens/s/gpu(SDK 口径,仅首 token) | 30.808 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 9.77 |
| 激活 activations | 29.20 |
| NCCL / 其他       | 4.20 |
| **合计**          | **46.10** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=64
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
| TTFT(单请求 prefill) | 2077.409 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 30.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1611.687 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 530.724 ms |
| MFU(Σ sol_math / 每步实测) | 80.41% |
| MBU(Σ sol_mem / 每步实测)  | 26.48% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 9.77 |
| 激活 activations  | 29.20 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.10** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 740.971 | 37.0% | 2 |
| GEMM | 497.930 | 24.8% | 11 |
| MoE 计算 | 336.420 | 16.8% | 2 |
| 线性 Attention(GDN/Mamba) | 287.409 | 14.3% | 2 |
| Elementwise / Norm | 105.166 | 5.2% | 7 |
| Attention | 36.504 | 1.8% | 3 |
| **合计** | **2004.401** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `766,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**51**

### 在 max_bs=51 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4917.065 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **331904.0** |
| prefill tokens/s(单 prefill worker) | 331904.0 |
| seq/s(请求速率) | 82.976 |
| seq/s/gpu | 10.3720 |
| tokens/s/gpu(SDK 口径,仅首 token) | 10.372 |

### 在 max_bs=51 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.99 |
| KV cache         | 7.78 |
| 激活 activations | 23.27 |
| NCCL / 其他       | 4.20 |
| **合计**          | **42.24** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=51 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=51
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
| TTFT(单请求 prefill) | 4917.065 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 10.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4507.087 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 413.183 ms |
| MFU(Σ sol_math / 每步实测) | 94.56% |
| MBU(Σ sol_mem / 每步实测)  | 8.67% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.99 |
| KV cache          | 7.78 |
| 激活 activations  | 23.27 |
| NCCL / 其他        | 4.20 |
| **合计**           | **42.24** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1994.912 | 41.9% | 11 |
| MoE 计算 | 1387.521 | 29.1% | 2 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1049.376 | 22.0% | 2 |
| 线性 Attention(GDN/Mamba) | 189.926 | 4.0% | 2 |
| Attention | 75.278 | 1.6% | 3 |
| Elementwise / Norm | 69.496 | 1.5% | 7 |
| **合计** | **4766.509** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2004.653 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **8172988.0** |
| prefill tokens/s(单 prefill worker) | 8172988.0 |
| seq/s(请求速率) | 2043.247 |
| seq/s/gpu | 31.9260 |
| tokens/s/gpu(SDK 口径,仅首 token) | 31.926 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 9.77 |
| 激活 activations | 29.20 |
| NCCL / 其他       | 4.20 |
| **合计**          | **46.10** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=64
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
| TTFT(单请求 prefill) | 2004.653 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 31.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1544.548 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 530.724 ms |
| MFU(Σ sol_math / 每步实测) | 79.73% |
| MBU(Σ sol_mem / 每步实测)  | 27.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 9.77 |
| 激活 activations  | 29.20 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.10** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 740.971 | 38.2% | 2 |
| GEMM | 459.560 | 23.7% | 11 |
| MoE 计算 | 310.480 | 16.0% | 2 |
| 线性 Attention(GDN/Mamba) | 287.409 | 14.8% | 2 |
| Elementwise / Norm | 105.166 | 5.4% | 7 |
| Attention | 33.689 | 1.7% | 3 |
| **合计** | **1937.274** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `830,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 944.750 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2167768.0** |
| prefill tokens/s(单 prefill worker) | 2167768.0 |
| seq/s(请求速率) | 541.942 |
| seq/s/gpu | 67.7430 |
| tokens/s/gpu(SDK 口径,仅首 token) | 67.743 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.78 |
| KV cache         | 9.77 |
| 激活 activations | 29.20 |
| NCCL / 其他       | 4.20 |
| **合计**          | **47.95** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=64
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
| TTFT(单请求 prefill) | 944.750 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 67.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 763.825 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 225.806 ms |
| MFU(Σ sol_math / 每步实测) | 81.93% |
| MBU(Σ sol_mem / 每步实测)  | 24.22% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.78 |
| KV cache          | 9.77 |
| 激活 activations  | 29.20 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.95** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 658.730 | 70.7% | 2 |
| 线性 Attention(GDN/Mamba) | 122.149 | 13.1% | 2 |
| GEMM | 61.267 | 6.6% | 11 |
| Elementwise / Norm | 44.696 | 4.8% | 7 |
| MoE 计算 | 39.268 | 4.2% | 2 |
| Attention | 6.214 | 0.7% | 3 |
| **合计** | **932.323** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `4,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3509.659 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **4668260.0** |
| prefill tokens/s(单 prefill worker) | 4668260.0 |
| seq/s(请求速率) | 1167.065 |
| seq/s/gpu | 18.2350 |
| tokens/s/gpu(SDK 口径,仅首 token) | 18.235 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 9.77 |
| 激活 activations | 29.20 |
| NCCL / 其他       | 4.20 |
| **合计**          | **46.10** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=64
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
| TTFT(单请求 prefill) | 3509.659 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 18.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2839.441 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 751.859 ms |
| MFU(Σ sol_math / 每步实测) | 83.62% |
| MBU(Σ sol_mem / 每步实测)  | 22.14% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 9.77 |
| 激活 activations  | 29.20 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.10** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1481.143 | 43.6% | 2 |
| GEMM | 776.679 | 22.9% | 11 |
| MoE 计算 | 524.843 | 15.5% | 2 |
| 线性 Attention(GDN/Mamba) | 407.162 | 12.0% | 2 |
| Elementwise / Norm | 148.985 | 4.4% | 7 |
| Attention | 56.949 | 1.7% | 3 |
| **合计** | **3395.761** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `491,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | b300_sxm | h20 | ppu_m530 | ppu_m890p | ppu_m890l | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|
| HBM 容量 | 288 GiB | 141 GiB | 64 GiB | 144 GiB | 96 GiB | h20=0.49×, ppu_m530=0.22×, ppu_m890p=0.50×, ppu_m890l=0.33× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 2.4 TB/s | 3.4 TB/s | 3.4 TB/s | h20=0.51×, ppu_m530=0.30×, ppu_m890p=0.42×, ppu_m890l=0.42× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 246 TFLOPS | 415 TFLOPS | 383 TFLOPS | h20=0.07×, ppu_m530=0.11×, ppu_m890p=0.18×, ppu_m890l=0.17× |
| FP8 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 491 TFLOPS | 830 TFLOPS | 766 TFLOPS | h20=0.07×, ppu_m530=0.11×, ppu_m890p=0.18×, ppu_m890l=0.17× |
| FP4 TFLOPS | 13125 TFLOPS | — | 982 TFLOPS | 1660 TFLOPS | 1532 TFLOPS | h20=—, ppu_m530=0.07×, ppu_m890p=0.13×, ppu_m890l=0.12× |
| TDP | 1400 W | 400 W | 450 W | 1000 W | 850 W | h20=0.29×, ppu_m530=0.32×, ppu_m890p=0.71×, ppu_m890l=0.61× |
| SM 架构版本 | 103 | 90 | 0 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 64 | 64 | 64 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 400 GB/s | 800 GB/s | 800 GB/s | h20=0.50×, ppu_m530=0.44×, ppu_m890p=0.89×, ppu_m890l=0.89× |
| 节点间单 GPU 带宽 | 100 GB/s | 50 GB/s | 400 GB/s | 800 GB/s | 800 GB/s | h20=0.50×, ppu_m530=4.00×, ppu_m890p=8.00×, ppu_m890l=8.00× |
| 互联拓扑 | nvswitch | nvswitch | icn_switch | icn_switch | icn_switch | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | h20=0.50×, ppu_m530=1.00×, ppu_m890p=1.00×, ppu_m890l=1.00× |

## 端到端对比

| 指标 | b300_sxm | h20 | ppu_m530 | ppu_m890p | ppu_m890l | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **37** | **4** | **8** | **14** | **14** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 296 | 32 | 512 | 896 | 896 | — |
| TTFT | 4968.694 ms | 4077.256 ms | 4704.951 ms | 4744.604 ms | 4975.369 ms | h20=0.82×, ppu_m530=0.95×, ppu_m890p=0.95×, ppu_m890l=1.00×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, ppu_m530=—, ppu_m890p=—, ppu_m890l=—  (越低越好) |
| tokens/s/gpu | 7.447 | 0.981 | 1.700 | 2.951 | 2.814 | h20=0.13×, ppu_m530=0.23×, ppu_m890p=0.40×, ppu_m890l=0.38×  (越高越好) |
| Σ sol_math(SDK 口径) | 3730.846 ms | 3158.714 ms | 3237.854 ms | 3114.811 ms | 3266.766 ms | h20=0.85×, ppu_m530=0.87×, ppu_m890p=0.83×, ppu_m890l=0.88×  (越低越好) |
| Σ sol_mem(SDK 口径) | 1041.597 ms | 259.654 ms | 751.219 ms | 927.506 ms | 927.506 ms | h20=0.25×, ppu_m530=0.72×, ppu_m890p=0.89×, ppu_m890l=0.89×  (越低越好) |
| MFU | 82.74 % | 95.10 % | 85.35 % | 81.94 % | 82.63 % | h20=1.15×, ppu_m530=1.03×, ppu_m890p=0.99×, ppu_m890l=1.00×  (越高越好) |
| MBU | 23.10 % | 7.82 % | 19.80 % | 24.40 % | 23.46 % | h20=0.34×, ppu_m530=0.86×, ppu_m890p=1.06×, ppu_m890l=1.02×  (越高越好) |
| 显存合计 / 容量 | 189.2 / 288 GiB (✅) | 30.7 / 141 GiB (✅) | 46.1 / 64 GiB (✅) | 75.3 / 144 GiB (✅) | 75.3 / 96 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | b300_sxm | h20 | ppu_m530 | ppu_m890p | ppu_m890l |
|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=37  TPOT=4968.69ms  tok/s/gpu=1906336.0 | max_bs=4  TPOT=4077.26ms  tok/s/gpu=251136.0 | max_bs=8  TPOT=4704.95ms  tok/s/gpu=3482304.0 | max_bs=14  TPOT=4744.60ms  tok/s/gpu=6043072.0 | max_bs=14  TPOT=4975.37ms  tok/s/gpu=5762784.0 |

## 大类耗时对比

| 算子大类 | b300_sxm | h20 | ppu_m530 | ppu_m890p | ppu_m890l | 差值(vs b300_sxm) | 比率 |
|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3043.726 ms | 658.730 ms | 1481.143 ms | 1296.100 ms | 1296.100 ms | -2384.996 ms | 0.22× |
| GEMM | 282.840 ms | 1251.738 ms | 776.667 ms | 803.991 ms | 871.139 ms | +968.898 ms | 4.43× |
| MoE 计算 | 181.616 ms | 870.601 ms | 524.843 ms | 543.339 ms | 588.736 ms | +688.986 ms | 4.79× |
| 线性 Attention(GDN/Mamba) | 564.064 ms | 118.985 ms | 406.533 ms | 502.188 ms | 502.188 ms | -445.079 ms | 0.21× |
| Attention | 229.910 ms | 377.865 ms | 455.593 ms | 471.649 ms | 511.055 ms | +147.955 ms | 1.64× |
| Elementwise / Norm | 206.717 ms | 43.605 ms | 148.985 ms | 184.041 ms | 184.041 ms | -163.112 ms | 0.21× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **1.0**,`b300_sxm` = **7.4**,后者高 **7.59×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- **TTFT SLO 限制**:在 bs=4 时 TTFT 已 = **4077.26 ms**,逼近 SLO,再加 batch 会超标。  此时显存只占 30.7 / 141 GiB,HBM 还有富余 → **瓶颈不在显存,而在延时**。

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| GEMM | 1251.738  (37.7%) | 282.840  (6.3%) |
| MoE 计算 | 870.601  (26.2%) | 181.616  (4.0%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 658.730  (19.8%) | 3043.726  (67.5%) |
| Attention | 377.865  (11.4%) | 229.910  (5.1%) |
| 线性 Attention(GDN/Mamba) | 118.985  (3.6%) | 564.064  (12.5%) |
| Elementwise / Norm | 43.605  (1.3%) | 206.717  (4.6%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **GEMM**(`h20` 耗 **1251.74 ms**,占 38%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b300_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 19029.80 ms(省 -17778.07 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **870.60 ms**,占 26%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b300_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 13235.50 ms(省 -12364.89 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **658.73 ms**,占 20%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b300_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 10014.48 ms(省 -9355.75 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**37**

### 在 max_bs=37 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4968.694 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1906336.0** |
| prefill tokens/s(单 prefill worker) | 1906336.0 |
| seq/s(请求速率) | 59.573 |
| seq/s/gpu | 7.4470 |
| tokens/s/gpu(SDK 口径,仅首 token) | 7.447 |

### 在 max_bs=37 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.78 |
| KV cache         | 45.17 |
| 激活 activations | 135.05 |
| NCCL / 其他       | 4.20 |
| **合计**          | **189.19** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=37 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=37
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
| TTFT(单请求 prefill) | 4968.694 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 7.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3730.846 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 1041.597 ms |
| MFU(Σ sol_math / 每步实测) | 82.74% |
| MBU(Σ sol_mem / 每步实测)  | 23.10% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.78 |
| KV cache          | 45.17 |
| 激活 activations  | 135.05 |
| NCCL / 其他        | 4.20 |
| **合计**           | **189.19** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3043.726 | 67.5% | 2 |
| 线性 Attention(GDN/Mamba) | 564.064 | 12.5% | 2 |
| GEMM | 282.840 | 6.3% | 11 |
| Attention | 229.910 | 5.1% | 3 |
| Elementwise / Norm | 206.717 | 4.6% | 7 |
| MoE 计算 | 181.616 | 4.0% | 2 |
| **合计** | **4508.874** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `4,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**4**

### 在 max_bs=4 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4077.256 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **251136.0** |
| prefill tokens/s(单 prefill worker) | 251136.0 |
| seq/s(请求速率) | 7.848 |
| seq/s/gpu | 0.9810 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.981 |

### 在 max_bs=4 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.99 |
| KV cache         | 4.88 |
| 激活 activations | 14.60 |
| NCCL / 其他       | 4.20 |
| **合计**          | **30.67** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=4 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=4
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
| TTFT(单请求 prefill) | 4077.256 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3158.714 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 259.654 ms |
| MFU(Σ sol_math / 每步实测) | 95.10% |
| MBU(Σ sol_mem / 每步实测)  | 7.82% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.99 |
| KV cache          | 4.88 |
| 激活 activations  | 14.60 |
| NCCL / 其他        | 4.20 |
| **合计**           | **30.67** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1251.738 | 37.7% | 11 |
| MoE 计算 | 870.601 | 26.2% | 2 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 658.730 | 19.8% | 2 |
| Attention | 377.865 | 11.4% | 3 |
| 线性 Attention(GDN/Mamba) | 118.985 | 3.6% | 2 |
| Elementwise / Norm | 43.605 | 1.3% | 7 |
| **合计** | **3321.526** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**8**

### 在 max_bs=8 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4704.951 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **3482304.0** |
| prefill tokens/s(单 prefill worker) | 3482304.0 |
| seq/s(请求速率) | 108.822 |
| seq/s/gpu | 1.7000 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.700 |

### 在 max_bs=8 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 9.77 |
| 激活 activations | 29.20 |
| NCCL / 其他       | 4.20 |
| **合计**          | **46.10** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=8 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=8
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
| TTFT(单请求 prefill) | 4704.951 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3237.854 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 751.219 ms |
| MFU(Σ sol_math / 每步实测) | 85.35% |
| MBU(Σ sol_mem / 每步实测)  | 19.80% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 9.77 |
| 激活 activations  | 29.20 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.10** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1481.143 | 39.0% | 2 |
| GEMM | 776.667 | 20.5% | 11 |
| MoE 计算 | 524.843 | 13.8% | 2 |
| Attention | 455.593 | 12.0% | 3 |
| 线性 Attention(GDN/Mamba) | 406.533 | 10.7% | 2 |
| Elementwise / Norm | 148.985 | 3.9% | 7 |
| **合计** | **3793.764** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `491,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4744.604 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **6043072.0** |
| prefill tokens/s(单 prefill worker) | 6043072.0 |
| seq/s(请求速率) | 188.846 |
| seq/s/gpu | 2.9510 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.951 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 17.09 |
| 激活 activations | 51.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **75.32** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=14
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
| TTFT(单请求 prefill) | 4744.604 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.0 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3114.811 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 927.506 ms |
| MFU(Σ sol_math / 每步实测) | 81.94% |
| MBU(Σ sol_mem / 每步实测)  | 24.40% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 17.09 |
| 激活 activations  | 51.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.32** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1296.100 | 34.1% | 2 |
| GEMM | 803.991 | 21.2% | 11 |
| MoE 计算 | 543.339 | 14.3% | 2 |
| 线性 Attention(GDN/Mamba) | 502.188 | 13.2% | 2 |
| Attention | 471.649 | 12.4% | 3 |
| Elementwise / Norm | 184.041 | 4.8% | 7 |
| **合计** | **3801.306** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `830,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**14**

### 在 max_bs=14 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4975.369 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **5762784.0** |
| prefill tokens/s(单 prefill worker) | 5762784.0 |
| seq/s(请求速率) | 180.087 |
| seq/s/gpu | 2.8140 |
| tokens/s/gpu(SDK 口径,仅首 token) | 2.814 |

### 在 max_bs=14 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 17.09 |
| 激活 activations | 51.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **75.32** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=14 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=14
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
| TTFT(单请求 prefill) | 4975.369 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 2.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3266.766 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 927.506 ms |
| MFU(Σ sol_math / 每步实测) | 82.63% |
| MBU(Σ sol_mem / 每步实测)  | 23.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 17.09 |
| 激活 activations  | 51.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **75.32** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1296.100 | 32.8% | 2 |
| GEMM | 871.139 | 22.0% | 11 |
| MoE 计算 | 588.736 | 14.9% | 2 |
| Attention | 511.055 | 12.9% | 3 |
| 线性 Attention(GDN/Mamba) | 502.188 | 12.7% | 2 |
| Elementwise / Norm | 184.041 | 4.7% | 7 |
| **合计** | **3953.259** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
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

| 指标 | b300_sxm | ppu_m890l | h20 | ppu_m890p | ppu_m530 | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|
| HBM 容量 | 288 GiB | 96 GiB | 141 GiB | 144 GiB | 64 GiB | ppu_m890l=0.33×, h20=0.49×, ppu_m890p=0.50×, ppu_m530=0.22× |
| HBM 带宽 | 8.0 TB/s | 3.4 TB/s | 4.1 TB/s | 3.4 TB/s | 2.4 TB/s | ppu_m890l=0.42×, h20=0.51×, ppu_m890p=0.42×, ppu_m530=0.30× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 383 TFLOPS | 148 TFLOPS | 415 TFLOPS | 246 TFLOPS | ppu_m890l=0.17×, h20=0.07×, ppu_m890p=0.18×, ppu_m530=0.11× |
| FP8 TFLOPS | 4500 TFLOPS | 766 TFLOPS | 296 TFLOPS | 830 TFLOPS | 491 TFLOPS | ppu_m890l=0.17×, h20=0.07×, ppu_m890p=0.18×, ppu_m530=0.11× |
| FP4 TFLOPS | 13125 TFLOPS | 1532 TFLOPS | — | 1660 TFLOPS | 982 TFLOPS | ppu_m890l=0.12×, h20=—, ppu_m890p=0.13×, ppu_m530=0.07× |
| TDP | 1400 W | 850 W | 400 W | 1000 W | 450 W | ppu_m890l=0.61×, h20=0.29×, ppu_m890p=0.71×, ppu_m530=0.32× |
| SM 架构版本 | 103 | 0 | 90 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 64 | 8 | 64 | 64 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 800 GB/s | 450 GB/s | 800 GB/s | 400 GB/s | ppu_m890l=0.89×, h20=0.50×, ppu_m890p=0.89×, ppu_m530=0.44× |
| 节点间单 GPU 带宽 | 100 GB/s | 800 GB/s | 50 GB/s | 800 GB/s | 400 GB/s | ppu_m890l=8.00×, h20=0.50×, ppu_m890p=8.00×, ppu_m530=4.00× |
| 互联拓扑 | nvswitch | icn_switch | nvswitch | icn_switch | icn_switch | — |
| PCIe 带宽 | 128 GB/s | 128 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | ppu_m890l=1.00×, h20=0.50×, ppu_m890p=1.00×, ppu_m530=1.00× |

## 端到端对比

| 指标 | b300_sxm | ppu_m890l | h20 | ppu_m890p | ppu_m530 | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **16** | **5** | **1** | **5** | **3** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 128 | 320 | 8 | 320 | 192 | — |
| TTFT | 4893.772 ms | 4649.174 ms | 2605.934 ms | 4399.899 ms | 4554.024 ms | ppu_m890l=0.95×, h20=0.53×, ppu_m890p=0.90×, ppu_m530=0.93×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | ppu_m890l=—, h20=—, ppu_m890p=—, ppu_m530=—  (越低越好) |
| tokens/s/gpu | 3.269 | 1.075 | 0.384 | 1.136 | 0.659 | ppu_m890l=0.33×, h20=0.12×, ppu_m890p=0.35×, ppu_m530=0.20×  (越高越好) |
| Σ sol_math(SDK 口径) | 3425.619 ms | 2698.659 ms | 1768.683 ms | 2561.973 ms | 2770.273 ms | ppu_m890l=0.79×, h20=0.52×, ppu_m890p=0.75×, ppu_m530=0.81×  (越低越好) |
| Σ sol_mem(SDK 口径) | 900.784 ms | 662.590 ms | 130.603 ms | 662.590 ms | 563.557 ms | ppu_m890l=0.74×, h20=0.14×, ppu_m890p=0.74×, ppu_m530=0.63×  (越低越好) |
| MFU | 83.58 % | 84.62 % | 95.59 % | 83.93 % | 86.92 % | ppu_m890l=1.01×, h20=1.14×, ppu_m890p=1.00×, ppu_m530=1.04×  (越高越好) |
| MBU | 21.98 % | 20.78 % | 7.06 % | 21.71 % | 17.68 % | ppu_m890l=0.95×, h20=0.32×, ppu_m890p=0.99×, ppu_m530=0.80×  (越高越好) |
| 显存合计 / 容量 | 164.8 / 288 GiB (✅) | 55.8 / 96 GiB (✅) | 20.9 / 141 GiB (✅) | 55.8 / 144 GiB (✅) | 36.4 / 64 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | b300_sxm | ppu_m890l | h20 | ppu_m890p | ppu_m530 |
|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=16  TPOT=4893.77ms  tok/s/gpu=1673984.0 | max_bs=5  TPOT=4649.17ms  tok/s/gpu=4405056.0 | max_bs=1  TPOT=2605.93ms  tok/s/gpu=196480.0 | max_bs=5  TPOT=4399.90ms  tok/s/gpu=4654656.0 | max_bs=3  TPOT=4554.02ms  tok/s/gpu=2698304.0 |

## 大类耗时对比

| 算子大类 | b300_sxm | ppu_m890l | h20 | ppu_m890p | ppu_m530 | 差值(vs b300_sxm) | 比率 |
|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2632.520 ms | 926.014 ms | 329.765 ms | 926.014 ms | 1111.057 ms | -1706.506 ms | 0.35× |
| Attention | 397.682 ms | 730.079 ms | 377.865 ms | 673.784 ms | 683.390 ms | +332.397 ms | 1.84× |
| GEMM | 244.636 ms | 622.327 ms | 625.993 ms | 574.364 ms | 582.606 ms | +377.691 ms | 2.54× |
| 线性 Attention(GDN/Mamba) | 487.714 ms | 358.613 ms | 59.477 ms | 358.613 ms | 304.821 ms | -129.101 ms | 0.74× |
| MoE 计算 | 157.073 ms | 420.526 ms | 435.301 ms | 388.099 ms | 393.632 ms | +263.452 ms | 2.68× |
| Elementwise / Norm | 178.782 ms | 131.458 ms | 21.803 ms | 131.458 ms | 111.739 ms | -47.325 ms | 0.74× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`ppu_m890l` 单卡吞吐(tokens/s/gpu)= **1.1**,`b300_sxm` = **3.3**,后者高 **3.04×**。问:为什么 `ppu_m890l` 吞吐更低?

### 第一步:`ppu_m890l` 的 max batch 受什么限制?

- **TTFT SLO 限制**:在 bs=5 时 TTFT 已 = **4649.17 ms**,逼近 SLO,再加 batch 会超标。  此时显存只占 55.8 / 96 GiB,HBM 还有富余 → **瓶颈不在显存,而在延时**。

### 第二步:在各自 max_bs 上,哪个 stage 占了 `ppu_m890l` 的 TTFT?

| 算子大类 | `ppu_m890l` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 926.014  (29.0%) | 2632.520  (64.2%) |
| Attention | 730.079  (22.9%) | 397.682  (9.7%) |
| GEMM | 622.327  (19.5%) | 244.636  (6.0%) |
| MoE 计算 | 420.526  (13.2%) | 157.073  (3.8%) |
| 线性 Attention(GDN/Mamba) | 358.613  (11.2%) | 487.714  (11.9%) |
| Elementwise / Norm | 131.458  (4.1%) | 178.782  (4.4%) |

### 第三步:根因 —— 哪个硬件轴让 `ppu_m890l` 受限?

- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`ppu_m890l` 耗 **926.01 ms**,占 29%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `ppu_m890l` 此轴 = 4.500e+15,`b300_sxm` = 7.660e+14(差 **0.17×**)。  若 `ppu_m890l` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 5440.03 ms(省 -4514.02 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`ppu_m890l` 耗 **730.08 ms**,占 23%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `ppu_m890l` 此轴 = 4.500e+15,`b300_sxm` = 7.660e+14(差 **0.17×**)。  若 `ppu_m890l` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 4288.98 ms(省 -3558.90 ms),TTFT 放松后 max batch 才能拉大。
- **GEMM**(`ppu_m890l` 耗 **622.33 ms**,占 20%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `ppu_m890l` 此轴 = 4.500e+15,`b300_sxm` = 7.660e+14(差 **0.17×**)。  若 `ppu_m890l` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 3655.97 ms(省 -3033.64 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**16**

### 在 max_bs=16 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4893.772 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1673984.0** |
| prefill tokens/s(单 prefill worker) | 1673984.0 |
| seq/s(请求速率) | 26.156 |
| seq/s/gpu | 3.2690 |
| tokens/s/gpu(SDK 口径,仅首 token) | 3.269 |

### 在 max_bs=16 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.78 |
| KV cache         | 39.06 |
| 激活 activations | 116.80 |
| NCCL / 其他       | 4.20 |
| **合计**          | **164.84** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=16 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=16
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
| TTFT(单请求 prefill) | 4893.772 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 3.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3425.619 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 900.784 ms |
| MFU(Σ sol_math / 每步实测) | 83.58% |
| MBU(Σ sol_mem / 每步实测)  | 21.98% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.78 |
| KV cache          | 39.06 |
| 激活 activations  | 116.80 |
| NCCL / 其他        | 4.20 |
| **合计**           | **164.84** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2632.520 | 64.2% | 2 |
| 线性 Attention(GDN/Mamba) | 487.714 | 11.9% | 2 |
| Attention | 397.682 | 9.7% | 3 |
| GEMM | 244.636 | 6.0% | 11 |
| Elementwise / Norm | 178.782 | 4.4% | 7 |
| MoE 计算 | 157.073 | 3.8% | 2 |
| **合计** | **4098.408** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `4,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4649.174 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **4405056.0** |
| prefill tokens/s(单 prefill worker) | 4405056.0 |
| seq/s(请求速率) | 68.829 |
| seq/s/gpu | 1.0750 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.075 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 12.21 |
| 激活 activations | 36.50 |
| NCCL / 其他       | 4.20 |
| **合计**          | **55.84** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4649.174 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2698.659 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 662.590 ms |
| MFU(Σ sol_math / 每步实测) | 84.62% |
| MBU(Σ sol_mem / 每步实测)  | 20.78% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 12.21 |
| 激活 activations  | 36.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **55.84** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 926.014 | 29.0% | 2 |
| Attention | 730.079 | 22.9% | 3 |
| GEMM | 622.327 | 19.5% | 11 |
| MoE 计算 | 420.526 | 13.2% | 2 |
| 线性 Attention(GDN/Mamba) | 358.613 | 11.2% | 2 |
| Elementwise / Norm | 131.458 | 4.1% | 7 |
| **合计** | **3189.016** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `766,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 2605.934 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **196480.0** |
| prefill tokens/s(单 prefill worker) | 196480.0 |
| seq/s(请求速率) | 3.070 |
| seq/s/gpu | 0.3840 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.384 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.99 |
| KV cache         | 2.44 |
| 激活 activations | 7.30 |
| NCCL / 其他       | 4.20 |
| **合计**          | **20.93** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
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
| TTFT(单请求 prefill) | 2605.934 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1768.683 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 130.603 ms |
| MFU(Σ sol_math / 每步实测) | 95.59% |
| MBU(Σ sol_mem / 每步实测)  | 7.06% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.99 |
| KV cache          | 2.44 |
| 激活 activations  | 7.30 |
| NCCL / 其他        | 4.20 |
| **合计**           | **20.93** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 625.993 | 33.8% | 11 |
| MoE 计算 | 435.301 | 23.5% | 2 |
| Attention | 377.865 | 20.4% | 3 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 329.765 | 17.8% | 2 |
| 线性 Attention(GDN/Mamba) | 59.477 | 3.2% | 2 |
| Elementwise / Norm | 21.803 | 1.2% | 7 |
| **合计** | **1850.204** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4399.899 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **4654656.0** |
| prefill tokens/s(单 prefill worker) | 4654656.0 |
| seq/s(请求速率) | 72.729 |
| seq/s/gpu | 1.1360 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.136 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 12.21 |
| 激活 activations | 36.50 |
| NCCL / 其他       | 4.20 |
| **合计**          | **55.84** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4399.899 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2561.973 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 662.590 ms |
| MFU(Σ sol_math / 每步实测) | 83.93% |
| MBU(Σ sol_mem / 每步实测)  | 21.71% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 12.21 |
| 激活 activations  | 36.50 |
| NCCL / 其他        | 4.20 |
| **合计**           | **55.84** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 926.014 | 30.3% | 2 |
| Attention | 673.784 | 22.1% | 3 |
| GEMM | 574.364 | 18.8% | 11 |
| MoE 计算 | 388.099 | 12.7% | 2 |
| 线性 Attention(GDN/Mamba) | 358.613 | 11.7% | 2 |
| Elementwise / Norm | 131.458 | 4.3% | 7 |
| **合计** | **3052.332** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `830,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `sol` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4554.024 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2698304.0** |
| prefill tokens/s(单 prefill worker) | 2698304.0 |
| seq/s(请求速率) | 42.161 |
| seq/s/gpu | 0.6590 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.659 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 7.32 |
| 激活 activations | 21.90 |
| NCCL / 其他       | 4.20 |
| **合计**          | **36.36** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4554.024 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2770.273 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 563.557 ms |
| MFU(Σ sol_math / 每步实测) | 86.92% |
| MBU(Σ sol_mem / 每步实测)  | 17.68% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 7.32 |
| 激活 activations  | 21.90 |
| NCCL / 其他        | 4.20 |
| **合计**           | **36.36** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1111.057 | 34.9% | 2 |
| Attention | 683.390 | 21.4% | 3 |
| GEMM | 582.606 | 18.3% | 11 |
| MoE 计算 | 393.632 | 12.4% | 2 |
| 线性 Attention(GDN/Mamba) | 304.821 | 9.6% | 2 |
| Elementwise / Norm | 111.739 | 3.5% | 7 |
| **合计** | **3187.245** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `491,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b300_sxm | ppu_m530 | ppu_m890p | ppu_m890l | 对比(vs h20) |
|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 288 GiB | 64 GiB | 144 GiB | 96 GiB | b300_sxm=2.04×, ppu_m530=0.45×, ppu_m890p=1.02×, ppu_m890l=0.68× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 2.4 TB/s | 3.4 TB/s | 3.4 TB/s | b300_sxm=1.95×, ppu_m530=0.59×, ppu_m890p=0.83×, ppu_m890l=0.83× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 246 TFLOPS | 415 TFLOPS | 383 TFLOPS | b300_sxm=15.20×, ppu_m530=1.66×, ppu_m890p=2.80×, ppu_m890l=2.59× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 491 TFLOPS | 830 TFLOPS | 766 TFLOPS | b300_sxm=15.20×, ppu_m530=1.66×, ppu_m890p=2.80×, ppu_m890l=2.59× |
| FP4 TFLOPS | — | 13125 TFLOPS | 982 TFLOPS | 1660 TFLOPS | 1532 TFLOPS | b300_sxm=—, ppu_m530=—, ppu_m890p=—, ppu_m890l=— |
| TDP | 400 W | 1400 W | 450 W | 1000 W | 850 W | b300_sxm=3.50×, ppu_m530=1.12×, ppu_m890p=2.50×, ppu_m890l=2.12× |
| SM 架构版本 | 90 | 103 | 0 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 64 | 64 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 400 GB/s | 800 GB/s | 800 GB/s | b300_sxm=2.00×, ppu_m530=0.89×, ppu_m890p=1.78×, ppu_m890l=1.78× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 400 GB/s | 800 GB/s | 800 GB/s | b300_sxm=2.00×, ppu_m530=8.00×, ppu_m890p=16.00×, ppu_m890l=16.00× |
| 互联拓扑 | nvswitch | nvswitch | icn_switch | icn_switch | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | b300_sxm=2.00×, ppu_m530=2.00×, ppu_m890p=2.00×, ppu_m890l=2.00× |

## 端到端对比

| 指标 | h20 | b300_sxm | ppu_m530 | ppu_m890p | ppu_m890l | 对比(vs h20) |
|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **36** | **64** | **58** | **64** | **64** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 288 | 512 | 3712 | 4096 | 4096 | — |
| TTFT | 4928.016 ms | 1652.711 ms | 4955.460 ms | 3032.299 ms | 3126.762 ms | b300_sxm=0.34×, ppu_m530=1.01×, ppu_m890p=0.62×, ppu_m890l=0.63×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b300_sxm=—, ppu_m530=—, ppu_m890p=—, ppu_m890l=—  (越低越好) |
| tokens/s/gpu | 7.305 | 38.724 | 11.704 | 21.106 | 20.468 | b300_sxm=5.30×, ppu_m530=1.60×, ppu_m890p=2.89×, ppu_m890l=2.80×  (越高越好) |
| Σ sol_math(SDK 口径) | 3181.708 ms | 763.825 ms | 2573.319 ms | 1544.548 ms | 1611.687 ms | b300_sxm=0.24×, ppu_m530=0.81×, ppu_m890p=0.49×, ppu_m890l=0.51×  (越低越好) |
| Σ sol_mem(SDK 口径) | 292.124 ms | 225.806 ms | 681.456 ms | 530.724 ms | 530.724 ms | b300_sxm=0.77×, ppu_m530=2.33×, ppu_m890p=1.82×, ppu_m890l=1.82×  (越低越好) |
| MFU | 66.97 % | 46.81 % | 53.80 % | 52.90 % | 53.63 % | b300_sxm=0.70×, ppu_m530=0.80×, ppu_m890p=0.79×, ppu_m890l=0.80×  (越高越好) |
| MBU | 6.15 % | 13.84 % | 14.25 % | 18.18 % | 17.66 % | b300_sxm=2.25×, ppu_m530=2.32×, ppu_m890p=2.96×, ppu_m890l=2.87×  (越高越好) |
| 显存合计 / 容量 | 33.1 / 141 GiB (✅) | 47.9 / 288 GiB (✅) | 42.4 / 64 GiB (✅) | 46.1 / 144 GiB (✅) | 46.1 / 96 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | b300_sxm | ppu_m530 | ppu_m890p | ppu_m890l |
|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=36  TPOT=4928.02ms  tok/s/gpu=233764.0 | max_bs=64  TPOT=1652.71ms  tok/s/gpu=1239176.0 | max_bs=58  TPOT=4955.46ms  tok/s/gpu=2996292.0 | max_bs=64  TPOT=3032.30ms  tok/s/gpu=5403160.0 | max_bs=64  TPOT=3126.76ms  tok/s/gpu=5239924.0 |

## 大类耗时对比

| 算子大类 | h20 | b300_sxm | ppu_m530 | ppu_m890p | ppu_m890l | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1481.943 ms | 1317.460 ms | 2684.721 ms | 1481.943 ms | 1481.943 ms | -164.483 ms | 0.89× |
| GEMM | 1760.223 ms | 76.583 ms | 879.881 ms | 574.449 ms | 622.413 ms | -1683.640 ms | 0.04× |
| MoE 计算 | 1224.283 ms | 49.085 ms | 594.549 ms | 388.099 ms | 420.526 ms | -1175.198 ms | 0.04× |
| 线性 Attention(GDN/Mamba) | 134.066 ms | 122.149 ms | 368.991 ms | 287.409 ms | 287.409 ms | -11.917 ms | 0.91× |
| Elementwise / Norm | 61.683 ms | 56.232 ms | 169.135 ms | 131.821 ms | 131.821 ms | -5.451 ms | 0.91× |
| Attention | 88.582 ms | 10.376 ms | 86.037 ms | 56.169 ms | 60.860 ms | -78.206 ms | 0.12× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **7.3**,`b300_sxm` = **38.7**,后者高 **5.30×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- **TTFT SLO 限制**:在 bs=36 时 TTFT 已 = **4928.02 ms**,逼近 SLO,再加 batch 会超标。  此时显存只占 33.1 / 141 GiB,HBM 还有富余 → **瓶颈不在显存,而在延时**。

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| GEMM | 1760.223  (37.1%) | 76.583  (4.7%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1481.943  (31.2%) | 1317.460  (80.7%) |
| MoE 计算 | 1224.283  (25.8%) | 49.085  (3.0%) |
| 线性 Attention(GDN/Mamba) | 134.066  (2.8%) | 122.149  (7.5%) |
| Attention | 88.582  (1.9%) | 10.376  (0.6%) |
| Elementwise / Norm | 61.683  (1.3%) | 56.232  (3.4%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **GEMM**(`h20` 耗 **1760.22 ms**,占 37%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 115.78 ms(省 1644.44 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **1481.94 ms**,占 31%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 97.48 ms(省 1384.46 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **1224.28 ms**,占 26%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 80.53 ms(省 1143.75 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**36**

### 在 max_bs=36 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4928.016 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **233764.0** |
| prefill tokens/s(单 prefill worker) | 233764.0 |
| seq/s(请求速率) | 58.441 |
| seq/s/gpu | 7.3050 |
| tokens/s/gpu(SDK 口径,仅首 token) | 7.305 |

### 在 max_bs=36 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.99 |
| KV cache         | 5.49 |
| 激活 activations | 16.42 |
| NCCL / 其他       | 4.20 |
| **合计**          | **33.11** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=36 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=36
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
| TTFT(单请求 prefill) | 4928.016 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 7.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3181.708 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 292.124 ms |
| MFU(Σ sol_math / 每步实测) | 66.97% |
| MBU(Σ sol_mem / 每步实测)  | 6.15% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.99 |
| KV cache          | 5.49 |
| 激活 activations  | 16.42 |
| NCCL / 其他        | 4.20 |
| **合计**           | **33.11** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1760.223 | 37.1% | 11 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1481.943 | 31.2% | 2 |
| MoE 计算 | 1224.283 | 25.8% | 2 |
| 线性 Attention(GDN/Mamba) | 134.066 | 2.8% | 2 |
| Attention | 88.582 | 1.9% | 3 |
| Elementwise / Norm | 61.683 | 1.3% | 7 |
| **合计** | **4750.780** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.786873` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_norm/EMPIRICAL` | `0.796677` | `final = sol_time / scale` |
| `query_gemm/context_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_ffn_norm/EMPIRICAL` | `0.796677` | `final = sol_time / scale` |
| `query_gemm/context_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_shared_relu2/EMPIRICAL` | `0.774169` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_attn_norm/EMPIRICAL` | `0.796677` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000748567` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_ffn_norm/EMPIRICAL` | `0.796677` | `final = sol_time / scale` |
| `query_gemm/context_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_shared_relu2/EMPIRICAL` | `0.774169` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 1652.711 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1239176.0** |
| prefill tokens/s(单 prefill worker) | 1239176.0 |
| seq/s(请求速率) | 309.794 |
| seq/s/gpu | 38.7240 |
| tokens/s/gpu(SDK 口径,仅首 token) | 38.724 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.78 |
| KV cache         | 9.77 |
| 激活 activations | 29.20 |
| NCCL / 其他       | 4.20 |
| **合计**          | **47.95** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1, BS=64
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
| TTFT(单请求 prefill) | 1652.711 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 38.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 763.825 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 225.806 ms |
| MFU(Σ sol_math / 每步实测) | 46.81% |
| MBU(Σ sol_mem / 每步实测)  | 13.84% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.78 |
| KV cache          | 9.77 |
| 激活 activations  | 29.20 |
| NCCL / 其他        | 4.20 |
| **合计**           | **47.95** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1317.460 | 80.7% | 2 |
| 线性 Attention(GDN/Mamba) | 122.149 | 7.5% | 2 |
| GEMM | 76.583 | 4.7% | 11 |
| Elementwise / Norm | 56.232 | 3.4% | 7 |
| MoE 计算 | 49.085 | 3.0% | 2 |
| Attention | 10.376 | 0.6% | 3 |
| **合计** | **1631.886** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `4,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.785615` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_norm/EMPIRICAL` | `0.796355` | `final = sol_time / scale` |
| `query_gemm/context_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_ffn_norm/EMPIRICAL` | `0.796355` | `final = sol_time / scale` |
| `query_gemm/context_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_shared_relu2/EMPIRICAL` | `0.771738` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_attn_norm/EMPIRICAL` | `0.796355` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000383816` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_ffn_norm/EMPIRICAL` | `0.796355` | `final = sol_time / scale` |
| `query_gemm/context_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_shared_relu2/EMPIRICAL` | `0.771738` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**58**

### 在 max_bs=58 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4955.460 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2996292.0** |
| prefill tokens/s(单 prefill worker) | 2996292.0 |
| seq/s(请求速率) | 749.073 |
| seq/s/gpu | 11.7040 |
| tokens/s/gpu(SDK 口径,仅首 token) | 11.704 |

### 在 max_bs=58 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 8.85 |
| 激活 activations | 26.46 |
| NCCL / 其他       | 4.20 |
| **合计**          | **42.45** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=58 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=58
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
| TTFT(单请求 prefill) | 4955.460 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 11.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2573.319 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 681.456 ms |
| MFU(Σ sol_math / 每步实测) | 53.80% |
| MBU(Σ sol_mem / 每步实测)  | 14.25% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 8.85 |
| 激活 activations  | 26.46 |
| NCCL / 其他        | 4.20 |
| **合计**           | **42.45** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2684.721 | 56.1% | 2 |
| GEMM | 879.881 | 18.4% | 11 |
| MoE 计算 | 594.549 | 12.4% | 2 |
| 线性 Attention(GDN/Mamba) | 368.991 | 7.7% | 2 |
| Elementwise / Norm | 169.135 | 3.5% | 7 |
| Attention | 86.037 | 1.8% | 3 |
| **合计** | **4783.314** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `491,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.79518` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_norm/EMPIRICAL` | `0.79879` | `final = sol_time / scale` |
| `query_gemm/context_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_ffn_norm/EMPIRICAL` | `0.79879` | `final = sol_time / scale` |
| `query_gemm/context_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_shared_relu2/EMPIRICAL` | `0.790418` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_attn_norm/EMPIRICAL` | `0.79879` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00127796` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_ffn_norm/EMPIRICAL` | `0.79879` | `final = sol_time / scale` |
| `query_gemm/context_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_shared_relu2/EMPIRICAL` | `0.790418` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3032.299 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **5403160.0** |
| prefill tokens/s(单 prefill worker) | 5403160.0 |
| seq/s(请求速率) | 1350.790 |
| seq/s/gpu | 21.1060 |
| tokens/s/gpu(SDK 口径,仅首 token) | 21.106 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 9.77 |
| 激活 activations | 29.20 |
| NCCL / 其他       | 4.20 |
| **合计**          | **46.10** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=64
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
| TTFT(单请求 prefill) | 3032.299 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 21.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1544.548 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 530.724 ms |
| MFU(Σ sol_math / 每步实测) | 52.90% |
| MBU(Σ sol_mem / 每步实测)  | 18.18% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 9.77 |
| 激活 activations  | 29.20 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.10** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1481.943 | 50.8% | 2 |
| GEMM | 574.449 | 19.7% | 11 |
| MoE 计算 | 388.099 | 13.3% | 2 |
| 线性 Attention(GDN/Mamba) | 287.409 | 9.8% | 2 |
| Elementwise / Norm | 131.821 | 4.5% | 7 |
| Attention | 56.169 | 1.9% | 3 |
| **合计** | **2919.889** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `830,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793822` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_norm/EMPIRICAL` | `0.798447` | `final = sol_time / scale` |
| `query_gemm/context_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_ffn_norm/EMPIRICAL` | `0.798447` | `final = sol_time / scale` |
| `query_gemm/context_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_shared_relu2/EMPIRICAL` | `0.78774` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_attn_norm/EMPIRICAL` | `0.798447` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00090251` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_ffn_norm/EMPIRICAL` | `0.798447` | `final = sol_time / scale` |
| `query_gemm/context_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_shared_relu2/EMPIRICAL` | `0.78774` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=4000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**64**

### 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3126.762 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **5239924.0** |
| prefill tokens/s(单 prefill worker) | 5239924.0 |
| seq/s(请求速率) | 1309.981 |
| seq/s/gpu | 20.4680 |
| tokens/s/gpu(SDK 口径,仅首 token) | 20.468 |

### 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 9.77 |
| 激活 activations | 29.20 |
| NCCL / 其他       | 4.20 |
| **合计**          | **46.10** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=1, BS=64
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
| TTFT(单请求 prefill) | 3126.762 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 20.5 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1611.687 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 530.724 ms |
| MFU(Σ sol_math / 每步实测) | 53.63% |
| MBU(Σ sol_mem / 每步实测)  | 17.66% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 9.77 |
| 激活 activations  | 29.20 |
| NCCL / 其他        | 4.20 |
| **合计**           | **46.10** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1481.943 | 49.3% | 2 |
| GEMM | 622.413 | 20.7% | 11 |
| MoE 计算 | 420.526 | 14.0% | 2 |
| 线性 Attention(GDN/Mamba) | 287.409 | 9.6% | 2 |
| Elementwise / Norm | 131.821 | 4.4% | 7 |
| Attention | 60.860 | 2.0% | 3 |
| **合计** | **3004.970** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `766,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793822` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_norm/EMPIRICAL` | `0.798447` | `final = sol_time / scale` |
| `query_gemm/context_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_ffn_norm/EMPIRICAL` | `0.798447` | `final = sol_time / scale` |
| `query_gemm/context_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_shared_relu2/EMPIRICAL` | `0.78774` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_attn_norm/EMPIRICAL` | `0.798447` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00090251` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_ffn_norm/EMPIRICAL` | `0.798447` | `final = sol_time / scale` |
| `query_gemm/context_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_shared_relu2/EMPIRICAL` | `0.78774` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b300_sxm | ppu_m530 | ppu_m890l | ppu_m890p | 对比(vs h20) |
|---|---|---|---|---|---|---|
| HBM 容量 | 141 GiB | 288 GiB | 64 GiB | 96 GiB | 144 GiB | b300_sxm=2.04×, ppu_m530=0.45×, ppu_m890l=0.68×, ppu_m890p=1.02× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | 2.4 TB/s | 3.4 TB/s | 3.4 TB/s | b300_sxm=1.95×, ppu_m530=0.59×, ppu_m890l=0.83×, ppu_m890p=0.83× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | 246 TFLOPS | 383 TFLOPS | 415 TFLOPS | b300_sxm=15.20×, ppu_m530=1.66×, ppu_m890l=2.59×, ppu_m890p=2.80× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | 491 TFLOPS | 766 TFLOPS | 830 TFLOPS | b300_sxm=15.20×, ppu_m530=1.66×, ppu_m890l=2.59×, ppu_m890p=2.80× |
| FP4 TFLOPS | — | 13125 TFLOPS | 982 TFLOPS | 1532 TFLOPS | 1660 TFLOPS | b300_sxm=—, ppu_m530=—, ppu_m890l=—, ppu_m890p=— |
| TDP | 400 W | 1400 W | 450 W | 850 W | 1000 W | b300_sxm=3.50×, ppu_m530=1.12×, ppu_m890l=2.12×, ppu_m890p=2.50× |
| SM 架构版本 | 90 | 103 | 0 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 64 | 64 | 64 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | 400 GB/s | 800 GB/s | 800 GB/s | b300_sxm=2.00×, ppu_m530=0.89×, ppu_m890l=1.78×, ppu_m890p=1.78× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | 400 GB/s | 800 GB/s | 800 GB/s | b300_sxm=2.00×, ppu_m530=8.00×, ppu_m890l=16.00×, ppu_m890p=16.00× |
| 互联拓扑 | nvswitch | nvswitch | icn_switch | icn_switch | icn_switch | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | b300_sxm=2.00×, ppu_m530=2.00×, ppu_m890l=2.00×, ppu_m890p=2.00× |

## 端到端对比

| 指标 | h20 | b300_sxm | ppu_m530 | ppu_m890l | ppu_m890p | 对比(vs h20) |
|---|---|---|---|---|---|---|
| 量化预设(preset) | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **3** | **21** | **5** | **9** | **9** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 24 | 168 | 320 | 576 | 576 | — |
| TTFT | 4525.875 ms | 4905.064 ms | 4663.733 ms | 4954.131 ms | 4737.028 ms | b300_sxm=1.08×, ppu_m530=1.03×, ppu_m890l=1.09×, ppu_m890p=1.05×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | b300_sxm=—, ppu_m530=—, ppu_m890l=—, ppu_m890p=—  (越低越好) |
| tokens/s/gpu | 0.663 | 4.281 | 1.072 | 1.817 | 1.900 | b300_sxm=6.46×, ppu_m530=1.62×, ppu_m890l=2.74×, ppu_m890p=2.87×  (越高越好) |
| Σ sol_math(SDK 口径) | 2369.235 ms | 2117.853 ms | 2023.959 ms | 2100.350 ms | 2002.664 ms | b300_sxm=0.89×, ppu_m530=0.85×, ppu_m890l=0.89×, ppu_m890p=0.85×  (越低越好) |
| Σ sol_mem(SDK 口径) | 195.137 ms | 591.399 ms | 469.845 ms | 596.478 ms | 596.478 ms | b300_sxm=3.03×, ppu_m530=2.41×, ppu_m890l=3.06×, ppu_m890p=3.06×  (越低越好) |
| MFU | 66.16 % | 47.38 % | 54.49 % | 54.43 % | 53.74 % | b300_sxm=0.72×, ppu_m530=0.82×, ppu_m890l=0.82×, ppu_m890p=0.81×  (越高越好) |
| MBU | 5.45 % | 13.23 % | 12.65 % | 15.46 % | 16.01 % | b300_sxm=2.43×, ppu_m530=2.32×, ppu_m890l=2.84×, ppu_m890p=2.94×  (越高越好) |
| 显存合计 / 容量 | 25.8 / 141 GiB (✅) | 111.3 / 288 GiB (✅) | 31.5 / 64 GiB (✅) | 51.0 / 96 GiB (✅) | 51.0 / 144 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | b300_sxm | ppu_m530 | ppu_m890l | ppu_m890p |
|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=3  TPOT=4525.88ms  tok/s/gpu=169696.0 | max_bs=21  TPOT=4905.06ms  tok/s/gpu=1096000.0 | max_bs=5  TPOT=4663.73ms  tok/s/gpu=2195680.0 | max_bs=9  TPOT=4954.13ms  tok/s/gpu=3720544.0 | max_bs=9  TPOT=4737.03ms  tok/s/gpu=3891040.0 |

## 大类耗时对比

| 算子大类 | h20 | b300_sxm | ppu_m530 | ppu_m890l | ppu_m890p | 差值(vs h20) | 比率 |
|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 988.495 ms | 3455.733 ms | 1852.028 ms | 1666.985 ms | 1666.985 ms | +2467.238 ms | 3.50× |
| GEMM | 1173.582 ms | 200.738 ms | 606.970 ms | 700.156 ms | 646.197 ms | -972.844 ms | 0.17× |
| MoE 计算 | 816.189 ms | 128.849 ms | 410.034 ms | 473.091 ms | 436.612 ms | -687.340 ms | 0.16× |
| Attention | 472.352 ms | 217.502 ms | 474.596 ms | 547.579 ms | 505.358 ms | -254.849 ms | 0.46× |
| 线性 Attention(GDN/Mamba) | 89.239 ms | 320.145 ms | 254.083 ms | 322.835 ms | 322.835 ms | +230.906 ms | 3.59× |
| Elementwise / Norm | 41.243 ms | 147.020 ms | 116.758 ms | 148.253 ms | 148.253 ms | +105.777 ms | 3.56× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.7**,`b300_sxm` = **4.3**,后者高 **6.46×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- 没有触发 OOM 也没有触发 SLO,max batch 撞到搜索上界。

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| GEMM | 1173.582  (32.8%) | 200.738  (4.5%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 988.495  (27.6%) | 3455.733  (77.3%) |
| MoE 计算 | 816.189  (22.8%) | 128.849  (2.9%) |
| Attention | 472.352  (13.2%) | 217.502  (4.9%) |
| 线性 Attention(GDN/Mamba) | 89.239  (2.5%) | 320.145  (7.2%) |
| Elementwise / Norm | 41.243  (1.2%) | 147.020  (3.3%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **GEMM**(`h20` 耗 **1173.58 ms**,占 33%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 77.20 ms(省 1096.39 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **988.50 ms**,占 28%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 65.02 ms(省 923.47 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 计算**(`h20` 耗 **816.19 ms**,占 23%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b300_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 53.69 ms(省 762.50 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4525.875 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **169696.0** |
| prefill tokens/s(单 prefill worker) | 169696.0 |
| seq/s(请求速率) | 5.303 |
| seq/s/gpu | 0.6630 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.663 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.99 |
| KV cache         | 3.66 |
| 激活 activations | 10.95 |
| NCCL / 其他       | 4.20 |
| **合计**          | **25.80** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4525.875 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2369.235 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 195.137 ms |
| MFU(Σ sol_math / 每步实测) | 66.16% |
| MBU(Σ sol_mem / 每步实测)  | 5.45% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.99 |
| KV cache          | 3.66 |
| 激活 activations  | 10.95 |
| NCCL / 其他        | 4.20 |
| **合计**           | **25.80** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 1173.582 | 32.8% | 11 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 988.495 | 27.6% | 2 |
| MoE 计算 | 816.189 | 22.8% | 2 |
| Attention | 472.352 | 13.2% | 3 |
| 线性 Attention(GDN/Mamba) | 89.239 | 2.5% | 2 |
| Elementwise / Norm | 41.243 | 1.2% | 7 |
| **合计** | **3581.100** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.780469` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_norm/EMPIRICAL` | `0.795026` | `final = sol_time / scale` |
| `query_gemm/context_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_ffn_norm/EMPIRICAL` | `0.795026` | `final = sol_time / scale` |
| `query_gemm/context_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_shared_relu2/EMPIRICAL` | `0.761869` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_attn_norm/EMPIRICAL` | `0.795026` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000748567` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_ffn_norm/EMPIRICAL` | `0.795026` | `final = sol_time / scale` |
| `query_gemm/context_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_shared_relu2/EMPIRICAL` | `0.761869` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**21**

### 在 max_bs=21 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4905.064 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1096000.0** |
| prefill tokens/s(单 prefill worker) | 1096000.0 |
| seq/s(请求速率) | 34.250 |
| seq/s/gpu | 4.2810 |
| tokens/s/gpu(SDK 口径,仅首 token) | 4.281 |

### 在 max_bs=21 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.78 |
| KV cache         | 25.64 |
| 激活 activations | 76.65 |
| NCCL / 其他       | 4.20 |
| **合计**          | **111.26** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=21 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=32000, OSL=1, BS=21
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
| TTFT(单请求 prefill) | 4905.064 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 4.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2117.853 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 591.399 ms |
| MFU(Σ sol_math / 每步实测) | 47.38% |
| MBU(Σ sol_mem / 每步实测)  | 13.23% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.78 |
| KV cache          | 25.64 |
| 激活 activations  | 76.65 |
| NCCL / 其他        | 4.20 |
| **合计**           | **111.26** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3455.733 | 77.3% | 2 |
| 线性 Attention(GDN/Mamba) | 320.145 | 7.2% | 2 |
| Attention | 217.502 | 4.9% | 3 |
| GEMM | 200.738 | 4.5% | 11 |
| Elementwise / Norm | 147.020 | 3.3% | 7 |
| MoE 计算 | 128.849 | 2.9% | 2 |
| **合计** | **4469.988** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `4,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.794458` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_norm/EMPIRICAL` | `0.798607` | `final = sol_time / scale` |
| `query_gemm/context_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_ffn_norm/EMPIRICAL` | `0.798607` | `final = sol_time / scale` |
| `query_gemm/context_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_shared_relu2/EMPIRICAL` | `0.788993` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_attn_norm/EMPIRICAL` | `0.798607` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000383816` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_ffn_norm/EMPIRICAL` | `0.798607` | `final = sol_time / scale` |
| `query_gemm/context_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_shared_relu2/EMPIRICAL` | `0.788993` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**5**

### 在 max_bs=5 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4663.733 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2195680.0** |
| prefill tokens/s(单 prefill worker) | 2195680.0 |
| seq/s(请求速率) | 68.615 |
| seq/s/gpu | 1.0720 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.072 |

### 在 max_bs=5 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 6.10 |
| 激活 activations | 18.25 |
| NCCL / 其他       | 4.20 |
| **合计**          | **31.49** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=5 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=5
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
| TTFT(单请求 prefill) | 4663.733 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2023.959 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 469.845 ms |
| MFU(Σ sol_math / 每步实测) | 54.49% |
| MBU(Σ sol_mem / 每步实测)  | 12.65% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 6.10 |
| 激活 activations  | 18.25 |
| NCCL / 其他        | 4.20 |
| **合计**           | **31.49** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1852.028 | 49.9% | 2 |
| GEMM | 606.970 | 16.3% | 11 |
| Attention | 474.596 | 12.8% | 3 |
| MoE 计算 | 410.034 | 11.0% | 2 |
| 线性 Attention(GDN/Mamba) | 254.083 | 6.8% | 2 |
| Elementwise / Norm | 116.758 | 3.1% | 7 |
| **合计** | **3714.469** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `491,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.79303` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_norm/EMPIRICAL` | `0.798246` | `final = sol_time / scale` |
| `query_gemm/context_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_ffn_norm/EMPIRICAL` | `0.798246` | `final = sol_time / scale` |
| `query_gemm/context_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_shared_relu2/EMPIRICAL` | `0.78618` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_attn_norm/EMPIRICAL` | `0.798246` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00127796` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_ffn_norm/EMPIRICAL` | `0.798246` | `final = sol_time / scale` |
| `query_gemm/context_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_shared_relu2/EMPIRICAL` | `0.78618` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4954.131 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **3720544.0** |
| prefill tokens/s(单 prefill worker) | 3720544.0 |
| seq/s(请求速率) | 116.267 |
| seq/s/gpu | 1.8170 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.817 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 10.99 |
| 激活 activations | 32.85 |
| NCCL / 其他       | 4.20 |
| **合计**          | **50.97** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=9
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
| TTFT(单请求 prefill) | 4954.131 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.8 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2100.350 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 596.478 ms |
| MFU(Σ sol_math / 每步实测) | 54.43% |
| MBU(Σ sol_mem / 每步实测)  | 15.46% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 10.99 |
| 激活 activations  | 32.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **50.97** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1666.985 | 43.2% | 2 |
| GEMM | 700.156 | 18.1% | 11 |
| Attention | 547.579 | 14.2% | 3 |
| MoE 计算 | 473.091 | 12.3% | 2 |
| 线性 Attention(GDN/Mamba) | 322.835 | 8.4% | 2 |
| Elementwise / Norm | 148.253 | 3.8% | 7 |
| **合计** | **3858.900** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `766,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.794504` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_norm/EMPIRICAL` | `0.798619` | `final = sol_time / scale` |
| `query_gemm/context_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_ffn_norm/EMPIRICAL` | `0.798619` | `final = sol_time / scale` |
| `query_gemm/context_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_shared_relu2/EMPIRICAL` | `0.789083` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_attn_norm/EMPIRICAL` | `0.798619` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00090251` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_ffn_norm/EMPIRICAL` | `0.798619` | `final = sol_time / scale` |
| `query_gemm/context_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_shared_relu2/EMPIRICAL` | `0.789083` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=32000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4737.028 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **3891040.0** |
| prefill tokens/s(单 prefill worker) | 3891040.0 |
| seq/s(请求速率) | 121.595 |
| seq/s/gpu | 1.9000 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.900 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 10.99 |
| 激活 activations | 32.85 |
| NCCL / 其他       | 4.20 |
| **合计**          | **50.97** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=32000, OSL=1, BS=9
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
| TTFT(单请求 prefill) | 4737.028 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 2002.664 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 596.478 ms |
| MFU(Σ sol_math / 每步实测) | 53.74% |
| MBU(Σ sol_mem / 每步实测)  | 16.01% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 10.99 |
| 激活 activations  | 32.85 |
| NCCL / 其他        | 4.20 |
| **合计**           | **50.97** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1666.985 | 44.7% | 2 |
| GEMM | 646.197 | 17.3% | 11 |
| Attention | 505.358 | 13.6% | 3 |
| MoE 计算 | 436.612 | 11.7% | 2 |
| 线性 Attention(GDN/Mamba) | 322.835 | 8.7% | 2 |
| Elementwise / Norm | 148.253 | 4.0% | 7 |
| **合计** | **3726.240** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `830,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.794504` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_norm/EMPIRICAL` | `0.798619` | `final = sol_time / scale` |
| `query_gemm/context_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_ffn_norm/EMPIRICAL` | `0.798619` | `final = sol_time / scale` |
| `query_gemm/context_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_shared_relu2/EMPIRICAL` | `0.789083` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_attn_norm/EMPIRICAL` | `0.798619` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00090251` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_ffn_norm/EMPIRICAL` | `0.798619` | `final = sol_time / scale` |
| `query_gemm/context_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_shared_relu2/EMPIRICAL` | `0.789083` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

# 系统对比总览

## 硬件规格对比

| 指标 | b300_sxm | h20 | ppu_m890p | ppu_m530 | ppu_m890l | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|
| HBM 容量 | 288 GiB | 141 GiB | 144 GiB | 64 GiB | 96 GiB | h20=0.49×, ppu_m890p=0.50×, ppu_m530=0.22×, ppu_m890l=0.33× |
| HBM 带宽 | 8.0 TB/s | 4.1 TB/s | 3.4 TB/s | 2.4 TB/s | 3.4 TB/s | h20=0.51×, ppu_m890p=0.42×, ppu_m530=0.30×, ppu_m890l=0.42× |
| BF16/FP16 TFLOPS | 2250 TFLOPS | 148 TFLOPS | 415 TFLOPS | 246 TFLOPS | 383 TFLOPS | h20=0.07×, ppu_m890p=0.18×, ppu_m530=0.11×, ppu_m890l=0.17× |
| FP8 TFLOPS | 4500 TFLOPS | 296 TFLOPS | 830 TFLOPS | 491 TFLOPS | 766 TFLOPS | h20=0.07×, ppu_m890p=0.18×, ppu_m530=0.11×, ppu_m890l=0.17× |
| FP4 TFLOPS | 13125 TFLOPS | — | 1660 TFLOPS | 982 TFLOPS | 1532 TFLOPS | h20=—, ppu_m890p=0.13×, ppu_m530=0.07×, ppu_m890l=0.12× |
| TDP | 1400 W | 400 W | 1000 W | 450 W | 850 W | h20=0.29×, ppu_m890p=0.71×, ppu_m530=0.32×, ppu_m890l=0.61× |
| SM 架构版本 | 103 | 90 | 0 | 0 | 0 | — |
| 每节点 GPU 数 | 8 | 8 | 64 | 64 | 64 | — |
| 节点内单 GPU 带宽 | 900 GB/s | 450 GB/s | 800 GB/s | 400 GB/s | 800 GB/s | h20=0.50×, ppu_m890p=0.89×, ppu_m530=0.44×, ppu_m890l=0.89× |
| 节点间单 GPU 带宽 | 100 GB/s | 50 GB/s | 800 GB/s | 400 GB/s | 800 GB/s | h20=0.50×, ppu_m890p=8.00×, ppu_m530=4.00×, ppu_m890l=8.00× |
| 互联拓扑 | nvswitch | nvswitch | icn_switch | icn_switch | icn_switch | — |
| PCIe 带宽 | 128 GB/s | 64 GB/s | 128 GB/s | 128 GB/s | 128 GB/s | h20=0.50×, ppu_m890p=1.00×, ppu_m530=1.00×, ppu_m890l=1.00× |

## 端到端对比

| 指标 | b300_sxm | h20 | ppu_m890p | ppu_m530 | ppu_m890l | 对比(vs b300_sxm) |
|---|---|---|---|---|---|---|
| 量化预设(preset) | `nvfp4` | `fp8` | `nvfp4` | `nvfp4` | `nvfp4` | ⚠️ 不同 preset(`--quant best`?),hw 差异和量化差异会叠加 |
| **local batch(per-DP)** | **9** | **1** | **3** | **2** | **3** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 72 | 8 | 192 | 128 | 192 | — |
| TTFT | 4763.834 ms | 3962.699 ms | 4169.461 ms | 4870.441 ms | 4398.639 ms | h20=0.83×, ppu_m890p=0.88×, ppu_m530=1.02×, ppu_m890l=0.92×  (越低越好) |
| TPOT(此处 osl=1 无意义) | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | 0.000 ms | h20=—, ppu_m890p=—, ppu_m530=—, ppu_m890l=—  (越低越好) |
| tokens/s/gpu | 1.889 | 0.252 | 0.720 | 0.411 | 0.682 | h20=0.13×, ppu_m890p=0.38×, ppu_m530=0.22×, ppu_m890l=0.36×  (越高越好) |
| Σ sol_math(SDK 口径) | 1927.261 ms | 1768.683 ms | 1537.504 ms | 1847.115 ms | 1619.516 ms | h20=0.92×, ppu_m890p=0.80×, ppu_m530=0.96×, ppu_m890l=0.84×  (越低越好) |
| Σ sol_mem(SDK 口径) | 506.916 ms | 130.603 ms | 397.805 ms | 376.001 ms | 397.805 ms | h20=0.26×, ppu_m890p=0.78×, ppu_m530=0.74×, ppu_m890l=0.78×  (越低越好) |
| MFU | 47.96 % | 65.43 % | 54.49 % | 55.11 % | 55.12 % | h20=1.36×, ppu_m890p=1.14×, ppu_m530=1.15×, ppu_m890l=1.15×  (越高越好) |
| MBU | 12.62 % | 4.83 % | 14.10 % | 11.22 % | 13.54 % | h20=0.38×, ppu_m890p=1.12×, ppu_m530=0.89×, ppu_m890l=1.07×  (越高越好) |
| 显存合计 / 容量 | 96.7 / 288 GiB (✅) | 20.9 / 141 GiB (✅) | 36.4 / 144 GiB (✅) | 26.6 / 64 GiB (✅) | 36.4 / 96 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | b300_sxm | h20 | ppu_m890p | ppu_m530 | ppu_m890l |
|---|---|---|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=9  TPOT=4763.83ms  tok/s/gpu=967296.0 | max_bs=1  TPOT=3962.70ms  tok/s/gpu=129216.0 | max_bs=3  TPOT=4169.46ms  tok/s/gpu=2947136.0 | max_bs=2  TPOT=4870.44ms  tok/s/gpu=1681984.0 | max_bs=3  TPOT=4398.64ms  tok/s/gpu=2793600.0 |

## 大类耗时对比

| 算子大类 | b300_sxm | h20 | ppu_m890p | ppu_m530 | ppu_m890l | 差值(vs b300_sxm) | 比率 |
|---|---|---|---|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2962.285 ms | 659.530 ms | 1111.857 ms | 1481.943 ms | 1111.857 ms | -2302.755 ms | 0.22× |
| GEMM | 172.086 ms | 782.491 ms | 430.922 ms | 485.681 ms | 466.895 ms | +610.406 ms | 4.55× |
| Attention | 372.847 ms | 629.795 ms | 673.804 ms | 759.342 ms | 730.099 ms | +256.948 ms | 1.69× |
| MoE 计算 | 110.442 ms | 544.126 ms | 291.075 ms | 328.027 ms | 315.394 ms | +433.684 ms | 4.93× |
| 线性 Attention(GDN/Mamba) | 274.339 ms | 59.477 ms | 215.168 ms | 203.214 ms | 215.168 ms | -214.862 ms | 0.22× |
| Elementwise / Norm | 126.069 ms | 27.616 ms | 98.956 ms | 93.479 ms | 98.956 ms | -98.453 ms | 0.22× |

## 瓶颈与根因

**问题**:在 TTFT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **0.3**,`b300_sxm` = **1.9**,后者高 **7.50×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- 没有触发 OOM 也没有触发 SLO,max batch 撞到搜索上界。

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TTFT?

| 算子大类 | `h20` ms(占比) | `b300_sxm` ms(占比) |
|---|---|---|
| GEMM | 782.491  (28.9%) | 172.086  (4.3%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 659.530  (24.4%) | 2962.285  (73.7%) |
| Attention | 629.795  (23.3%) | 372.847  (9.3%) |
| MoE 计算 | 544.126  (20.1%) | 110.442  (2.7%) |
| 线性 Attention(GDN/Mamba) | 59.477  (2.2%) | 274.339  (6.8%) |
| Elementwise / Norm | 27.616  (1.0%) | 126.069  (3.1%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **GEMM**(`h20` 耗 **782.49 ms**,占 29%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b300_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 11895.98 ms(省 -11113.49 ms),TTFT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **659.53 ms**,占 24%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b300_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 10026.64 ms(省 -9367.11 ms),TTFT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **629.80 ms**,占 23%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 4.500e+15,`b300_sxm` = 2.960e+14(差 **0.07×**)。  若 `h20` 拥有 `b300_sxm` 的 tc_flops,这段延时会降到 ≈ 9574.59 ms(省 -8944.80 ms),TTFT 放松后 max batch 才能拉大。


# 系统 `b300_sxm` 详细拆解

## TTFT SLO 扫描:`b300_sxm` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**9**

### 在 max_bs=9 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4763.834 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **967296.0** |
| prefill tokens/s(单 prefill worker) | 967296.0 |
| seq/s(请求速率) | 15.114 |
| seq/s/gpu | 1.8890 |
| tokens/s/gpu(SDK 口径,仅首 token) | 1.889 |

### 在 max_bs=9 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 4.78 |
| KV cache         | 21.97 |
| 激活 activations | 65.70 |
| NCCL / 其他       | 4.20 |
| **合计**          | **96.65** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=9 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=1, BS=9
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
| TTFT(单请求 prefill) | 4763.834 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 1.9 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1927.261 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 506.916 ms |
| MFU(Σ sol_math / 每步实测) | 47.96% |
| MBU(Σ sol_mem / 每步实测)  | 12.62% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 4.78 |
| KV cache          | 21.97 |
| 激活 activations  | 65.70 |
| NCCL / 其他        | 4.20 |
| **合计**           | **96.65** / 288.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 2962.285 | 73.7% | 2 |
| Attention | 372.847 | 9.3% | 3 |
| 线性 Attention(GDN/Mamba) | 274.339 | 6.8% | 2 |
| GEMM | 172.086 | 4.3% | 11 |
| Elementwise / Norm | 126.069 | 3.1% | 7 |
| MoE 计算 | 110.442 | 2.7% | 2 |
| **合计** | **4018.068** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `4,500,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.793542` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_norm/EMPIRICAL` | `0.798376` | `final = sol_time / scale` |
| `query_gemm/context_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_ffn_norm/EMPIRICAL` | `0.798376` | `final = sol_time / scale` |
| `query_gemm/context_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_shared_relu2/EMPIRICAL` | `0.787188` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_attn_norm/EMPIRICAL` | `0.798376` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000383816` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_ffn_norm/EMPIRICAL` | `0.798376` | `final = sol_time / scale` |
| `query_gemm/context_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_shared_relu2/EMPIRICAL` | `0.787188` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `h20` 详细拆解

## TTFT SLO 扫描:`h20` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**1**

### 在 max_bs=1 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 3962.699 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **129216.0** |
| prefill tokens/s(单 prefill worker) | 129216.0 |
| seq/s(请求速率) | 2.019 |
| seq/s/gpu | 0.2520 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.252 |

### 在 max_bs=1 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 6.99 |
| KV cache         | 2.44 |
| 激活 activations | 7.30 |
| NCCL / 其他       | 4.20 |
| **合计**          | **20.93** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=1 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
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
| TTFT(单请求 prefill) | 3962.699 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.3 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1768.683 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 130.603 ms |
| MFU(Σ sol_math / 每步实测) | 65.43% |
| MBU(Σ sol_mem / 每步实测)  | 4.83% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 6.99 |
| KV cache          | 2.44 |
| 激活 activations  | 7.30 |
| NCCL / 其他        | 4.20 |
| **合计**           | **20.93** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| GEMM | 782.491 | 28.9% | 11 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 659.530 | 24.4% | 2 |
| Attention | 629.795 | 23.3% | 3 |
| MoE 计算 | 544.126 | 20.1% | 2 |
| 线性 Attention(GDN/Mamba) | 59.477 | 2.2% | 2 |
| Elementwise / Norm | 27.616 | 1.0% | 7 |
| **合计** | **2703.036** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `8` |
| `n_per_rack` | `8` |
| `domain_size` | `8` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.771057` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_norm/EMPIRICAL` | `0.792562` | `final = sol_time / scale` |
| `query_gemm/context_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_ffn_norm/EMPIRICAL` | `0.792562` | `final = sol_time / scale` |
| `query_gemm/context_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_shared_relu2/EMPIRICAL` | `0.744135` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_attn_norm/EMPIRICAL` | `0.792562` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.000748567` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_ffn_norm/EMPIRICAL` | `0.792562` | `final = sol_time / scale` |
| `query_gemm/context_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_shared_relu2/EMPIRICAL` | `0.744135` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890p` 详细拆解

## TTFT SLO 扫描:`ppu_m890p` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4169.461 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2947136.0** |
| prefill tokens/s(单 prefill worker) | 2947136.0 |
| seq/s(请求速率) | 46.049 |
| seq/s/gpu | 0.7200 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.720 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 7.32 |
| 激活 activations | 21.90 |
| NCCL / 其他       | 4.20 |
| **合计**          | **36.36** / 144.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890p`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4169.461 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1537.504 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 397.805 ms |
| MFU(Σ sol_math / 每步实测) | 54.49% |
| MBU(Σ sol_mem / 每步实测)  | 14.10% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 7.32 |
| 激活 activations  | 21.90 |
| NCCL / 其他        | 4.20 |
| **合计**           | **36.36** / 144.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1111.857 | 39.4% | 2 |
| Attention | 673.804 | 23.9% | 3 |
| GEMM | 430.922 | 15.3% | 11 |
| MoE 计算 | 291.075 | 10.3% | 2 |
| 线性 Attention(GDN/Mamba) | 215.168 | 7.6% | 2 |
| Elementwise / Norm | 98.956 | 3.5% | 7 |
| **合计** | **2821.782** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `830,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791784` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_norm/EMPIRICAL` | `0.79793` | `final = sol_time / scale` |
| `query_gemm/context_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_ffn_norm/EMPIRICAL` | `0.79793` | `final = sol_time / scale` |
| `query_gemm/context_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_shared_relu2/EMPIRICAL` | `0.783736` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_attn_norm/EMPIRICAL` | `0.79793` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00090251` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_ffn_norm/EMPIRICAL` | `0.79793` | `final = sol_time / scale` |
| `query_gemm/context_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_shared_relu2/EMPIRICAL` | `0.783736` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m530` 详细拆解

## TTFT SLO 扫描:`ppu_m530` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**2**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4870.441 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **1681984.0** |
| prefill tokens/s(单 prefill worker) | 1681984.0 |
| seq/s(请求速率) | 26.281 |
| seq/s/gpu | 0.4110 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.411 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 4.88 |
| 激活 activations | 14.60 |
| NCCL / 其他       | 4.20 |
| **合计**          | **26.62** / 64.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m530`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=2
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
| TTFT(单请求 prefill) | 4870.441 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1847.115 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 376.001 ms |
| MFU(Σ sol_math / 每步实测) | 55.11% |
| MBU(Σ sol_mem / 每步实测)  | 11.22% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 4.88 |
| 激活 activations  | 14.60 |
| NCCL / 其他        | 4.20 |
| **合计**           | **26.62** / 64.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1481.943 | 44.2% | 2 |
| Attention | 759.342 | 22.7% | 3 |
| GEMM | 485.681 | 14.5% | 11 |
| MoE 计算 | 328.027 | 9.8% | 2 |
| 线性 Attention(GDN/Mamba) | 203.214 | 6.1% | 2 |
| Elementwise / Norm | 93.479 | 2.8% | 7 |
| **合计** | **3351.686** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `491,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791306` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_norm/EMPIRICAL` | `0.797809` | `final = sol_time / scale` |
| `query_gemm/context_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_ffn_norm/EMPIRICAL` | `0.797809` | `final = sol_time / scale` |
| `query_gemm/context_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_shared_relu2/EMPIRICAL` | `0.7828` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_attn_norm/EMPIRICAL` | `0.797809` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00127796` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_ffn_norm/EMPIRICAL` | `0.797809` | `final = sol_time / scale` |
| `query_gemm/context_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_shared_relu2/EMPIRICAL` | `0.7828` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |


# 系统 `ppu_m890l` 详细拆解

## TTFT SLO 扫描:`ppu_m890l` / `empirical` / ISL=64000  (目标 TTFT ≤ 5.0s = 5000 ms)

- **最大 prefill batch size**:**3**

### 在 max_bs=3 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TTFT | 4398.639 ms  (满足 SLO) |
| **prefill tokens/s/gpu(单卡 prefill 吞吐)** | **2793600.0** |
| prefill tokens/s(单 prefill worker) | 2793600.0 |
| seq/s(请求速率) | 43.650 |
| seq/s/gpu | 0.6820 |
| tokens/s/gpu(SDK 口径,仅首 token) | 0.682 |

### 在 max_bs=3 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 2.93 |
| KV cache         | 7.32 |
| 激活 activations | 21.90 |
| NCCL / 其他       | 4.20 |
| **合计**          | **36.36** / 96.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=3 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`ppu_m890l`
- **模型**:`Qwen/Qwen3.5-35B-A3B`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=64000, OSL=1, BS=3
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
| TTFT(单请求 prefill) | 4398.639 ms |
| TPOT(decode 平均每 token) | 0.000 ms |
| tokens/s/gpu | 0.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 1619.516 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 397.805 ms |
| MFU(Σ sol_math / 每步实测) | 55.12% |
| MBU(Σ sol_mem / 每步实测)  | 13.54% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 2.93 |
| KV cache          | 7.32 |
| 激活 activations  | 21.90 |
| NCCL / 其他        | 4.20 |
| **合计**           | **36.36** / 96.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 1111.857 | 37.8% | 2 |
| Attention | 730.099 | 24.8% | 3 |
| GEMM | 466.895 | 15.9% | 11 |
| MoE 计算 | 315.394 | 10.7% | 2 |
| 线性 Attention(GDN/Mamba) | 215.168 | 7.3% | 2 |
| Elementwise / Norm | 98.956 | 3.4% | 7 |
| **合计** | **2938.369** | 100.0% | 27 |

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
| `eff_inter_normal` | `0.85` |
| `n_per_node` | `64` |
| `n_per_rack` | `64` |
| `domain_size` | `64` |
| `n_domains_spanned` | `1` |
| `cross_node_frac` | `0` |
| `tc_flops_fp8` | `766,000,000,000,000` |

### 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/context_embedding/EMPIRICAL` | `0.791784` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_norm/EMPIRICAL` | `0.79793` | `final = sol_time / scale` |
| `query_gemm/context_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_ffn_norm/EMPIRICAL` | `0.79793` | `final = sol_time / scale` |
| `query_gemm/context_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_gdn_shared_relu2/EMPIRICAL` | `0.783736` | `final = sol_time / scale` |
| `query_gemm/context_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_attn_norm/EMPIRICAL` | `0.79793` | `final = sol_time / scale` |
| `query_gemm/context_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_context_attention/context_attention/EMPIRICAL` | `0.6` | `final = sol_time / scale` |
| `query_mem_op/context_attention/EMPIRICAL` | `0.00090251` | `final = sol_time / scale` |
| `query_gemm/context_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_ffn_norm/EMPIRICAL` | `0.79793` | `final = sol_time / scale` |
| `query_gemm/context_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_normal/context_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/context_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/context_full_shared_relu2/EMPIRICAL` | `0.783736` | `final = sol_time / scale` |
| `query_gemm/context_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/context_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

