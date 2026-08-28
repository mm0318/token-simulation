# Qwen3.6-397B 仿真报告

> **生成时间**: 2026-05-07  
> **模型**: Qwen/Qwen3.6-397B  
> **架构**: Qwen3_5MoeForConditionalGeneration (Hybrid MoE)  
> **总参数**: 397B (激活参数 ~17B)

---

## 📊 一、模型配置

| 配置项 | 值 |
|--------|-----|
| **架构** | Qwen3_5MoeForConditionalGeneration |
| **总层数** | 60 |
| **隐藏维度** | 4096 |
| **专家数量** | 512 |
| **Top-K** | 10 |
| **激活率** | 1.95% (10/512) |
| **最大位置编码** | 65,536 |
| **Linear Attention** | 45 层 (75%) |
| **Full Attention** | 15 层 (25%) |
| **MoE 中间维度** | 1024 |
| **共享专家中间维度** | 1024 |

---

## 🚀 二、Prefill 性能总结

### 2.1 紧凑汇总表

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=64k tok/s/gpu | ISL=64k MFU |
|------|------|----------------|------------------|------------|-------------------|-------------|-------------------|-------------|
| **H20** | SOL | 1/8/8 | **7,828** | 97.2% | **6,624** | 97.4% | **5,632** | 97.5% |
| **B300 SXM** | SOL | 1/8/8 | **71,326** | 87.1% | **64,328** | 87.5% | **57,824** | 88.0% |
| **H20** | EMPIRICAL | 1/8/8 | **5,715** | 71.2% | **4,680** | 70.5% | **3,880** | 69.7% |
| **B300 SXM** | EMPIRICAL | 1/8/8 | **40,755** | 49.7% | **36,916** | 50.1% | **33,328** | 50.4% |

### 2.2 关键发现

#### 📈 性能表现

1. **B300 vs H20 加速比**:
   - ISL=4k: **9.11x** (SOL), **7.13x** (EMPIRICAL)
   - ISL=32k: **9.71x** (SOL), **7.89x** (EMPIRICAL)
   - ISL=64k: **10.27x** (SOL), **8.59x** (EMPIRICAL)

2. **MFU 分析**:
   - H20 (SOL): 97-98% - 接近理论峰值，算力利用极佳
   - B300 (SOL): 87-88% - NVFP4 量化带来额外开销
   - H20 (EMPIRICAL): 70-71% - 经验模型更接近实际
   - B300 (EMPIRICAL): 49-50% - NVFP4 kernel 优化空间较大

3. **长序列性能**:
   - ISL 从 4k → 64k，H20 吞吐量下降 **28%** (7,828 → 5,632)
   - ISL 从 4k → 64k，B300 吞吐量下降 **19%** (71,326 → 57,824)
   - B300 长序列性能更稳定

#### 🔍 延迟拆解 (ISL=4k, B300 SOL)

| 组件 | 延迟 (ms) | 占比 | 说明 |
|------|-----------|------|------|
| GDN MoE AlltoAll | 1,851 | **52.1%** | 🔴 **最大瓶颈** - MoE 通信 |
| GDN Attn Compute | 593 | 16.7% | GDN Linear Attention 计算 |
| Full MoE AlltoAll | 617 | 17.4% | Full Attention 层 MoE 通信 |
| GDN MoE Compute | 221 | 6.2% | GDN MoE 专家计算 |
| Full Attn Compute | 76 | 2.1% | Full Attention 计算 |
| Full MoE Compute | 74 | 2.1% | Full MoE 专家计算 |
| 其他 | 120 | 3.4% | Router/Norm/Shared Expert |

**通信/计算比**: 2.28x - **通信密集型**

---

## 💬 三、Decode 性能总结

