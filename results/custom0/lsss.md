# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system h20 b200_sxm --model deepseek-ai/DeepSeek-V3 --tp 1 --dp 8 --ep 8 --quant fp8 --db-mode empirical --tpot-slo 50 --isl 4000 --osl 200 --wordy --report results/custom0/lsss.md
```
# 紧凑汇总

> **模型**:deepseek-ai/DeepSeek-V3  **量化**:`fp8`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 |
| --- | --- | --- | --- | --- | --- | --- |
| `h20` | `EMPIRICAL` | 1/8/8 | 2 | **48** | 9.7% | 1.00x |
| `b200_sxm` | `EMPIRICAL` | 1/8/8 | 82 | **1644** | 15.7% | 34.48x |

# 执行总结 (decode)

> **模型**:deepseek-ai/DeepSeek-V3  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`fp8` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TPOT | ISL=4000 tok/s/gpu |
| --- | --- | --- | --- | --- |
| `h20` | `EMPIRICAL` | 2 | 41.9 ms | **48** |
| `b200_sxm` | `EMPIRICAL` | 82 | 49.9 ms | **1644** |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% |
| --- | --- | --- | --- | --- |
| `h20` | `EMPIRICAL` | 9.7% | 40.6% | 0% |
| `b200_sxm` | `EMPIRICAL` | 15.7% | 41.6% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TPOT ms | `h20` (EMPIRICAL) tok/s/gpu | `b200_sxm` (EMPIRICAL) BS | `b200_sxm` (EMPIRICAL) TPOT ms | `b200_sxm` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- |
| 4000 | 2 | 41.9 | **48** | 82 | 49.9 | **1644** |
# 各 ISL 详细拆解

## ISL=4000, `h20` (EMPIRICAL), BS=2, TPOT=41.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 8.349 | 19.9% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=2 s=4176 n=?/n_kv=? h=?  → 单次 **0.1272 ms** × 61 层 = **7.762 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.0023): mem-op 28,672B  → 单次 **0.0030 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.369 | 0.9% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.0092): mem-op 114,688B  → 单次 **0.0030 ms** × 61 层 = **0.185 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.002): mem-op 24,576B  → 单次 **0.0030 ms** × 61 层 = **0.183 ms** |
| * GEMM | 2.017 | 4.8% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×4096×7168 (fp8)  → 单次 **0.0140 ms** × 61 层 = **0.851 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×2112×7168 (fp8)  → 单次 **0.0096 ms** × 61 层 = **0.587 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 2×7168×2048 (fp8)  → 单次 **0.0095 ms** × 61 层 = **0.578 ms** |
| * MoE Communication | 4.990 | 11.9% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=2·topk=8, H=7168, D+C=114,688+229,376B, intra on bw=450,000,000,000B/s  → 单次 **0.0818 ms** × 61 层 = **4.990 ms** |
| * MoE Compute | 26.221 | 62.5% | `generation_moe` (query_moe, memory, empirical ÷0.4): MoE tok=16·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.4299 ms** × 61 层 = **26.221 ms** |
| **总计** | **41.948** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:41.95 ms(100.0%)  — 通信/计算 = 0.00×

## ISL=4000, `b200_sxm` (EMPIRICAL), BS=82, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 13.699 | 27.5% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=82 s=4176 n=?/n_kv=? h=?  → 单次 **0.2171 ms** × 61 层 = **13.242 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×2112×7168 (fp8)  → 单次 **0.0075 ms** × 61 层 = **0.457 ms** |
| Logits + Other | 0.003 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.046): mem-op 1,175,552B  → 单次 **0.0032 ms** × 1 层 = **0.003 ms** |
| * Elementwise / Norm | 0.420 | 0.8% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.16): mem-op 4,702,208B  → 单次 **0.0037 ms** × 61 层 = **0.228 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.04): mem-op 1,007,616B  → 单次 **0.0032 ms** × 61 层 = **0.193 ms** |
| * GEMM | 1.502 | 3.0% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×4096×7168 (fp8)  → 单次 **0.0097 ms** × 61 层 = **0.594 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×2112×7168 (fp8)  → 单次 **0.0075 ms** × 61 层 = **0.457 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 82×7168×2048 (fp8)  → 单次 **0.0074 ms** × 61 层 = **0.452 ms** |
| * MoE Communication | 7.130 | 14.3% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=82·topk=8, H=7168, D+C=4,702,208+9,404,416B, intra on bw=900,000,000,000B/s  → 单次 **0.1169 ms** × 61 层 = **7.130 ms** |
| * MoE Compute | 27.121 | 54.4% | `generation_moe` (query_moe, memory, empirical ÷0.4): MoE tok=656·topk=8, H=7168, I=2048, E=256/EP=8  → 单次 **0.4446 ms** × 61 层 = **27.121 ms** |
| **总计** | **49.875** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.88 ms(100.0%)  — 通信/计算 = 0.00×

## 通信 vs 计算汇总


**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 41.95 | 100.0% | 0.00× |

**`b200_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.88 | 100.0% | 0.00× |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | b200_sxm | 对比(vs h20) |
|---|---|---|---|
| HBM 容量 | 141 GiB | 180 GiB | b200_sxm=1.28× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | b200_sxm=1.95× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2250 TFLOPS | b200_sxm=15.20× |
| FP8 TFLOPS | 296 TFLOPS | 4500 TFLOPS | b200_sxm=15.20× |
| FP4 TFLOPS | — | 9000 TFLOPS | b200_sxm=— |
| TDP | 400 W | 1000 W | b200_sxm=2.50× |
| SM 架构版本 | 90 | 100 | — |
| 每节点 GPU 数 | 8 | 8 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | b200_sxm=2.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 100 GB/s | b200_sxm=2.00× |
| 互联拓扑 | nvswitch | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 128 GB/s | b200_sxm=2.00× |

