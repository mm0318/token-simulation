# Wan 2.7 仿真快速入门

## 概述

Wan 2.7 (万相 2.7) 仿真系统已实现，支持对阿里通义万相图像生成模型进行算子级性能建模。

## 快速开始

### 1. 基础测试

```bash
cd token-simulation
python3 test_wan27.py
```

### 2. 编程使用

```python
from aiconfigurator.sdk.wan27 import (
    Wan27ModelConfig,
    Wan27RuntimeConfig,
    Wan27ParallelConfig,
    Wan27Model,
    simulate,
)

# 配置模型 (7B 或 32B)
model_config = Wan27ModelConfig(model_size="7B")

# 配置运行时参数
runtime = Wan27RuntimeConfig(
    task_type="i2i",              # 任务类型: t2i/i2i/t2g/ti2g
    height=1440,                  # 输出高度
    width=1440,                   # 输出宽度
    num_inference_steps=16,       # Flow Matching 步数
    text_seq_len=100,             # 文本 prompt 长度
    use_cfg=True,                 # 启用 CFG (×2 forward)
    guide_scale=1.0,              # CFG 引导强度
    use_refiner=False,            # 是否使用 Refiner
    flop_efficiency=0.5,          # 计算效率
    mem_bw_efficiency=0.8,        # 内存带宽效率
    flash_attn_efficiency=0.4,    # FlashAttention 效率
    parallel=Wan27ParallelConfig(
        num_gpus=4,
        tp_size=4,                # Tensor Parallel
        sp_degree=1,              # Sequence Parallel
        cfg_parallel=1,           # CFG Parallel
    ),
)

# 创建模型
model = Wan27Model(
    model_path="/path/to/wan2.7-7b",
    model_config=model_config,
    runtime=runtime,
)

# 构建算子
model.build_ops()

# 仿真 (H100)
result = simulate(model, "h100_sxm")

# 查看结果
print(result.summary())
```

## 仿真结果示例

```
Wan 2.7 Simulation Result
========================
Model: 7B
Task: I2I
Resolution: 1440×1440
Steps: 16
CFG: On (×2)
Refiner: Off
System: h100_sxm

Total Latency: 47.22 ms (0.05 s)

Component Breakdown:
  vit            :     0.44 ms (  0.9%)
  vae_encode     :     3.80 ms (  8.0%)
  mllm           :    41.77 ms ( 88.5%)
  vae_decode     :     1.21 ms (  2.6%)
  refiner        :     0.00 ms (  0.0%)

Sequence Lengths:
  Text:  100
  Image: 8100
  Total: 8200
```

## 支持的任务类型

| 任务 | 描述 | 步数 | CFG Scale |
|------|------|------|-----------|
| `t2i` | 文生图 | 50 | 4.0 |
| `i2i` | 图生图 | 16 | 1.0 |
| `t2g` | 文生组图 | 50 | 3.5 |
| `ti2g` | 文图生组图 | 50 | 3.5 |

## 支持的 GPU 硬件

系统支持 token-simulation 中配置的所有 GPU，包括：

- **NVIDIA**: H100, H200, B200, B300, GB200, GB300, A100, L40S, RTX 4090/5090
- **PPU (真武)**: M890P, M890L, M530, ZW810, ZW810E, ZW610
- **其他**: Ascend 950PR, MI308X, MI355X

## 模型架构

### 核心组件

1. **PlusViTDense** (视觉编码器)
   - 32 层 Transformer
   - Window Attention (112×112 窗口)
   - 4/32 层使用 Full Attention

2. **GPTDense** (多模态生成模型)
   - 7B: 28 层 Text + 28 层 Vision
   - 32B: 64 层 Text + 64 层 Vision
   - 双流架构 (Text GQA + Vision MHA)

3. **ImageVAEMoE** (变分自编码器)
   - 16×16 空间压缩
   - f16z48 配置 (48 维潜在空间)
   - MoE 架构

4. **GPTDenseRefiner** (可选精修)
   - 4 步快速精修
   - 双倍输入 (拼接原图)

## 并行策略

### Tensor Parallel (TP)

```python
parallel=Wan27ParallelConfig(
    num_gpus=4,
    tp_size=4,    # 4 卡 Tensor Parallel
)
```

- 切分 Attention 头和 FFN 维度
- 每步计算后 AllReduce 同步

### CFG Parallel

```python
parallel=Wan27ParallelConfig(
    num_gpus=8,
    tp_size=4,
    cfg_parallel=2,  # cond/uncond 各 4 卡
)
```

- cond/uncond 分配到不同 GPU
- 无需 AllReduce，天然并行

## 性能调优

### 调整 Efficiency 参数

仿真使用 roofline 模型，需要校准 efficiency 参数：

```python
runtime = Wan27RuntimeConfig(
    flop_efficiency=0.5,          # 计算效率 (0.3-0.7)
    mem_bw_efficiency=0.8,        # 内存效率 (0.6-0.9)
    flash_attn_efficiency=0.4,    # FlashAttention (0.3-0.5)
)
```

**建议校准方法**：
1. 收集实测数据 (Profiling)
2. 调整 `flop_efficiency` 使 MLLM 延迟匹配
3. 调整 `flash_attn_efficiency` 使 Vision Attention 占比正确

### 典型 Efficiency 值

| GPU | flop_eff | flash_attn_eff | 说明 |
|-----|----------|----------------|------|
| H100 | 0.5 | 0.4 | FlashAttention 优化好 |
| GB200 | 0.6 | 0.5 | 新一代架构更高效 |
| PPU-M890P | 0.4 | 0.3 | 非 NVIDIA 架构，效率略低 |

## 仿真范围

### In-Scope (已实现)

- ✅ ViT Window/Full Attention
- ✅ MLLM Text/Vision Attention (GQA/MHA)
- ✅ SwiGLU FFN
- ✅ VAE Encoder/Decoder
- ✅ Refiner (4 步)
- ✅ CFG × 2 forward
- ✅ Tensor Parallel

### Out-of-Scope (未实现)

- ❌ Text Encoder (外部 LLM)
- ❌ Flow Matching 调度器 (简单计算)
- ❌ 图像预处理 (CPU I/O)
- ❌ HTTP 服务层
- ❌ 多进程通信

## 下一步工作

### Phase 1: 校准 Efficiency (进行中)

- [ ] 收集 H100 实测数据
- [ ] 校准 `flop_efficiency`
- [ ] 校准 `flash_attn_efficiency`

### Phase 2: 高级特性

- [ ] VAE Tiling 支持
- [ ] Sequence Parallel (SP>1)
- [ ] FSDP 建模
- [ ] DiT Cache 优化

### Phase 3: 工具链

- [ ] 创建 `tools/wan27_breakdown.analyze` 脚本
- [ ] 全量 GPU 扫描
- [ ] 生成 Markdown 报告

## 技术细节

### FLOPs 计算

**Attention** (FlashAttention):
```python
attn_flops = 2 × seq_len² × hidden_size
```

**FFN** (SwiGLU):
```python
ffn_flops = 3 × 2 × seq_len × dim × mlp_dim
```

**Conv2d**:
```python
conv_flops = 2 × in_ch × out_ch × kernel_h × kernel_w × H × W
```

###  Roofline 模型

```python
latency_ms = max(
    flops / (tflops × 1e12) × efficiency,
    memory_bytes / (bw_gbs × 1e9) × efficiency
) × 1000
```

## 参考文档

- [Wan 2.7 仿真执行计划](wan27_simulation_plan.md)
- [Wan 2.7 推理部署分析](../Wan2.7推理部署原理分析.md)
- [HH 模型仿真计划](hh_model_simulation_plan.md)

## 常见问题

### Q: 为什么仿真延迟比预期低？

A: 当前使用的是理论 roofline 模型，efficiency 参数需要校准。建议：
1. 降低 `flop_efficiency` 到 0.3-0.4
2. 降低 `flash_attn_efficiency` 到 0.2-0.3
3. 收集实测数据进行校准

### Q: 如何添加新的 GPU 硬件？

A: 在 `src/aiconfigurator/systems/` 下创建 YAML 配置文件，参考 `h100_sxm.yaml`。

### Q: Refiner 的延迟为什么是 0？

A: 确保设置 `use_refiner=True`，Refiner 默认关闭。

## 联系

如有问题或建议，请联系 @wuwenchao。
