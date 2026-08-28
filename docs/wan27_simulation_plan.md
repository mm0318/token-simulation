# Wan 2.7 图像生成模型仿真执行计划

## 一、模型架构理解

### 1.1 Pipeline 整体结构

Wan 2.7 (万相 2.7) 是阿里通义万相系列的新一代图像生成模型，支持文生图 (T2I)、图生图 (I2I)、文图生组图 (TI2G) 等多种任务。核心架构包含以下组件：

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         Wan 2.7 Pipeline                                 │
├──────────────────┬──────────────────────┬───────────────────────────────┤
│   Vision Encoder │      MLLM (DiT)      │         VAE Decoder           │
│  PlusViTDense    │     GPTDense 7B/32B  │      ImageVAEMoE              │
│  (视觉特征提取)   │  (多模态生成模型)     │   (Latent → 图像解码)          │
├──────────────────┼──────────────────────┼───────────────────────────────┤
│  编码输入图像     │  自回归生成 Latent    │  Decode: latent → RGB 图像    │
│  14×14 Patch     │  CFG × 2 (cond/uncond)│  支持 Tiling 并行             │
│  输出 3584/5120  │  Flow Matching 采样   │  最大 4096×4096               │
└──────────────────┴──────────────────────┴───────────────────────────────┘
         │                    │                     │
         └────────────────────┴─────────────────────┘
                    OmniTokenizerDense
              (多模态 Tokenizer: 文本+图像)
                    Refiner (可选精修)
              GPTDenseRefiner (4 步快速精修)
```

### 1.2 核心组件详细规格

#### 1.2.1 MLLM (GPTDense) - 多模态生成模型

**参考文件**: `wan_mace/gpt_gc.py`

| 属性 | 7B 模型 | 32B 模型 | 说明 |
|------|---------|----------|------|
| **参数量** | ~7B | ~32B | 总参数量 |
| dim (hidden) | 3584 | 5120 | 隐藏层维度 |
| mlp_dim | 18944 | 27648 | FFN 中间层维度 |
| num_heads | 28 | 40 | 注意力头数 |
| num_kv_heads_txt | 4 | 8 | 文本 KV 头数 (GQA) |
| num_kv_heads_vis | 28 | 40 | 视觉 KV 头数 (MHA) |
| num_layers_txt | 28 | 64 | 文本 Transformer 层数 |
| num_layers_vis | 28 | 64 | 视觉 Transformer 层数 |
| vocab_size | 152064 | 152064 | 词表大小 |
| in_dim | 48 | 48 | 视觉输入维度 (VAE latent) |
| freq_dim | 256 | 256 | RoPE 频率维度 |
| **精度** | BF16 | BF16 | 推理精度 |

**GPTDense Block 内部结构** (双流架构):
```
┌──────────────────────┬──────────────────────┐
│   Text Stream        │   Vision Stream       │
│  (文本 Token)         │  (视觉 Token/Latent)   │
├──────────────────────┼──────────────────────┤
│  txt_norm1           │  vis_norm1            │
│                      │                       │
│  ╔═══ 双流 Attention ═══╗                  │
│  ║  Q_txt/K_txt/V_txt   ║                  │
│  ║  Q_vis/K_vis/V_vis   ║                  │
│  ║  → RoPE 位置编码     ║                  │
│  ║  → FlashAttention    ║                  │
│  ╚══════════════════════╝                  │
│                      │                       │
│  txt_norm2           │  vis_norm2            │
│  txt_mlp (FFN)       │  vis_mlp (FFN)        │
└──────────────────────┴──────────────────────┘
```

**每个 Block 的计算** (以 7B 为例):
1. **文本 Attention**:
   - Q/K/V 投影: 3 × Linear(3584, 3584)
   - RoPE 位置编码 (M-RoPE): `txt_mrope_section=[16, 24, 24]`
   - FlashAttention 计算 (O(N²) 复杂度)
   - 输出投影: Linear(3584, 3584)

2. **视觉 Attention**:
   - Q/K/V 投影: 3 × Linear(3584, 3584)
   - RoPE 位置编码: `rope_theta=[10000, 1024, 1024]` (3D RoPE)
   - QK Norm: `qk_norm_vis=True`
   - FlashAttention 计算
   - 输出投影: Linear(3584, 3584)

3. **FFN** (2 流):
   - SwiGLU 激活: Linear(dim, mlp_dim) → SiLU → Linear(mlp_dim, dim)
   - 7B: 3584 → 18944 → 3584
   - 32B: 5120 → 27648 → 5120

**Sequence 长度计算** (以 1440×1440 I2I 为例):

```
VAE 压缩后 latent 尺寸 (f16z48, 16×16 压缩):
  height_latent = 1440 / 16 = 90
  width_latent  = 1440 / 16 = 90

图像 Token 数 (in_dim=48 已打包):
  image_tokens = 90 × 90 = 8,100

文本 Token 数 (prompt 编码后):
  text_tokens ≈ 50-100 (典型 prompt 长度)

