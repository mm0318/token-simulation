# VL 拆解分析

```bash
python -m tools.vl_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e ppu_m890p ppu_m890l ppu_m530 --model Qwen/Qwen2.5-VL-7B-Instruct --image-size 1024 1024 --num-images 1 --isl 1024 --osl 256 --batch-size 1 --num-gpus 1 --report results/vl-Qwen2.5-VL-7B-Instruct.md
```

# 执行总结

| 系统 | ISL | 模式 | total_ms | vision_ms | llm_ms | tokens/GPU/s | vs H20 |
|---|---|---|---|---|---|---|---|
| `h20` | 1024 | empirical | 276.5 | 135.9 | 140.5 | **926.0** | 1.00x |
| `h20_96gb` | 1024 | empirical | 276.5 | 135.9 | 140.5 | **926.0** | 1.00x |
| `b200_sxm` | 1024 | empirical | 21.2 | 9.3 | 11.9 | **12056.8** | 13.02x |
| `b300_sxm` | 1024 | empirical | 21.2 | 9.3 | 11.9 | **12056.8** | 13.02x |
| `gb200` | 1024 | empirical | 19.4 | 8.4 | 11.0 | **13163.4** | 14.22x |
| `gb300` | 1024 | empirical | 19.4 | 8.4 | 11.0 | **13163.4** | 14.22x |
| `h100_sxm` | 1024 | empirical | 47.2 | 21.2 | 26.0 | **5419.3** | 5.85x |
| `h800_sxm` | 1024 | empirical | 47.2 | 21.2 | 26.0 | **5420.6** | 5.85x |
| `ascend_950pr` | 1024 | empirical | 109.8 | 49.1 | 60.7 | **2332.0** | 2.52x |
| `a100_sxm` | 1024 | empirical | 138.5 | 65.7 | 72.8 | **1848.4** | 2.00x |
| `h200_sxm` | 1024 | empirical | 45.5 | 20.9 | 24.6 | **5620.7** | 6.07x |
| `l20` | 1024 | empirical | 190.3 | 87.5 | 102.8 | **1345.1** | 1.45x |
| `mi308x` | 1024 | empirical | 201.9 | 99.1 | 102.8 | **1267.8** | 1.37x |
| `mi355x` | 1024 | empirical | 19.3 | 8.4 | 11.0 | **13234.7** | 14.29x |
| `rtx4090` | 1024 | empirical | 140.8 | 63.9 | 76.9 | **1818.2** | 1.96x |
| `rtx4090_48gb` | 1024 | empirical | 140.8 | 63.9 | 76.9 | **1818.2** | 1.96x |
| `rtx5090` | 1024 | empirical | 106.9 | 49.6 | 57.3 | **2395.6** | 2.59x |
| `rtx_pro_5000` | 1024 | empirical | 161.0 | 75.4 | 85.5 | **1590.4** | 1.72x |
| `rtx_pro_6000` | 1024 | empirical | 95.4 | 44.8 | 50.6 | **2683.4** | 2.90x |
| `ppu_m890p` | 1024 | empirical | 102.9 | 49.2 | 53.7 | **2488.3** | 2.69x |
| `ppu_m890l` | 1024 | empirical | 111.0 | 53.2 | 57.8 | **2307.1** | 2.49x |
| `ppu_m530` | 1024 | empirical | 171.8 | 82.7 | 89.1 | **1490.0** | 1.61x |
| `ppu_zw610` | 1024 | empirical | — | — | — | **不支持 FP8** | — |
| `ppu_zw810` | 1024 | empirical | — | — | — | **不支持 FP8** | — |
| `ppu_zw810e` | 1024 | empirical | — | — | — | **不支持 FP8** | — |

# 系统 `h20` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `h20` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **926.0** |
| **total_ms** | **276.5 ms** |
| vision_ms | 135.94 ms |
| llm_ms | 140.52 ms |
| Vision 占比 | 49.2% |
| LLM 占比 | 50.8% |
### Vision vs LLM 阶段拆分

```
Vision [███████████████████                     ] 135.9 ms (49.2%)
LLM    [████████████████████                    ] 140.5 ms (50.8%)
Total  ────────────────────────────────────────  276.5 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.108 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.1084 ms** × 1 层 = **0.108 ms** |
| Vision Self-Attention | 93.080 | 34.2% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **2.9087 ms** × 32 层 = **93.080 ms** |
| Vision FFN | 40.352 | 14.8% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **1.2610 ms** × 32 层 = **40.352 ms** |
| Vision Norm | 0.799 | 0.3% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0250 ms** × 32 层 = **0.799 ms** |
| Vision Merger | 1.604 | 0.6% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **1.6043 ms** × 1 层 = **1.604 ms** |
| LLM Attention | 18.505 | 6.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.3286 ms** × 28 层 = **9.202 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.2556 ms** × 28 层 = **7.157 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.2e-05): mem-op 512B  → 单次 **0.0767 ms** × 28 层 = **2.147 ms** |
| LLM Other | 117.177 | 43.1% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **2.7020 ms** × 28 层 = **75.657 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **1.3510 ms** × 28 层 = **37.829 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 267,792,384B  → 单次 **0.0846 ms** × 28 层 = **2.370 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.7): mem-op 67,551,232B  → 单次 **0.0236 ms** × 28 层 = **0.661 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.7): mem-op 67,551,232B  → 单次 **0.0236 ms** × 28 层 = **0.661 ms** |
| Logits | 0.341 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **0.3324 ms** × 1 层 = **0.332 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.51): mem-op 16,887,808B  → 单次 **0.0081 ms** × 1 层 = **0.008 ms** |
| **总计** | **271.966** | **100%** | |

> Vision 合计:135.94 ms(50.0%)  — LLM 合计:136.02 ms(50.0%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 148000000000000 |
| flop_efficiency | 0.5 |
| fp8_tc_flops | 296000000000000 |
| int8_tc_flops | 296000000000000 |
| mem_bw | 4.100e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 1.480e+14 |
| tc_flops_float16 | 148000000000000 |
| tc_flops_fp8 | 296000000000000 |
| work_split | 1 |

# 系统 `h20_96gb` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `h20_96gb` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **926.0** |
| **total_ms** | **276.5 ms** |
| vision_ms | 135.94 ms |
| llm_ms | 140.52 ms |
| Vision 占比 | 49.2% |
| LLM 占比 | 50.8% |
### Vision vs LLM 阶段拆分

```
Vision [███████████████████                     ] 135.9 ms (49.2%)
LLM    [████████████████████                    ] 140.5 ms (50.8%)
Total  ────────────────────────────────────────  276.5 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.108 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.1084 ms** × 1 层 = **0.108 ms** |
| Vision Self-Attention | 93.080 | 34.2% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **2.9087 ms** × 32 层 = **93.080 ms** |
| Vision FFN | 40.352 | 14.8% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **1.2610 ms** × 32 层 = **40.352 ms** |
| Vision Norm | 0.799 | 0.3% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0250 ms** × 32 层 = **0.799 ms** |
| Vision Merger | 1.604 | 0.6% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **1.6043 ms** × 1 层 = **1.604 ms** |
| LLM Attention | 18.505 | 6.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.3286 ms** × 28 层 = **9.202 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.2556 ms** × 28 层 = **7.157 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.2e-05): mem-op 512B  → 单次 **0.0767 ms** × 28 层 = **2.147 ms** |
| LLM Other | 117.177 | 43.1% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **2.7020 ms** × 28 层 = **75.657 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **1.3510 ms** × 28 层 = **37.829 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 267,792,384B  → 单次 **0.0846 ms** × 28 层 = **2.370 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.7): mem-op 67,551,232B  → 单次 **0.0236 ms** × 28 层 = **0.661 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.7): mem-op 67,551,232B  → 单次 **0.0236 ms** × 28 层 = **0.661 ms** |
| Logits | 0.341 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **0.3324 ms** × 1 层 = **0.332 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.51): mem-op 16,887,808B  → 单次 **0.0081 ms** × 1 层 = **0.008 ms** |
| **总计** | **271.966** | **100%** | |

