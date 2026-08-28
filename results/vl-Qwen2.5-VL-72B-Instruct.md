# VL 拆解分析

```bash
python -m tools.vl_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e ppu_m890p ppu_m890l ppu_m530 --model Qwen/Qwen2.5-VL-72B-Instruct --image-size 1024 1024 --num-images 1 --isl 1024 --osl 256 --batch-size 1 --num-gpus 1 --report results/vl-Qwen2.5-VL-72B-Instruct.md
```

# 执行总结

| 系统 | ISL | 模式 | total_ms | vision_ms | llm_ms | tokens/GPU/s | vs H20 |
|---|---|---|---|---|---|---|---|
| `h20` | 1024 | empirical | 1595.6 | 137.2 | 1458.4 | **160.4** | 1.00x |
| `h20_96gb` | 1024 | empirical | 1595.6 | 137.2 | 1458.4 | **160.4** | 1.00x |
| `b200_sxm` | 1024 | empirical | 115.6 | 9.4 | 106.3 | **2213.8** | 13.80x |
| `b300_sxm` | 1024 | empirical | 115.6 | 9.4 | 106.3 | **2213.8** | 13.80x |
| `gb200` | 1024 | empirical | 105.3 | 8.5 | 96.8 | **2431.6** | 15.16x |
| `gb300` | 1024 | empirical | 105.3 | 8.5 | 96.8 | **2431.6** | 15.16x |
| `h100_sxm` | 1024 | empirical | 261.0 | 21.4 | 239.6 | **980.8** | 6.11x |
| `h800_sxm` | 1024 | empirical | 260.9 | 21.4 | 239.5 | **981.2** | 6.12x |
| `ascend_950pr` | 1024 | empirical | 630.8 | 49.6 | 581.3 | **405.8** | 2.53x |
| `a100_sxm` | 1024 | empirical | 787.5 | 66.3 | 721.2 | **325.1** | 2.03x |
| `h200_sxm` | 1024 | empirical | 253.9 | 21.1 | 232.8 | **1008.3** | 6.28x |
| `l20` | 1024 | empirical | 1068.4 | 88.3 | 980.1 | **239.6** | 1.49x |
| `mi308x` | 1024 | empirical | 1164.6 | 100.1 | 1064.6 | **219.8** | 1.37x |
| `mi355x` | 1024 | empirical | 104.7 | 8.4 | 96.2 | **2445.8** | 15.24x |
| `rtx4090` | 1024 | empirical | 785.4 | 64.4 | 721.0 | **325.9** | 2.03x |
| `rtx4090_48gb` | 1024 | empirical | 785.4 | 64.4 | 721.0 | **325.9** | 2.03x |
| `rtx5090` | 1024 | empirical | 601.9 | 50.0 | 551.9 | **425.3** | 2.65x |
| `rtx_pro_5000` | 1024 | empirical | 909.7 | 76.1 | 833.6 | **281.4** | 1.75x |
| `rtx_pro_6000` | 1024 | empirical | 520.1 | 45.2 | 474.9 | **492.2** | 3.07x |
| `ppu_m890p` | 1024 | empirical | 586.6 | 49.6 | 537.0 | **436.4** | 2.72x |
| `ppu_m890l` | 1024 | empirical | 633.5 | 53.7 | 579.8 | **404.1** | 2.52x |
| `ppu_m530` | 1024 | empirical | 983.8 | 83.4 | 900.3 | **260.2** | 1.62x |
| `ppu_zw610` | 1024 | empirical | — | — | — | **不支持 FP8** | — |
| `ppu_zw810` | 1024 | empirical | — | — | — | **不支持 FP8** | — |
| `ppu_zw810e` | 1024 | empirical | — | — | — | **不支持 FP8** | — |

# 系统 `h20` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **160.4** |
| **total_ms** | **1595.6 ms** |
| vision_ms | 137.22 ms |
| llm_ms | 1458.38 ms |
| Vision 占比 | 8.6% |
| LLM 占比 | 91.4% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 137.2 ms (8.6%)
LLM    [████████████████████████████████████    ] 1458.4 ms (91.4%)
Total  ────────────────────────────────────────  1595.6 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.108 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.1084 ms** × 1 层 = **0.108 ms** |
| Vision Self-Attention | 93.080 | 5.9% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **2.9087 ms** × 32 层 = **93.080 ms** |
| Vision FFN | 40.776 | 2.6% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **1.2743 ms** × 32 层 = **40.776 ms** |
| Vision Norm | 0.799 | 0.1% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0250 ms** × 32 层 = **0.799 ms** |
| Vision Merger | 2.454 | 0.2% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **2.4537 ms** × 1 层 = **2.454 ms** |
| LLM Attention | 254.183 | 16.2% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **1.6692 ms** × 80 层 = **133.538 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **1.3354 ms** × 80 层 = **106.830 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **0.1727 ms** × 80 层 = **13.815 ms** |
| LLM Other | 1175.216 | 75.0% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **9.6397 ms** × 80 层 = **771.179 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **4.8199 ms** × 80 层 = **385.590 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 417,973,248B  → 单次 **0.1304 ms** × 80 层 = **10.434 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.75): mem-op 154,402,816B  → 单次 **0.0501 ms** × 80 层 = **4.006 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.75): mem-op 154,402,816B  → 单次 **0.0501 ms** × 80 层 = **4.006 ms** |
| Logits | 0.774 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **0.7597 ms** × 1 层 = **0.760 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.64): mem-op 38,600,704B  → 单次 **0.0148 ms** × 1 层 = **0.015 ms** |
| **总计** | **1567.390** | **100%** | |