Total sequence = 8100 + 100 ≈ 8,200 tokens
```

#### 1.2.2 Vision Encoder (PlusViTDense) - 视觉特征提取

**参考文件**: `wan_mace/vit.py`

| 属性 | 值 | 说明 |
|------|-----|------|
| depth | 32 | ViT 层数 |
| hidden_size | 1280 | ViT 隐藏层维度 |
| num_heads | 16 | 注意力头数 |
| intermediate_size | 3420 (7B) / 3456 (32B) | FFN 中间层 |
| patch_size | 14 | 空间 Patch 大小 (14×14) |
| spatial_merge_size | 2 | 空间合并 (2×2) |
| temporal_patch_size | 2 | 时间 Patch (图像任务=2) |
| window_size | 112 | Window Attention 窗口大小 |
| fullatt_block_indexes | [7, 15, 23, 31] | 全注意力层索引 (每 8 层一次) |
| out_hidden_size | 3584 (7B) / 5120 (32B) | 输出维度 (对齐 MLLM) |

**ViT 结构**:
```
输入图像 [1, 3, H, W]
    ↓
Patch Embedding (14×14 patch → 1280 dim)
    ↓
┌──────────────────────────────────┐
│  Block 0-6:   Window Attention   │  (局部窗口)
│  Block 7:     Full Attention     │  (全局)
│  Block 8-14:  Window Attention   │
│  Block 15:    Full Attention     │
│  ...                            │
│  Block 31:    Full Attention     │
└──────────────────────────────────┘
    ↓
Spatial Merge (2×2) → 输出 3584/5120 维特征
```

**Window vs Full Attention**:
- Window Attention: 局部 112×112 窗口内计算，复杂度 O(N×W²)
- Full Attention: 全局计算，复杂度 O(N²)
- 仅 4/32 层使用 Full Attention，大幅降低计算量

#### 1.2.3 VAE (ImageVAEMoE) - 图像编解码器

**参考文件**: `wan_mace/vae39_moe.py`

| 属性 | 值 | 说明 |
|------|-----|------|
| vae_type | f16z48_png | VAE 配置标识 |
| in_channels | 4 | 输入通道 (RGB+Alpha?) |
| dim (base) | 288 | 基础通道数 |
| z_dim | 48 | 潜在空间维度 |
| dim_mult | [1, 2, 4, 4] | 通道倍率 |
| num_res_blocks | [6, 10, 6, 6] | 每层 ResBlock 数 |
| patch_size | 2 | 下采样 Patch |
| post_patch_size | 1 | 后处理 Patch |
| **空间压缩比** | 16×16 | 总压缩率 256 倍 |

**Encoder 结构** (图像→latent):
```
输入 [1, 4, H, W]
    ↓
Conv2d(4→288) → ResBlock×6 → Downsample(×2)
             → ResBlock×10 → Downsample(×2)
             → ResBlock×6 → Downsample(×2)
             → ResBlock×6
             → Mid Block (Attention + ResBlock)
             → quant_conv → latent [1, 48, H/16, W/16]
```

**Decoder 结构** (latent→图像):
```
latent [1, 48, H/16, W/16]
    ↓
post_quant_conv → Conv2d(48→288) → Mid Block
             → ResBlock×6 → Upsample(×2)
             → ResBlock×6 → Upsample(×2)
             → ResBlock×10 → Upsample(×2)
             → ResBlock×6
             → Conv2d(288→4) → 输出图像 [1, 4, H, W]
