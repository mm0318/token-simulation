# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system b300_sxm --model Qwen/Qwen3.5-397B-A17B --best-parallel --wordy --quant best --db-mode sol empirical --tpot-slo 50 --isl 64000 --osl 4000 --report results/custom0/llm-decode-Qwen3.5-397B-A17B-b300.md
```
# 紧凑汇总

> **模型**:Qwen/Qwen3.5-397B-A17B  **量化**:`nvfp4`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=64k BS | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 1/8/8 | 64 | **3777** | 21.8% | — |
| `b300_sxm` | `EMPIRICAL` | 1/8/8 | 64 | **2550** | 14.7% | — |

# 执行总结 (decode)

> **模型**:Qwen/Qwen3.5-397B-A17B  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`nvfp4` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=64000 BS | ISL=64000 TPOT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 64 | 16.9 ms | **3777** |
| `b300_sxm` | `EMPIRICAL` | 64 | 25.1 ms | **2550** |

## 详细指标

| 卡型 | 模式 | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 21.8% | 82.2% | 18% |
| `b300_sxm` | `EMPIRICAL` | 14.7% | 55.5% | 24% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

## 各 ISL × 卡型/模式 总览

| ISL | `b300_sxm` (SOL) BS | `b300_sxm` (SOL) TPOT ms | `b300_sxm` (SOL) tok/s/gpu | `b300_sxm` (EMPIRICAL) BS | `b300_sxm` (EMPIRICAL) TPOT ms | `b300_sxm` (EMPIRICAL) tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- |
| 64000 | 64 | 16.9 | **3777** | 64 | 25.1 | **2550** |
# 各 ISL 详细拆解

## ISL=64000, `b300_sxm` (SOL), BS=64, TPOT=16.9 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 1.985 | 11.7% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=64, s=None  → 单次 **0.0338 ms** × 45 层 = **1.523 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, memory): GEMM 64×22528×4096 (nvfp4)  → 单次 **0.0066 ms** × 45 层 = **0.297 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, memory): GEMM 64×4096×8192 (nvfp4)  → 单次 **0.0024 ms** × 45 层 = **0.109 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=64, s=None  → 单次 **0.0010 ms** × 45 层 = **0.044 ms**<br>`generation_gdn_norm` (query_mem_op, memory): mem-op 2,097,152B  → 单次 **0.0003 ms** × 45 层 = **0.012 ms** |
| GDN MoE AlltoAll | 2.263 | 13.4% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=64·topk=10, H=4096, D+C=2,621,440+5,242,880B, intra on bw=900,000,000,000B/s  → 单次 **0.0503 ms** × 45 层 = **2.263 ms** |
| GDN MoE Compute | 2.571 | 15.2% | `generation_gdn_moe` (query_moe, memory): MoE tok=512·topk=10, H=4096, I=1024, E=512/EP=8  → 单次 **0.0571 ms** × 45 层 = **2.571 ms** |
| GDN Router + Norm | 0.039 | 0.2% | `generation_gdn_router_gemm` (query_gemm, memory): GEMM 64×512×4096 (float16)  → 单次 **0.0006 ms** × 45 层 = **0.027 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory): mem-op 2,097,152B  → 单次 **0.0003 ms** × 45 层 = **0.012 ms** |
| GDN Shared Expert | 0.030 | 0.2% | `generation_gdn_shared_up_gemm` (query_gemm, memory): GEMM 64×1024×4096 (nvfp4)  → 单次 **0.0003 ms** × 45 层 = **0.014 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory): GEMM 64×4096×1024 (nvfp4)  → 单次 **0.0003 ms** × 45 层 = **0.014 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory): mem-op 262,144B  → 单次 **0.0000 ms** × 45 层 = **0.001 ms** |
| Full Attn Compute | 8.164 | 48.2% | `generation_attention` (query_generation_attention, memory): attn b=64 s=67501 n=32/n_kv=2 h=256  → 单次 **0.5389 ms** × 15 层 = **8.083 ms**<br>`generation_qkv_gemm` (query_gemm, memory): GEMM 64×9216×4096 (nvfp4)  → 单次 **0.0027 ms** × 15 层 = **0.041 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 64×4096×8192 (nvfp4)  → 单次 **0.0024 ms** × 15 层 = **0.036 ms**<br>`generation_full_attn_norm` (query_mem_op, memory): mem-op 2,097,152B  → 单次 **0.0003 ms** × 15 层 = **0.004 ms** |
| Full MoE AlltoAll | 0.754 | 4.5% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute): MoE-AllToAll tok=64·topk=10, H=4096, D+C=2,621,440+5,242,880B, intra on bw=900,000,000,000B/s  → 单次 **0.0503 ms** × 15 层 = **0.754 ms** |
| Full MoE Compute | 0.857 | 5.1% | `generation_full_moe` (query_moe, memory): MoE tok=512·topk=10, H=4096, I=1024, E=512/EP=8  → 单次 **0.0571 ms** × 15 层 = **0.857 ms** |
| Full Router + Norm | 0.013 | 0.1% | `generation_full_router_gemm` (query_gemm, memory): GEMM 64×512×4096 (float16)  → 单次 **0.0006 ms** × 15 层 = **0.009 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory): mem-op 2,097,152B  → 单次 **0.0003 ms** × 15 层 = **0.004 ms** |
| Full Shared Expert | 0.010 | 0.1% | `generation_full_shared_up_gemm` (query_gemm, memory): GEMM 64×1024×4096 (nvfp4)  → 单次 **0.0003 ms** × 15 层 = **0.005 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory): GEMM 64×4096×1024 (nvfp4)  → 单次 **0.0003 ms** × 15 层 = **0.005 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory): mem-op 262,144B  → 单次 **0.0000 ms** × 15 层 = **0.000 ms** |
| Logits + Other | 0.258 | 1.5% | `generation_logits_gemm` (query_gemm, memory): GEMM 64×248320×4096 (float16)  → 单次 **0.2583 ms** × 1 层 = **0.258 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 524,288B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| **总计** | **16.944** | **100%** | |

> 通信合计:3.02 ms(17.8%)  — 计算合计:13.93 ms(82.2%)  — 通信/计算 = 0.22×

## ISL=64000, `b300_sxm` (EMPIRICAL), BS=64, TPOT=25.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| GDN Attn Compute | 2.675 | 10.7% | `generation_gdn_recurrence` (query_gdn, memory): fused_sigmoid_gating_delta_rule_update bs=64, s=None  → 单次 **0.0338 ms** × 45 层 = **1.523 ms**<br>`generation_gdn_in_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×22528×4096 (nvfp4)  → 单次 **0.0133 ms** × 45 层 = **0.597 ms**<br>`generation_gdn_out_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×4096×8192 (nvfp4)  → 单次 **0.0080 ms** × 45 层 = **0.361 ms**<br>`generation_gdn_norm` (query_mem_op, memory, empirical ÷0.079): mem-op 2,097,152B  → 单次 **0.0033 ms** × 45 层 = **0.150 ms**<br>`generation_gdn_conv1d` (query_gdn, memory): causal_conv1d_update bs=64, s=None  → 单次 **0.0010 ms** × 45 层 = **0.044 ms** |
| GDN MoE AlltoAll | 4.525 | 18.0% | `generation_gdn_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=64·topk=10, H=4096, D+C=2,621,440+5,242,880B, intra on bw=900,000,000,000B/s  → 单次 **0.1006 ms** × 45 层 = **4.525 ms** |
| GDN MoE Compute | 3.214 | 12.8% | `generation_gdn_moe` (query_moe, memory, empirical ÷0.8): MoE tok=512·topk=10, H=4096, I=1024, E=512/EP=8  → 单次 **0.0714 ms** × 45 层 = **3.214 ms** |
| GDN Router + Norm | 0.408 | 1.6% | `generation_gdn_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×512×4096 (float16)  → 单次 **0.0057 ms** × 45 层 = **0.259 ms**<br>`generation_gdn_ffn_norm` (query_mem_op, memory, empirical ÷0.079): mem-op 2,097,152B  → 单次 **0.0033 ms** × 45 层 = **0.150 ms** |
| GDN Shared Expert | 0.623 | 2.5% | `generation_gdn_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×1024×4096 (nvfp4)  → 单次 **0.0054 ms** × 45 层 = **0.243 ms**<br>`generation_gdn_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×4096×1024 (nvfp4)  → 单次 **0.0054 ms** × 45 层 = **0.243 ms**<br>`generation_gdn_shared_relu2` (query_mem_op, memory, empirical ÷0.011): mem-op 262,144B  → 单次 **0.0030 ms** × 45 层 = **0.137 ms** |
| Full Attn Compute | 10.400 | 41.4% | `generation_attention` (query_generation_attention, memory, empirical ÷0.8): attn b=64 s=67501 n=32/n_kv=2 h=256  → 单次 **0.6736 ms** × 15 层 = **10.104 ms**<br>`generation_qkv_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×9216×4096 (nvfp4)  → 单次 **0.0084 ms** × 15 层 = **0.126 ms**<br>`generation_proj_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×4096×8192 (nvfp4)  → 单次 **0.0080 ms** × 15 层 = **0.120 ms**<br>`generation_full_attn_norm` (query_mem_op, memory, empirical ÷0.079): mem-op 2,097,152B  → 单次 **0.0033 ms** × 15 层 = **0.050 ms** |
| Full MoE AlltoAll | 1.508 | 6.0% | `generation_full_moe_pre_dispatch` (query_moe_alltoall_ll, compute, empirical ÷0.5): MoE-AllToAll tok=64·topk=10, H=4096, D+C=2,621,440+5,242,880B, intra on bw=900,000,000,000B/s  → 单次 **0.1006 ms** × 15 层 = **1.508 ms** |
| Full MoE Compute | 1.071 | 4.3% | `generation_full_moe` (query_moe, memory, empirical ÷0.8): MoE tok=512·topk=10, H=4096, I=1024, E=512/EP=8  → 单次 **0.0714 ms** × 15 层 = **1.071 ms** |
| Full Router + Norm | 0.136 | 0.5% | `generation_full_router_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×512×4096 (float16)  → 单次 **0.0057 ms** × 15 层 = **0.086 ms**<br>`generation_full_ffn_norm` (query_mem_op, memory, empirical ÷0.079): mem-op 2,097,152B  → 单次 **0.0033 ms** × 15 层 = **0.050 ms** |
| Full Shared Expert | 0.208 | 0.8% | `generation_full_shared_up_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×1024×4096 (nvfp4)  → 单次 **0.0054 ms** × 15 层 = **0.081 ms**<br>`generation_full_shared_down_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×4096×1024 (nvfp4)  → 单次 **0.0054 ms** × 15 层 = **0.081 ms**<br>`generation_full_shared_relu2` (query_mem_op, memory, empirical ÷0.011): mem-op 262,144B  → 单次 **0.0030 ms** × 15 层 = **0.046 ms** |
| Logits + Other | 0.326 | 1.3% | `generation_logits_gemm` (query_gemm, memory, empirical ÷0.8): GEMM 64×248320×4096 (float16)  → 单次 **0.3229 ms** × 1 层 = **0.323 ms**<br>`generation_embedding` (query_mem_op, memory, empirical ÷0.021): mem-op 524,288B  → 单次 **0.0031 ms** × 1 层 = **0.003 ms** |
| **总计** | **25.094** | **100%** | |