> Vision 合计:137.22 ms(8.8%)  — LLM 合计:1430.17 ms(91.2%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **160.4** |
| **total_ms** | **1595.6 ms** |
| vision_ms | 137.22 ms |
| llm_ms | 1458.38 ms |
| Vision 占比 | 8.6% |
| LLM 占比 | 91.4% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 137.2 ms (8.6%)
LLM    [████████████████████████████████████    ] 1458.4 ms (91.4%)
Total  ────────────────────────────────────────  1595.6 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.108 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.1084 ms** × 1 层 = **0.108 ms** |
| Vision Self-Attention | 93.080 | 5.9% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **2.9087 ms** × 32 层 = **93.080 ms** |
| Vision FFN | 40.776 | 2.6% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **1.2743 ms** × 32 层 = **40.776 ms** |
| Vision Norm | 0.799 | 0.1% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0250 ms** × 32 层 = **0.799 ms** |
| Vision Merger | 2.454 | 0.2% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **2.4537 ms** × 1 层 = **2.454 ms** |
| LLM Attention | 254.183 | 16.2% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **1.6692 ms** × 80 层 = **133.538 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **1.3354 ms** × 80 层 = **106.830 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷8.3e-05): mem-op 1,024B  → 单次 **0.1727 ms** × 80 层 = **13.815 ms** |
| LLM Other | 1175.216 | 75.0% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **9.6397 ms** × 80 层 = **771.179 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **4.8199 ms** × 80 层 = **385.590 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 417,973,248B  → 单次 **0.1304 ms** × 80 层 = **10.434 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.75): mem-op 154,402,816B  → 单次 **0.0501 ms** × 80 层 = **4.006 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.75): mem-op 154,402,816B  → 单次 **0.0501 ms** × 80 层 = **4.006 ms** |
| Logits | 0.774 | 0.0% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **0.7597 ms** × 1 层 = **0.760 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.64): mem-op 38,600,704B  → 单次 **0.0148 ms** × 1 层 = **0.015 ms** |
| **总计** | **1567.390** | **100%** | |

> Vision 合计:137.22 ms(8.8%)  — LLM 合计:1430.17 ms(91.2%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **2213.8** |
| **total_ms** | **115.6 ms** |
| vision_ms | 9.38 ms |
| llm_ms | 106.25 ms |
| Vision 占比 | 8.1% |
| LLM 占比 | 91.9% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 9.4 ms (8.1%)
LLM    [████████████████████████████████████    ] 106.3 ms (91.9%)
Total  ────────────────────────────────────────  115.6 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.007 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0071 ms** × 1 层 = **0.007 ms** |
| Vision Self-Attention | 6.123 | 5.4% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **0.1913 ms** × 32 层 = **6.123 ms** |
| Vision FFN | 2.682 | 2.4% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.0838 ms** × 32 层 = **2.682 ms** |
| Vision Norm | 0.409 | 0.4% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0128 ms** × 32 层 = **0.409 ms** |
| Vision Merger | 0.161 | 0.1% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.1614 ms** × 1 层 = **0.161 ms** |
| LLM Attention | 17.002 | 15.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **0.1098 ms** × 80 层 = **8.784 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.0878 ms** × 80 层 = **7.027 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.0149 ms** × 80 层 = **1.192 ms** |
| LLM Other | 85.894 | 76.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **0.6341 ms** × 80 层 = **50.726 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **0.3170 ms** × 80 层 = **25.363 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 417,973,248B  → 单次 **0.0683 ms** × 80 层 = **5.465 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.71): mem-op 154,402,816B  → 单次 **0.0271 ms** × 80 层 = **2.170 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.71): mem-op 154,402,816B  → 单次 **0.0271 ms** × 80 层 = **2.170 ms** |
| Logits | 0.398 | 0.4% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **0.3893 ms** × 1 层 = **0.389 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.53): mem-op 38,600,704B  → 单次 **0.0090 ms** × 1 层 = **0.009 ms** |
| **总计** | **112.678** | **100%** | |

> Vision 合计:9.38 ms(8.3%)  — LLM 合计:103.30 ms(91.7%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **2213.8** |
| **total_ms** | **115.6 ms** |
| vision_ms | 9.38 ms |
| llm_ms | 106.25 ms |
| Vision 占比 | 8.1% |
| LLM 占比 | 91.9% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 9.4 ms (8.1%)
LLM    [████████████████████████████████████    ] 106.3 ms (91.9%)
Total  ────────────────────────────────────────  115.6 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.007 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0071 ms** × 1 层 = **0.007 ms** |
| Vision Self-Attention | 6.123 | 5.4% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **0.1913 ms** × 32 层 = **6.123 ms** |
| Vision FFN | 2.682 | 2.4% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.0838 ms** × 32 层 = **2.682 ms** |
| Vision Norm | 0.409 | 0.4% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0128 ms** × 32 层 = **0.409 ms** |
| Vision Merger | 0.161 | 0.1% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.1614 ms** × 1 层 = **0.161 ms** |
| LLM Attention | 17.002 | 15.1% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **0.1098 ms** × 80 层 = **8.784 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.0878 ms** × 80 层 = **7.027 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.0149 ms** × 80 层 = **1.192 ms** |
| LLM Other | 85.894 | 76.2% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **0.6341 ms** × 80 层 = **50.726 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **0.3170 ms** × 80 层 = **25.363 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 417,973,248B  → 单次 **0.0683 ms** × 80 层 = **5.465 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.71): mem-op 154,402,816B  → 单次 **0.0271 ms** × 80 层 = **2.170 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.71): mem-op 154,402,816B  → 单次 **0.0271 ms** × 80 层 = **2.170 ms** |
| Logits | 0.398 | 0.4% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **0.3893 ms** × 1 层 = **0.389 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.53): mem-op 38,600,704B  → 单次 **0.0090 ms** × 1 层 = **0.009 ms** |
| **总计** | **112.678** | **100%** | |