```

**MoE 特性**:
- VAE 内部使用 Mixture of Experts
- 不同区域使用不同的 Expert 网络
- 提升编解码质量和效率

#### 1.2.4 Tokenizer (OmniTokenizerDense) - 多模态分词

**参考文件**: `wan_mace/tokenizer.py`

| 属性 | 值 | 说明 |
|------|-----|------|
| vision_start_token | "<|vision_end|>" | 视觉序列开始标记 |
| vision_end_token | "<think>" | 视觉序列结束标记 |
| image_token | "<|video_pad|>" | 单个图像 token |
| vae_image_token | "<\|vae_image_pad\|>" | VAE 图像 padding |
| vae_factor | [16, 16] | VAE 压缩比 |
| max_gen_size | [2048, 2048] | 最大生成尺寸 |
| max_gen_size_i2i | [1440, 1440] | I2I 最大尺寸 |
| rope_span | 60 | RoPE 位置编码跨度 |

**Token 序列格式**:
```
[ <|user|> 文本 prompt <|image_pad|> <think> edImage_token_1...image_token_N </think> <think> <|assistant|> <think> response_start edImage_token...]
```

#### 1.2.5 Refiner (GPTDenseRefiner) - 可选精修模型

**参考文件**: `wan_mace/refiner_gpt_gc.py`, `wan_mace/refiner_algo.py`

| 属性 | 值 | 说明 |
|------|-----|------|
| 模型大小 | 7B | 固定使用 7B 配置 |
| sample_steps | 4 | 仅 4 步快速精修 |
| guide_scale | 1.0 | 无 CFG 引导 |
| patch_embedding | Linear(in_dim×2, dim) | 双倍输入维度 (拼接原图) |

**Refiner 工作流程**:
```
1. VAE 编码基础生成图像 → latent_base
2. 拼接 latent_base + 原图 latent → [latent_base, latent_orig]
3. Refiner 采样 (4 步) → latent_refined
4. VAE 解码 → 最终精修图像
```

### 1.3 并行策略

**从 algo.py 确认的并行配置**:

```python
# config.py
cfg.tp_size = int(os.getenv('TP_SIZE', 4))  # Tensor Parallel
cfg.sp_size = int(os.getenv('SP_SIZE', 1))  # Sequence Parallel
cfg.use_cfg_parallel = int(os.getenv('CFG_PARALLEL', 0))  # CFG Parallel
cfg.sharding_size = int(os.getenv('SHARDING_SIZE', 1))  # FSDP
```

**并行维度**:

| 并行类型 | 作用范围 | 并行度 | 说明 |
|---------|---------|--------|------|
| **Tensor Parallel (TP)** | GPTDense MLLM | TP=4 (默认) | 沿注意力头/FFN 维度切分 |
| **Sequence Parallel (SP)** | DiT Attention | SP=1 (默认) | 沿 sequence 维度切分 |
| **CFG Parallel** | Classifier-Free Guidance | 2 | cond/uncond 各分配 GPU |
| **FSDP** | MLLM 参数 | sharding_size | Fully Sharded Data Parallel |
| **VAE Parallel** | VAE Encode/Decode | 未使用 | 支持但未启用 |

**TP=4 工作原理**:
- 将 MLLM 权重切分到 4 张 GPU
- Attention: Q/K/V/O 矩阵按头数切分 (28 头 → 每卡 7 头)
- FFN: MLP 矩阵按中间维度切分 (18944 → 每卡 4736)
- 每步计算后 AllReduce 同步结果

### 1.4 推理流程 (I2I 图生图为例)

```
1. 预处理 (一次性):
   ├─ 加载输入图像 → resize 到 1440×1440
   ├─ VAE Encode → latent_x [1, 48, 90, 90]
   ├─ ViT 编码 → vit_features [1, N_patches, 3584]
   └─ Tokenizer 编码 → prompt_tokens [1, seq_len]
   
2. Flow Matching 采样循环 (16 步):
   For t = 16 → 0:
   ├─ 拼接条件: [latent_x, vit_features, prompt_tokens]
   ├─ CFG × 2 forward:
   │  ├─ Unconditional (negative prompt)
   │  └─ Conditional (positive prompt)
   ├─ CFG 融合: noise = noise_uncond + 1.0 × (noise_cond - noise_uncond)
   └─ UniPC 采样器更新 latent
   
3. VAE Decode:
   latent_out [1, 48, 90, 90] → 图像 [1, 4, 1440, 1440]
   
4. Refiner 精修 (可选):
   ├─ VAE 编码生成图像 → latent_base
   ├─ Refiner 采样 (4 步) → latent_refined
   └─ VAE 解码 → 最终图像
   
5. 后处理:
   ├─ 保存图像 (12 线程并行)
   └─ 返回结果