> Vision 合计:135.94 ms(50.0%)  — LLM 合计:136.02 ms(50.0%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 148000000000000 |
| flop_efficiency | 0.5 |
| fp8_tc_flops | 296000000000000 |
| int8_tc_flops | 296000000000000 |
| mem_bw | 4.100e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 1.480e+14 |
| tc_flops_float16 | 148000000000000 |
| tc_flops_fp8 | 296000000000000 |
| work_split | 1 |

# 系统 `b200_sxm` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `b200_sxm` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **12056.8** |
| **total_ms** | **21.2 ms** |
| vision_ms | 9.30 ms |
| llm_ms | 11.93 ms |
| Vision 占比 | 43.8% |
| LLM 占比 | 56.2% |
### Vision vs LLM 阶段拆分

```
Vision [█████████████████                       ] 9.3 ms (43.8%)
LLM    [██████████████████████                  ] 11.9 ms (56.2%)
Total  ────────────────────────────────────────  21.2 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.007 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0071 ms** × 1 层 = **0.007 ms** |
| Vision Self-Attention | 6.123 | 29.8% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **0.1913 ms** × 32 层 = **6.123 ms** |
| Vision FFN | 2.654 | 12.9% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.0829 ms** × 32 层 = **2.654 ms** |
| Vision Norm | 0.409 | 2.0% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0128 ms** × 32 层 = **0.409 ms** |
| Vision Merger | 0.106 | 0.5% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.1055 ms** × 1 层 = **0.106 ms** |
| LLM Attention | 1.596 | 7.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.0266 ms** × 28 层 = **0.745 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.0218 ms** × 28 层 = **0.611 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **0.0086 ms** × 28 层 = **0.240 ms** |
| LLM Other | 9.480 | 46.1% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **0.1777 ms** × 28 层 = **4.977 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.0889 ms** × 28 层 = **2.488 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.75): mem-op 267,792,384B  → 单次 **0.0448 ms** × 28 层 = **1.256 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.62): mem-op 67,551,232B  → 单次 **0.0136 ms** × 28 层 = **0.380 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.62): mem-op 67,551,232B  → 单次 **0.0136 ms** × 28 层 = **0.380 ms** |
| Logits | 0.176 | 0.9% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **0.1704 ms** × 1 层 = **0.170 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.37): mem-op 16,887,808B  → 单次 **0.0056 ms** × 1 层 = **0.006 ms** |
| **总计** | **20.551** | **100%** | |

> Vision 合计:9.30 ms(45.2%)  — LLM 合计:11.25 ms(54.8%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 2250000000000000 |
| flop_efficiency | 0.5 |
| fp4_tc_flops | 9000000000000000 |
| fp8_tc_flops | 4500000000000000 |
| int8_tc_flops | 4500000000000000 |
| mem_bw | 8.000e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 2.250e+15 |
| tc_flops_float16 | 2250000000000000 |
| tc_flops_fp8 | 4500000000000000 |
| work_split | 1 |

# 系统 `b300_sxm` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `b300_sxm` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **12056.8** |
| **total_ms** | **21.2 ms** |
| vision_ms | 9.30 ms |
| llm_ms | 11.93 ms |
| Vision 占比 | 43.8% |
| LLM 占比 | 56.2% |
### Vision vs LLM 阶段拆分

```
Vision [█████████████████                       ] 9.3 ms (43.8%)
LLM    [██████████████████████                  ] 11.9 ms (56.2%)
Total  ────────────────────────────────────────  21.2 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.007 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0071 ms** × 1 层 = **0.007 ms** |
| Vision Self-Attention | 6.123 | 29.8% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **0.1913 ms** × 32 层 = **6.123 ms** |
| Vision FFN | 2.654 | 12.9% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.0829 ms** × 32 层 = **2.654 ms** |
| Vision Norm | 0.409 | 2.0% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0128 ms** × 32 层 = **0.409 ms** |
| Vision Merger | 0.106 | 0.5% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.1055 ms** × 1 层 = **0.106 ms** |
| LLM Attention | 1.596 | 7.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.0266 ms** × 28 层 = **0.745 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.0218 ms** × 28 层 = **0.611 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **0.0086 ms** × 28 层 = **0.240 ms** |
| LLM Other | 9.480 | 46.1% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **0.1777 ms** × 28 层 = **4.977 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.0889 ms** × 28 层 = **2.488 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.75): mem-op 267,792,384B  → 单次 **0.0448 ms** × 28 层 = **1.256 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.62): mem-op 67,551,232B  → 单次 **0.0136 ms** × 28 层 = **0.380 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.62): mem-op 67,551,232B  → 单次 **0.0136 ms** × 28 层 = **0.380 ms** |
| Logits | 0.176 | 0.9% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **0.1704 ms** × 1 层 = **0.170 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.37): mem-op 16,887,808B  → 单次 **0.0056 ms** × 1 层 = **0.006 ms** |
| **总计** | **20.551** | **100%** | |

