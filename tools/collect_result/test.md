# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system h20 gb200 --model deepseek-ai/DeepSeek-V3 --best-parallel --wordy --quant fp8 --db-mode empirical --tpot-slo 50 --isl 4000 --osl 200
```
# 紧凑汇总

> **模型**:deepseek-ai/DeepSeek-V3  **量化**:`fp8`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 |
| --- | --- | --- | --- | --- | --- | --- |
| `h20` | `EMPIRICAL` | 1/8/8 | 2 | **48** | 9.7% | 1.00x |
| `gb200` | `EMPIRICAL` | 1/64/64 | 235 | **4712** | 33.3% | 98.82x |

# 执行总结 (decode)

> **模型**:deepseek-ai/DeepSeek-V3  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`fp8` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TPOT | ISL=4000 tok/s/gpu |
| --- | --- | --- | --- | --- |
| `h20` | `EMPIRICAL` | 2 | 41.9 ms | **48** |
| `gb200` | `EMPIRICAL` | 235 | 49.9 ms | **4712** |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% |
| --- | --- | --- | --- | --- |
| `h20` | `EMPIRICAL` | 9.7% | 40.6% | 0% |
| `gb200` | `EMPIRICAL` | 33.3% | 48.3% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `h20` (EMPIRICAL) BS | `h20` (EMPIRICAL) TPOT ms | `h20` (EMPIRICAL) tok/s/gpu | `gb200` (EMPIRICAL) BS | `gb200` (EMPIRICAL) TPOT ms | `gb200` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- |
| 4000 | 2 | 41.9 | **48** | 235 | 49.9 | **4712** |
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

## ISL=4000, `gb200` (EMPIRICAL), BS=235, TPOT=49.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 31.431 | 63.0% | `generation_attention` (query_wideep_generation_mla, memory, empirical ÷0.7): attn b=235 s=4176 n=?/n_kv=? h=?  → 单次 **0.5076 ms** × 61 层 = **30.961 ms**<br>`generation_qkv_a_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 235×2112×7168 (fp8)  → 单次 **0.0077 ms** × 61 层 = **0.470 ms** |
| Logits + Other | 0.004 | 0.0% | `generation_embedding` (query_mem_op, memory, empirical ÷0.12): mem-op 3,368,960B  → 单次 **0.0035 ms** × 1 层 = **0.004 ms** |
| * Elementwise / Norm | 0.522 | 1.0% | `generation_add_norm_1` (query_mem_op, memory, empirical ÷0.33): mem-op 13,475,840B  → 单次 **0.0051 ms** × 61 层 = **0.311 ms**<br>`generation_act_gate` (query_mem_op, memory, empirical ÷0.1): mem-op 2,887,680B  → 单次 **0.0035 ms** × 61 层 = **0.211 ms** |
| * GEMM | 1.546 | 3.1% | `generation_gate_ffn1_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 235×4096×7168 (fp8)  → 单次 **0.0100 ms** × 61 层 = **0.610 ms**<br>`generation_downscale_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 235×2112×7168 (fp8)  → 单次 **0.0077 ms** × 61 层 = **0.470 ms**<br>`generation_ffn2_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 235×7168×2048 (fp8)  → 单次 **0.0076 ms** × 61 层 = **0.466 ms** |
| * MoE Communication | 11.327 | 22.7% | `generation_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=235·topk=8, H=7168, D+C=13,475,840+26,951,680B, intra+inter×16 on bw=900,000,000,000B/s ∥ 9.000e+11B/s  → 单次 **0.1857 ms** × 61 层 = **11.327 ms** |
| * MoE Compute | 5.051 | 10.1% | `generation_moe` (query_moe, compute, empirical ÷0.4): MoE tok=15040·topk=8, H=7168, I=2048, E=256/EP=64  → 单次 **0.0828 ms** × 61 层 = **5.051 ms** |
| **总计** | **49.880** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49.88 ms(100.0%)  — 通信/计算 = 0.00×

## 通信 vs 计算汇总


**`h20` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 41.95 | 100.0% | 0.00× |

**`gb200` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 4000 | 0.00 | 0.0% | 49.88 | 100.0% | 0.00× |

# 系统对比总览

## 硬件规格对比

