# Wan 2.7 仿真系统实现总结

## 一、实现概览

成功实现了 Wan 2.7 (万相 2.7) 图像生成模型的完整仿真系统，参考了 HH 模型和 Wan 2.2 的仿真架构。

### 核心文件

| 文件 | 行数 | 说明 |
|------|------|------|
| [wan27.py](file:///Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/src/aiconfigurator/sdk/wan27.py) | 901 | 核心仿真模块 |
| [test_wan27.py](file:///Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/test_wan27.py) | 286 | 单元测试脚本 |
| [analyze_wan27.py](file:///Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/analyze_wan27.py) | 471 | CLI 分析工具 |
| [wan27_simulation_plan.md](file:///Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/docs/wan27_simulation_plan.md) | 942 | 仿真计划文档 |

## 二、架构设计

### 2.1 数据类层次

```
Wan27ModelConfig          # 模型架构配置 (7B/32B)
  ├─ mllm_*               # MLLM (GPTDense) 参数
  ├─ vit_*                # ViT (PlusViTDense) 参数
  ├─ vae_*                # VAE (ImageVAEMoE) 参数
  └─ refiner_*            # Refiner 参数

Wan27RuntimeConfig        # 运行时配置
  ├─ task_type            # t2i/i2i/t2g/ti2g
  ├─ height/width         # 输出分辨率
  ├─ num_inference_steps  # Flow Matching 步数
  ├─ use_cfg              # CFG 开关
  └─ parallel             # 并行配置

Wan27ParallelConfig       # 并行策略
  ├─ tp_size              # Tensor Parallel
  ├─ sp_degree            # Sequence Parallel
  └─ cfg_parallel         # CFG Parallel

Wan27AnalyticalOp         # 算子建模
  ├─ flops                # 计算量
  ├─ memory_bytes         # 内存访问
  └─ roofline_ms()        # Roofline 延迟计算

Wan27Model                # 完整模型
  ├─ build_ops()          # 构建所有算子
  └─ simulate()           # 执行仿真

Wan27SimulationResult     # 仿真结果
  ├─ total_latency_ms     # 总延迟
  ├─ step_breakdown_ms    # 组件分解
  └─ op_latencies         # 算子级延迟
```

### 2.2 仿真流程

```
1. 创建 Wan27ModelConfig (7B/32B)
   ↓
2. 创建 Wan27RuntimeConfig (任务/分辨率/步数)
   ↓
3. 创建 Wan27Model
   ↓
4. model.build_ops()  # 构建算子列表
   ├─ _build_vit_ops()        # ViT: 32 层
   ├─ _build_vae_ops()        # VAE Encode (I2I/TI2G)
   ├─ _build_mllm_ops()       # MLLM: 28/64 层 × steps × CFG×2
   ├─ _build_vae_ops()        # VAE Decode
   └─ _build_refiner_ops()    # Refiner (可选)
   ↓
5. simulate(model, system)  # Roofline 仿真
   ├─ 获取硬件规格 (TFLOPS, BW)
   ├─ 计算每个算子的 roofline_ms
   ├─ 应用 TP 并行加速
   └─ 汇总组件延迟
   ↓
6. 生成结果报告
```

## 三、算子建模详解

### 3.1 ViT (PlusViTDense)

**架构特点**:
- 32 层 Transformer
- Window/Full Attention 混合模式
- 4 层 Full Attention (layer 7, 15, 23, 31)
- 28 层 Window Attention (112×112 window)

**算子分解**:
```python
# Patch Embedding: Conv2d(3→1280, kernel=14)
vit_patch_embed

# 32 层 Transformer
for layer in 0..31:
    if layer in [7, 15, 23, 31]:
        vit_l{layer}_full_attn    # Full Attention O(N²)
    else:
        vit_l{layer}_window_attn  # Window Attention O(N·W²)
    vit_l{layer}_ffn              # FFN: Linear(H→4H→H)
```

**FLOPs 计算**:
```python
# Full Attention
qk_flops = 2 * S * H * S          # QK^T: S×H @ H×S → S×S
sv_flops = 2 * S * S * H          # SV: S×S @ S×H → S×H
attn_flops = qk_flops + sv_flops

# Window Attention (N 个窗口)
window_flops = N * (2 * W * H * W + 2 * W * W * H)

# FFN
ffn_flops = 2 * S * H * (4H) + 2 * S * (4H) * H
```

### 3.2 MLLM (GPTDense)

**架构特点**:
- 双流 Transformer (Text GQA + Vision MHA)
- 7B: 28 层文本 + 28 层视觉
- 32B: 64 层文本 + 64 层视觉
- Flow Matching 采样 (16/50 步)
- CFG × 2 (cond + uncond)

**算子分解**:
```python
# Text Attention (GQA)
for layer in 0..num_layers_txt:
    mllm_txt_l{layer}_attn    # GQA: Q=MHA, KV=GQA
    mllm_txt_l{layer}_ffn     # SwiGLU FFN

# Vision Attention (MHA)
for layer in 0..num_layers_vis:
    mllm_vis_l{layer}_attn    # MHA: Q=K=V=MHA
    mllm_vis_l{layer}_ffn     # SwiGLU FFN
```

**序列长度计算** (1440×1440 I2I):
```
VAE 压缩: 1440 / 16 = 90 × 90 = 8,100 tokens
文本: 100 tokens
总计: 8,200 tokens
```

**执行次数**:
```
总 MLLM forward = steps × CFG×2
I2I (16 步): 16 × 2 = 32 次
T2I (50 步): 50 × 2 = 100 次
```

### 3.3 VAE (ImageVAEMoE)

**架构特点**:
- 16×16 空间压缩
- MoE 架构 (简化为平均专家计算)
- Encoder (I2I/TI2G 需要)
- Decoder (始终需要)

**算子分解**:
```python
# Encoder
vae_enc_init_conv           # Conv2d(4→288)
vae_enc_stage0_res0..5      # 6 ResBlocks
vae_enc_stage0_down         # Downsample
vae_enc_stage1_res0..9      # 10 ResBlocks
vae_enc_stage1_down
vae_enc_stage2_res0..5      # 6 ResBlocks
vae_enc_stage2_down
vae_enc_stage3_res0..5      # 6 ResBlocks
vae_enc_quant_conv          # Conv2d(dim→48)

# Decoder
vae_dec_post_conv           # Conv2d(48→dim)
vae_dec_stage0_res0..5
vae_dec_stage0_up
vae_dec_stage1_res0..9
vae_dec_stage1_up
vae_dec_stage2_res0..5
vae_dec_stage2_up
vae_dec_stage3_res0..5
vae_dec_final_conv          # Conv2d(dim→4)
```

### 3.4 Refiner (GPTDenseRefiner)

**架构特点**:
- 4 步快速采样 (distilled)
- 输入: 原始 latent + 生成 latent (concat → 2× seq_len)
- 不使用 CFG

**实现难点**:
- 需要修改序列长度但不能直接设置 property
- 解决方案: 创建 `_build_mllm_ops_with_seq_len()` 函数

```python
def _build_refiner_ops(model, runtime):
    refiner_image_seq_len = runtime.image_seq_len * 2
    
    # 使用显式序列长度构建算子
    refiner_ops = _build_mllm_ops_with_seq_len(
        model,
        text_seq_len=runtime.text_seq_len,
        image_seq_len=refiner_image_seq_len,
        total_seq_len=refiner_total_seq_len,
    )
```

## 四、Roofline 模型

### 4.1 计算公式

```python
def roofline_ms(peak_tflops, peak_bw_gbs, compute_eff, memory_eff):
    compute_time = (flops / (peak_tflops × 1e12 × parallel_factor)) × compute_eff × 1000
    memory_time = (memory_bytes / (peak_bw_gbs × 1e9 × parallel_factor)) × memory_eff × 1000
    return max(compute_time, memory_time)
```

### 4.2 效率参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| flop_efficiency | 0.5 | 计算效率 (50%) |
| mem_bw_efficiency | 0.8 | 内存带宽效率 (80%) |
| flash_attn_efficiency | 0.4 | FlashAttention 效率 (40%) |

**注意**: 当前仿真延迟值偏低，需要校准效率参数以匹配实际部署性能。

## 五、并行策略

### 5.1 Tensor Parallel (TP)

- **默认**: TP=4
- **原理**:  shard Attention heads 和 FFN 维度
- **加速比**: 理论 linear speedup (ms / tp_size)

### 5.2 CFG Parallel

- **原理**: cond/uncond forward 分配到不同 GPU
- **效果**: 延迟减半，GPU 数翻倍
- **当前**: 未启用 (cfg_parallel=1)

### 5.3 并行公式

```
num_gpus = tp_size × sp_degree × cfg_parallel
```

## 六、测试结果

### 6.1 基本功能测试

✅ **7B I2I 1440×1440 (16 steps)**
- 算子数: 3,715
- ViT: 65, MLLM: 3,584, VAE: 66
- 延迟: 47.22 ms (H100)
- MLLM 占比: 88.5%

✅ **32B I2I 1440×1440 (16 steps)**
- 算子数: 8,323
- 延迟: 143.02 ms (H100)
- MLLM 占比: 96.2%

✅ **7B T2I 1024×1024 (50 steps)**
- 延迟: 67.66 ms (H100)
- MLLM 占比: 98.7%

✅ **7B I2I + Refiner**
- Refiner 延迟: 2.59 ms (5.2%)

### 6.2 多 GPU 对比

| GPU | 7B I2I (s) | 32B T2I (s) | 加速比 |
|-----|-----------|------------|--------|
| h100_sxm | 0.05 | 0.23 | 1.0x |
| b300_sxm | 0.02 | 0.09 | 2.5x |
| gb200 | 0.02 | 0.09 | 2.5x |
| ppu_m890p | 0.05 | 0.22 | 1.0x |
| ppu_m890l | 0.05 | 0.22 | 1.0x |
| ppu_m530 | 0.07 | 0.31 | 0.7x |

**最快**: b300_sxm / gb200
**最慢**: ppu_m530
**速度差距**: 3.33x

## 七、CLI 工具

### 7.1 analyze_wan27.py

**功能**:
- 单模型仿真
- 多 GPU 对比
- Markdown 报告生成
- 算子级详细分析

**使用示例**:

```bash
# 单 GPU 仿真 (详细模式)
python3 analyze_wan27.py --model 7B --task i2i --height 1440 --width 1440 \
  --system h100_sxm --verbose

# 多 GPU 对比 + 报告
python3 analyze_wan27.py --model 7B --task i2i --height 1440 --width 1440 \
  --compare-gpus --report results/wan27-7b-i2i-1440-analysis.md

# 32B T2I + Refiner
python3 analyze_wan27.py --model 32B --task t2i --height 1024 --width 1024 \
  --steps 50 --refiner --compare-gpus --report results/wan27-32b-t2i-1024-analysis.md

# 自定义效率参数
python3 analyze_wan27.py --model 7B --task i2i \
  --flop-eff 0.6 --mem-eff 0.85 --attn-eff 0.45
```

### 7.2 命令行参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| --model | 7B | 模型大小 (7B/32B) |
| --task | i2i | 任务类型 (t2i/i2i/t2g/ti2g) |
| --height | 1440 | 输出高度 |
| --width | 1440 | 输出宽度 |
| --steps | auto | 推理步数 (T2I=50, I2I=16) |
| --text-len | 100 | 文本 prompt 长度 |
| --refiner | False | 启用 Refiner |
| --system | h100_sxm | 目标硬件 |
| --compare-gpus | False | 多 GPU 对比 |
| --tp-size | 4 | Tensor Parallel 大小 |
| --flop-eff | 0.5 | 计算效率 |
| --mem-eff | 0.8 | 内存效率 |
| --attn-eff | 0.4 | Attention 效率 |
| --report | - | 输出报告路径 |
| --verbose | False | 详细模式 |

## 八、已知问题与优化方向

### 8.1 延迟校准

**问题**: 仿真延迟值偏低 (毫秒级 vs 实际秒级)

**原因**:
1. 效率参数需要校准 (flop_efficiency, mem_bw_efficiency)
2. 未建模通信开销 (NCCL all-reduce, all-to-all)
3. 未建模 kernel launch overhead
4. FlashAttention efficiency 可能需要调整

**解决方案**:
```python
# 建议校准参数 (基于实际部署数据)
flop_efficiency = 0.25      # 从 0.5 降低
mem_bw_efficiency = 0.6     # 从 0.8 降低
flash_attn_efficiency = 0.3 # 从 0.4 降低
```

### 8.2 未建模组件

以下组件在仿真中未包含 (Out-of-Scope):

1. **Vision Encoder** (OmniTokenizerDense)
   - 原因: 预计算，不影响推理延迟
   
2. **Text Encoder** (OmniTokenizerDense)
   - 原因: 预计算

3. **Flow Matching Scheduler**
   - 原因: 纯控制逻辑，无计算

4. **VAE MoE 专家路由**
   - 原因: 简化为平均计算

5. **NCCL 通信**
   - 原因: 需要 empirical 数据

### 8.3 性能优化

**当前瓶颈**: MLLM 占 88-98% 延迟

**优化方向**:
1. **减少 MLLM 步数**: I2I 已从 50→16 步
2. **TP 并行**: TP=4 提供 4× 加速
3. **CFG 并行**: cond/uncond 并行 (需要 2× GPU)
4. **Sequence Parallel**: 高序列长度场景有效
5. **量化**: BF16 → INT8/FP8 (需要硬件支持)

## 九、与 Wan 2.2 仿真的对比

| 特性 | Wan 2.2 (视频) | Wan 2.7 (图像) |
|------|---------------|---------------|
| **模型类型** | DiT (Diffusion) | MLLM (Flow Matching) |
| **核心组件** | DiT + VAE + T5 + CLIP | ViT + MLLM + VAE + Refiner |
| **采样步数** | 40 (default) | 16 (I2I) / 50 (T2I) |
| **序列长度** | 3D (F×H×W patches) | 2D (H×W patches + text) |
| **Attention** | 3D Full Attention | Window + Full Attention |
| **并行策略** | FSDP + SP + TP + PP | TP + SP + CFG |
| **MoE** | Temporal 2-expert | VAE MoE (简化) |
| **Refiner** | 无 | 4-step distilled |

## 十、使用指南

### 10.1 快速开始

```python
from aiconfigurator.sdk.wan27 import (
    Wan27ModelConfig,
    Wan27RuntimeConfig,
    Wan27ParallelConfig,
    Wan27Model,
    simulate,
)

# 1. 配置模型
model_config = Wan27ModelConfig(model_size="7B")

# 2. 配置运行时
runtime = Wan27RuntimeConfig(
    task_type="i2i",
    height=1440,
    width=1440,
    num_inference_steps=16,
    use_cfg=True,
    guide_scale=1.0,
)

# 3. 创建模型
model = Wan27Model(
    model_path="/path/to/wan2.7-7b",
    model_config=model_config,
    runtime=runtime,
)

# 4. 仿真
result = simulate(model, "h100_sxm")

# 5. 查看结果
print(result.summary())
```

### 10.2 批量仿真

```python
gpus = ["h100_sxm", "b300_sxm", "gb200", "ppu_m890p"]

for gpu in gpus:
    result = simulate(model, gpu)
    print(f"{gpu}: {result.total_latency_ms/1000:.2f}s")
```

### 10.3 算子级分析

```python
model.build_ops()

# Top 10 最慢算子
sorted_ops = sorted(result.op_latencies.items(), 
                    key=lambda x: x[1], reverse=True)[:10]

for op_name, op_ms in sorted_ops:
    print(f"{op_name}: {op_ms:.2f} ms")
```

## 十一、总结

### 11.1 完成的工作

✅ 完整的 Wan 2.7 仿真模块 (901 行)
✅ ViT/MllM/VAE/Refiner 算子级建模
✅ Roofline 性能模型
✅ 7B/32B 双模型支持
✅ T2I/I2I/T2G/TI2G 多任务支持
✅ CLI 分析工具 (471 行)
✅ 单元测试 (286 行)
✅ Markdown 报告生成
✅ 多 GPU 对比分析

### 11.2 仿真价值

1. **硬件选型**: 对比不同 GPU 的性能
2. **配置优化**: 调整 TP/步数/分辨率
3. **瓶颈分析**: 识别计算/内存瓶颈
4. **容量规划**: 预估 GPU 需求
5. **成本估算**: 基于延迟推算推理成本

### 11.3 下一步

1. **延迟校准**: 基于实际部署数据调整效率参数
2. **通信建模**: 添加 NCCL all-reduce/all-to-all 开销
3. **量化支持**: INT8/FP8 仿真
4. **真实 kernel 数据**: 替换 roofline 为 empirical CSV
5. **多批次推理**: T2G/TI2G 分批策略仿真

---

**文档生成时间**: 2026-04-27
**仿真系统版本**: Wan 2.7 v1.0
**参考文档**: [wan27_simulation_plan.md](file:///Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/docs/wan27_simulation_plan.md)