### 3.1 紧凑汇总表

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=64k tok/s/gpu | ISL=64k MFU |
|------|------|----------------|------------------|------------|-------------------|-------------|-------------------|-------------|
| **B300 SXM** | SOL | 1/8/8 | **19,575** | 30.9% | **6,852** | 23.4% | **3,914** | 21.6% |
| **H20** | SOL | 1/8/8 | **4,787** | 72.5% | **1,712** | 41.7% | **942** | 33.0% |
| **H20** | EMPIRICAL | 1/8/8 | **3,023** | 47.6% | **1,216** | 29.6% | **665** | 23.3% |
| **B300 SXM** | EMPIRICAL | 1/8/8 | **13,512** | 22.8% | **4,717** | 16.1% | **2,653** | 14.6% |

### 3.2 关键发现

#### 📈 性能表现

1. **B300 vs H20 加速比**:
   - ISL=4k: **4.09x** (SOL), **4.47x** (EMPIRICAL)
   - ISL=32k: **4.00x** (SOL), **3.88x** (EMPIRICAL)
   - ISL=64k: **4.15x** (SOL), **3.99x** (EMPIRICAL)

2. **MFU 分析**:
   - H20 (SOL): 33-73% - 短序列算力利用高，长序列受显存带宽限制
   - B300 (SOL): 22-31% - NVFP4 在 decode 阶段优势不明显
   - MBU 普遍 > 60% - **显存带宽密集型**

3. **Batch Size 能力**:
   - ISL=4k: B300 最大 BS=978, H20 最大 BS=239
   - B300 显存优势: **4x** 并发能力

#### 🔍 延迟拆解 (ISL=4k, B300 SOL)

| 组件 | 延迟 (ms) | 占比 | 说明 |
|------|-----------|------|------|
| GDN Attn Compute | 25.0 | **50.0%** | GDN Linear Attention 计算 |
| GDN MoE AlltoAll | 8.9 | 17.8% | MoE 通信 |
| Full Attn Compute | 8.0 | 15.9% | Full Attention 计算 |
| Full MoE AlltoAll | 3.0 | 5.9% | Full MoE 通信 |
| GDN MoE Compute | 2.9 | 5.8% | GDN MoE 专家计算 |
| 其他 | 2.2 | 4.6% | Router/Norm/Shared Expert |

**通信/计算比**: 较低 - **计算密集型**

---

## 🔬 四、深度硬件分析

### 4.1 Prefill vs Decode 对比

| 维度 | Prefill | Decode |
|------|---------|--------|
| **主导瓶颈** | MoE 通信 (52%) | GDN 计算 (50%) |
| **MFU 范围** | 50-97% | 15-73% |
| **MBU 范围** | 4-19% | 54-88% |
| **计算类型** | 计算密集型 | 显存带宽密集型 |
| **Batch Size** | 小 (1-64) | 大 (22-978) |

### 4.2 Linear Attention (GDN) 优势

Qwen3.6-397B 使用 **45/60 = 75%** 的 Linear Attention 层：

**Prefill 阶段**:
- GDN 层延迟: 1,479ms (H20, ISL=4k) vs Full Attn: 304ms
- GDN 通信: 521ms vs Full Attn 通信: 174ms
- **GDN 在长序列下 O(s) vs O(s²) 优势显著**

**Decode 阶段**:
- GDN 层延迟: 25ms (B300, ISL=4k) vs Full Attn: 8ms
- GDN 需要 recurrence 更新状态，单次 token 延迟略高
- **但长序列 KV Cache 显存占用大幅降低**

### 4.3 MoE 通信瓶颈分析

**Prefill 阶段 MoE 通信占比**:
- H20: 15% (SOL) → 23% (EMPIRICAL)
- B300: 69% (SOL) → 79% (EMPIRICAL)

**原因**:
1. **Top-K=10** 导致每个 token 需要 10 个专家的数据
2. **512 专家** 需要大规模 All-to-All 通信
3. **EP=8** 并行度下，每次 dispatch 需要跨 8 卡通信

**优化建议**:
- 增加 EP 并行度 (如 EP=16)
- 使用 WideDeep 后端优化通信
- 启用 EPLB (Expert Parallel Load Balancing)

---

## 📈 五、性能对比分析

### 5.1 与 Qwen3.5-397B-A17B 对比