> Vision 合计:9.38 ms(8.3%)  — LLM 合计:103.30 ms(91.7%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **2431.6** |
| **total_ms** | **105.3 ms** |
| vision_ms | 8.49 ms |
| llm_ms | 96.80 ms |
| Vision 占比 | 8.1% |
| LLM 占比 | 91.9% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 8.5 ms (8.1%)
LLM    [████████████████████████████████████    ] 96.8 ms (91.9%)
Total  ────────────────────────────────────────  105.3 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.006 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0064 ms** × 1 层 = **0.006 ms** |
| Vision Self-Attention | 5.510 | 5.4% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **0.1722 ms** × 32 层 = **5.510 ms** |
| Vision FFN | 2.414 | 2.4% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.0754 ms** × 32 层 = **2.414 ms** |
| Vision Norm | 0.409 | 0.4% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0128 ms** × 32 层 = **0.409 ms** |
| Vision Merger | 0.145 | 0.1% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.1453 ms** × 1 层 = **0.145 ms** |
| LLM Attention | 15.332 | 15.0% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **0.0988 ms** × 80 层 = **7.905 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.0791 ms** × 80 层 = **6.324 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.0138 ms** × 80 层 = **1.102 ms** |
| LLM Other | 78.285 | 76.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **0.5707 ms** × 80 层 = **45.654 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **0.2853 ms** × 80 层 = **22.827 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 417,973,248B  → 单次 **0.0683 ms** × 80 层 = **5.465 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.71): mem-op 154,402,816B  → 单次 **0.0271 ms** × 80 层 = **2.170 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.71): mem-op 154,402,816B  → 单次 **0.0271 ms** × 80 层 = **2.170 ms** |
| Logits | 0.398 | 0.4% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **0.3893 ms** × 1 层 = **0.389 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.53): mem-op 38,600,704B  → 单次 **0.0090 ms** × 1 层 = **0.009 ms** |
| **总计** | **102.501** | **100%** | |

> Vision 合计:8.49 ms(8.3%)  — LLM 合计:94.02 ms(91.7%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **2431.6** |
| **total_ms** | **105.3 ms** |
| vision_ms | 8.49 ms |
| llm_ms | 96.80 ms |
| Vision 占比 | 8.1% |
| LLM 占比 | 91.9% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 8.5 ms (8.1%)
LLM    [████████████████████████████████████    ] 96.8 ms (91.9%)
Total  ────────────────────────────────────────  105.3 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.006 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0064 ms** × 1 层 = **0.006 ms** |
| Vision Self-Attention | 5.510 | 5.4% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **0.1722 ms** × 32 层 = **5.510 ms** |
| Vision FFN | 2.414 | 2.4% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.0754 ms** × 32 层 = **2.414 ms** |
| Vision Norm | 0.409 | 0.4% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0128 ms** × 32 层 = **0.409 ms** |
| Vision Merger | 0.145 | 0.1% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.1453 ms** × 1 层 = **0.145 ms** |
| LLM Attention | 15.332 | 15.0% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **0.0988 ms** × 80 层 = **7.905 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.0791 ms** × 80 层 = **6.324 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.0138 ms** × 80 层 = **1.102 ms** |
| LLM Other | 78.285 | 76.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **0.5707 ms** × 80 层 = **45.654 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **0.2853 ms** × 80 层 = **22.827 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 417,973,248B  → 单次 **0.0683 ms** × 80 层 = **5.465 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.71): mem-op 154,402,816B  → 单次 **0.0271 ms** × 80 层 = **2.170 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.71): mem-op 154,402,816B  → 单次 **0.0271 ms** × 80 层 = **2.170 ms** |
| Logits | 0.398 | 0.4% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **0.3893 ms** × 1 层 = **0.389 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.53): mem-op 38,600,704B  → 单次 **0.0090 ms** × 1 层 = **0.009 ms** |
| **总计** | **102.501** | **100%** | |

> Vision 合计:8.49 ms(8.3%)  — LLM 合计:94.02 ms(91.7%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **980.8** |
| **total_ms** | **261.0 ms** |
| vision_ms | 21.39 ms |
| llm_ms | 239.63 ms |
| Vision 占比 | 8.2% |
| LLM 占比 | 91.8% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 21.4 ms (8.2%)
LLM    [████████████████████████████████████    ] 239.6 ms (91.8%)
Total  ────────────────────────────────────────  261.0 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.016 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0162 ms** × 1 层 = **0.016 ms** |
| Vision Self-Attention | 13.929 | 5.4% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **0.4353 ms** × 32 层 = **13.929 ms** |
| Vision FFN | 6.102 | 2.4% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.1907 ms** × 32 层 = **6.102 ms** |
| Vision Norm | 0.977 | 0.4% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0305 ms** × 32 层 = **0.977 ms** |
| Vision Merger | 0.367 | 0.1% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.3672 ms** × 1 层 = **0.367 ms** |
| LLM Attention | 38.174 | 14.9% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **0.2498 ms** × 80 层 = **19.983 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.1998 ms** × 80 层 = **15.987 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **0.0275 ms** × 80 层 = **2.204 ms** |
| LLM Other | 195.521 | 76.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **1.4426 ms** × 80 层 = **115.404 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **0.7213 ms** × 80 层 = **57.702 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 417,973,248B  → 单次 **0.1590 ms** × 80 层 = **12.717 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.76): mem-op 154,402,816B  → 单次 **0.0606 ms** × 80 层 = **4.849 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.76): mem-op 154,402,816B  → 单次 **0.0606 ms** × 80 层 = **4.849 ms** |
| Logits | 0.947 | 0.4% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **0.9298 ms** × 1 层 = **0.930 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.66): mem-op 38,600,704B  → 单次 **0.0174 ms** × 1 层 = **0.017 ms** |
| **总计** | **256.034** | **100%** | |