> Vision 合计:9.30 ms(45.2%)  — LLM 合计:11.25 ms(54.8%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 2250000000000000 |
| flop_efficiency | 0.5 |
| fp4_tc_flops | 13125000000000000 |
| fp8_tc_flops | 4500000000000000 |
| int8_tc_flops | 4500000000000000 |
| mem_bw | 8.000e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 2.250e+15 |
| tc_flops_float16 | 2250000000000000 |
| tc_flops_fp8 | 4500000000000000 |
| work_split | 1 |

# 系统 `gb200` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `gb200` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **13163.4** |
| **total_ms** | **19.4 ms** |
| vision_ms | 8.41 ms |
| llm_ms | 11.04 ms |
| Vision 占比 | 43.2% |
| LLM 占比 | 56.8% |
### Vision vs LLM 阶段拆分

```
Vision [█████████████████                       ] 8.4 ms (43.2%)
LLM    [██████████████████████                  ] 11.0 ms (56.8%)
Total  ────────────────────────────────────────  19.4 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.006 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0064 ms** × 1 层 = **0.006 ms** |
| Vision Self-Attention | 5.510 | 29.3% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **0.1722 ms** × 32 层 = **5.510 ms** |
| Vision FFN | 2.389 | 12.7% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.0747 ms** × 32 层 = **2.389 ms** |
| Vision Norm | 0.409 | 2.2% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0128 ms** × 32 层 = **0.409 ms** |
| Vision Merger | 0.095 | 0.5% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.0950 ms** × 1 层 = **0.095 ms** |
| LLM Attention | 1.475 | 7.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.0245 ms** × 28 层 = **0.685 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.0201 ms** × 28 层 = **0.564 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **0.0081 ms** × 28 层 = **0.226 ms** |
| LLM Other | 8.733 | 46.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **0.1600 ms** × 28 层 = **4.479 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.0800 ms** × 28 层 = **2.239 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.75): mem-op 267,792,384B  → 单次 **0.0448 ms** × 28 层 = **1.256 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.62): mem-op 67,551,232B  → 单次 **0.0136 ms** × 28 层 = **0.380 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.62): mem-op 67,551,232B  → 单次 **0.0136 ms** × 28 层 = **0.380 ms** |
| Logits | 0.176 | 0.9% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **0.1704 ms** × 1 层 = **0.170 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.37): mem-op 16,887,808B  → 单次 **0.0056 ms** × 1 层 = **0.006 ms** |
| **总计** | **18.794** | **100%** | |

> Vision 合计:8.41 ms(44.7%)  — LLM 合计:10.38 ms(55.3%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 2500000000000000 |
| flop_efficiency | 0.5 |
| fp4_tc_flops | 10000000000000000 |
| fp8_tc_flops | 5000000000000000 |
| int8_tc_flops | 5000000000000000 |
| mem_bw | 8.000e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 2.500e+15 |
| tc_flops_float16 | 2500000000000000 |
| tc_flops_fp8 | 5000000000000000 |
| work_split | 1 |

# 系统 `gb300` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `gb300` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **13163.4** |
| **total_ms** | **19.4 ms** |
| vision_ms | 8.41 ms |
| llm_ms | 11.04 ms |
| Vision 占比 | 43.2% |
| LLM 占比 | 56.8% |
### Vision vs LLM 阶段拆分

```
Vision [█████████████████                       ] 8.4 ms (43.2%)
LLM    [██████████████████████                  ] 11.0 ms (56.8%)
Total  ────────────────────────────────────────  19.4 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.006 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0064 ms** × 1 层 = **0.006 ms** |
| Vision Self-Attention | 5.510 | 29.3% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **0.1722 ms** × 32 层 = **5.510 ms** |
| Vision FFN | 2.389 | 12.7% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.0747 ms** × 32 层 = **2.389 ms** |
| Vision Norm | 0.409 | 2.2% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0128 ms** × 32 层 = **0.409 ms** |
| Vision Merger | 0.095 | 0.5% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.0950 ms** × 1 层 = **0.095 ms** |
| LLM Attention | 1.475 | 7.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.0245 ms** × 28 层 = **0.685 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.0201 ms** × 28 层 = **0.564 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **0.0081 ms** × 28 层 = **0.226 ms** |
| LLM Other | 8.733 | 46.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **0.1600 ms** × 28 层 = **4.479 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.0800 ms** × 28 层 = **2.239 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.75): mem-op 267,792,384B  → 单次 **0.0448 ms** × 28 层 = **1.256 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.62): mem-op 67,551,232B  → 单次 **0.0136 ms** × 28 层 = **0.380 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.62): mem-op 67,551,232B  → 单次 **0.0136 ms** × 28 层 = **0.380 ms** |
| Logits | 0.176 | 0.9% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **0.1704 ms** × 1 层 = **0.170 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.37): mem-op 16,887,808B  → 单次 **0.0056 ms** × 1 层 = **0.006 ms** |
| **总计** | **18.794** | **100%** | |

> Vision 合计:8.41 ms(44.7%)  — LLM 合计:10.38 ms(55.3%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 2500000000000000 |
| flop_efficiency | 0.5 |
| fp4_tc_flops | 15000000000000000 |
| fp8_tc_flops | 5000000000000000 |
| int8_tc_flops | 165000000000000 |
| mem_bw | 8.000e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 2.500e+15 |
| tc_flops_float16 | 2500000000000000 |
| tc_flops_fp8 | 5000000000000000 |
| work_split | 1 |

# 系统 `h100_sxm` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `h100_sxm` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **5419.3** |
| **total_ms** | **47.2 ms** |
| vision_ms | 21.20 ms |
| llm_ms | 26.04 ms |
| Vision 占比 | 44.9% |
| LLM 占比 | 55.1% |
### Vision vs LLM 阶段拆分

```
Vision [█████████████████                       ] 21.2 ms (44.9%)
LLM    [██████████████████████                  ] 26.0 ms (55.1%)
Total  ────────────────────────────────────────  47.2 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.016 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0162 ms** × 1 层 = **0.016 ms** |
| Vision Self-Attention | 13.929 | 30.1% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **0.4353 ms** × 32 层 = **13.929 ms** |
| Vision FFN | 6.038 | 13.1% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.1887 ms** × 32 层 = **6.038 ms** |
| Vision Norm | 0.977 | 2.1% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0305 ms** × 32 层 = **0.977 ms** |
| Vision Merger | 0.240 | 0.5% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.2401 ms** × 1 层 = **0.240 ms** |
| LLM Attention | 3.144 | 6.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.0542 ms** × 28 层 = **1.517 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.0432 ms** × 28 层 = **1.211 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷5.1e-05): mem-op 512B  → 单次 **0.0148 ms** × 28 层 = **0.416 ms** |
| LLM Other | 21.444 | 46.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **0.4044 ms** × 28 层 = **11.322 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.2022 ms** × 28 层 = **5.661 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 267,792,384B  → 单次 **0.1029 ms** × 28 层 = **2.882 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.71): mem-op 67,551,232B  → 单次 **0.0282 ms** × 28 层 = **0.790 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.71): mem-op 67,551,232B  → 单次 **0.0282 ms** × 28 层 = **0.790 ms** |
| Logits | 0.416 | 0.9% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **0.4068 ms** × 1 层 = **0.407 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.54): mem-op 16,887,808B  → 单次 **0.0093 ms** × 1 层 = **0.009 ms** |
| **总计** | **46.205** | **100%** | |

> Vision 合计:21.20 ms(45.9%)  — LLM 合计:25.00 ms(54.1%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 989000000000000 |
| flop_efficiency | 0.5 |
| fp8_tc_flops | 1978000000000000 |
| int8_tc_flops | 1978000000000000 |
| mem_bw | 3.350e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 9.890e+14 |
| tc_flops_float16 | 989000000000000 |
| tc_flops_fp8 | 1978000000000000 |
| work_split | 1 |

# 系统 `h800_sxm` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `h800_sxm` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **5420.6** |
| **total_ms** | **47.2 ms** |
| vision_ms | 21.20 ms |
| llm_ms | 26.03 ms |
| Vision 占比 | 44.9% |
| LLM 占比 | 55.1% |
### Vision vs LLM 阶段拆分

```
Vision [█████████████████                       ] 21.2 ms (44.9%)
LLM    [██████████████████████                  ] 26.0 ms (55.1%)
Total  ────────────────────────────────────────  47.2 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.016 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0162 ms** × 1 层 = **0.016 ms** |
| Vision Self-Attention | 13.929 | 30.2% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **0.4353 ms** × 32 层 = **13.929 ms** |
| Vision FFN | 6.038 | 13.1% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.1887 ms** × 32 层 = **6.038 ms** |
| Vision Norm | 0.977 | 2.1% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0305 ms** × 32 层 = **0.977 ms** |
| Vision Merger | 0.240 | 0.5% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.2401 ms** × 1 层 = **0.240 ms** |
| LLM Attention | 3.142 | 6.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.0542 ms** × 28 层 = **1.516 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.0432 ms** × 28 层 = **1.210 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷5.1e-05): mem-op 512B  → 单次 **0.0148 ms** × 28 层 = **0.415 ms** |
| LLM Other | 21.436 | 46.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **0.4041 ms** × 28 层 = **11.316 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.2021 ms** × 28 层 = **5.658 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 267,792,384B  → 单次 **0.1029 ms** × 28 层 = **2.882 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.71): mem-op 67,551,232B  → 单次 **0.0282 ms** × 28 层 = **0.790 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.71): mem-op 67,551,232B  → 单次 **0.0282 ms** × 28 层 = **0.790 ms** |
| Logits | 0.416 | 0.9% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **0.4068 ms** × 1 层 = **0.407 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.54): mem-op 16,887,808B  → 单次 **0.0093 ms** × 1 层 = **0.009 ms** |
| **总计** | **46.195** | **100%** | |