Qwen3.6-397B 与 Qwen3.5-397B-A17B **架构完全相同**，性能预期一致。

**唯一差异**: 最大位置编码从 262K 降至 64K，但不影响 ISL ≤ 64K 的性能。

### 5.2 与 Qwen3.5-35B-A3B 对比

| 指标 | Qwen3.5-35B-A3B | Qwen3.6-397B | 差异 |
|------|-----------------|--------------|------|
| **激活参数** | 3B | 17B | 5.67x |
| **Prefill (H20, ISL=4k)** | ~41K tok/s | ~7.8K tok/s | 5.3x 慢 |
| **Decode (H20, ISL=4k)** | ~17K tok/s | ~4.8K tok/s | 3.5x 慢 |
| **专家数** | 256 | 512 | 2x |
| **Top-K** | 8 | 10 | 1.25x |

**结论**: 参数量增长 5.67x，但性能下降 3-5x，符合预期。

---

## 🎯 六、关键结论

### 6.1 Prefill 阶段

✅ **优势**:
- B300 NVFP4 量化带来 **7-10x** 加速
- MFU 高 (87-97%)，算力利用充分
- Linear Attention 长序列性能稳定

⚠️ **瓶颈**:
- **MoE 通信是最大瓶颈** (52-79%)
- 通信/计算比高达 2.28x
- 需要优化 EP 并行策略

### 6.2 Decode 阶段

✅ **优势**:
- B300 显存优势支持 **4x** 更大 Batch Size
- MBU 高 (54-88%)，显存带宽利用充分
- TPOT 稳定 < 50ms (满足 SLO)

⚠️ **瓶颈**:
- MFU 较低 (15-73%)，NVFP4 优化空间大
- 显存带宽限制长序列性能
- GDN recurrence 更新开销

### 6.3 硬件选型建议

| 场景 | 推荐硬件 | 理由 |
|------|----------|------|
| **高吞吐 Prefill** | B300 SXM | 7-10x 加速，NVFP4 优势明显 |
| **低延迟 Decode** | B300 SXM | 4x 更大 Batch，显存充足 |
| **成本敏感** | H20 | EMPIRICAL 模式仍可提供 3-5K tok/s |
| **长序列场景** | B300 SXM | 长序列性能衰减更少 |

---

## 📁 七、输出文件清单

| 文件 | 大小 | 内容 |
|------|------|------|
| [llm-prefill-Qwen3.6-397B.md](file:///Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/results/llm-prefill-Qwen3.6-397B.md) | 123 KB | Prefill 完整报告 |
| [llm-decode-Qwen3.6-397B.md](file:///Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/results/llm-decode-Qwen3.6-397B.md) | 125 KB | Decode 完整报告 |
| [Qwen3.6-397B仿真报告.md](file:///Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/results/Qwen3.6-397B仿真报告.md) | 本文档 | 综合分析 |
| [Qwen--Qwen3.6-397B_config.json](file:///Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/src/aiconfigurator/model_configs/Qwen--Qwen3.6-397B_config.json) | 配置文件 | 模型结构 |

---

## 📝 八、后续优化建议

### P0 (高优先级)

1. **优化 MoE 通信**
   - 测试 EP=16 配置
   - 启用 WideDeep 后端
   - 校准 EMPIRICAL 模式通信系数

2. **实测验证**
   - 对比仿真 vs 实测延迟
   - 校准 MFU/MBU 估算

### P1 (中优先级)

3. **NVFP4 优化**
   - 分析 B300 decode 阶段 MFU 偏低原因
   - 优化 GEMM kernel 调度

4. **显存建模验证**
   - 对比仿真 vs 实测显存占用
   - 验证 KV Cache 估算准确性

### P2 (低优先级)

5. **EPLB 测试**
   - 启用 Expert Parallel Load Balancing
   - 评估负载不均衡场景

6. **多模态仿真**
   - 视觉编码器延迟建模
   - 图像/视频 token 混合序列

---

*报告版本: v1.0*  
*最后更新: 2026-05-07*