```

**采样步数对比**:

| 任务 | 采样步数 | CFG Scale | 说明 |
|------|----------|-----------|------|
| T2I | 50 | 4.0 | 文生图 (从噪声开始) |
| I2I | 16 | 1.0 | 图生图 (从输入图像 latent 开始) |
| T2G | 50 | 3.5 | 文生组图 |
| TI2G | 50 | 3.5 | 文图生组图 |
| Refiner | 4 | 1.0 | 精修 (从基础生成开始) |

---

## 二、仿真范围定义

### 2.1 仿真目标

对 Wan 2.7 图像生成模型进行**算子级性能建模**，预测在不同 GPU 硬件、分辨率、并行配置下的：
- 端到端推理延迟 (ms)
- 显存峰值占用 (GB)
- 各组件耗时占比 (ViT / MLLM / VAE / Refiner)
- 各算子耗时拆解 (Attention / FFN / Conv / Norm)

### 2.2 仿真范围 (In-Scope)

#### P0: 核心组件 (必须仿真)

| 组件 | 仿真内容 | 关键算子 |
|------|---------|---------|
| **ViT (PlusViTDense)** | 视觉特征提取延迟 | Window/Full Attention, Patch Embed, FFN |
| **MLLM (GPTDense)** | Flow Matching 采样延迟 | Text/Vis Attention, FFN, RoPE |
| **VAE (ImageVAEMoE)** | 编解码延迟 | Conv2d, ResBlock, GroupNorm, MoE |
| **Tokenizer** | Token 编码延迟 | Embedding, Chat Template |

#### P1: 优化组件 (建议仿真)

| 组件 | 仿真内容 | 说明 |
|------|---------|------|
| **Refiner** | 精修延迟 (4 步) | GPTDenseRefiner, 类似 MLLM |
| **CFG × 2** | 双倍 forward 开销 | cond/uncond 并行或串行 |
| **TP=4** | Tensor Parallel 通信 | AllReduce, AllGather |

#### P2: 高级特性 (可选仿真)

| 组件 | 仿真内容 | 说明 |
|------|---------|------|
| **SP>1** | Sequence Parallel | Ulysses SP, All-To-All |
| **FSDP** | 参数分片 | AllGather 参数, Reduce-Scatter 梯度 |
| **VAE Tiling** | 大图分块编解码 | Tile 切分, 边界重叠 |
| **DiT Cache** | 中间特征缓存 | 前 28 步缓存复用 |

### 2.3 不仿真范围 (Out-of-Scope)

| 组件 | 原因 | 影响评估 |
|------|------|---------|
| **Text Encoder** | 不在 Wan 2.7 仓库内，使用外部 LLM | 一次性开销 <50ms，影响可忽略 |
| **Flow Matching 调度器** | 数学计算简单，非计算瓶颈 | <10ms，不影响端到端延迟 |
| **图像加载/预处理** | I/O 操作，非 GPU 计算 | <100ms，不在关键路径 |
| **结果保存** | 磁盘 I/O，异步执行 | 不阻塞推理，可重叠 |
| **HTTP 服务层** | FastAPI 框架开销 | <10ms，非仿真目标 |
| **多进程通信** | Queue 开销极小 | <5ms，可忽略 |

---

## 三、仿真建模方案

### 3.1 总体架构设计

参考 PixelRefiner 和 HH 模型的仿真框架，设计 Wan27Simulation 系统：

```
┌──────────────────────────────────────────────────────────────┐
│                    Wan27Simulation                            │
├────────────┬──────────────────┬────────────────┬─────────────┤
│  ViT Model │   MLLM Model     │   VAE Model    │  Refiner    │
│ Simulator  │   Simulator      │   Simulator    │  Simulator  │
├────────────┼──────────────────┼────────────────┼─────────────┤
│ - Patch    │ - Text Attn      │ - Conv2d       │ - 同 MLLM   │
│   Embed    │ - Vision Attn    │ - ResBlock     │   (4 步)    │
│ - Window   │ - FFN (SwiGLU)   │ - GroupNorm    │             │
│   Attn     │ - RoPE           │ - MoE Expert   │             │
│ - Full     │ - LayerNorm      │ - Attention    │             │
│   Attn     │                  │                │             │
├────────────┴──────────────────┴────────────────┴─────────────┤
│                   Hardware Database                            │
│           (GPU Specs: TFLOPS, BW, Capacity)                   │
└──────────────────────────────────────────────────────────────┘
```

### 3.2 ViT 仿真建模

#### 3.2.1 Patch Embedding

```python
# 算子: Conv2d(3→1280, kernel=14, stride=14)
patch_embed_flops = 3 × 1280 × 14 × 14 × (H/14) × (W/14)
patch_embed_memory = 3 × H × W + 1280 × (H/14) × (W/14)  # bytes

# 延迟建模
patch_embed_ms = max(
    patch_embed_flops / (tflops × 1e12),  # 计算受限
    patch_embed_memory / (mem_bw × 1e9)    # 内存受限
) × empirical_scale
```

#### 3.2.2 Window Attention

```python
# Window Attention (局部 112×112 窗口)
window_size = 112
patches_per_window = (window_size / 14)² = 64 patches

# 每层 Window Attn FLOPs (以 7B 为例)
qkv_proj_flops = 3 × (1280 × 1280) × num_patches
attn_flops = 2 × num_windows × 64² × 1280  # QK^V + SoftmaxV
out_proj_flops = 1280 × 1280 × num_patches

# 延迟建模 (FlashAttention)
attn_ms = max(
    total_flops / (tflops × 1e12 × fa_efficiency),
    memory_access / (mem_bw × 1e9)
)
```

**关键点**:
- Window Attention 仅在 112×112 局部窗口计算
- 使用 FlashAttention，IO 感知优化
-  empirical_scale 需根据实测调整 (初始 0.4-0.6)

#### 3.2.3 Full Attention

```python
# Full Attention (全局，仅 4/32 层)
attn_flops = 2 × num_patches² × 1280

# 复杂度对比 (1440×1440 图像)
num_patches = (1440/14/2)² ≈ 5,200
window_attn_flops ∝ 5200 × 64² × 1280
full_attn_flops ∝ 5200² × 1280  # 大 81 倍！
```

**优化策略**:
- 仅 4 层使用 Full Attention (block 7, 15, 23, 31)
- 可考虑近似算法 (Linear Attention, Nyström)

### 3.3 MLLM 仿真建模

#### 3.3.1 Text Attention

```python
# 文本 Attention (GQA: 28Q → 4KV)
text_seq_len ≈ 100 tokens

# Q 投影 (MHA)
q_proj_flops = 2 × 3584 × 3584 × text_seq_len

# K/V 投影 (GQA)
kv_proj_flops = 2 × 2 × (3584 × (3584/28×4)) × text_seq_len

# FlashAttention
attn_flops = 2 × text_seq_len² × 3584