> Vision 合计:21.39 ms(8.4%)  — LLM 合计:234.64 ms(91.6%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **981.2** |
| **total_ms** | **260.9 ms** |
| vision_ms | 21.39 ms |
| llm_ms | 239.52 ms |
| Vision 占比 | 8.2% |
| LLM 占比 | 91.8% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 21.4 ms (8.2%)
LLM    [████████████████████████████████████    ] 239.5 ms (91.8%)
Total  ────────────────────────────────────────  260.9 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.016 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0162 ms** × 1 层 = **0.016 ms** |
| Vision Self-Attention | 13.929 | 5.4% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **0.4353 ms** × 32 层 = **13.929 ms** |
| Vision FFN | 6.102 | 2.4% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.1907 ms** × 32 层 = **6.102 ms** |
| Vision Norm | 0.977 | 0.4% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0305 ms** × 32 层 = **0.977 ms** |
| Vision Merger | 0.367 | 0.1% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.3672 ms** × 1 层 = **0.367 ms** |
| LLM Attention | 38.155 | 14.9% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **0.2497 ms** × 80 层 = **19.973 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.1997 ms** × 80 层 = **15.979 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **0.0275 ms** × 80 层 = **2.203 ms** |
| LLM Other | 195.433 | 76.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **1.4418 ms** × 80 层 = **115.346 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **0.7209 ms** × 80 层 = **57.673 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 417,973,248B  → 单次 **0.1590 ms** × 80 层 = **12.717 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.76): mem-op 154,402,816B  → 单次 **0.0606 ms** × 80 层 = **4.849 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.76): mem-op 154,402,816B  → 单次 **0.0606 ms** × 80 层 = **4.849 ms** |
| Logits | 0.947 | 0.4% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **0.9298 ms** × 1 层 = **0.930 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.66): mem-op 38,600,704B  → 单次 **0.0174 ms** × 1 层 = **0.017 ms** |
| **总计** | **255.927** | **100%** | |

> Vision 合计:21.39 ms(8.4%)  — LLM 合计:234.54 ms(91.6%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **405.8** |
| **total_ms** | **630.8 ms** |
| vision_ms | 49.55 ms |
| llm_ms | 581.28 ms |
| Vision 占比 | 7.9% |
| LLM 占比 | 92.1% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 49.6 ms (7.9%)
LLM    [████████████████████████████████████    ] 581.3 ms (92.1%)
Total  ────────────────────────────────────────  630.8 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.038 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0377 ms** × 1 层 = **0.038 ms** |
| Vision Self-Attention | 32.414 | 5.2% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.0129 ms** × 32 层 = **32.414 ms** |
| Vision FFN | 14.200 | 2.3% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.4437 ms** × 32 层 = **14.200 ms** |
| Vision Norm | 2.046 | 0.3% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0639 ms** × 32 层 = **2.046 ms** |
| Vision Merger | 0.854 | 0.1% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.8545 ms** × 1 层 = **0.854 ms** |
| LLM Attention | 94.149 | 15.2% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **0.6176 ms** × 80 层 = **49.409 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.4941 ms** × 80 层 = **39.527 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **0.0652 ms** × 80 层 = **5.213 ms** |
| LLM Other | 474.148 | 76.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **3.5667 ms** × 80 层 = **285.336 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **1.7834 ms** × 80 层 = **142.668 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 417,973,248B  → 单次 **0.3295 ms** × 80 层 = **26.363 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 154,402,816B  → 单次 **0.1236 ms** × 80 层 = **9.890 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 154,402,816B  → 单次 **0.1236 ms** × 80 层 = **9.890 ms** |
| Logits | 1.980 | 0.3% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **1.9467 ms** × 1 层 = **1.947 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.73): mem-op 38,600,704B  → 单次 **0.0332 ms** × 1 层 = **0.033 ms** |
| **总计** | **619.829** | **100%** | |

> Vision 合计:49.55 ms(8.0%)  — LLM 合计:570.28 ms(92.0%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **325.1** |
| **total_ms** | **787.5 ms** |
| vision_ms | 66.32 ms |
| llm_ms | 721.15 ms |
| Vision 占比 | 8.4% |
| LLM 占比 | 91.6% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 66.3 ms (8.4%)
LLM    [████████████████████████████████████    ] 721.2 ms (91.6%)
Total  ────────────────────────────────────────  787.5 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.051 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0514 ms** × 1 层 = **0.051 ms** |
| Vision Self-Attention | 44.153 | 5.7% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.3798 ms** × 32 层 = **44.153 ms** |
| Vision FFN | 19.343 | 2.5% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.6045 ms** × 32 层 = **19.343 ms** |
| Vision Norm | 1.606 | 0.2% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0502 ms** × 32 层 = **1.606 ms** |
| Vision Merger | 1.164 | 0.2% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **1.1639 ms** × 1 层 = **1.164 ms** |
| LLM Attention | 120.658 | 15.6% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **0.7918 ms** × 80 层 = **63.345 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.6334 ms** × 80 层 = **50.676 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00017): mem-op 1,024B  → 单次 **0.0830 ms** × 80 层 = **6.638 ms** |
| LLM Other | 585.088 | 75.6% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **4.5727 ms** × 80 层 = **365.816 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **2.2863 ms** × 80 层 = **182.908 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 417,973,248B  → 单次 **0.2592 ms** × 80 层 = **20.739 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 154,402,816B  → 单次 **0.0977 ms** × 80 层 = **7.812 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 154,402,816B  → 单次 **0.0977 ms** × 80 层 = **7.812 ms** |
| Logits | 1.554 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **1.5275 ms** × 1 层 = **1.528 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.71): mem-op 38,600,704B  → 单次 **0.0267 ms** × 1 层 = **0.027 ms** |
| **总计** | **773.617** | **100%** | |

> Vision 合计:66.32 ms(8.6%)  — LLM 合计:707.30 ms(91.4%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **1008.3** |
| **total_ms** | **253.9 ms** |
| vision_ms | 21.10 ms |
| llm_ms | 232.79 ms |
| Vision 占比 | 8.3% |
| LLM 占比 | 91.7% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 21.1 ms (8.3%)
LLM    [████████████████████████████████████    ] 232.8 ms (91.7%)
Total  ────────────────────────────────────────  253.9 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.016 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0162 ms** × 1 层 = **0.016 ms** |
| Vision Self-Attention | 13.929 | 5.6% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **0.4353 ms** × 32 层 = **13.929 ms** |
| Vision FFN | 6.102 | 2.5% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.1907 ms** × 32 层 = **6.102 ms** |
| Vision Norm | 0.682 | 0.3% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0213 ms** × 32 层 = **0.682 ms** |
| Vision Merger | 0.367 | 0.1% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.3672 ms** × 1 层 = **0.367 ms** |
| LLM Attention | 38.174 | 15.3% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **0.2498 ms** × 80 层 = **19.983 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.1998 ms** × 80 层 = **15.987 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷7.1e-05): mem-op 1,024B  → 单次 **0.0275 ms** × 80 层 = **2.204 ms** |
| LLM Other | 188.967 | 75.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **1.4426 ms** × 80 层 = **115.404 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **0.7213 ms** × 80 层 = **57.702 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 417,973,248B  → 单次 **0.1118 ms** × 80 层 = **8.948 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.74): mem-op 154,402,816B  → 单次 **0.0432 ms** × 80 层 = **3.457 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.74): mem-op 154,402,816B  → 单次 **0.0432 ms** × 80 层 = **3.457 ms** |
| Logits | 0.662 | 0.3% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **0.6489 ms** × 1 层 = **0.649 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.62): mem-op 38,600,704B  → 单次 **0.0131 ms** × 1 层 = **0.013 ms** |
| **总计** | **248.899** | **100%** | |

