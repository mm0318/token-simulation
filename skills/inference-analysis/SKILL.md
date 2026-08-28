---
name: inference-analysis
description: >
  AIConfigurator 大模型推理仿真分析。用于 PD 分离场景下的 prefill / decode 性能建模、
  瓶颈拆解、显存分析、MFU 计算、吞吐对比。支持多种硬件（GB300/Vera Rubin/H20 等），
  NVFP4/FP8/FP16 量化，EP/DP/TP 并行配置。
  当用户要求跑仿真、做 prefill/decode 分析、对比硬件/量化方案、拆解延时瓶颈、看 MFU 时加载此 skill。
metadata:
  author: chamuwlp
  version: '2.0'
  repo: https://github.com/chamuwlp/aiconfigurator
  branch: main
---

# AIConfigurator 推理仿真分析

## When to Use This Skill

当用户要求以下任务时加载此 skill：

- 跑 prefill 或 decode 仿真（PD 分离场景）
- 拆解 TTFT / TPOT / 延时瓶颈（计算 vs 通信 vs 显存）
- 分析 MFU（Model FLOPS Utilization）
- 对比不同硬件（GB300 vs Vera Rubin vs H20 等）的吞吐
- 分析不同量化方案（NVFP4/FP8/FP16）对性能的影响
- 分析 batch size 与 OOM/显存的关系
- 分析 EP MoE all-to-all 通信占比
- 帕累托前沿分析（吞吐 vs 延迟 tradeoff）

## 核心原则

### 1. 最小侵入，复用 SDK

所有仿真必须通过 SDK 原生接口完成，不要自己手算。SDK 的 `InferenceSession.run_static()` 已经包含了算子级建模、通信建模、显存估算，直接用。

### 2. FP4 推理 Default 配置

**NVFP4 是我们 FP4 推理的默认配置**，不要每次都问。对应的量化参数：

| 组件 | 精度 | 说明 |
|------|------|------|
| 模型权重 (GEMM) | NVFP4 | `gemm_quant_mode=nvfp4` |
| MoE 计算 | NVFP4 | `moe_quant_mode=nvfp4` |
| Attention (FMHA) | FP8 | `fmha_quant_mode=fp8` |
| KV Cache | FP8 | `kvcache_quant_mode=fp8` |
| 通信 | FP8 | `comm_quant_mode=fp8`（不是 half） |

**常见错误**：`comm_quant_mode` 用 `"half"` — 这是错的。FP4 推理下通信也应该用 FP8。

### 3. Batch Size 是 Local Per-Card

SDK 的 `batch_size` 参数是**单卡 local batch**，不是全局。全局 batch = local × DP。

- 对比和展示时**始终标注清楚** local vs global
- 不要把 local batch 直接放到全局带宽公式里算

### 4. 显存瓶颈分析

batch size 上限 = **纯 OOM**。

- **Prefill**: activation 内存随 batch 增长，权重是大头
- **Decode**: KV cache 占显存 ~95%

始终用二分搜索找 OOM 边界（参考 `tools/*/analyze.py` 的 `_find_max_batch`）。

### 5. 并行策略

**Scale-Up NVL72 (EP=64)**:
- Attention: DP=64, MoE: EP=64, TP=1
- 总共 64 张卡，不是 72

**单机多卡**:
- 如 H20 单机 4 卡: TP=1, DP=4, EP=4
- 如 H100 单机 8 卡: TP=1, DP=8, EP=8

SDK 约束: `tp_size * attention_dp_size == moe_tp_size * moe_ep_size`

### 6. Database Mode

仿真使用 **HYBRID** 模式（`DatabaseMode.HYBRID`）：

- 有实测数据的算子用 SILICON 模式（精确查表）
- 没有实测数据的算子回退到 SOL 模式（理论计算）

### 7. MFU 计算

每个仿真数据点都应附带 MFU。两个工具都已内置 MFU 计算。

**公式**:
```
MFU = per_gpu_FLOPs / (peak_FLOPS_per_gpu × time)
    = model_FLOPs / (tp_size × peak_FLOPS_per_gpu × time)
```