# 输出投影
out_proj_flops = 2 × 3584 × 3584 × text_seq_len
```

#### 3.3.2 Vision Attention

```python
# 视觉 Attention (MHA: 28Q → 28KV)
vis_seq_len = 8100 tokens (1440×1440)

# Q/K/V 投影
qkv_proj_flops = 3 × 2 × (3584 × 3584) × vis_seq_len

# FlashAttention (主要瓶颈！)
attn_flops = 2 × vis_seq_len² × 3584
           = 2 × 8100² × 3584 ≈ 470 TFLOPs  # 巨大！

# 输出投影
out_proj_flops = 2 × 3584 × 3584 × vis_seq_len
```

**关键发现**:
- Vision Attention 是 MLLM 的绝对瓶颈
- O(N²) 复杂度，N=8100 时计算量巨大
- 必须使用 FlashAttention 优化

#### 3.3.3 FFN (SwiGLU)

```python
# SwiGLU FFN (7B: 3584 → 18944 → 3584)
gate_proj_flops = 2 × 3584 × 18944 × seq_len
up_proj_flops = 2 × 3584 × 18944 × seq_len
down_proj_flops = 2 × 18944 × 3584 × seq_len

# SiLU 激活
silu_flops = seq_len × 18944  # 逐元素操作

total_ffn_flops = gate + up + down + silu
```

#### 3.3.4 Flow Matching 采样循环

```python
# I2I: 16 步采样
for step in range(16):
    # CFG × 2 forward
    unconditional_forward()  # negative prompt
    conditional_forward()    # positive prompt
    
    # CFG 融合
    noise = noise_uncond + guide_scale × (noise_cond - noise_uncond)
    
    # UniPC 采样器更新
    latent = scheduler.step(noise, t, latent)

# 总 FLOPs = 16 × 2 × (text_attn + vis_attn + ffn) × num_layers
```

### 3.4 VAE 仿真建模

#### 3.4.1 Conv2d + ResBlock

```python
# Conv2d (通用公式)
conv_flops = 2 × in_channels × out_channels × kernel_h × kernel_w × H × W
conv_memory = in_channels × H × W + out_channels × H × W  # bytes

# ResBlock 结构
resblock_flops = conv_flops × num_res_blocks + norm_flops + silu_flops
```

#### 3.4.2 Encoder (图像→latent)

```python
# 1440×1440 → 90×90 latent
total_encoder_flops = sum([
    conv2d(4→288, k=3) × H×W,
    resblock×6 × 288 × H×W,
    downsample(×2) × 288 × H×W,
    resblock×10 × 576 × (H/2)(W/2),
    downsample(×2) × 576 × (H/2)(W/2),
    resblock×6 × 1152 × (H/4)(W/4),
    downsample(×2) × 1152 × (H/4)(W/4),
    resblock×6 × 1152 × (H/8)(W/8),
    mid_block (attn + resblock),
    quant_conv × z_dim × (H/16)(W/16)
])
```

#### 3.4.3 Decoder (latent→图像)

```python
# 90×90 latent → 1440×1440
total_decoder_flops = sum([
    post_quant_conv × z_dim × (H/16)(W/16),
    conv2d(z_dim→288) × (H/16)(W/16),
    mid_block,
    resblock×6 × 288 × (H/16)(W/16),
    upsample(×2) × 288 × (H/16)(W/16),
    resblock×6 × 576 × (H/8)(W/8),
    upsample(×2) × 576 × (H/8)(W/8),
    resblock×10 × 1152 × (H/4)(W/4),
    upsample(×2) × 1152 × (H/4)(W/4),
    resblock×6 × 288 × (H/2)(W/2),
    conv2d(288→4) × H×W
])
```

**VAE Tiling 优化** (可选):
```python
# 大图分块 (如 1440×1440 → 4 个 720×720 tiles)
tile_size = 720
num_tiles = (H / tile_size) × (W / tile_size)

# 每块独立编解码，避免 OOM
tile_decoder_flops = total_decoder_flops / num_tiles

# 边界重叠处理 (overlap=64 pixels)
overlap_flops = overlap_area × conv_flops_per_pixel
```

### 3.5 Refiner 仿真建模

Refiner 与 MLLM 结构相同，仅采样步数不同：

```python
# Refiner: 4 步采样 (vs MLLM 16/50 步)
refiner_flops = 4 × 2 × (text_attn + vis_attn + ffn) × num_layers