> 通信合计:6.03 ms(24.0%)  — 计算合计:19.06 ms(76.0%)  — 通信/计算 = 0.32×

## 通信 vs 计算汇总


**`b300_sxm` (SOL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 64000 | 3.02 | 17.8% | 13.93 | 82.2% | 0.22× |

**`b300_sxm` (EMPIRICAL)**:

| ISL | 通信延迟 (ms) | 通信占比 | 计算延迟 (ms) | 计算占比 | 通信/计算 |
|---|---|---|---|---|---|
| 64000 | 6.03 | 24.0% | 19.06 | 76.0% | 0.32× |


# 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**64**
- **全局 batch**(DP=1 × per-DP):**64**

## 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 16.944 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 59.02 |
| **tokens/s/gpu(单卡吞吐)** | **3777.1** |
| tokens/s(整集群 / 单 decode worker) | 30217.0 |
| seq/s(请求速率) | 7.556 |
| seq/s/gpu | 0.9450 |

## 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.13 |
| KV cache         | 249.02 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **286.45** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

# 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3.5-397B-A17B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=4000, BS=64
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

## 关键硬件规格(来自 system YAML)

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


## 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

# 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **16.944 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 16.944 ms |
| TPOT(decode 平均每 token) | 16.944 ms |
| tokens/s/gpu | 3777.1 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.686 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.927 ms |
| MFU(Σ sol_math / 每步实测) | 21.75% |
| MBU(Σ sol_mem / 每步实测)  | 82.20% |

## 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.13 |
| KV cache          | 249.02 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **286.45** / 288.0  (✅ 装得下) |

# 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 8.083 | 47.7% | 8 |
| MoE 计算 | 3.428 | 20.2% | 16 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 3.017 | 17.8% | 16 |
| 线性 Attention(GDN/Mamba) | 1.567 | 9.3% | 16 |
| GEMM | 0.815 | 4.8% | 88 |
| Elementwise / Norm | 0.033 | 0.2% | 56 |
| **合计** | **16.944** | 100.0% | 200 |

# 魔数常量汇总(Magic Number Reference)

## 硬件常量(来自 system YAML)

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

## 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*


# 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

- **每个 DP rank 最大 batch**:**64**
- **全局 batch**(DP=1 × per-DP):**64**

## 在 max_bs=64 时的吞吐 / 延时

| 指标 | 数值 |
|---|---|
| 实测 TPOT | 25.094 ms  (满足 SLO) |
| tokens/s/user(单请求吐字速度) | 39.85 |
| **tokens/s/gpu(单卡吞吐)** | **2550.4** |
| tokens/s(整集群 / 单 decode worker) | 20403.4 |
| seq/s(请求速率) | 5.102 |
| seq/s/gpu | 0.6380 |

## 在 max_bs=64 时的单卡显存

| 组成 | GiB |
|---|---|
| 权重 weights     | 33.13 |
| KV cache         | 249.02 |
| 激活 activations | 0.10 |
| NCCL / 其他       | 4.20 |
| **合计**          | **286.45** / 288.0 GiB |

> （用户未指定 `--batch-size`,自动使用 SLO/显存下的 max_bs=64 作为主体报告 batch;要看 bs=1 请显式加 `--batch-size 1`。）

# 配置

- **系统**:`b300_sxm`
- **模型**:`Qwen/Qwen3.5-397B-A17B`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=64000, OSL=4000, BS=64
- **数据库模式**:`EMPIRICAL`
- **后端**:`sglang`(版本 `latest`)

## 关键硬件规格(来自 system YAML)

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


## 量化配置

预设 baseline:`nvfp4`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `nvfp4` |
| moe     | `nvfp4` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

# 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **25.094 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 25.094 ms |
| TPOT(decode 平均每 token) | 25.094 ms |
| tokens/s/gpu | 2550.4 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 3.686 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 13.927 ms |
| MFU(Σ sol_math / 每步实测) | 14.69% |
| MBU(Σ sol_mem / 每步实测)  | 55.50% |

## 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 33.13 |
| KV cache          | 249.02 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **286.45** / 288.0  (✅ 装得下) |

# 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| Attention | 10.104 | 40.3% | 8 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 6.034 | 24.0% | 16 |
| MoE 计算 | 4.285 | 17.1% | 16 |
| GEMM | 2.519 | 10.0% | 88 |
| 线性 Attention(GDN/Mamba) | 1.567 | 6.2% | 16 |
| Elementwise / Norm | 0.585 | 2.3% | 56 |
| **合计** | **25.094** | 100.0% | 200 |

# 魔数常量汇总(Magic Number Reference)

## 硬件常量(来自 system YAML)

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

## 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

| 触发点 | scale | 含义 |
|---|---|---|
| `query_mem_op/generation_embedding/EMPIRICAL` | `0.0212647` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_norm/EMPIRICAL` | `0.0787768` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_in_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_out_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_ffn_norm/EMPIRICAL` | `0.0787768` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_gdn_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_gdn_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_gdn_shared_relu2/EMPIRICAL` | `0.0107755` | `final = sol_time / scale` |
| `query_gemm/generation_gdn_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_attn_norm/EMPIRICAL` | `0.0787768` | `final = sol_time / scale` |
| `query_gemm/generation_qkv_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_generation_attention/generation_attention/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_proj_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_ffn_norm/EMPIRICAL` | `0.0787768` | `final = sol_time / scale` |
| `query_gemm/generation_full_router_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_moe_alltoall_ll/generation_full_moe_pre_dispatch/EMPIRICAL` | `0.5` | `final = sol_time / scale` |
| `query_moe/generation_full_moe/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_up_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_mem_op/generation_full_shared_relu2/EMPIRICAL` | `0.0107755` | `final = sol_time / scale` |
| `query_gemm/generation_full_shared_down_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |
| `query_gemm/generation_logits_gemm/EMPIRICAL` | `0.8` | `final = sol_time / scale` |