- **model_FLOPs**: 精确计算的前向传播 FLOPs（含 attention score 二次方项）
- **tp_size**: TP 并行将 GEMM 切分到多卡，每卡只做 1/tp 的 FLOPs
- **peak_FLOPS**: 根据量化精度从系统规格取:
  - BF16 → `float16_tc_flops`
  - FP8 → `fp8_tc_flops`
  - NVFP4 → `fp4_tc_flops`（若存在）

**注意**: DP 不需要额外校正（model_FLOPs 已基于 local_batch 计算），
EP 由 SDK 约束 `tp×dp = moe_tp×moe_ep` 保证 DP fan-in 补偿 EP 切分。

## 工具使用

### Prefill 分析

```bash
# 基本用法
python -m tools.prefill_breakdown.analyze --system gb300

# 单机 4 卡 H20
python -m tools.prefill_breakdown.analyze --system h20 --tp 1 --dp 4 --ep 4 --quant float16

# 多 ISL 扫描
python -m tools.prefill_breakdown.analyze --system gb300 --isl 1024 4096 16384

# 导出 JSON
python -m tools.prefill_breakdown.analyze --system gb300 vera_rubin --output prefill.json
```

输出包含:
- OOM max batch
- Batch sweep（含 TTFT、inp tok/s/gpu、MFU、eff TFLOPS）
- 帕累托前沿
- 延时拆解（按 op 类别分组）
- Top 算子排序

### Decode 分析

```bash
# 基本用法
python -m tools.decode_breakdown.analyze --system gb300

# 多系统对比
python -m tools.decode_breakdown.analyze --system gb300 vera_rubin --isl 1024 10000

# 单机场景
python -m tools.decode_breakdown.analyze --system h20 --tp 1 --dp 4 --ep 4 --quant float16
```

输出包含:
- OOM max batch
- Batch sweep（含 TPOT、tok/s/gpu、MFU）
- 延时拆解
- Top 算子排序

### SDK API 直接调用

当 CLI 工具不满足需求时（如自定义 batch sweep、帕累托分析），直接用 SDK。
参考 `references/sdk-api.md` 了解关键 API。

## 输出规范

### 汇总表（必须）

Prefill:
```
| System | ISL | Quant | LocalBS | TTFT(ms) | inp tok/s/gpu | MFU | Mem |
```

Decode:
```
| System | ISL/OSL | Quant | LocalBS | GlobalBS | TPOT(ms) | tok/s/gpu | MFU | Mem |
```

### MFU 展示（必须）

每个仿真数据点都要展示 MFU。帕累托前沿点也要附带 MFU。

### 分析 Insight（必须）

不要只给数据，要给出分析结论：

1. **瓶颈定位**：计算瓶颈还是通信瓶颈？哪类 op 占比最高？
2. **MFU 变化解读**：MFU 突降 = GEMM tiling 边界或通信瓶颈
3. **Batch size 与显存**：OOM 根因，能否通过量化扩大 batch？
4. **硬件对比**（如适用）：倍数差异及物理解释
5. **Prefill vs Decode 特性**：Prefill 计算密集（MFU 高），Decode 访存密集（MFU 低）

### 图表（按需）

Prefill 帕累托: X 轴 = TTFT (ms), Y 轴 = inp tok/s/gpu
Decode 帕累托: X 轴 = Generation Speed (tok/s/user = 1000/TPOT), Y 轴 = tok/s/gpu
Batch sweep 图: 吞吐 + MFU 双轴
显存组成图: stacked bar

## 常见陷阱

1. **不要用 `"half"` 作为 NVFP4 的通信精度** — 用 `"fp8"`
2. **不要把 local batch 当 global batch 去算通信量**
3. **Prefill 吞吐 ≠ SDK tokens/s/gpu** — SDK 在 static_ctx 模式下 tokens/s/gpu = output tokens (BS/TTFT)，要用 `BS × ISL / TTFT` 算输入吞吐
4. **MFU > 100% 是正常的** — 仿真使用 SILICON 实测数据，不要过滤或修正
5. **不要忽略 HYBRID 模式** — 仿真数据依赖 HYBRID 回退
6. **tokens/s/user 不要乘以或除以 DP** — DP 影响并发用户数，不影响单用户速度
7. **NVLink 带宽单位要统一** — GB300=1.8 TB/s 双向，Vera Rubin=3.6 TB/s 双向