## 端到端对比

| 指标 | h20 | b200_sxm | 对比(vs h20) |
|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | — |
| **local batch(per-DP)** | **2** | **82** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 16 | 656 | — |
| 单 decode step 延时(= TPOT) | 41.948 ms | 49.874 ms | b200_sxm=1.19×  (越低越好) |
| tokens/s/gpu | 47.678 | 1644.133 | b200_sxm=34.48×  (越高越好) |
| Σ sol_math(SDK 口径) | 4.069 ms | 7.810 ms | b200_sxm=1.92×  (越低越好) |
| Σ sol_mem(SDK 口径) | 17.031 ms | 20.753 ms | b200_sxm=1.22×  (越低越好) |
| MFU | 9.70 % | 15.66 % | b200_sxm=1.61×  (越高越好) |
| MBU | 40.60 % | 41.61 % | b200_sxm=1.02×  (越高越好) |
| 显存合计 / 容量 | 90.6 / 141 GiB (✅) | 101.6 / 180 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | b200_sxm |
|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=2  TPOT=41.95ms  tok/s/gpu=47.7 | max_bs=82  TPOT=49.87ms  tok/s/gpu=1644.1 |

## 大类耗时对比

| 算子大类 | h20 | b200_sxm | 差值(vs h20) | 比率 |
|---|---|---|---|---|
| MoE 计算 | 26.221 ms | 27.121 ms | +0.899 ms | 1.03× |
| Attention | 7.762 ms | 13.242 ms | +5.480 ms | 1.71× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.990 ms | 7.130 ms | +2.140 ms | 1.43× |
| GEMM | 2.604 ms | 1.959 ms | -0.645 ms | 0.75× |
| Elementwise / Norm | 0.372 ms | 0.424 ms | +0.052 ms | 1.14× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **47.7**,`b200_sxm` = **1644.1**,后者高 **34.48×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- **TPOT SLO 限制**:在 bs=2 时 TPOT 已 = **41.95 ms**,逼近 SLO,再加 batch 会超标。  此时显存只占 90.6 / 141 GiB,HBM 还有富余 → **瓶颈不在显存,而在延时**。

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `b200_sxm` ms(占比) |
|---|---|---|
| MoE 计算 | 26.221  (62.5%) | 27.121  (54.4%) |
| Attention | 7.762  (18.5%) | 13.242  (26.6%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.990  (11.9%) | 7.130  (14.3%) |
| GEMM | 2.604  (6.2%) | 1.959  (3.9%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **26.22 ms**,占 63%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 13.44 ms(省 12.78 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **7.76 ms**,占 19%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`b200_sxm` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `b200_sxm` 的 mem_bw,这段延时会降到 ≈ 3.98 ms(省 3.78 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **4.99 ms**,占 12%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`b200_sxm` = 4.500e+15(差 **15.20×**)。  若 `h20` 拥有 `b200_sxm` 的 tc_flops,这段延时会降到 ≈ 0.33 ms(省 4.66 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=8 × per-DP):**16**

### 在 max_bs=2 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 41.948 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 23.84 |
| **tokens/s/gpu(单卡吞吐)** | **47.7** |
| tokens/s(整集群 / 单 decode worker) | 381.4 |
| seq/s(请求速率) | 1.917 |
| seq/s/gpu | 0.2400 |

### 在 max_bs=2 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 0.27 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **90.59** / 141.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=2 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`h20`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=2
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
| 单 decode step 延时(= TPOT) | **41.948 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 41.948 ms |
| TPOT(decode 平均每 token) | 41.948 ms |
| tokens/s/gpu | 47.7 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 4.069 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 17.031 ms |
| MFU(Σ sol_math / 每步实测) | 9.70% |
| MBU(Σ sol_mem / 每步实测)  | 40.60% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 0.27 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **90.59** / 141.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 26.221 | 62.5% | 8 |
| Attention | 7.762 | 18.5% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.990 | 11.9% | 8 |
| GEMM | 2.604 | 6.2% | 32 |
| Elementwise / Norm | 0.372 | 0.9% | 24 |
| **合计** | **41.948** | 100.0% | 80 |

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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.00232428` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.0092168` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.00199307` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |


# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**82**
- **全局 batch**(DP=8 × per-DP):**656**

### 在 max_bs=82 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.874 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.05 |
| **tokens/s/gpu(单卡吞吐)** | **1644.1** |
| tokens/s(整集群 / 单 decode worker) | 13153.1 |
| seq/s(请求速率) | 66.096 |
| seq/s/gpu | 8.2620 |

### 在 max_bs=82 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 86.01 |
| KV cache         | 11.27 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **101.58** / 180.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=82 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`b200_sxm`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=200, BS=82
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
| 单 decode step 延时(= TPOT) | **49.874 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.875 ms |
| TPOT(decode 平均每 token) | 49.874 ms |
| tokens/s/gpu | 1644.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 7.810 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 20.753 ms |
| MFU(Σ sol_math / 每步实测) | 15.66% |
| MBU(Σ sol_mem / 每步实测)  | 41.61% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 86.01 |
| KV cache          | 11.27 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **101.58** / 180.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 27.121 | 54.4% | 8 |
| Attention | 13.242 | 26.6% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 7.130 | 14.3% | 8 |
| GEMM | 1.959 | 3.9% | 32 |
| Elementwise / Norm | 0.424 | 0.8% | 24 |
| **合计** | **49.875** | 100.0% | 80 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,250,000,000,000,000` |
| `fp8_tc_flops` | `4,500,000,000,000,000` |
| `fp4_tc_flops` | `9,000,000,000,000,000` |
| `int8_tc_flops` | `4,500,000,000,000,000` |
| `tc_flops_fp8` | `4,500,000,000,000,000` |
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
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.0398905` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |

