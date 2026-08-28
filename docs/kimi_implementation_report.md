# Kimi K2/K2.5/K2.6 模型支持实施报告

## 📋 执行概要

**执行日期**: 2026-05-07  
**状态**: ✅ 基础支持完成，⚠️ 仿真需修复

---

## ✅ 已完成工作

### 1. 配置文件下载

从 ModelScope 成功下载了 3 个 Kimi 模型的配置文件：

| 模型 | 文件 | 大小 | 状态 |
|------|------|------|------|
| **Kimi-K2** | `moonshotai--Kimi-K2_config.json` | 2.2 KB | ✅ |
| **Kimi-K2.5** | `moonshotai--Kimi-K2.5_config.json` | 6.0 KB | ✅ |
| **Kimi-K2.6** | `moonshotai--Kimi-K2.6_config.json` | 6.0 KB | ✅ |

**下载源**: ModelScope (HuggingFace 连接失败)

### 2. 模型注册

已将 Kimi 模型添加到 `DefaultHFModels` 白名单：

**文件**: `src/aiconfigurator/sdk/common.py` (第 432-435 行)

```python
# Kimi Models (Moonshot AI)
"moonshotai/Kimi-K2",
"moonshotai/Kimi-K2.5",
"moonshotai/Kimi-K2.6",
```

### 3. 配置修复

移除了不支持的 `compressed-tensors` 量化配置：

```python
# 移除的字段
- quantization_config (顶层)
- text_config.quantization_config
- vision_config.quantization_config
```

### 4. 配置验证

所有模型配置验证通过：

| 参数 | Kimi-K2 | Kimi-K2.5 | Kimi-K2.6 |
|------|---------|-----------|-----------|
| **架构** | DeepseekV3ForCausalLM | KimiK25ForConditionalGeneration | KimiK25ForConditionalGeneration |
| **模型家族** | KIMIK25 | KIMIK25 | KIMIK25 |
| **层数** | 61 | 61 | 61 |
| **Hidden Size** | 7168 | 7168 | 7168 |
| **专家数** | 384 | 384 | 384 |
| **Top-K** | 8 | 8 | 8 |
| **MoE Inter** | 2048 | 2048 | 2048 |
| **KV LoRA** | 512 | 512 | 512 |
| **QK Rope** | 64 | 64 | 64 |

---

## 📊 Kimi 模型架构分析

### 核心架构特征

**Kimi K2/K2.5/K2.6 共享相同的底层架构**：

1. **MoE 架构**
   - 总参数：约 1T (推测)
   - 激活参数：32B (每 token)
   - 专家数：384
   - Top-K：8
   - 共享专家：1 (n_shared_experts)

2. **MLA 注意力** (Multi-Latent Attention)
   - KV LoRA Rank: 512
   - QK Rope Head Dim: 64
   - QK NoPe Head Dim: 128
   - Q LoRA Rank: 1536
   - V Head Dim: 128

3. **多模态支持** (K2.5/K2.6)
   - 架构：`KimiK25ForConditionalGeneration`
   - 视觉编码器：MoonViT (patch_size=14)
   - 文本配置嵌套在 `text_config` 中

4. **上下文长度**
   - K2: 128K (131072 tokens)
   - K2.5/K2.6: 待确认 (配置中未直接暴露)

### 与 DeepSeek-V3 的对比

| 特性 | DeepSeek-V3 | Kimi K2.5 | 相似度 |
|------|-------------|-----------|--------|
| 架构 | MoE + MLA | MoE + MLA | ✅ 相同 |
| 专家数 | 256 | 384 | ⚠️ 不同 |
| Top-K | 8 | 8 | ✅ 相同 |
| KV LoRA | 512 | 512 | ✅ 相同 |
| 层数 | 61 | 61 | ✅ 相同 |
| Hidden | 7168 | 7168 | ✅ 相同 |

**结论**: Kimi K2.5 与 DeepSeek-V3 架构非常相似，可以复用大部分仿真逻辑。

---

## ⚠️ 当前问题

### 问题 1: 仿真变量作用域错误

**错误信息**:
```
cannot access local variable 'model' where it is not associated with a value
```

**触发条件**: 运行 `decode_breakdown.analyze` 时

**可能原因**: 
- 模型创建逻辑中的变量作用域问题
- 多模态模型 (`KimiK25ForConditionalGeneration`) 的处理路径可能不完整

**需要修复的文件**: 
- `src/aiconfigurator/sdk/models.py` - 模型工厂函数
- `src/aiconfigurator/sdk/backends/sglang_backend.py` - 模型初始化

### 问题 2: 量化配置兼容性

**问题**: 原始配置使用 `compressed-tensors` 量化，仿真器不支持

**已解决**: 移除量化配置，使用命令行 `--quant` 参数指定

---

## 🔧 下一步工作

### Phase 1: 修复仿真错误 (1-2 天)

1. **定位变量作用域错误**
   ```bash
   # 使用调试模式运行
   python3 -m pdb -c continue -m tools.decode_breakdown.analyze \
       --system h20 \
       --model moonshotai/Kimi-K2.5 \
       --best-parallel \
       --quant fp8 \
       --db-mode sol \
       --isl 4000 \
       --batch-size 32
   ```

2. **检查模型创建路径**
   - 确认 `KimiK25ForConditionalGeneration` 是否正确映射到 `DeepSeekModel` 或专用类
   - 验证多模态配置的处理逻辑

3. **修复并测试**
   - 修复作用域错误
   - 运行完整仿真
   - 验证结果合理性

### Phase 2: MoonViT 视觉编码器仿真 (3-5 天)

**当前状态**: ❌ 未实现

**需要实现**:
1. 创建 `src/aiconfigurator/sdk/kimi.py`
2. 实现 `MoonViTEncoder` 类
3. 实现视觉 token 估算
4. 集成到 `KimiK25Model` 类

**参考实现**:
- CLIP-ViT 仿真
- Qwen3-VL 的视觉处理

### Phase 3: 性能数据采集 (2-3 天)

**测试矩阵**:

| GPU | 量化 | ISL | Batch | 指标 |
|-----|------|-----|-------|------|
| H20 | FP8 | 4K | 32 | TPOT, tok/s |
| H20 | FP8 | 8K | 32 | TPOT, tok/s |
| B300 | NVFP4 | 4K | 32 | TPOT, tok/s |

**执行命令**:
```bash
# Kimi K2.5 基准测试
python3 -m tools.decode_breakdown.analyze \
    --system h20 \
    --model moonshotai/Kimi-K2.5 \
    --best-parallel \
    --quant fp8 \
    --db-mode sol \
    --isl 4000 \
    --batch-size 32

# Kimi K2.6 对比测试
python3 -m tools.decode_breakdown.analyze \
    --system h20 \
    --model moonshotai/Kimi-K2.6 \
    --best-parallel \
    --quant fp8 \
    --db-mode sol \
    --isl 4000 \
    --batch-size 32
```

### Phase 4: 长上下文测试 (1 天)

测试 128K/256K 上下文的显存占用和性能：

```bash
python3 -m tools.decode_breakdown.analyze \
    --system h20 \
    --model moonshotai/Kimi-K2.5 \
    --best-parallel \
    --quant fp8 \
    --db-mode sol \
    --isl 65536 \
    --batch-size 1
```

---

## 📁 文件清单

### 新增文件

| 文件 | 说明 |
|------|------|
| `src/aiconfigurator/model_configs/moonshotai--Kimi-K2_config.json` | Kimi-K2 配置 |
| `src/aiconfigurator/model_configs/moonshotai--Kimi-K2.5_config.json` | Kimi-K2.5 配置 |
| `src/aiconfigurator/model_configs/moonshotai--Kimi-K2.6_config.json` | Kimi-K2.6 配置 |

### 修改文件

| 文件 | 修改内容 |
|------|---------|
| `src/aiconfigurator/sdk/common.py` | 添加 Kimi 模型到 DefaultHFModels |

### 待创建文件

| 文件 | 说明 | 优先级 |
|------|------|--------|
| `src/aiconfigurator/sdk/kimi.py` | Kimi 专用模型实现 | P1 |
| `docs/kimi_k25_k26_support_plan.md` | 详细支持方案 (已存在) | P0 |

---

## 🎯 关键发现

### 1. Kimi K2.5/K2.6 架构相同

两个模型使用完全相同的配置：
- 相同的层数、专家数、MLA 参数
- 可能只是训练数据或权重不同
- 可以共用仿真逻辑

### 2. 与 DeepSeek-V3 高度相似

Kimi K2.5 与 DeepSeek-V3 的架构相似度 > 90%：
- 相同的 MLA 设计
- 相同的 MoE 结构
- 可以复用 DeepSeek 的性能数据作为初始估算

### 3. 多模态支持

K2.5/K2.6 是多模态模型：
- 包含 `vision_config`
- 使用 MoonViT 视觉编码器
- patch_size = 14 (与 CLIP-ViT-L/14 相同)
- **需要单独仿真视觉路径**

### 4. 量化策略

- 原始配置使用 `compressed-tensors` (仿真器不支持)
- 建议使用 FP8/NVFP4 进行仿真
- B300 上可以使用 NVFP4 获得最佳性能

---

## 💡 建议

### 短期 (本周)

1. **修复仿真变量作用域错误**
   - 这是阻塞性问题
   - 预计 1-2 天可修复

2. **运行基础仿真**
   - 文本模式 (不带图像)
   - 验证 MLA + MoE 仿真正确性

3. **与 DeepSeek-V3 对比**
   - 运行相同配置的仿真
   - 验证性能估算合理性

### 中期 (2 周内)

1. **实现 MoonViT 仿真**
   - 创建 Kimi 专用模型类
   - 实现视觉编码器 FLOPs 计算
   - 支持多模态任务仿真

2. **采集性能数据**
   - H20/B300 实测
   - 不同 ISL/Batch 组合
   - 建立性能数据库

### 长期 (1 个月内)

1. **支持 Agent 模式** (K2.6)
   - Tool Calling 延迟仿真
   - Code Execution 延迟估算
   - 多轮对话累积延迟

2. **优化长上下文**
   - 128K/256K 显存优化
   - 滑动窗口/分层注意力
   - 性能衰减建模

---

## 📊 测试验证

### 配置加载测试

```python
✅ moonshotai/Kimi-K2
  ✅ 配置文件存在
  ✅ 架构: DeepseekV3ForCausalLM
  ✅ 层数: 61
  ✅ 专家数: 384

✅ moonshotai/Kimi-K2.5
  ✅ 配置文件存在
  ✅ 架构: KimiK25ForConditionalGeneration
  ✅ 层数: 61
  ✅ 专家数: 384

✅ moonshotai/Kimi-K2.6
  ✅ 配置文件存在
  ✅ 架构: KimiK25ForConditionalGeneration
  ✅ 层数: 61
  ✅ 专家数: 384
```

### 仿真测试 (待修复后)

```bash
# 预期成功的命令
python3 -m tools.decode_breakdown.analyze \
    --system h20 \
    --model moonshotai/Kimi-K2.5 \
    --best-parallel \
    --quant fp8 \
    --db-mode sol \
    --isl 4000 \
    --batch-size 32
```

---

## 📝 总结

### ✅ 完成
1. 配置文件下载 (3 个模型)
2. DefaultHFModels 注册
3. 量化配置清理
4. 配置验证通过

### ⚠️ 待解决
1. 仿真变量作用域错误 (阻塞)
2. MoonViT 视觉编码器仿真 (未实现)
3. 性能数据采集 (未开始)

### 🎯 下一步
1. 修复仿真错误 (P0)
2. 运行基础仿真 (P0)
3. 实现 MoonViT (P1)
4. 采集性能数据 (P1)

---

**报告生成时间**: 2026-05-07 15:45  
**负责人**: AI Assistant  
**状态**: 基础支持完成，仿真待修复
