# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system h20 --model moonshotai/Kimi-K2.5 --best-parallel --wordy --quant fp8 --db-mode sol --isl 4000 --batch-size 32 --report results/kimi_k25_success.md
```
# 紧凑汇总

> **模型**:moonshotai/Kimi-K2.5  **量化**:`fp8`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 |
| --- | --- | --- | --- | --- | --- | --- |
| `h20` | `SOL` | 1/8/8 | 32 | **742** | 34.7% | 1.00x |

# 执行总结 (decode)

> **模型**:moonshotai/Kimi-K2.5  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`fp8` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TPOT | ISL=4000 tok/s/gpu |
| --- | --- | --- | --- | --- |
| `h20` | `SOL` | 32 | 43.1 ms | **742** |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% |
| --- | --- | --- | --- | --- |
| `h20` | `SOL` | 34.7% | 84.0% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

# 各 ISL 详细拆解

## ISL=4000, `h20` (SOL), BS=32, TPOT=43.1 ms

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Full Attn Compute | 9.605 | 22.3% | `generation_attention` (query_generation_mla, compute): attn b=32 s=4993 n=?/n_kv=? h=?  → 单次 **0.1354 ms** × 61 层 = **8.260 ms**<br>`generation_proj_gemm` (query_gemm, memory): GEMM 32×7168×7168 (fp8)  → 单次 **0.0126 ms** × 61 层 = **0.771 ms**<br>`generation_q_b_proj_gemm` (query_gemm, memory): GEMM 32×24576×1536 (fp8)  → 单次 **0.0094 ms** × 61 层 = **0.574 ms** |
| Logits + Other | 0.576 | 1.3% | `generation_logits_gemm` (query_gemm, memory): GEMM 32×163840×7168 (float16)  → 单次 **0.5755 ms** × 1 层 = **0.576 ms**<br>`generation_embedding` (query_mem_op, memory): mem-op 458,752B  → 单次 **0.0001 ms** × 1 层 = **0.000 ms** |
| * Attention | 0.164 | 0.4% | `generation_bmm_pre` (query_mla_bmm, memory): num_tokens=32, num_heads=64, quant_mode=fp8  → 单次 **0.0013 ms** × 61 层 = **0.082 ms**<br>`generation_bmm_post` (query_mla_bmm, memory): num_tokens=32, num_heads=64, quant_mode=fp8  → 单次 **0.0013 ms** × 61 层 = **0.082 ms** |
| * Elementwise / Norm | 0.055 | 0.1% | `generation_add_norm_1` (query_mem_op, memory): mem-op 1,835,008B  → 单次 **0.0004 ms** × 61 层 = **0.027 ms**<br>`generation_add_norm_2` (query_mem_op, memory): mem-op 1,835,008B  → 单次 **0.0004 ms** × 61 层 = **0.027 ms** |
| * GEMM | 0.319 | 0.7% | `generation_downscale_gemm` (query_gemm, memory): GEMM 32×2112×7168 (fp8)  → 单次 **0.0038 ms** × 61 层 = **0.230 ms**<br>`generation_router_gemm` (query_gemm, memory): GEMM 32×384×7168 (float16)  → 单次 **0.0015 ms** × 61 层 = **0.089 ms** |
| * MoE Communication | 0.871 | 2.0% | `generation_moe_pre_dispatch` (query_nccl, memory): all_gather 8-way, 3,670,016B on bw=450,000,000,000B/s  → 单次 **0.0071 ms** × 61 层 = **0.435 ms**<br>`generation_moe_post_dispatch` (query_nccl, memory): reduce_scatter 8-way, 3,670,016B on bw=450,000,000,000B/s  → 单次 **0.0071 ms** × 61 层 = **0.435 ms** |
| * MoE Compute | 31.529 | 73.1% | `generation_moe` (query_moe, memory): MoE tok=256·topk=8, H=7168, I=2048, E=384/EP=8  → 单次 **0.5169 ms** × 61 层 = **31.529 ms** |
| **总计** | **43.118** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:43.12 ms(100.0%)  — 通信/计算 = 0.00×

> **OverlapOp 折叠**(`max(group_a, group_b)`,未进上表的 loser-group 单列):
> - `generation_moe_overlap`: group_a=32.489 ms, group_b=0.671 ms → 计入 max = 32.489 ms;被遮蔽的 group_b(0.671 ms)未计入上表,成员: generation_shared_act_gate, generation_shared_ffn2_gemm, generation_shared_gate_up_gemm


# 配置

- **系统**:`h20`
- **模型**:`moonshotai/Kimi-K2.5`
- **并行度**:TP=1, DP=8, EP=8, MoE-TP=1, PP=1  → 单 worker 用 **8 张** GPU
- **shape**:ISL=4000, OSL=1024, BS=32
- **数据库模式**:`SOL`
- **后端**:`sglang`(版本 `latest`)

## 关键硬件规格(来自 system YAML)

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


## 量化配置

预设 baseline:`fp8`,生效模式:

| 维度 | 量化模式 |
|---|---|
| gemm    | `fp8` |
| moe     | `fp8` |
| kvcache | `fp8` |
| fmha    | `fp8` |
| comm    | `fp8` |

# 端到端(decode)

| 指标 | 数值 |
|---|---|
| 单 decode step 延时(= TPOT) | **43.117 ms** |
| └─ Σ trace 每步均值(= TPOT, 应一致) | 43.118 ms |
| TPOT(decode 平均每 token) | 43.117 ms |
| tokens/s/gpu | 742.2 |
| Σ sol_math(SDK 屋顶线 compute,每步) | 14.973 ms |
| Σ sol_mem(SDK 屋顶线 memory,每步)  | 36.223 ms |
| MFU(Σ sol_math / 每步实测) | 34.73% |
| MBU(Σ sol_mem / 每步实测)  | 84.01% |

## 显存占用(单卡)

| 组成 | GiB |
|---|---|
| 权重 weights      | 137.91 |
| KV cache          | 5.26 |
| 激活 activations  | 0.10 |
| NCCL / 其他        | 4.20 |
| **合计**           | **147.47** / 141.0  (❌ OOM(超了)) |

# 大类耗时汇总

| 算子大类 | Σ ms | 占比 | 算子数 |
|---|---|---|---|
| MoE 计算 | 31.529 | 73.1% | 32 |
| Attention | 8.424 | 19.5% | 96 |
| GEMM | 2.240 | 5.2% | 224 |
| MoE 分发通信(AlltoAll / AllGather / ReduceScatter 等) | 0.871 | 2.0% | 64 |
| Elementwise / Norm | 0.055 | 0.1% | 128 |
| **合计** | **43.118** | 100.0% | 544 |

# 魔数常量汇总(Magic Number Reference)

## 硬件常量(来自 system YAML)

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

## 经验缩放因子(EMPIRICAL 除数 / HYBRID 回退)

*(本次仿真没有触发任何经验缩放 —— 所有算子都用了纯 SOL 或 silicon 表。)*