# 注意: Refiner 输入维度翻倍 (拼接原图)
refiner_vis_seq_len = vis_seq_len × 2  # [latent_base, latent_orig]
```

---

## 四、实施计划

### 4.1 Phase 0: 准备工作 (1-2 天)

**任务清单**:

| 任务 | 交付物 | 负责人 | 状态 |
|------|--------|--------|------|
| 创建 wan27.py 仿真模块 | `src/aiconfigurator/sdk/wan27.py` | - | PENDING |
| 定义数据类 (Model/Runtime/Op) | Wan27ModelConfig, Wan27RuntimeConfig | - | PENDING |
| 创建测试用例 (7B/32B) | 1440×1440 I2I 配置 | - | PENDING |
| 验证 GPU 硬件配置 | ppu_m890p.yaml 等 | - | PENDING |

**关键技术决策**:
- 是否复用 PixelRefiner 的算子建模框架？
  - **建议**: 新建 wan27.py，但复用底层 GEMM/Attention 公式
- VAE MoE 如何建模？
  - **建议**: 简化为普通 Conv2d，MoE 路由开销忽略

### 4.2 Phase 1: ViT 仿真实现 (2-3 天)

**任务清单**:

| 任务 | 交付物 | 状态 |
|------|--------|------|
| 实现 Patch Embedding 算子 | conv2d_flops(), patch_embed_ms() | PENDING |
| 实现 Window Attention | window_attn_flops(), flash_attn_ms() | PENDING |
| 实现 Full Attention | full_attn_flops() | PENDING |
| 实现 ViT FFN | ffn_flops(), silu_flops() | PENDING |
| 组装 ViT 模型 | build_vit_ops(), simulate_vit() | PENDING |
| 单元测试 (对比 HH ViT) | test_vit_1440x1440.py | PENDING |

**验收标准**:
- ✅ 1440×1440 分辨率下 ViT 延迟 < 200ms
- ✅ Window vs Full Attention 复杂度差异 > 50x
- ✅ 算子级 breakdown 覆盖所有层

### 4.3 Phase 2: MLLM 仿真实现 (3-4 天)

**任务清单**:

| 任务 | 交付物 | 状态 |
|------|--------|------|
| 实现 Text Attention (GQA) | text_attn_flops(), gqa_kv_proj() | PENDING |
| 实现 Vision Attention (MHA) | vis_attn_flops(), rope_flops() | PENDING |
| 实现 SwiGLU FFN | swiglu_ffn_flops() | PENDING |
| 实现 RoPE 位置编码 | rope_flops(), mrope_flops() | PENDING |
| 实现 Flow Matching 循环 | flow_matching_loop(), cfg_x2_forward() | PENDING |
| 组装 MLLM 模型 | build_mllm_ops(), simulate_mllm() | PENDING |
| 单元测试 (7B vs 32B) | test_mllm_7b_32b.py | PENDING |

**关键技术挑战**:
- **Vision Attention O(N²) 爆炸**:
  - 1440×1440: N=8100 → 65.6M pairs
  - 必须使用 FlashAttention 公式 (IO 感知)
  - empirical_scale 需仔细调优 (0.3-0.5)
  
- **CFG × 2 开销**:
  - cond/uncond 可并行 (CFG Parallel) 或串行
  - 需支持两种模式建模

**验收标准**:
- ✅ 7B I2I (16 步) MLLM 延迟 < 10s (TP=4)
- ✅ 32B I2I (16 步) MLLM 延迟 < 20s (TP=4)
- ✅ Vision Attn 占总延迟 > 70%

### 4.4 Phase 3: VAE 仿真实现 (2-3 天)

**任务清单**:

| 任务 | 交付物 | 状态 |
|------|--------|------|
| 实现 Conv2d + ResBlock | conv2d_flops(), resblock_flops() | PENDING |
| 实现 GroupNorm + SiLU | groupnorm_flops(), silu_flops() | PENDING |
| 实现 Encoder | build_vae_encoder_ops() | PENDING |
| 实现 Decoder | build_vae_decoder_ops() | PENDING |
| (可选) 实现 Tiling | vae_tiling_flops() | PENDING |
| 组装 VAE 模型 | simulate_vae_encode(), simulate_vae_decode() | PENDING |
| 单元测试 (不同分辨率) | test_vae_1024_1440_2048.py | PENDING |

**验收标准**:
- ✅ VAE Encode + Decode < 2s (1440×1440)
- ✅ Tiling 模式下显存峰值降低 > 50%
- ✅ 分辨率缩放符合 O(H×W) 线性关系

### 4.5 Phase 4: Refiner 仿真实现 (1-2 天)

**任务清单**:

| 任务 | 交付物 | 状态 |
|------|--------|------|
| 复用 MLLM 仿真器 | build_refiner_ops() | PENDING |
| 调整采样步数 (4 步) | refiner_sample_steps=4 | PENDING |
| 处理双倍输入维度 | vis_seq_len × 2 | PENDING |
| 单元测试 (with/without refiner) | test_refiner_impact.py | PENDING |

**验收标准**:
- ✅ Refiner 额外延迟 < 2s (4 步 vs 16 步)
- ✅ 端到端延迟增加 < 15%

### 4.6 Phase 5: 集成测试与报告 (2-3 天)

**任务清单**:

| 任务 | 交付物 | 状态 |
|------|--------|------|
| 创建 analyze 脚本 | `tools/wan27_breakdown.analyze` | PENDING |
| 全量 GPU 扫描 (19 种) | wan27-prefill-*.md | PENDING |
| 生成综合报告 | Wan27全量仿真报告.md | PENDING |
| 对比实测数据 (如有) | validation_report.md | PENDING |
| 更新 README | 添加 Wan 2.7 章节 | PENDING |

**测试矩阵**:

| 维度 | 测试值 |
|------|--------|
| **模型** | 7B, 32B |
| **任务** | T2I (50 步), I2I (16 步), T2G (50 步) |
| **分辨率** | 1024×1024, 1440×1440, 2048×2048 |
| **GPU** | 全量 19 种 (含 PPU) |
| **并行** | TP=1, TP=4, TP=8 |
| **Refiner** | On/Off |

**预期输出**:
```
results/
├── llm-prefill-Wan2.7-7B-I2I-1440.md
├── llm-prefill-Wan2.7-32B-I2I-1440.md
├── llm-prefill-Wan2.7-7B-T2I-1024.md
├── Wan27全量GPU对比报告.md
└── Wan27性能优化建议.md
```

---

## 五、关键技术挑战

### 5.1 Vision Attention O(N²) 复杂度

**问题**: 
- 1440×1440: N=8100 → Attention FLOPs = 2 × 8100² × 3584 ≈ 470 TFLOPs
- 50 步采样 → 总 FLOPs ≈ 23,500 TFLOPs
- 即使 H100 (989 TFLOPS) 也需 ~24s

**解决方案**:
1. **FlashAttention 建模**:
   - 使用 IO 感知公式，考虑 SRAM 限制
   - empirical_scale = 0.3-0.5 (需实测校准)
   
2. **近似算法** (后续优化):
   - Linear Attention (O(N) 复杂度)
   - Windowed Attention (局部窗口)
   - Nyströmformer (低秩近似)

3. **序列长度优化**:
   - 降低 VAE 压缩比 (16×16 → 32×32)
   - 使用 Token Pruning (移除冗余 token)

### 5.2 CFG × 2 双倍开销

**问题**:
- Classifier-Free Guidance 需运行 2 次 forward (cond + uncond)
- 延迟翻倍 (除非使用 CFG Parallel)

**解决方案**:
1. **CFG Parallel**:
   - cond/uncond 分配到不同 GPU
   - 无需 AllReduce，天然并行
   - 需 2× GPU 数量

2. **Guide Scale = 1.0 优化**:
   - I2I 任务 guide_scale=1.0 → CFG 退化
   - 可跳过 uncond forward，节省 50% 时间

### 5.3 VAE MoE 建模复杂度

**问题**:
- ImageVAEMoE 使用 Mixture of Experts
- 不同区域使用不同 Expert，路由开销难建模

**解决方案**:
1. **简化建模**:
   - 忽略 MoE 路由开销 (<5%)
   - 按平均 Expert 容量计算 FLOPs
   
2. **后续优化**:
   - 收集实测数据，校准 empirical_scale
   - 分析 Expert 负载分布

### 5.4 Tensor Parallel 通信开销

**问题**:
- TP=4 需 AllReduce 同步 Attention/FFN 结果
- 通信开销随 GPU 数量和互联带宽变化

**解决方案**:
1. **通信建模**:
   ```python
   allreduce_latency = (message_size / bandwidth) + latency
   # TP=4: 3 次 AllReduce (QKV, Out, FFN)
   ```

2. **GPU 互联带宽**:
   - NVLink (GB200): 900 GB/s → 通信 < 5ms
   - PCIe (PPU): 128 GB/s → 通信 ~30ms
   - 需根据硬件配置动态调整

---

## 六、预期结果

### 6.1 性能预测 (I2I 1440×1440, TP=4)

| 组件 | 7B 延迟 | 32B 延迟 | 占比 |
|------|---------|----------|------|
| **ViT** | 150ms | 200ms | 1-2% |
| **VAE Encode** | 100ms | 100ms | 1% |
| **MLLM (16 步)** | 8-10s | 15-18s | 75-80% |
| - Vision Attn | 6-8s | 12-15s | 60-70% |
| - Text Attn | 0.5s | 1s | 5% |
| - FFN | 1.5s | 2s | 15% |
| **VAE Decode** | 800ms | 800ms | 6-8% |
| **Refiner (可选)** | 1.2s | 1.5s | 10-12% |
| **总计** | **10-12s** | **18-22s** | **100%** |

### 6.2 显存预测 (TP=4, 单卡)

| 组件 | 7B 显存 | 32B 显存 |
|------|---------|----------|
| 模型参数 | 3.5 GB | 8 GB |
| KV Cache | 2 GB | 4 GB |
| 激活值 (1440²) | 4 GB | 6 GB |
| VAE 中间层 | 1 GB | 1 GB |
| **总计** | **~10.5 GB** | **~19 GB** |

### 6.3 硬件推荐

| GPU | 7B I2I 延迟 | 32B I2I 延迟 | 性价比 |
|-----|-------------|--------------|--------|
| **H100 SXM** | ~10s | ~18s | ⭐⭐⭐⭐⭐ |
| **B300 SXM** | ~8s | ~14s | ⭐⭐⭐⭐ |
| **GB200** | ~6s | ~12s | ⭐⭐⭐⭐⭐ |
| **PPU-M890P** | ~12s | ~22s | ⭐⭐⭐ |
| **PPU-M530** | ~18s | ~35s | ⭐⭐ |

---

## 七、未仿真项说明

### 7.1 明确不仿真的组件

| 组件 | 原因 | 影响评估 | 后续计划 |
|------|------|---------|---------|
| **Text Encoder** | 外部 LLM (Qwen2.5-VL)，不在仓库内 | <50ms，一次性开销 | 如有需要可单独建模 |
| **Flow Matching 调度器** | 简单数学计算 (sigma 更新) | <10ms | 无需仿真 |
| **图像预处理** | CPU 操作 (resize, normalize) | <100ms，非关键路径 | 忽略 |
| **结果保存** | 异步磁盘 I/O (12 线程) | 不阻塞推理 | 忽略 |
| **HTTP 服务** | FastAPI 框架开销 | <10ms | 非仿真目标 |

### 7.2 简化建模的组件

| 组件 | 简化方式 | 精度损失 | 改进计划 |
|------|---------|---------|---------|
| **VAE MoE** | 按平均 Expert 计算，忽略路由 | <5% | 收集实测数据后校准 |
| **FlashAttention** | 使用 empirical_scale (0.3-0.5) | 10-20% | 需实测校准 |
| **TP 通信** | 简化 AllReduce 公式 | 5-10% | 需 NCCL 实测 |
| **RoPE** | 逐元素操作简化 | <2% | 足够精确 |

### 7.3 未来可扩展项

| 组件 | 优先级 | 工作量 | 说明 |
|------|--------|--------|------|
| **SP>1 仿真** | P2 | 2 天 | Ulysses Sequence Parallel |
| **FSDP 仿真** | P2 | 2 天 | 参数分片通信建模 |
| **VAE Tiling** | P1 | 1 天 | 大图分块编解码 |
| **DiT Cache** | P2 | 1 天 | 中间特征缓存优化 |
| **多节点推理** | P3 | 3 天 | 跨节点通信建模 |

---

## 八、实施时间线

```
Week 1:  [████████████████████] Phase 0-1 (准备工作 + ViT 仿真)
Week 2:  [████████████████████] Phase 2 (MLLM 仿真 - 核心难点)
Week 3:  [████████████████████] Phase 3-4 (VAE + Refiner 仿真)
Week 4:  [████████████████████] Phase 5 (集成测试 + 报告)
```

**总计**: 4 周 (20 个工作日)

**关键里程碑**:
- **Day 3**: ViT 仿真完成，可通过单元测试
- **Day 7**: MLLM 核心 Attention 建模完成
- **Day 10**: MLLM Flow Matching 循环完成
- **Day 13**: VAE + Refiner 仿真完成
- **Day 15**: 全量 GPU 扫描完成
- **Day 20**: 最终报告交付

---

## 九、参考文档

### 9.1 内部文档

- [HH 模型仿真计划](hh_model_simulation_plan.md) - VAE + DiT 仿真参考
- [PixelRefiner 仿真文档](pixelrefiner_1080p_example.md) - DiT Window Attention 建模
- [Wan 2.7 推理部署分析](../Wan2.7推理部署原理分析.md) - 架构理解

### 9.2 源码参考

| 组件 | 文件路径 | 关键行号 |
|------|---------|---------|
| MLLM (GPTDense) | `wan_mace/gpt_gc.py` | L718-1000 |
| ViT (PlusViTDense) | `wan_mace/vit.py` | L221-400 |
| VAE (ImageVAEMoE) | `wan_mace/vae39_moe.py` | L424-700 |
| Tokenizer | `wan_mace/tokenizer.py` | 全文 |
| Refiner | `wan_mace/refiner_algo.py` | 全文 |
| Flow Matching | `wan_mace/flow_matching.py` | L1-200 |
| 推理流程 | `algo.py` | L1251-1518 |

### 9.3 外部资料

- FlashAttention 论文: https://arxiv.org/abs/2205.14135
- Flow Matching 论文: https://arxiv.org/abs/2210.02747
- Wan 2.1/2.5 技术报告 (如有公开)

---

## 十、总结

### 10.1 仿真价值

1. **性能预测**: 提前评估 Wan 2.7 在不同硬件上的推理延迟
2. **瓶颈定位**: 识别 Vision Attention、VAE Decode 等关键瓶颈
3. **优化指导**: 为 TP/SP/CFG Parallel 配置提供数据支持
4. **成本评估**: 预估 GPU 数量和部署成本

### 10.2 核心难点

1. **Vision Attention O(N²)**: 需精确建模 FlashAttention 优化效果
2. **CFG × 2 开销**: 支持并行/串行两种模式
3. **VAE MoE**: 简化建模，后续需实测校准
4. **TP 通信**: 依赖 GPU 互联带宽，需动态调整

### 10.3 成功标准

- ✅ 端到端延迟预测误差 < 20% (对比实测)
- ✅ 算子级 breakdown 覆盖所有核心组件
- ✅ 支持全量 19 种 GPU 硬件
- ✅ 生成可读性强的 Markdown 报告

---

**文档版本**: v1.0  
**创建日期**: 2026-04-27  
**状态**: 待审批  
**审批人**: @wuwenchao