> Vision 合计:21.20 ms(45.9%)  — LLM 合计:24.99 ms(54.1%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 989000000000000 |
| flop_efficiency | 0.5 |
| fp8_tc_flops | 1979000000000000 |
| int8_tc_flops | 1979000000000000 |
| mem_bw | 3.350e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 9.890e+14 |
| tc_flops_float16 | 989000000000000 |
| tc_flops_fp8 | 1979000000000000 |
| work_split | 1 |

# 系统 `ascend_950pr` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `ascend_950pr` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **2332.0** |
| **total_ms** | **109.8 ms** |
| vision_ms | 49.11 ms |
| llm_ms | 60.67 ms |
| Vision 占比 | 44.7% |
| LLM 占比 | 55.3% |
### Vision vs LLM 阶段拆分

```
Vision [█████████████████                       ] 49.1 ms (44.7%)
LLM    [██████████████████████                  ] 60.7 ms (55.3%)
Total  ────────────────────────────────────────  109.8 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.038 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0377 ms** × 1 层 = **0.038 ms** |
| Vision Self-Attention | 32.414 | 30.0% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.0129 ms** × 32 层 = **32.414 ms** |
| Vision FFN | 14.052 | 13.0% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.4391 ms** × 32 层 = **14.052 ms** |
| Vision Norm | 2.046 | 1.9% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0639 ms** × 32 层 = **2.046 ms** |
| Vision Merger | 0.559 | 0.5% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.5587 ms** × 1 层 = **0.559 ms** |
| LLM Attention | 6.882 | 6.4% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.1216 ms** × 28 层 = **3.405 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.0946 ms** × 28 层 = **2.648 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00011): mem-op 512B  → 单次 **0.0296 ms** × 28 层 = **0.830 ms** |
| LLM Other | 51.055 | 47.3% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **0.9998 ms** × 28 层 = **27.993 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.4999 ms** × 28 层 = **13.997 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 267,792,384B  → 单次 **0.2122 ms** × 28 层 = **5.942 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.76): mem-op 67,551,232B  → 单次 **0.0558 ms** × 28 层 = **1.562 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.76): mem-op 67,551,232B  → 单次 **0.0558 ms** × 28 层 = **1.562 ms** |
| Logits | 0.868 | 0.8% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **0.8518 ms** × 1 层 = **0.852 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.65): mem-op 16,887,808B  → 单次 **0.0162 ms** × 1 层 = **0.016 ms** |
| **总计** | **107.914** | **100%** | |

> Vision 合计:49.11 ms(45.5%)  — LLM 合计:58.81 ms(54.5%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 425000000000000 |
| flop_efficiency | 0.5 |
| fp4_tc_flops | 1600000000000000 |
| fp8_tc_flops | 800000000000000 |
| int8_tc_flops | 800000000000000 |
| mem_bw | 1.600e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 4.250e+14 |
| tc_flops_float16 | 425000000000000 |
| tc_flops_fp8 | 800000000000000 |
| work_split | 1 |

# 系统 `a100_sxm` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `a100_sxm` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **1848.4** |
| **total_ms** | **138.5 ms** |
| vision_ms | 65.71 ms |
| llm_ms | 72.79 ms |
| Vision 占比 | 47.4% |
| LLM 占比 | 52.6% |
### Vision vs LLM 阶段拆分

```
Vision [██████████████████                      ] 65.7 ms (47.4%)
LLM    [█████████████████████                   ] 72.8 ms (52.6%)
Total  ────────────────────────────────────────  138.5 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.051 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0514 ms** × 1 层 = **0.051 ms** |
| Vision Self-Attention | 44.153 | 32.4% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.3798 ms** × 32 层 = **44.153 ms** |
| Vision FFN | 19.141 | 14.1% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.5982 ms** × 32 层 = **19.141 ms** |
| Vision Norm | 1.606 | 1.2% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0502 ms** × 32 层 = **1.606 ms** |
| Vision Merger | 0.761 | 0.6% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.7610 ms** × 1 层 = **0.761 ms** |
| LLM Attention | 8.808 | 6.5% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.1559 ms** × 28 层 = **4.365 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.1212 ms** × 28 层 = **3.395 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷8.4e-05): mem-op 512B  → 单次 **0.0374 ms** × 28 层 = **1.048 ms** |
| LLM Other | 61.001 | 44.8% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **1.2817 ms** × 28 层 = **35.889 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.6409 ms** × 28 层 = **17.944 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 267,792,384B  → 单次 **0.1672 ms** × 28 层 = **4.681 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.75): mem-op 67,551,232B  → 单次 **0.0444 ms** × 28 层 = **1.244 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.75): mem-op 67,551,232B  → 单次 **0.0444 ms** × 28 层 = **1.244 ms** |
| Logits | 0.682 | 0.5% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **0.6684 ms** × 1 层 = **0.668 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.62): mem-op 16,887,808B  → 单次 **0.0134 ms** × 1 层 = **0.013 ms** |
| **总计** | **136.203** | **100%** | |