| 指标 | h20 | gb200 | 对比(vs h20) |
|---|---|---|---|
| HBM 容量 | 141 GiB | 185 GiB | gb200=1.31× |
| HBM 带宽 | 4.1 TB/s | 8.0 TB/s | gb200=1.95× |
| BF16/FP16 TFLOPS | 148 TFLOPS | 2500 TFLOPS | gb200=16.89× |
| FP8 TFLOPS | 296 TFLOPS | 5000 TFLOPS | gb200=16.89× |
| FP4 TFLOPS | — | 10000 TFLOPS | gb200=— |
| TDP | 400 W | 1200 W | gb200=3.00× |
| SM 架构版本 | 90 | 100 | — |
| 每节点 GPU 数 | 8 | 4 | — |
| 节点内单 GPU 带宽 | 450 GB/s | 900 GB/s | gb200=2.00× |
| 节点间单 GPU 带宽 | 50 GB/s | 900 GB/s | gb200=18.00× |
| 互联拓扑 | nvswitch | nvswitch | — |
| PCIe 带宽 | 64 GB/s | 64 GB/s | gb200=1.00× |

## 端到端对比

| 指标 | h20 | gb200 | 对比(vs h20) |
|---|---|---|---|
| 量化预设(preset) | `fp8` | `fp8` | — |
| **local batch(per-DP)** | **2** | **235** | ⚠️ batch 不同,下面数值非 iso-workload |
| global batch(DP×per-DP) | 16 | 15040 | — |
| 单 decode step 延时(= TPOT) | 41.948 ms | 49.877 ms | gb200=1.19×  (越低越好) |
| tokens/s/gpu | 47.678 | 4711.580 | gb200=98.82×  (越高越好) |
| Σ sol_math(SDK 口径) | 4.069 ms | 16.612 ms | gb200=4.08×  (越低越好) |
| Σ sol_mem(SDK 口径) | 17.031 ms | 24.071 ms | gb200=1.41×  (越低越好) |
| MFU | 9.70 % | 33.30 % | gb200=3.43×  (越高越好) |
| MBU | 40.60 % | 48.26 % | gb200=1.19×  (越高越好) |
| 显存合计 / 容量 | 90.6 / 141 GiB (✅) | 52.7 / 185 GiB (✅) | — |

## SLO / max-batch 对比

| 指标 | h20 | gb200 |
|---|---|---|
| SLO 下最大 batch / 实测 | max_bs=2  TPOT=41.95ms  tok/s/gpu=47.7 | max_bs=235  TPOT=49.88ms  tok/s/gpu=4711.6 |

## 大类耗时对比

| 算子大类 | h20 | gb200 | 差值(vs h20) | 比率 |
|---|---|---|---|---|
| Attention | 7.762 ms | 30.961 ms | +23.199 ms | 3.99× |
| MoE 计算 | 26.221 ms | 5.051 ms | -21.171 ms | 0.19× |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.990 ms | 11.327 ms | +6.338 ms | 2.27× |
| GEMM | 2.604 ms | 2.016 ms | -0.588 ms | 0.77× |
| Elementwise / Norm | 0.372 ms | 0.525 ms | +0.154 ms | 1.41× |

## 瓶颈与根因

**问题**:在 TPOT SLO 约束下,`h20` 单卡吞吐(tokens/s/gpu)= **47.7**,`gb200` = **4711.6**,后者高 **98.82×**。问:为什么 `h20` 吞吐更低?

### 第一步:`h20` 的 max batch 受什么限制?

- **TPOT SLO 限制**:在 bs=2 时 TPOT 已 = **41.95 ms**,逼近 SLO,再加 batch 会超标。  此时显存只占 90.6 / 141 GiB,HBM 还有富余 → **瓶颈不在显存,而在延时**。

### 第二步:在各自 max_bs 上,哪个 stage 占了 `h20` 的 TPOT?

| 算子大类 | `h20` ms(占比) | `gb200` ms(占比) |
|---|---|---|
| MoE 计算 | 26.221  (62.5%) | 5.051  (10.1%) |
| Attention | 7.762  (18.5%) | 30.961  (62.1%) |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 4.990  (11.9%) | 11.327  (22.7%) |
| GEMM | 2.604  (6.2%) | 2.016  (4.0%) |