> Vision 合计:21.10 ms(8.5%)  — LLM 合计:227.80 ms(91.5%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **239.6** |
| **total_ms** | **1068.4 ms** |
| vision_ms | 88.27 ms |
| llm_ms | 980.10 ms |
| Vision 占比 | 8.3% |
| LLM 占比 | 91.7% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 88.3 ms (8.3%)
LLM    [████████████████████████████████████    ] 980.1 ms (91.7%)
Total  ────────────────────────────────────────  1068.4 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.067 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0671 ms** × 1 层 = **0.067 ms** |
| Vision Self-Attention | 57.639 | 5.5% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.8012 ms** × 32 层 = **57.639 ms** |
| Vision FFN | 25.251 | 2.4% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.7891 ms** × 32 层 = **25.251 ms** |
| Vision Norm | 3.790 | 0.4% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.1184 ms** × 32 层 = **3.790 ms** |
| Vision Merger | 1.519 | 0.1% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **1.5194 ms** × 1 层 = **1.519 ms** |
| LLM Attention | 157.464 | 15.0% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **1.0337 ms** × 80 层 = **82.693 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.8269 ms** × 80 层 = **66.154 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00039): mem-op 1,024B  → 单次 **0.1077 ms** × 80 层 = **8.617 ms** |
| LLM Other | 801.164 | 76.3% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **5.9694 ms** × 80 层 = **477.550 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **2.9847 ms** × 80 层 = **238.775 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 417,973,248B  → 单次 **0.6077 ms** × 80 层 = **48.617 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 154,402,816B  → 单次 **0.2264 ms** × 80 层 = **18.111 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 154,402,816B  → 单次 **0.2264 ms** × 80 层 = **18.111 ms** |
| Logits | 3.664 | 0.3% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **3.6049 ms** × 1 层 = **3.605 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.76): mem-op 38,600,704B  → 单次 **0.0588 ms** × 1 层 = **0.059 ms** |
| **总计** | **1050.557** | **100%** | |

> Vision 合计:88.27 ms(8.4%)  — LLM 合计:962.29 ms(91.6%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **219.8** |
| **total_ms** | **1164.6 ms** |
| vision_ms | 100.08 ms |
| llm_ms | 1064.56 ms |
| Vision 占比 | 8.6% |
| LLM 占比 | 91.4% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 100.1 ms (8.6%)
LLM    [████████████████████████████████████    ] 1064.6 ms (91.4%)
Total  ────────────────────────────────────────  1164.6 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.079 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0790 ms** × 1 层 = **0.079 ms** |
| Vision Self-Attention | 67.861 | 5.9% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **2.1207 ms** × 32 层 = **67.861 ms** |
| Vision FFN | 29.729 | 2.6% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.9290 ms** × 32 层 = **29.729 ms** |
| Vision Norm | 0.618 | 0.1% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0193 ms** × 32 层 = **0.618 ms** |
| Vision Merger | 1.789 | 0.2% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **1.7889 ms** × 1 层 = **1.789 ms** |
| LLM Attention | 185.359 | 16.2% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **1.2170 ms** × 80 层 = **97.357 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.9736 ms** × 80 层 = **77.886 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷6.4e-05): mem-op 1,024B  → 单次 **0.1264 ms** × 80 层 = **10.116 ms** |
| LLM Other | 857.792 | 75.0% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **7.0280 ms** × 80 层 = **562.239 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **3.5140 ms** × 80 层 = **281.120 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 417,973,248B  → 单次 **0.1016 ms** × 80 层 = **8.126 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.74): mem-op 154,402,816B  → 单次 **0.0394 ms** × 80 层 = **3.153 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.74): mem-op 154,402,816B  → 单次 **0.0394 ms** × 80 层 = **3.153 ms** |
| Logits | 0.600 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **0.5877 ms** × 1 层 = **0.588 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.6): mem-op 38,600,704B  → 单次 **0.0121 ms** × 1 层 = **0.012 ms** |
| **总计** | **1143.826** | **100%** | |

> Vision 合计:100.08 ms(8.7%)  — LLM 合计:1043.75 ms(91.3%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **2445.8** |
| **total_ms** | **104.7 ms** |
| vision_ms | 8.43 ms |
| llm_ms | 96.24 ms |
| Vision 占比 | 8.1% |
| LLM 占比 | 91.9% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 8.4 ms (8.1%)
LLM    [████████████████████████████████████    ] 96.2 ms (91.9%)
Total  ────────────────────────────────────────  104.7 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.006 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0064 ms** × 1 层 = **0.006 ms** |
| Vision Self-Attention | 5.474 | 5.4% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **0.1711 ms** × 32 层 = **5.474 ms** |
| Vision FFN | 2.398 | 2.4% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.0749 ms** × 32 层 = **2.398 ms** |
| Vision Norm | 0.409 | 0.4% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0128 ms** × 32 层 = **0.409 ms** |
| Vision Merger | 0.144 | 0.1% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.1443 ms** × 1 层 = **0.144 ms** |
| LLM Attention | 15.233 | 14.9% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **0.0982 ms** × 80 层 = **7.854 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.0785 ms** × 80 层 = **6.283 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷4.3e-05): mem-op 1,024B  → 单次 **0.0137 ms** × 80 层 = **1.096 ms** |
| LLM Other | 77.836 | 76.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **0.5669 ms** × 80 层 = **45.354 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **0.2835 ms** × 80 层 = **22.677 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.76): mem-op 417,973,248B  → 单次 **0.0683 ms** × 80 层 = **5.465 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.71): mem-op 154,402,816B  → 单次 **0.0271 ms** × 80 层 = **2.170 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.71): mem-op 154,402,816B  → 单次 **0.0271 ms** × 80 层 = **2.170 ms** |
| Logits | 0.398 | 0.4% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **0.3893 ms** × 1 层 = **0.389 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.53): mem-op 38,600,704B  → 单次 **0.0090 ms** × 1 层 = **0.009 ms** |
| **总计** | **101.900** | **100%** | |