> Vision 合计:65.71 ms(48.2%)  — LLM 合计:70.49 ms(51.8%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 312000000000000 |
| flop_efficiency | 0.5 |
| int8_tc_flops | 624000000000000 |
| mem_bw | 2.039e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 3.120e+14 |
| tc_flops_float16 | 312000000000000 |
| tc_flops_fp8 | 624000000000000 |
| work_split | 1 |

# 系统 `h200_sxm` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `h200_sxm` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **5620.7** |
| **total_ms** | **45.5 ms** |
| vision_ms | 20.91 ms |
| llm_ms | 24.64 ms |
| Vision 占比 | 45.9% |
| LLM 占比 | 54.1% |
### Vision vs LLM 阶段拆分

```
Vision [██████████████████                      ] 20.9 ms (45.9%)
LLM    [█████████████████████                   ] 24.6 ms (54.1%)
Total  ────────────────────────────────────────  45.5 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.016 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0162 ms** × 1 层 = **0.016 ms** |
| Vision Self-Attention | 13.929 | 31.3% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **0.4353 ms** × 32 层 = **13.929 ms** |
| Vision FFN | 6.038 | 13.6% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.1887 ms** × 32 层 = **6.038 ms** |
| Vision Norm | 0.682 | 1.5% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0213 ms** × 32 层 = **0.682 ms** |
| Vision Merger | 0.240 | 0.5% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.2401 ms** × 1 层 = **0.240 ms** |
| LLM Attention | 3.144 | 7.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.0542 ms** × 28 层 = **1.517 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.0432 ms** × 28 层 = **1.211 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷3.6e-05): mem-op 512B  → 单次 **0.0148 ms** × 28 层 = **0.416 ms** |
| LLM Other | 20.173 | 45.3% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **0.4044 ms** × 28 层 = **11.322 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.2022 ms** × 28 层 = **5.661 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.77): mem-op 267,792,384B  → 单次 **0.0727 ms** × 28 层 = **2.037 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.68): mem-op 67,551,232B  → 单次 **0.0206 ms** × 28 层 = **0.577 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.68): mem-op 67,551,232B  → 单次 **0.0206 ms** × 28 层 = **0.577 ms** |
| Logits | 0.291 | 0.7% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **0.2839 ms** × 1 层 = **0.284 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.48): mem-op 16,887,808B  → 单次 **0.0074 ms** × 1 层 = **0.007 ms** |
| **总计** | **44.513** | **100%** | |

> Vision 合计:20.91 ms(47.0%)  — LLM 合计:23.61 ms(53.0%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 989000000000000 |
| flop_efficiency | 0.5 |
| fp8_tc_flops | 1978000000000000 |
| int8_tc_flops | 1978000000000000 |
| mem_bw | 4.800e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 9.890e+14 |
| tc_flops_float16 | 989000000000000 |
| tc_flops_fp8 | 1978000000000000 |
| work_split | 1 |

# 系统 `l20` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `l20` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **1345.1** |
| **total_ms** | **190.3 ms** |
| vision_ms | 87.48 ms |
| llm_ms | 102.84 ms |
| Vision 占比 | 46.0% |
| LLM 占比 | 54.0% |
### Vision vs LLM 阶段拆分

```
Vision [██████████████████                      ] 87.5 ms (46.0%)
LLM    [█████████████████████                   ] 102.8 ms (54.0%)
Total  ────────────────────────────────────────  190.3 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.067 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0671 ms** × 1 层 = **0.067 ms** |
| Vision Self-Attention | 57.639 | 30.8% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.8012 ms** × 32 层 = **57.639 ms** |
| Vision FFN | 24.988 | 13.3% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.7809 ms** × 32 层 = **24.988 ms** |
| Vision Norm | 3.790 | 2.0% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.1184 ms** × 32 层 = **3.790 ms** |
| Vision Merger | 0.993 | 0.5% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.9935 ms** × 1 层 = **0.993 ms** |
| LLM Attention | 11.481 | 6.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.2035 ms** × 28 层 = **5.698 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.1583 ms** × 28 层 = **4.432 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.0002): mem-op 512B  → 单次 **0.0482 ms** × 28 层 = **1.351 ms** |
| LLM Other | 86.849 | 46.3% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **1.6732 ms** × 28 层 = **46.851 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.8366 ms** × 28 层 = **23.425 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 267,792,384B  → 单次 **0.3904 ms** × 28 层 = **10.932 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 67,551,232B  → 单次 **0.1007 ms** × 28 层 = **2.820 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 67,551,232B  → 单次 **0.1007 ms** × 28 层 = **2.820 ms** |
| Logits | 1.605 | 0.9% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **1.5774 ms** × 1 层 = **1.577 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.71): mem-op 16,887,808B  → 单次 **0.0274 ms** × 1 层 = **0.027 ms** |
| **总计** | **187.412** | **100%** | |

> Vision 合计:87.48 ms(46.7%)  — LLM 合计:99.93 ms(53.3%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 239000000000000 |
| flop_efficiency | 0.5 |
| fp8_tc_flops | 478000000000000 |
| int8_tc_flops | 478000000000000 |
| mem_bw | 8.640e+11 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 2.390e+14 |
| tc_flops_float16 | 239000000000000 |
| tc_flops_fp8 | 478000000000000 |
| work_split | 1 |

# 系统 `mi308x` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `mi308x` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **1267.8** |
| **total_ms** | **201.9 ms** |
| vision_ms | 99.15 ms |
| llm_ms | 102.78 ms |
| Vision 占比 | 49.1% |
| LLM 占比 | 50.9% |
### Vision vs LLM 阶段拆分

```
Vision [███████████████████                     ] 99.1 ms (49.1%)
LLM    [████████████████████                    ] 102.8 ms (50.9%)
Total  ────────────────────────────────────────  201.9 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.079 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0790 ms** × 1 层 = **0.079 ms** |
| Vision Self-Attention | 67.861 | 34.2% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **2.1207 ms** × 32 层 = **67.861 ms** |
| Vision FFN | 29.419 | 14.8% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.9193 ms** × 32 层 = **29.419 ms** |
| Vision Norm | 0.618 | 0.3% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0193 ms** × 32 层 = **0.618 ms** |
| Vision Merger | 1.170 | 0.6% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **1.1697 ms** × 1 层 = **1.170 ms** |
| LLM Attention | 13.507 | 6.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.2396 ms** × 28 层 = **6.709 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.1863 ms** × 28 层 = **5.218 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷3.2e-05): mem-op 512B  → 单次 **0.0564 ms** × 28 层 = **1.580 ms** |
| LLM Other | 85.651 | 43.1% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **1.9700 ms** × 28 层 = **55.159 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.9850 ms** × 28 层 = **27.580 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 267,792,384B  → 单次 **0.0662 ms** × 28 层 = **1.852 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.67): mem-op 67,551,232B  → 单次 **0.0189 ms** × 28 层 = **0.530 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.67): mem-op 67,551,232B  → 单次 **0.0189 ms** × 28 层 = **0.530 ms** |
| Logits | 0.264 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **0.2571 ms** × 1 层 = **0.257 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.46): mem-op 16,887,808B  → 单次 **0.0070 ms** × 1 层 = **0.007 ms** |
| **总计** | **198.569** | **100%** | |

> Vision 合计:99.15 ms(49.9%)  — LLM 合计:99.42 ms(50.1%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 203000000000000 |
| flop_efficiency | 0.5 |
| fp8_tc_flops | 406000000000000 |
| int8_tc_flops | 406000000000000 |
| mem_bw | 5.300e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 2.030e+14 |
| tc_flops_float16 | 203000000000000 |
| tc_flops_fp8 | 406000000000000 |
| work_split | 1 |

# 系统 `mi355x` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `mi355x` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **13234.7** |
| **total_ms** | **19.3 ms** |
| vision_ms | 8.36 ms |
| llm_ms | 10.99 ms |
| Vision 占比 | 43.2% |
| LLM 占比 | 56.8% |
### Vision vs LLM 阶段拆分

```
Vision [█████████████████                       ] 8.4 ms (43.2%)
LLM    [██████████████████████                  ] 11.0 ms (56.8%)
Total  ────────────────────────────────────────  19.3 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.006 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0064 ms** × 1 层 = **0.006 ms** |
| Vision Self-Attention | 5.474 | 29.3% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **0.1711 ms** × 32 层 = **5.474 ms** |
| Vision FFN | 2.373 | 12.7% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.0742 ms** × 32 层 = **2.373 ms** |
| Vision Norm | 0.409 | 2.2% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0128 ms** × 32 层 = **0.409 ms** |
| Vision Merger | 0.094 | 0.5% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.0943 ms** × 1 层 = **0.094 ms** |
| LLM Attention | 1.468 | 7.9% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.0243 ms** × 28 层 = **0.681 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.0200 ms** × 28 层 = **0.561 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷2.1e-05): mem-op 512B  → 单次 **0.0081 ms** × 28 层 = **0.226 ms** |
| LLM Other | 8.689 | 46.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **0.1589 ms** × 28 层 = **4.450 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.0795 ms** × 28 层 = **2.225 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.75): mem-op 267,792,384B  → 单次 **0.0448 ms** × 28 层 = **1.256 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.62): mem-op 67,551,232B  → 单次 **0.0136 ms** × 28 层 = **0.380 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.62): mem-op 67,551,232B  → 单次 **0.0136 ms** × 28 层 = **0.380 ms** |
| Logits | 0.176 | 0.9% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **0.1704 ms** × 1 层 = **0.170 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.37): mem-op 16,887,808B  → 单次 **0.0056 ms** × 1 层 = **0.006 ms** |
| **总计** | **18.690** | **100%** | |

> Vision 合计:8.36 ms(44.7%)  — LLM 合计:10.33 ms(55.3%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 2516600000000000 |
| flop_efficiency | 0.5 |
| fp4_tc_flops | 10066000000000000 |
| fp8_tc_flops | 5033000000000000 |
| int8_tc_flops | 5033000000000000 |
| mem_bw | 8.000e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 2.517e+15 |
| tc_flops_float16 | 2516600000000000 |
| tc_flops_fp8 | 5033000000000000 |
| work_split | 1 |

# 系统 `rtx4090` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `rtx4090` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **1818.2** |
| **total_ms** | **140.8 ms** |
| vision_ms | 63.86 ms |
| llm_ms | 76.94 ms |
| Vision 占比 | 45.4% |
| LLM 占比 | 54.6% |
### Vision vs LLM 阶段拆分

```
Vision [██████████████████                      ] 63.9 ms (45.4%)
LLM    [█████████████████████                   ] 76.9 ms (54.6%)
Total  ────────────────────────────────────────  140.8 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.049 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0486 ms** × 1 层 = **0.049 ms** |
| Vision Self-Attention | 41.745 | 30.1% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.3045 ms** × 32 层 = **41.745 ms** |
| Vision FFN | 18.097 | 13.1% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.5655 ms** × 32 层 = **18.097 ms** |
| Vision Norm | 3.248 | 2.3% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.1015 ms** × 32 层 = **3.248 ms** |
| Vision Merger | 0.720 | 0.5% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.7195 ms** × 1 层 = **0.720 ms** |
| LLM Attention | 8.318 | 6.0% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.1472 ms** × 28 层 = **4.121 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.1145 ms** × 28 层 = **3.205 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00017): mem-op 512B  → 单次 **0.0354 ms** × 28 层 = **0.992 ms** |
| LLM Other | 65.061 | 46.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **1.2100 ms** × 28 层 = **33.880 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.6050 ms** × 28 层 = **16.940 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 267,792,384B  → 单次 **0.3351 ms** × 28 层 = **9.382 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 67,551,232B  → 单次 **0.0868 ms** × 28 层 = **2.430 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.77): mem-op 67,551,232B  → 单次 **0.0868 ms** × 28 层 = **2.430 ms** |
| Logits | 1.376 | 1.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **1.3521 ms** × 1 层 = **1.352 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.7): mem-op 16,887,808B  → 单次 **0.0239 ms** × 1 层 = **0.024 ms** |
| **总计** | **138.613** | **100%** | |

> Vision 合计:63.86 ms(46.1%)  — LLM 合计:74.76 ms(53.9%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 330000000000000 |
| flop_efficiency | 0.5 |
| fp8_tc_flops | 661000000000000 |
| int8_tc_flops | 661000000000000 |
| mem_bw | 1.008e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 3.300e+14 |
| tc_flops_float16 | 330000000000000 |
| tc_flops_fp8 | 661000000000000 |
| work_split | 1 |

# 系统 `rtx4090_48gb` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `rtx4090_48gb` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **1818.2** |
| **total_ms** | **140.8 ms** |
| vision_ms | 63.86 ms |
| llm_ms | 76.94 ms |
| Vision 占比 | 45.4% |
| LLM 占比 | 54.6% |
### Vision vs LLM 阶段拆分

```
Vision [██████████████████                      ] 63.9 ms (45.4%)
LLM    [█████████████████████                   ] 76.9 ms (54.6%)
Total  ────────────────────────────────────────  140.8 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.049 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0486 ms** × 1 层 = **0.049 ms** |
| Vision Self-Attention | 41.745 | 30.1% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.3045 ms** × 32 层 = **41.745 ms** |
| Vision FFN | 18.097 | 13.1% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.5655 ms** × 32 层 = **18.097 ms** |
| Vision Norm | 3.248 | 2.3% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.1015 ms** × 32 层 = **3.248 ms** |
| Vision Merger | 0.720 | 0.5% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.7195 ms** × 1 层 = **0.720 ms** |
| LLM Attention | 8.318 | 6.0% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.1472 ms** × 28 层 = **4.121 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.1145 ms** × 28 层 = **3.205 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00017): mem-op 512B  → 单次 **0.0354 ms** × 28 层 = **0.992 ms** |
| LLM Other | 65.061 | 46.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **1.2100 ms** × 28 层 = **33.880 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.6050 ms** × 28 层 = **16.940 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 267,792,384B  → 单次 **0.3351 ms** × 28 层 = **9.382 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 67,551,232B  → 单次 **0.0868 ms** × 28 层 = **2.430 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.77): mem-op 67,551,232B  → 单次 **0.0868 ms** × 28 层 = **2.430 ms** |
| Logits | 1.376 | 1.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **1.3521 ms** × 1 层 = **1.352 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.7): mem-op 16,887,808B  → 单次 **0.0239 ms** × 1 层 = **0.024 ms** |
| **总计** | **138.613** | **100%** | |