### 第三步:根因 —— 哪个硬件轴让 `h20` 受限?

- **MoE 计算**(`h20` 耗 **26.22 ms**,占 63%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`gb200` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `gb200` 的 mem_bw,这段延时会降到 ≈ 13.44 ms(省 12.78 ms),TPOT 放松后 max batch 才能拉大。
- **Attention**(`h20` 耗 **7.76 ms**,占 19%):主导性质 `memory` → 关键轴是 **`mem_bw`**。  `h20` 此轴 = 4.100e+12,`gb200` = 8.000e+12(差 **1.95×**)。  若 `h20` 拥有 `gb200` 的 mem_bw,这段延时会降到 ≈ 3.98 ms(省 3.78 ms),TPOT 放松后 max batch 才能拉大。
- **MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等)**(`h20` 耗 **4.99 ms**,占 12%):主导性质 `compute` → 关键轴是 **`tc_flops`**。  `h20` 此轴 = 2.960e+14,`gb200` = 5.000e+15(差 **16.89×**)。  若 `h20` 拥有 `gb200` 的 tc_flops,这段延时会降到 ≈ 0.30 ms(省 4.69 ms),TPOT 放松后 max batch 才能拉大。


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**2**
- **全局 batch**(DP=1 × per-DP):**2**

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


# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**235**
- **全局 batch**(DP=1 × per-DP):**235**

### 在 max_bs=235 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 49.877 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 20.05 |
| **tokens/s/gpu(单卡吞吐)** | **4711.6** |
| tokens/s(整集群 / 单 decode worker) | 301541.1 |
| seq/s(请求速率) | 1515.282 |
| seq/s/gpu | 23.6760 |

### 在 max_bs=235 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 15.96 |
| KV cache         | 32.30 |
| 激活 activations | 0.22 |
| NCCL / 其他       | 4.20 |
| **合计**          | **52.67** / 185.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=235 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

## 配置

- **系统**:`gb200`
- **模型**:`deepseek-ai/DeepSeek-V3`
- **并行度**:TP=1, DP=64, EP=64, MoE-TP=1, PP=1  → 单 worker 用 **64 张** GPU
- **shape**:ISL=4000, OSL=200, BS=235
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
| 单 decode step 延时(= TPOT) | **49.877 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 49.880 ms |
| TPOT(decode 平均每 token) | 49.877 ms |
| tokens/s/gpu | 4711.6 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 16.612 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 24.071 ms |
| MFU(Σ sol_math / 每步实测) | 33.30% |
| MBU(Σ sol_mem / 每步实测)  | 48.26% |

### 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 15.96 |
| KV cache          | 32.30 |
| 激活 activations  | 0.22 |
| NCCL / 其他        | 4.20 |
| **合计**           | **52.67** / 185.0  (✅ 装得下) |

## 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 30.961 | 62.1% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 11.327 | 22.7% | 8 |
| MoE 计算 | 5.051 | 10.1% | 8 |
| GEMM | 2.016 | 4.0% | 32 |
| Elementwise / Norm | 0.525 | 1.1% | 24 |
| **合计** | **49.880** | 100.0% | 80 |

## 魔数常量汇总(Magic Number Reference)

### 硬件常量(来自 system YAML)

| 名称 | 值 |
|---|---|
| `float16_tc_flops` | `2,500,000,000,000,000` |
| `fp8_tc_flops` | `5,000,000,000,000,000` |
| `fp4_tc_flops` | `10,000,000,000,000,000` |
| `int8_tc_flops` | `5,000,000,000,000,000` |
| `tc_flops_fp8` | `5,000,000,000,000,000` |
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
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.119419` | `final = sol_time / scale` |
| `query_mem_op/generation_add_norm_1/EMPIRICAL` | `0.329928` | `final = sol_time / scale` |
| `query_gemm/generation_downscale_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_wideep_generation_mla/generation_attention/EMPIRICAL` | `0.7` | `final = sol_time / scale` |
| `query_gemm/generation_gate_ffn1_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_act_gate/EMPIRICAL` | `0.10459` | `final = sol_time / scale` |
| `query_gemm/generation_ffn2_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_moe/EMPIRICAL` | `0.4` | `final = sol_time / scale` |