> Vision 合计:8.43 ms(8.3%)  — LLM 合计:93.47 ms(91.7%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **325.9** |
| **total_ms** | **785.4 ms** |
| vision_ms | 64.43 ms |
| llm_ms | 721.01 ms |
| Vision 占比 | 8.2% |
| LLM 占比 | 91.8% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 64.4 ms (8.2%)
LLM    [████████████████████████████████████    ] 721.0 ms (91.8%)
Total  ────────────────────────────────────────  785.4 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.049 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0486 ms** × 1 层 = **0.049 ms** |
| Vision Self-Attention | 41.745 | 5.4% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.3045 ms** × 32 层 = **41.745 ms** |
| Vision FFN | 18.288 | 2.4% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.5715 ms** × 32 层 = **18.288 ms** |
| Vision Norm | 3.248 | 0.4% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.1015 ms** × 32 层 = **3.248 ms** |
| Vision Merger | 1.100 | 0.1% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **1.1004 ms** × 1 层 = **1.100 ms** |
| LLM Attention | 113.914 | 14.7% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **0.7475 ms** × 80 层 = **59.799 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.5980 ms** × 80 层 = **47.839 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **0.0784 ms** × 80 层 = **6.276 ms** |
| LLM Other | 590.830 | 76.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **4.3167 ms** × 80 层 = **345.339 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **2.1584 ms** × 80 层 = **172.670 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 417,973,248B  → 单次 **0.5213 ms** × 80 层 = **41.706 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 154,402,816B  → 单次 **0.1945 ms** × 80 层 = **15.558 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 154,402,816B  → 单次 **0.1945 ms** × 80 层 = **15.558 ms** |
| Logits | 3.141 | 0.4% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **3.0900 ms** × 1 层 = **3.090 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 38,600,704B  → 单次 **0.0509 ms** × 1 层 = **0.051 ms** |
| **总计** | **772.314** | **100%** | |

> Vision 合计:64.43 ms(8.3%)  — LLM 合计:707.88 ms(91.7%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **325.9** |
| **total_ms** | **785.4 ms** |
| vision_ms | 64.43 ms |
| llm_ms | 721.01 ms |
| Vision 占比 | 8.2% |
| LLM 占比 | 91.8% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 64.4 ms (8.2%)
LLM    [████████████████████████████████████    ] 721.0 ms (91.8%)
Total  ────────────────────────────────────────  785.4 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.049 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0486 ms** × 1 层 = **0.049 ms** |
| Vision Self-Attention | 41.745 | 5.4% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.3045 ms** × 32 层 = **41.745 ms** |
| Vision FFN | 18.288 | 2.4% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.5715 ms** × 32 层 = **18.288 ms** |
| Vision Norm | 3.248 | 0.4% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.1015 ms** × 32 层 = **3.248 ms** |
| Vision Merger | 1.100 | 0.1% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **1.1004 ms** × 1 层 = **1.100 ms** |
| LLM Attention | 113.914 | 14.7% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **0.7475 ms** × 80 层 = **59.799 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.5980 ms** × 80 层 = **47.839 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00034): mem-op 1,024B  → 单次 **0.0784 ms** × 80 层 = **6.276 ms** |
| LLM Other | 590.830 | 76.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **4.3167 ms** × 80 层 = **345.339 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **2.1584 ms** × 80 层 = **172.670 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.8): mem-op 417,973,248B  → 单次 **0.5213 ms** × 80 层 = **41.706 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.79): mem-op 154,402,816B  → 单次 **0.1945 ms** × 80 层 = **15.558 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.79): mem-op 154,402,816B  → 单次 **0.1945 ms** × 80 层 = **15.558 ms** |
| Logits | 3.141 | 0.4% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **3.0900 ms** × 1 层 = **3.090 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.75): mem-op 38,600,704B  → 单次 **0.0509 ms** × 1 层 = **0.051 ms** |
| **总计** | **772.314** | **100%** | |

> Vision 合计:64.43 ms(8.3%)  — LLM 合计:707.88 ms(91.7%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **425.3** |
| **total_ms** | **601.9 ms** |
| vision_ms | 50.00 ms |
| llm_ms | 551.88 ms |
| Vision 占比 | 8.3% |
| LLM 占比 | 91.7% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 50.0 ms (8.3%)
LLM    [████████████████████████████████████    ] 551.9 ms (91.7%)
Total  ────────────────────────────────────────  601.9 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.038 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0383 ms** × 1 层 = **0.038 ms** |
| Vision Self-Attention | 32.878 | 5.6% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.0274 ms** × 32 层 = **32.878 ms** |
| Vision FFN | 14.403 | 2.4% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.4501 ms** × 32 层 = **14.403 ms** |
| Vision Norm | 1.819 | 0.3% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0568 ms** × 32 层 = **1.819 ms** |
| Vision Merger | 0.867 | 0.1% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.8667 ms** × 1 层 = **0.867 ms** |
| LLM Attention | 89.887 | 15.2% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **0.5896 ms** × 80 层 = **47.168 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.4717 ms** × 80 层 = **37.735 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00019): mem-op 1,024B  → 单次 **0.0623 ms** × 80 层 = **4.984 ms** |
| LLM Other | 449.693 | 76.0% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **3.4050 ms** × 80 层 = **272.398 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **1.7025 ms** × 80 层 = **136.199 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 417,973,248B  → 单次 **0.2933 ms** × 80 层 = **23.461 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 154,402,816B  → 单次 **0.1102 ms** × 80 层 = **8.818 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 154,402,816B  → 单次 **0.1102 ms** × 80 层 = **8.818 ms** |
| Logits | 1.760 | 0.3% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **1.7304 ms** × 1 层 = **1.730 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.72): mem-op 38,600,704B  → 单次 **0.0298 ms** × 1 层 = **0.030 ms** |
| **总计** | **591.345** | **100%** | |