> Vision 合计:63.86 ms(46.1%)  — LLM 合计:74.76 ms(53.9%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 330000000000000 |
| flop_efficiency | 0.5 |
| fp8_tc_flops | 661000000000000 |
| int8_tc_flops | 661000000000000 |
| mem_bw | 1.008e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 3.300e+14 |
| tc_flops_float16 | 330000000000000 |
| tc_flops_fp8 | 661000000000000 |
| work_split | 1 |

# 系统 `rtx5090` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `rtx5090` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **2395.6** |
| **total_ms** | **106.9 ms** |
| vision_ms | 49.55 ms |
| llm_ms | 57.31 ms |
| Vision 占比 | 46.4% |
| LLM 占比 | 53.6% |
### Vision vs LLM 阶段拆分

```
Vision [██████████████████                      ] 49.6 ms (46.4%)
LLM    [█████████████████████                   ] 57.3 ms (53.6%)
Total  ────────────────────────────────────────  106.9 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.038 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0383 ms** × 1 层 = **0.038 ms** |
| Vision Self-Attention | 32.878 | 31.3% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.0274 ms** × 32 层 = **32.878 ms** |
| Vision FFN | 14.253 | 13.6% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.4454 ms** × 32 层 = **14.253 ms** |
| Vision Norm | 1.819 | 1.7% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0568 ms** × 32 层 = **1.819 ms** |
| Vision Merger | 0.567 | 0.5% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.5667 ms** × 1 层 = **0.567 ms** |
| LLM Attention | 6.573 | 6.3% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.1161 ms** × 28 层 = **3.250 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.0903 ms** × 28 层 = **2.528 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷9.5e-05): mem-op 512B  → 单次 **0.0284 ms** × 28 层 = **0.795 ms** |
| LLM Other | 48.172 | 45.8% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **0.9544 ms** × 28 层 = **26.724 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.4772 ms** × 28 层 = **13.362 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 267,792,384B  → 单次 **0.1890 ms** × 28 层 = **5.291 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.75): mem-op 67,551,232B  → 单次 **0.0499 ms** × 28 层 = **1.397 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.75): mem-op 67,551,232B  → 单次 **0.0499 ms** × 28 层 = **1.397 ms** |
| Logits | 0.772 | 0.7% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **0.7572 ms** × 1 层 = **0.757 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.64): mem-op 16,887,808B  → 单次 **0.0147 ms** × 1 层 = **0.015 ms** |
| **总计** | **105.071** | **100%** | |

> Vision 合计:49.55 ms(47.2%)  — LLM 合计:55.52 ms(52.8%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 419000000000000 |
| flop_efficiency | 0.5 |
| fp4_tc_flops | 1678000000000000 |
| fp8_tc_flops | 838000000000000 |
| int8_tc_flops | 838000000000000 |
| mem_bw | 1.800e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 4.190e+14 |
| tc_flops_float16 | 419000000000000 |
| tc_flops_fp8 | 838000000000000 |
| work_split | 1 |

# 系统 `rtx_pro_5000` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `rtx_pro_5000` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **1590.4** |
| **total_ms** | **161.0 ms** |
| vision_ms | 75.43 ms |
| llm_ms | 85.54 ms |
| Vision 占比 | 46.9% |
| LLM 占比 | 53.1% |
### Vision vs LLM 阶段拆分

```
Vision [██████████████████                      ] 75.4 ms (46.9%)
LLM    [█████████████████████                   ] 85.5 ms (53.1%)
Total  ────────────────────────────────────────  161.0 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.059 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0586 ms** × 1 层 = **0.059 ms** |
| Vision Self-Attention | 50.277 | 31.7% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.5711 ms** × 32 层 = **50.277 ms** |
| Vision FFN | 21.796 | 13.8% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.6811 ms** × 32 层 = **21.796 ms** |
| Vision Norm | 2.436 | 1.5% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0761 ms** × 32 层 = **2.436 ms** |
| Vision Merger | 0.867 | 0.5% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.8666 ms** × 1 层 = **0.867 ms** |
| LLM Attention | 10.003 | 6.3% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.1772 ms** × 28 层 = **4.961 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.1378 ms** × 28 层 = **3.859 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00013): mem-op 512B  → 单次 **0.0423 ms** × 28 层 = **1.183 ms** |
| LLM Other | 71.931 | 45.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **1.4568 ms** × 28 层 = **40.792 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.7284 ms** × 28 层 = **20.396 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 267,792,384B  → 单次 **0.2521 ms** × 28 层 = **7.058 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.76): mem-op 67,551,232B  → 单次 **0.0658 ms** × 28 层 = **1.843 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.76): mem-op 67,551,232B  → 单次 **0.0658 ms** × 28 层 = **1.843 ms** |
| Logits | 1.033 | 0.7% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **1.0140 ms** × 1 层 = **1.014 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.67): mem-op 16,887,808B  → 单次 **0.0187 ms** × 1 层 = **0.019 ms** |
| **总计** | **158.401** | **100%** | |

> Vision 合计:75.43 ms(47.6%)  — LLM 合计:82.97 ms(52.4%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 274000000000000 |
| flop_efficiency | 0.5 |
| fp4_tc_flops | 1098000000000000 |
| fp8_tc_flops | 549000000000000 |
| int8_tc_flops | 549000000000000 |
| mem_bw | 1.344e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 2.740e+14 |
| tc_flops_float16 | 274000000000000 |
| tc_flops_fp8 | 549000000000000 |
| work_split | 1 |

# 系统 `rtx_pro_6000` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `rtx_pro_6000` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **2683.4** |
| **total_ms** | **95.4 ms** |
| vision_ms | 44.79 ms |
| llm_ms | 50.61 ms |
| Vision 占比 | 46.9% |
| LLM 占比 | 53.1% |
### Vision vs LLM 阶段拆分

```
Vision [██████████████████                      ] 44.8 ms (46.9%)
LLM    [█████████████████████                   ] 50.6 ms (53.1%)
Total  ────────────────────────────────────────  95.4 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.034 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0343 ms** × 1 层 = **0.034 ms** |
| Vision Self-Attention | 29.436 | 31.4% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **0.9199 ms** × 32 层 = **29.436 ms** |
| Vision FFN | 12.761 | 13.6% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.3988 ms** × 32 层 = **12.761 ms** |
| Vision Norm | 2.050 | 2.2% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0641 ms** × 32 层 = **2.050 ms** |
| Vision Merger | 0.507 | 0.5% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.5073 ms** × 1 层 = **0.507 ms** |
| LLM Attention | 5.517 | 5.9% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.0973 ms** × 28 层 = **2.724 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.0757 ms** × 28 层 = **2.118 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00011): mem-op 512B  → 单次 **0.0241 ms** × 28 层 = **0.675 ms** |
| LLM Other | 42.674 | 45.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **0.7998 ms** × 28 层 = **22.395 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.3999 ms** × 28 层 = **11.197 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 267,792,384B  → 单次 **0.2126 ms** × 28 层 = **5.953 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.76): mem-op 67,551,232B  → 单次 **0.0559 ms** × 28 层 = **1.564 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.76): mem-op 67,551,232B  → 单次 **0.0559 ms** × 28 层 = **1.564 ms** |
| Logits | 0.870 | 0.9% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **0.8534 ms** × 1 层 = **0.853 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.65): mem-op 16,887,808B  → 单次 **0.0162 ms** × 1 层 = **0.016 ms** |
| **总计** | **93.849** | **100%** | |

> Vision 合计:44.79 ms(47.7%)  — LLM 合计:49.06 ms(52.3%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 468000000000000 |
| flop_efficiency | 0.5 |
| fp4_tc_flops | 2000000000000000 |
| fp8_tc_flops | 1000000000000000 |
| int8_tc_flops | 1000000000000000 |
| mem_bw | 1.597e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 4.680e+14 |
| tc_flops_float16 | 468000000000000 |
| tc_flops_fp8 | 1000000000000000 |
| work_split | 1 |

# 系统 `ppu_m890p` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `ppu_m890p` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **2488.3** |
| **total_ms** | **102.9 ms** |
| vision_ms | 49.16 ms |
| llm_ms | 53.72 ms |
| Vision 占比 | 47.8% |
| LLM 占比 | 52.2% |
### Vision vs LLM 阶段拆分

```
Vision [███████████████████                     ] 49.2 ms (47.8%)
LLM    [████████████████████                    ] 53.7 ms (52.2%)
Total  ────────────────────────────────────────  102.9 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.039 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0387 ms** × 1 层 = **0.039 ms** |
| Vision Self-Attention | 33.195 | 32.8% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.0373 ms** × 32 层 = **33.195 ms** |
| Vision FFN | 14.390 | 14.2% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.4497 ms** × 32 层 = **14.390 ms** |
| Vision Norm | 0.963 | 1.0% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0301 ms** × 32 层 = **0.963 ms** |
| Vision Merger | 0.572 | 0.6% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.5721 ms** × 1 层 = **0.572 ms** |
| LLM Attention | 6.636 | 6.6% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.1172 ms** × 28 层 = **3.282 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.0912 ms** × 28 层 = **2.552 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷5e-05): mem-op 512B  → 单次 **0.0286 ms** × 28 层 = **0.802 ms** |
| LLM Other | 44.872 | 44.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **0.9636 ms** × 28 层 = **26.981 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.4818 ms** × 28 层 = **13.491 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 267,792,384B  → 单次 **0.1015 ms** × 28 层 = **2.841 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.71): mem-op 67,551,232B  → 单次 **0.0278 ms** × 28 层 = **0.779 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.71): mem-op 67,551,232B  → 单次 **0.0278 ms** × 28 层 = **0.779 ms** |
| Logits | 0.410 | 0.4% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **0.4008 ms** × 1 层 = **0.401 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.54): mem-op 16,887,808B  → 单次 **0.0092 ms** × 1 层 = **0.009 ms** |
| **总计** | **101.076** | **100%** | |

> Vision 合计:49.16 ms(48.6%)  — LLM 合计:51.92 ms(51.4%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 415000000000000 |
| flop_efficiency | 0.5 |
| fp4_tc_flops | 1660000000000000 |
| fp8_tc_flops | 830000000000000 |
| int8_tc_flops | 830000000000000 |
| mem_bw | 3.400e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 4.150e+14 |
| tc_flops_float16 | 415000000000000 |
| tc_flops_fp8 | 830000000000000 |
| work_split | 1 |

# 系统 `ppu_m890l` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `ppu_m890l` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **2307.1** |
| **total_ms** | **111.0 ms** |
| vision_ms | 53.19 ms |
| llm_ms | 57.78 ms |
| Vision 占比 | 47.9% |
| LLM 占比 | 52.1% |
### Vision vs LLM 阶段拆分

```
Vision [███████████████████                     ] 53.2 ms (47.9%)
LLM    [████████████████████                    ] 57.8 ms (52.1%)
Total  ────────────────────────────────────────  111.0 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.042 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0419 ms** × 1 层 = **0.042 ms** |
| Vision Self-Attention | 35.968 | 33.0% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.1240 ms** × 32 层 = **35.968 ms** |
| Vision FFN | 15.593 | 14.3% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.4873 ms** × 32 层 = **15.593 ms** |
| Vision Norm | 0.963 | 0.9% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0301 ms** × 32 层 = **0.963 ms** |
| Vision Merger | 0.620 | 0.6% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.6199 ms** × 1 层 = **0.620 ms** |
| LLM Attention | 7.185 | 6.6% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.1270 ms** × 28 层 = **3.556 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.0988 ms** × 28 层 = **2.766 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷5e-05): mem-op 512B  → 单次 **0.0309 ms** × 28 层 = **0.864 ms** |
| LLM Other | 48.253 | 44.3% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **1.0441 ms** × 28 层 = **29.236 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.5221 ms** × 28 层 = **14.618 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 267,792,384B  → 单次 **0.1015 ms** × 28 层 = **2.841 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.71): mem-op 67,551,232B  → 单次 **0.0278 ms** × 28 层 = **0.779 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.71): mem-op 67,551,232B  → 单次 **0.0278 ms** × 28 层 = **0.779 ms** |
| Logits | 0.410 | 0.4% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **0.4008 ms** × 1 层 = **0.401 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.54): mem-op 16,887,808B  → 单次 **0.0092 ms** × 1 层 = **0.009 ms** |
| **总计** | **109.034** | **100%** | |

> Vision 合计:53.19 ms(48.8%)  — LLM 合计:55.85 ms(51.2%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 383000000000000 |
| flop_efficiency | 0.5 |
| fp4_tc_flops | 1532000000000000 |
| fp8_tc_flops | 766000000000000 |
| int8_tc_flops | 766000000000000 |
| mem_bw | 3.400e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 3.830e+14 |
| tc_flops_float16 | 383000000000000 |
| tc_flops_fp8 | 766000000000000 |
| work_split | 1 |

# 系统 `ppu_m530` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-7B-Instruct` |
| 系统 | `ppu_m530` |
| 图像尺寸 | 1024×1024 |
| 图像数 | 1 |
| ISL (文本) | 1024 |
| OSL | 256 |
| Batch Size | 1 |
| LLM 并行 | TP=1 DP=1 EP=1 PP=1 |
| Vision 并行 | TP=1 FSDP=1 |
| 量化 | fp8 |
| 模式 | empirical |
### 端到端指标

| 指标 | 值 |
|---|---|
| **tokens/GPU/s** | **1490.0** |
| **total_ms** | **171.8 ms** |
| vision_ms | 82.67 ms |
| llm_ms | 89.14 ms |
| Vision 占比 | 48.1% |
| LLM 占比 | 51.9% |
### Vision vs LLM 阶段拆分

```
Vision [███████████████████                     ] 82.7 ms (48.1%)
LLM    [████████████████████                    ] 89.1 ms (51.9%)
Total  ────────────────────────────────────────  171.8 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.065 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0652 ms** × 1 层 = **0.065 ms** |
| Vision Self-Attention | 55.999 | 33.1% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.7500 ms** × 32 层 = **55.999 ms** |
| Vision FFN | 24.277 | 14.4% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,420  → 单次 **0.7586 ms** × 32 层 = **24.277 ms** |
| Vision Norm | 1.364 | 0.8% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0426 ms** × 32 层 = **1.364 ms** |
| Vision Merger | 0.965 | 0.6% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.9652 ms** × 1 层 = **0.965 ms** |
| LLM Attention | 11.178 | 6.6% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×4608×3584 (fp8)  → 单次 **0.1981 ms** × 28 层 = **5.547 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×3584 (fp8)  → 单次 **0.1541 ms** × 28 层 = **4.314 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷7.1e-05): mem-op 512B  → 单次 **0.0470 ms** × 28 层 = **1.317 ms** |
| LLM Other | 74.543 | 44.1% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×37888×3584 (fp8)  → 单次 **1.6289 ms** × 28 层 = **45.610 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×3584×18944 (fp8)  → 单次 **0.8145 ms** × 28 层 = **22.805 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 267,792,384B  → 单次 **0.1425 ms** × 28 层 = **3.989 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.74): mem-op 67,551,232B  → 单次 **0.0382 ms** × 28 层 = **1.069 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.74): mem-op 67,551,232B  → 单次 **0.0382 ms** × 28 层 = **1.069 ms** |
| Logits | 0.580 | 0.3% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×3584 (float16)  → 单次 **0.5679 ms** × 1 层 = **0.568 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.6): mem-op 16,887,808B  → 单次 **0.0118 ms** × 1 层 = **0.012 ms** |
| **总计** | **168.971** | **100%** | |

> Vision 合计:82.67 ms(48.9%)  — LLM 合计:86.30 ms(51.1%)
### 硬件常量

| 常量 | 值 |
|---|---|
| float16_tc_flops | 246000000000000 |
| flop_efficiency | 0.5 |
| fp4_tc_flops | 982000000000000 |
| fp8_tc_flops | 491000000000000 |
| int8_tc_flops | 491000000000000 |
| mem_bw | 2.400e+12 |
| mem_bw_efficiency | 0.8 |
| mem_bw_empirical_scaling_factor | 0.8 |
| mem_empirical_constant_latency_s | 3e-06 |
| peak_flops | 2.460e+14 |
| tc_flops_float16 | 246000000000000 |
| tc_flops_fp8 | 491000000000000 |
| work_split | 1 |