> Vision 合计:50.00 ms(8.5%)  — LLM 合计:541.34 ms(91.5%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **281.4** |
| **total_ms** | **909.7 ms** |
| vision_ms | 76.12 ms |
| llm_ms | 833.58 ms |
| Vision 占比 | 8.4% |
| LLM 占比 | 91.6% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 76.1 ms (8.4%)
LLM    [████████████████████████████████████    ] 833.6 ms (91.6%)
Total  ────────────────────────────────────────  909.7 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.059 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0586 ms** × 1 层 = **0.059 ms** |
| Vision Self-Attention | 50.277 | 5.6% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.5711 ms** × 32 层 = **50.277 ms** |
| Vision FFN | 22.025 | 2.5% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.6883 ms** × 32 层 = **22.025 ms** |
| Vision Norm | 2.436 | 0.3% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0761 ms** × 32 层 = **2.436 ms** |
| Vision Merger | 1.325 | 0.1% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **1.3253 ms** × 1 层 = **1.325 ms** |
| LLM Attention | 137.120 | 15.3% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **0.9000 ms** × 80 层 = **71.998 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.7200 ms** × 80 层 = **57.599 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00025): mem-op 1,024B  → 单次 **0.0940 ms** × 80 层 = **7.523 ms** |
| LLM Other | 678.482 | 75.9% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **5.1974 ms** × 80 层 = **415.791 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **2.5987 ms** × 80 层 = **207.895 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 417,973,248B  → 单次 **0.3917 ms** × 80 层 = **31.339 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 154,402,816B  → 单次 **0.1466 ms** × 80 层 = **11.728 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 154,402,816B  → 单次 **0.1466 ms** × 80 层 = **11.728 ms** |
| Logits | 2.356 | 0.3% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **2.3175 ms** × 1 层 = **2.317 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.74): mem-op 38,600,704B  → 单次 **0.0389 ms** × 1 层 = **0.039 ms** |
| **总计** | **894.080** | **100%** | |

> Vision 合计:76.12 ms(8.5%)  — LLM 合计:817.96 ms(91.5%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **492.2** |
| **total_ms** | **520.1 ms** |
| vision_ms | 45.19 ms |
| llm_ms | 474.95 ms |
| Vision 占比 | 8.7% |
| LLM 占比 | 91.3% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 45.2 ms (8.7%)
LLM    [████████████████████████████████████    ] 474.9 ms (91.3%)
Total  ────────────────────────────────────────  520.1 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.034 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0343 ms** × 1 层 = **0.034 ms** |
| Vision Self-Attention | 29.436 | 5.8% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **0.9199 ms** × 32 层 = **29.436 ms** |
| Vision FFN | 12.895 | 2.5% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.4030 ms** × 32 层 = **12.895 ms** |
| Vision Norm | 2.050 | 0.4% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0641 ms** × 32 层 = **2.050 ms** |
| Vision Merger | 0.776 | 0.2% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.7759 ms** × 1 层 = **0.776 ms** |
| LLM Attention | 75.351 | 14.7% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **0.4941 ms** × 80 层 = **39.527 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.3953 ms** × 80 层 = **31.622 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00021): mem-op 1,024B  → 单次 **0.0525 ms** × 80 层 = **4.202 ms** |
| LLM Other | 388.633 | 76.0% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **2.8534 ms** × 80 层 = **228.269 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **1.4267 ms** × 80 层 = **114.135 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 417,973,248B  → 单次 **0.3302 ms** × 80 层 = **26.412 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.78): mem-op 154,402,816B  → 单次 **0.1239 ms** × 80 层 = **9.908 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.78): mem-op 154,402,816B  → 单次 **0.1239 ms** × 80 层 = **9.908 ms** |
| Logits | 1.984 | 0.4% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **1.9503 ms** × 1 层 = **1.950 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.73): mem-op 38,600,704B  → 单次 **0.0332 ms** × 1 层 = **0.033 ms** |
| **总计** | **511.158** | **100%** | |

> Vision 合计:45.19 ms(8.8%)  — LLM 合计:465.97 ms(91.2%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **436.4** |
| **total_ms** | **586.6 ms** |
| vision_ms | 49.61 ms |
| llm_ms | 536.95 ms |
| Vision 占比 | 8.5% |
| LLM 占比 | 91.5% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 49.6 ms (8.5%)
LLM    [████████████████████████████████████    ] 537.0 ms (91.5%)
Total  ────────────────────────────────────────  586.6 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.039 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0387 ms** × 1 层 = **0.039 ms** |
| Vision Self-Attention | 33.195 | 5.8% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.0373 ms** × 32 层 = **33.195 ms** |
| Vision FFN | 14.542 | 2.5% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.4544 ms** × 32 层 = **14.542 ms** |
| Vision Norm | 0.963 | 0.2% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0301 ms** × 32 层 = **0.963 ms** |
| Vision Merger | 0.875 | 0.2% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.8750 ms** × 1 层 = **0.875 ms** |
| LLM Attention | 90.751 | 15.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **0.5953 ms** × 80 层 = **47.623 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.4762 ms** × 80 层 = **38.098 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **0.0629 ms** × 80 层 = **5.030 ms** |
| LLM Other | 434.630 | 75.5% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **3.4378 ms** × 80 层 = **275.023 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **1.7189 ms** × 80 层 = **137.512 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 417,973,248B  → 单次 **0.1567 ms** × 80 层 = **12.533 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.76): mem-op 154,402,816B  → 单次 **0.0598 ms** × 80 层 = **4.781 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.76): mem-op 154,402,816B  → 单次 **0.0598 ms** × 80 层 = **4.781 ms** |
| Logits | 0.933 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **0.9161 ms** × 1 层 = **0.916 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.66): mem-op 38,600,704B  → 单次 **0.0172 ms** × 1 层 = **0.017 ms** |
| **总计** | **575.928** | **100%** | |

> Vision 合计:49.61 ms(8.6%)  — LLM 合计:526.32 ms(91.4%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **404.1** |
| **total_ms** | **633.5 ms** |
| vision_ms | 53.68 ms |
| llm_ms | 579.80 ms |
| Vision 占比 | 8.5% |
| LLM 占比 | 91.5% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 53.7 ms (8.5%)
LLM    [████████████████████████████████████    ] 579.8 ms (91.5%)
Total  ────────────────────────────────────────  633.5 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.042 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0419 ms** × 1 层 = **0.042 ms** |
| Vision Self-Attention | 35.968 | 5.8% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.1240 ms** × 32 层 = **35.968 ms** |
| Vision FFN | 15.757 | 2.5% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.4924 ms** × 32 层 = **15.757 ms** |
| Vision Norm | 0.963 | 0.2% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0301 ms** × 32 层 = **0.963 ms** |
| Vision Merger | 0.948 | 0.2% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **0.9482 ms** × 1 层 = **0.948 ms** |
| LLM Attention | 98.320 | 15.8% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **0.6450 ms** × 80 层 = **51.602 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.5160 ms** × 80 层 = **41.282 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.0001): mem-op 1,024B  → 单次 **0.0680 ms** × 80 层 = **5.437 ms** |
| LLM Other | 469.098 | 75.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **3.7250 ms** × 80 层 = **298.001 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **1.8625 ms** × 80 层 = **149.001 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.78): mem-op 417,973,248B  → 单次 **0.1567 ms** × 80 层 = **12.533 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.76): mem-op 154,402,816B  → 单次 **0.0598 ms** × 80 层 = **4.781 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.76): mem-op 154,402,816B  → 单次 **0.0598 ms** × 80 层 = **4.781 ms** |
| Logits | 0.933 | 0.2% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **0.9161 ms** × 1 层 = **0.916 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.66): mem-op 38,600,704B  → 单次 **0.0172 ms** × 1 层 = **0.017 ms** |
| **总计** | **622.030** | **100%** | |

> Vision 合计:53.68 ms(8.6%)  — LLM 合计:568.35 ms(91.4%)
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
| 模型 | `Qwen/Qwen2.5-VL-72B-Instruct` |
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
| **tokens/GPU/s** | **260.2** |
| **total_ms** | **983.8 ms** |
| vision_ms | 83.44 ms |
| llm_ms | 900.34 ms |
| Vision 占比 | 8.5% |
| LLM 占比 | 91.5% |
### Vision vs LLM 阶段拆分

```
Vision [███                                     ] 83.4 ms (8.5%)
LLM    [████████████████████████████████████    ] 900.3 ms (91.5%)
Total  ────────────────────────────────────────  983.8 ms
```
### 大类耗时

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Vision Patch Embed | 0.065 | 0.0% | `patch_embed` (analytical_ViTPatchEmbed, compute): num_tokens=5,329, hidden_size=1,280, patch_pixels=588  → 单次 **0.0652 ms** × 1 层 = **0.065 ms** |
| Vision Self-Attention | 55.999 | 5.8% | `self_attn` (analytical_ViTSelfAttn, compute): num_tokens=5,329, hidden_size=1,280, num_heads=16  → 单次 **1.7500 ms** × 32 层 = **55.999 ms** |
| Vision FFN | 24.532 | 2.5% | `ffn` (analytical_ViTFFN, compute): num_tokens=5,329, hidden_size=1,280, intermediate_size=3,456  → 单次 **0.7666 ms** × 32 层 = **24.532 ms** |
| Vision Norm | 1.364 | 0.1% | `norms_and_residuals` (analytical_ViTNorm, memory): num_tokens=5,329, hidden_size=1,280, layers=32  → 单次 **0.0426 ms** × 32 层 = **1.364 ms** |
| Vision Merger | 1.476 | 0.2% | `merger` (analytical_VisionMergerMLP, compute): num_tokens_in=5,329, num_tokens_out=1,332, hidden_size=1,280  → 单次 **1.4762 ms** × 1 层 = **1.476 ms** |
| LLM Attention | 153.298 | 15.9% | `context_qkv_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×10240×8192 (fp8)  → 单次 **1.0063 ms** × 80 层 = **80.503 ms**<br>`context_proj_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×8192 (fp8)  → 单次 **0.8050 ms** × 80 层 = **64.403 ms**<br>`context_attention` (query_mem_op, memory, empirical ÷0.00014): mem-op 1,024B  → 单次 **0.1049 ms** × 80 层 = **8.392 ms** |
| LLM Other | 728.362 | 75.4% | `context_gate_ffn1_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×59136×8192 (fp8)  → 单次 **5.8113 ms** × 80 层 = **464.907 ms**<br>`context_ffn2_gemm` (query_gemm, compute, empirical ÷0.8): GEMM 2356×8192×29568 (fp8)  → 单次 **2.9057 ms** × 80 层 = **232.453 ms**<br>`context_act_gate` (query_mem_op, memory, empirical ÷0.79): mem-op 417,973,248B  → 单次 **0.2207 ms** × 80 层 = **17.656 ms**<br>`context_add_norm_1` (query_mem_op, memory, empirical ÷0.77): mem-op 154,402,816B  → 单次 **0.0834 ms** × 80 层 = **6.673 ms**<br>`context_add_norm_2` (query_mem_op, memory, empirical ÷0.77): mem-op 154,402,816B  → 单次 **0.0834 ms** × 80 层 = **6.673 ms** |
| Logits | 1.321 | 0.1% | `context_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 1×152064×8192 (float16)  → 单次 **1.2978 ms** × 1 层 = **1.298 ms**<br>`context_embedding` (query_mem_op, memory, empirical ÷0.7): mem-op 38,600,704B  → 单次 **0.0231 ms** × 1 层 = **0.023 ms** |
| **总计** | **966.418** | **100%** | |

> Vision 合计:83.44 ms(8.6%)  — LLM 合计:882.98 ms(91.4%)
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
