# HH 模型（Qwen-Video）VAE + DiT 仿真执行计划

## 一、模型架构理解

### 1.1 Pipeline 整体结构

Qwen-Video 是一个多模态视频生成模型，包含以下核心组件：

```
┌─────────────────────────────────────────────────────────────────────┐
│                        QwenVideoPipeline                            │
├──────────────┬──────────────────────┬───────────────────────────────┤
│  Text Encoder│         DiT          │            VAE                │
│ Qwen2.5-VL   │  QwenVideoTransformer│   AutoencoderKLQwenImage      │
│ (LLM+Vision) │     3DModel (DiT)    │   (Video/Image Latent Codec)   │
├──────────────┼──────────────────────┼───────────────────────────────┤
│  编码 prompt │  去噪循环 (N steps)  │  Encode: 图像→latent           │
│  max_len=2048│  CFG × 2 (cond/uncond)│ Decode: latent→视频帧         │
└──────────────┴──────────────────────┴───────────────────────────────┘
         │                    │                     │
         └────────────────────┴─────────────────────┘
                          Audio VAE (DAC codec)
                    AutoencoderKLQwenAudio (音频编解码)
```

### 1.2 VAE（AutoencoderKLQwenImage）架构

**参考文件**: `DiffSynth-Engine/diffsynth_engine/models/qwen_image/autoencoder_kl_qwenimage.py`

| 属性 | 值 | 说明 |
|------|-----|------|
| 输入通道 | 3 (RGB) | 视频帧 / 参考图像 |
| 潜在空间维度 z_dim | 16 | 编码后的 latent channels |
| dim_mult | [1, 2, 4, 4] | 每层通道数倍率 |
| base_dim | 128 | 基础通道数（Encoder3d/Decoder3d 的 `dim` 参数） |
| num_res_blocks | 2 | 每个分辨率的 ResNet 块数 |
| temporal_downsample | [False, True, True] | 3 级时间下采样 |
| **空间压缩比** | 2^3 = 8 | 高度和宽度各压缩 8 倍 |
| **时间压缩比** | 2^2 = 4 | 帧数压缩 4 倍（第 0 级不压缩） |
| **总压缩率** | 8 × 8 × 4 = 256 | 像素数 → latent 数 |

**Encoder 结构** (图像→latent):
```
Conv3d(3→96) → ResBlock → ResBlock → Downsample3d
             → ResBlock → ResBlock → Downsample3d (temporal)
             → ResBlock → ResBlock → Downsample3d (temporal)
             → ResBlock → ResBlock
             → Mid Block (Attention + ResBlock)
             → quant_conv → DiagonalGaussian
```

**Decoder 结构** (latent→视频帧):
```
post_quant_conv → Conv3d(16→768) → Mid Block
             → ResBlock → ResBlock → Upsample3d
             → ResBlock → ResBlock → Upsample3d (temporal)
             → ResBlock → ResBlock → Upsample3d (temporal)
             → ResBlock → ResBlock
             → Conv3d(96→3) → 视频帧
```

**关键卷积参数**:
- 3D Causal Conv: 时间维度使用因果卷积 (padding 只在过去)
- kernel_size: 通常 (3,3,3) 或 (3,1,1)
- GroupNorm + SiLU activation
- 支持 **Tile 并行** (`enable_tiling()`): 对大空间分辨率切 tile 分别 decode

### 1.3 DiT（QwenVideoTransformer3DModel）架构

**参考文件**: `DiffSynth-Engine/diffsynth_engine/models/qwen_video/transformer_qwenvideo.py`

| 属性 | 值 | 说明 |
|------|-----|------|
| num_layers | 60 | Transformer block 数 |
| num_attention_heads | 24 | 注意力头数 |
| attention_head_dim | 128 | 每头维度 |
| inner_dim (hidden) | 24 × 128 = 3072 | 隐藏层维度 |
| in_channels | 64 | 输入 latent 通道 (packed 后) |
| out_channels | 16 | 输出 latent 通道 |
| joint_attention_dim | 3584 | text encoder 输出维度 (Qwen2.5-VL) |
| audio_in_dim | 128 | 音频 latent 输入维度 |
| patch_size | 2 | 2×2 空间 patch |
| axes_dims_rope | (16, 56, 56) | RoPE 三轴维度 (time, height, width) |
| zero_text_pe_index | True | 文本位置编码从零开始 |

**DiT Block 内部结构** (`QwenVideoTransformerBlock`):
每个 block 处理三流 (Triple-Stream):
```
┌──────────────────┬──────────────────┬──────────────────┐
│  Image Stream    │   Text Stream    │   Audio Stream    │
│  (video latent)  │  (prompt embed)  │  (audio latent)   │
├──────────────────┼──────────────────┼──────────────────┤
│  img_mod (SiLU)  │  txt_mod (SiLU)  │  aud_mod (SiLU)   │
│  img_norm1       │  txt_norm1       │  aud_norm1        │
│                  │                  │                   │
│  ╔═══ Triple-Stream Attention ═══╗ │                   │
│  ║  Q/K/V 投影 (三流分别)         ║ │                   │
│  ║  async_ulysses_mm_qkv_proj    ║ │                   │
│  ║  → 拼接 [txt, img, aud]       ║ │                   │
│  ║  → LocalAttention (FA/SDPA)   ║ │                   │
│  ║  → ulysses_all_to_all 反拼接  ║ │                   │
│  ╚═══════════════════════════════╝ │                   │
│                  │                  │                   │
│  img_norm2       │  txt_norm2       │  aud_norm2        │
│  img_mlp (FFN)   │  txt_mlp (FFN)   │  aud_mlp (FFN)    │
└──────────────────┴──────────────────┴──────────────────┘
```

**每个 Block 的计算**:
1. **Modulation** (3 个 SiLU + Linear): `dim → 6*dim` 每流
2. **Triple-Stream Attention**:
   - Q/K/V 投影: 3 流 × 3 (Q,K,V) × Linear(dim, dim)
   - Ulysses SP 切分: `sequence_parallel_shard` 沿 seq_dim=1 切
   - 拼接 joint sequence: `[txt, img, aud]` → 统一 Attention
   - LocalAttention 计算 (FlashAttention / SDPA)
   - `ulysses_all_to_all` 反拼接
   - 输出投影: 3 流 × Linear(dim, dim)
3. **FFN** (3 流):
   - GELU 激活: Linear(dim, 4*dim) → GELU → Linear(4*dim, dim)
4. **AdaLayerNorm + Modulation** 贯穿每个子层

**Sequence 长度计算** (以 848×480 分辨率, 361 帧为例):

```
VAE 压缩后 latent 尺寸:
  height_latent = 480 / 8 = 60
  width_latent  = 848 / 8 = 106
  frame_latent  = 361 / 4 ≈ 90

Patch 打包 (2×2 spatial patch):
  h_patch = 60 / 2 = 30
  w_patch = 106 / 2 = 53
  
Image sequence length = frame_latent × h_patch × w_patch
                     = 90 × 30 × 53 = 143,100

Text sequence length = max_sequence_length = 2048 (prompt 编码后截断)
Audio sequence length = sample_aud_length = 189

Total joint sequence = 2048 + 143100 + 189 ≈ 145,337
```

### 1.4 并行策略

**从示例代码确认的并行配置**:
```python
config = QwenVideoPipelineConfig(
    parallelism=8,          # 总 GPU 数
    use_vae_parallel=True,  # VAE 使用 VAE Parallel Group
    use_fsdp=True,          # H100 使用 FSDP; B200 不使用 (用 Ulysses SP)
    zero_text_pe_index=True,
    attn_type=AttentionType.FA4,  # B200 用 FA4; H100 用 FA3
)
```

**并行维度**:

| 并行类型 | 作用范围 | 并行度 | 说明 |
|---------|---------|--------|------|
| **VAE Parallel** | VAE Encode/Decode | VAE_SP | 沿空间维度切分 VAE 计算 |
| **FSDP** | DiT Transformer | N (全卡) | Fully Sharded Data Parallel, 每层参数切分 |
| **Ulysses Sequence Parallel** | DiT Attention | SP | 沿 sequence 维度切分 QKV 投影和 Attention |
| **CFG Parallel** | Classifier-Free Guidance | 2 | cond/uncond 各分配一个 GPU |
| **TP (Tensor Parallel)** | 未使用 | 1 | DiT 内部不使用 TP |
| **PP (Pipeline Parallel)** | 未使用 | 1 | 无 pipeline |

**关键并行理解**:

1. **VAE Parallel**:
   - VAE 的 encode/decode 支持空间切分
   - `enable_vae_parallel()` 启用后，通过 `get_vae_parallel_group()` 获取通信组
   - 大分辨率时 VAE 是显存瓶颈，切分后可降低单卡显存

2. **FSDP (Fully Sharded Data Parallel)**:
   - DiT 的 60 层 Transformer Block 参数全切分到 N 卡
   - 每卡只持有 60/N 层参数
   - Forward 时 All-Gather 当前层参数 → 计算 → Reduce-Scatter 梯度
   - 每块包装 `QwenVideoTransformerBlock` (`transformer_auto_wrap_policy`)

3. **Ulysses Sequence Parallel (SP)**:
   - Attention 计算前: `sequence_parallel_shard` 切分 sequence
   - QKV 投影使用 `async_ulysses_mm_qkv_projection` (异步 All-To-All + GEMM)
   - Attention 计算后: `ulysses_all_to_all` 恢复完整 sequence
   - 这类似 DeepSeek-V3 的 Ulysses SP，但用于 diffusion 模型的 attention

4. **CFG Parallel**:
   - `use_cfg_parallel=True` 时，cond 和 uncond 各跑在一个 GPU 上
   - 每个 GPU 只需跑一次 forward (而非单卡串行跑两次)
   - 最后 All-Reduce 融合结果

### 1.5 推理流程 (I2V 为例)

```
1. Text Encode (一次性):
   prompt → Tokenizer → Qwen2.5_VLForConditionalGeneration
   → prompt_embeds [1, seq_len, 3584]
   → negative_prompt_embeds [1, seq_len, 3584]
   
2. VAE Encode (一次性，I2V 场景):
   reference_image → resize → [1, 3, 1, H, W]
   → VAE.encode() → image_latents [1, 16, 1, H/8, W/8]
   → normalize + rearrange

3. Prepare Latents:
   noise_latents [1, frame_latent, 16, H/8, W/8]
   → pack (2×2 patch): [1, seq_img, 64]  (seq_img = f×h/2×w/2)
   audio_latents [1, seq_aud, 128]

4. Denoising Loop (N=50 steps):
   for each timestep t:
     a. CFG Parallel 分发:
        - GPU 0: cond forward (prompt_embeds)
        - GPU 1: uncond forward (negative_prompt_embeds)
     b. Transformer Forward (每个 CFG 分支):
        - img_in: Linear(64→3072)
        - txt_in: Linear(3584→3072)  
        - aud_in: Linear(128→3072)
        - sequence_parallel_shard 切分 sequence
        - 60 × QwenVideoTransformerBlock:
          * modulation (SiLU+Linear)
          * Triple-Stream Attention (QKV proj → Ulysses → FA → All-To-All)
          * FFN (3 streams)
        - sequence_parallel_unshard 恢复
        - norm_out + proj_out: Linear(3072→64)
        - aud_norm_out + aud_proj_out: Linear(3072→128)
     c. CFG 融合:
        noise_pred = uncond + cfg_scale × (cond - uncond)
     d. Scheduler Step:
        latents = scheduler.step(noise_pred, t, latents)

5. VAE Decode (一次性):
   latents → unpack → [1, 16, frame_latent, H/8, W/8]
   → VAE.decode() → [1, 3, frame, H, W] (视频帧)

6. Audio VAE Decode (一次性):
   aud_latents → AudioVAE.decode() → 音频波形
```

### 1.6 计算量分析

**DiT 单 Step 计算量** (忽略 CFG × 2):

```
设: L = 60 (layers), S = seq_len (joint), D = 3072 (hidden), H = 24 (heads)
    S_txt = 2048, S_img = 143100, S_aud = 189
    S_total = S_txt + S_img + S_aud ≈ 145,337

1. Input Projection (3 流):
   img_in:   S_img × 64 × 3072      ≈ 2.8 TFLOPs
   txt_in:   S_txt × 3584 × 3072    ≈ 22.5 GFLOPs
   aud_in:   S_aud × 128 × 3072     ≈ 74 MFLOPs
   
2. Per-Layer (× 60):
   a. Modulation (3 × SiLU + Linear dim→6dim):
      3 × S × D × 6D × 2 ≈ 3 × 145K × 3072 × 18432 × 2 ≈ 49.3 TFLOPs
   
   b. QKV Projection (3 streams × 3 × Linear):
      9 × S × D × D × 2 = 9 × 145K × 3072² × 2 ≈ 24.7 TFLOPs
      (Ulysses 切分后每卡做 1/SP)
   
   c. Attention (FlashAttention):
      QK^T: S² × D × 2 (memory-bound, 实际看 seq_len²)
      Softmax + PV: 类似
      ≈ 145K² × 3072 × 2 ≈ 128.7 TFLOPs (理论)
      实际 FA 复杂度 ≈ 2 × S² × D (但主要受 memory bandwidth 限制)
   
   d. Output Projection (3 streams × Linear):
      3 × S × D × D × 2 ≈ 8.2 TFLOPs
   
   e. FFN (3 streams × 2 Linear):
      3 × 2 × S × D × 4D × 2 = 48 × S × D² ≈ 66.0 TFLOPs
   
   Per-Layer Total ≈ 49.3 + 24.7 + 128.7 + 8.2 + 66.0 ≈ 277 TFLOPs

3. Output Projection:
   proj_out: S_img × D × 64 × 2 ≈ 18.4 GFLOPs
   aud_proj_out: S_aud × D × 128 × 2 ≈ 1.5 GFLOPs

DiT 单 Step Total ≈ 2.8 + 60 × 277 + 0.02 ≈ 16,623 TFLOPs ≈ 16.6 PFLOPs

CFG × 2: 16.6 × 2 = 33.2 PFLOPs/step
50 steps: 33.2 × 50 = 1,660 PFLOPs = 1.66 EFLOPs (单次生成总计算量)
```

**VAE Encode/Decode 计算量**:

```
设输入: [1, 3, 1, 480, 848] (I2V 单帧参考图像)
Latent: [1, 16, 1, 60, 106]

Encoder (Conv 为主):
  每层 Conv3d 计算量 ≈ Cin × Cout × K³ × H × W × T
  总 ≈ 几十 GFLOPs (相对 DiT 可忽略)

Decoder (视频):
  输入: [1, 16, 90, 60, 106] latent
  输出: [1, 3, 361, 480, 848] 视频帧
  大量 Upsample3d + Conv3d
  总 ≈ 几百 GFLOPs ~ 1 TFLOP (仍远小于 DiT)
```

**结论**: DiT 去噪循环占总计算量 99%+，VAE 可忽略。仿真重点在 DiT。

---

## 二、仿真方案设计

### 2.1 仿真目标

在 token-simulation/aiconfigurator 框架下，对 HH (Qwen-Video) 模型进行：
1. **VAE Encode/Decode** 的 roofline 分析 (Conv3d 为主)
2. **DiT 单 Step** 的详细拆解 (Attention + FFN + Modulation)
3. **端到端延迟** = VAE Encode + N × CFG × DiT_Step + VAE Decode
4. **显存分析** = 参数 (FSDP 切分) + Activation + KV Cache (无) + Communication

### 2.2 参考现有 WAN DiT 仿真

`token-simulation/src/aiconfigurator/sdk/wan.py` 已有一套 WAN DiT 仿真框架：
- `WanDitModel`: DiT 模型定义
- `WanRuntimeConfig`: 运行时配置 (frames, height, width, sample_steps, cfg_factor)
- `WanParallelConfig`: 并行配置 (num_gpus, fsdp, sp, tp, pp, cfg_parallel)
- `simulate()`: 执行仿真，返回 `WanResult` (total_ms, per_step_ms, step_breakdown_ms)
- `tools/wan_breakdown/analyze.py`: CLI 入口

**HH 仿真可以复用 WAN 框架**，但需要扩展以下差异点：

| 维度 | WAN | Qwen-Video (HH) |
|------|-----|-----------------|
| DiT Layers | 40 (1.3B) / 100 (14B) | 60 |
| Hidden Dim | 1536 / 5120 | 3072 |
| Attention | MLA (Multi-Latent Attention) | Triple-Stream Joint Attention |
| Parallel | FSDP only | FSDP + Ulysses SP + VAE Parallel + CFG Parallel |
| Modalities | Video only | Video + Text + Audio (三流) |
| VAE | 3D Conv (similar) | 3D Causal Conv + Tile support |
| Position Encoding | 3D RoPE | 3D RoPE (axes_dims 不同) |
| Attention Backend | FA3/FA4 | FA3/FA4 + Ulysses All-To-All |

### 2.3 仿真实现路径

#### 方案 A: 扩展 wan.py 支持 Qwen-Video (推荐)

在现有 `WanDitModel` / `WanRuntimeConfig` 上增加 HH 模型变体：

```python
# src/aiconfigurator/sdk/wan.py 扩展

class WanModelVariant(Enum):
    WAN_1_3B = "Wan-AI/Wan2.1-T2V-1.3B"
    WAN_14B = "Wan-AI/Wan2.1-T2V-14B"
    QWEN_VIDEO_BASE = "Qwen/Qwen-Video"  # 新增

@dataclass
class WanRuntimeConfig:
    # ... 现有字段 ...
    # 新增:
    model_variant: WanModelVariant = WanModelVariant.WAN_14B
    text_seq_len: int = 2048       # HH 特有
    audio_seq_len: int = 189       # HH 特有
    use_ulysses_sp: bool = True    # HH 特有
    use_vae_parallel: bool = True  # HH 特有
```

#### 方案 B: 新建 qwen_video.py 独立模块

完全独立实现，不依赖 wan.py：

```python
# src/aiconfigurator/sdk/qwen_video.py

@dataclass
class QwenVideoRuntimeConfig:
    height: int
    width: int
    frame: int
    sample_aud_length: int
    num_inference_steps: int
    cfg_scale: float
    audio_cfg_scale: float
    max_sequence_length: int
    parallel: QwenVideoParallelConfig
    
@dataclass  
class QwenVideoParallelConfig:
    num_gpus: int
    fsdp_degree: int          # FSDP 切分
    sp_degree: int            # Ulysses Sequence Parallel
    vae_parallel: int         # VAE 空间切分
    cfg_parallel: bool        # CFG 并行 (cond/uncond 分离)

class QwenVideoDiTModel:
    """DiT Transformer 仿真模型"""
    
class QwenVideoVAEModel:
    """VAE 仿真模型"""
    
def build_qwen_video_model(model_path, runtime) -> QwenVideoDiTModel: ...
def simulate_qwen_video(model, system, tracer) -> QwenVideoResult: ...
```

### 2.4 算子级仿真细节

#### 2.4.1 DiT Attention (Triple-Stream + Ulysses SP)

```python
# 伪代码: Triple-Stream Attention 仿真

def simulate_triple_stream_attention(
    S_txt: int, S_img: int, S_aud: int,  # 各流 sequence 长度
    D: int, H: int, head_dim: int,        # hidden, heads, head_dim
    sp_degree: int,                        # Ulysses SP 度
    system_spec: dict,                     # 硬件规格
    flops_efficiency: float,
    mem_bw_efficiency: float,
) -> dict:
    """
    计算 Triple-Stream Attention 的延迟
    
    步骤:
    1. QKV Projection (每流独立 GEMM)
       - txt: S_txt × D × D × 3 × 2 FLOPs
       - img: S_img × D × D × 3 × 2 FLOPs  
       - aud: S_aud × D × D × 3 × 2 FLOPs
       - SP 切分: 每卡做 (S_txt + S_img + S_aud) / SP
    
    2. async_ulysses_mm_qkv_projection:
       - All-To-All 通信 (NCCL all-to-all)
       - 异步 GEMM 与通信重叠
    
    3. LocalAttention (FlashAttention):
       - QK^T + Softmax + PV
       - 受 memory bandwidth 限制 (seq_len² 很大)
    
    4. ulysses_all_to_all:
       - 反向 All-To-All 恢复完整 sequence
    
    5. Output Projection (3 流独立 GEMM)
    """
    S_total = S_txt + S_img + S_aud
    S_local = S_total // sp_degree
    
    # QKV Projection
    qkv_flops = S_local * D * D * 3 * 2
    qkv_time = qkv_flops / (system_spec["tflops"] * 1e12 * flops_efficiency)
    
    # Ulysses All-To-All (通信)
    all2all_bytes = S_local * D * 2 * sp_degree  # fp16
    all2all_time = all2all_bytes / (system_spec["nvlink_bw"] * 1e9)
    
    # FlashAttention (memory-bound)
    attn_read_write = S_total * D * 4 + S_total * S_total * 2  # 近似
    attn_time = attn_read_write / (system_spec["hbm_bw"] * 1e9 * mem_bw_efficiency)
    
    # Output Projection
    out_flops = S_local * D * D * 3 * 2
    out_time = out_flops / (system_spec["tflops"] * 1e12 * flops_efficiency)
    
    return {
        "qkv_proj_ms": qkv_time * 1000,
        "all2all_ms": all2all_time * 1000,
        "attn_ms": attn_time * 1000,
        "out_proj_ms": out_time * 1000,
        "total_ms": (qkv_time + all2all_time + attn_time + out_time) * 1000,
    }
```

#### 2.4.2 DiT FFN (3 Streams)

```python
def simulate_dit_ffn(
    S_txt: int, S_img: int, S_aud: int,
    D: int,
    sp_degree: int,
    system_spec: dict,
    flops_efficiency: float,
) -> dict:
    """
    FFN: GELU(dim→4dim) + Linear(4dim→dim)
    每流独立计算，SP 切分 sequence
    """
    S_local = (S_txt + S_img + S_aud) // sp_degree
    
    # 2 个 Linear + GELU (GELU 计算量忽略)
    ffn_flops = S_local * D * 4 * D * 2 * 3  # 3 streams × up + down
    ffn_time = ffn_flops / (system_spec["tflops"] * 1e12 * flops_efficiency)
    
    return {"ffn_ms": ffn_time * 1000}
```

#### 2.4.3 DiT Modulation

```python
def simulate_dit_modulation(
    S_total: int, D: int,
    sp_degree: int,
    system_spec: dict,
    flops_efficiency: float,
) -> dict:
    """
    Modulation: SiLU + Linear(dim → 6*dim)
    每 block × 3 streams (img/txt/aud)，每个 stream × 2 次 (norm1/norm2)
    """
    S_local = S_total // sp_degree
    mod_flops = S_local * D * 6 * D * 2 * 3 * 2  # 3 streams × 2 mods
    mod_time = mod_flops / (system_spec["tflops"] * 1e12 * flops_efficiency)
    
    return {"modulation_ms": mod_time * 1000}
```

#### 2.4.4 VAE Conv3d

```python
def simulate_vae_conv3d(
    in_ch: int, out_ch: int, 
    kernel: tuple, stride: tuple,
    shape: tuple,  # (B, C, T, H, W)
    is_causal: bool,
    system_spec: dict,
    flops_efficiency: float,
    mem_bw_efficiency: float,
) -> dict:
    """
    3D Conv 计算:
    FLOPs = B × Cout × T_out × H_out × W_out × Cin × Kt × Kh × Kw × 2
    """
    B, Cin, T, H, W = shape
    Kt, Kh, Kw = kernel
    St, Sh, Sw = stride
    
    T_out = (T - Kt) // St + 1
    H_out = (H - Kh) // Sh + 1
    W_out = (W - Kw) // Sw + 1
    
    conv_flops = B * out_ch * T_out * H_out * W_out * in_ch * Kt * Kh * Kw * 2
    conv_time = conv_flops / (system_spec["tflops"] * 1e12 * flops_efficiency)
    
    # Memory bound check (Conv 通常 compute-bound 除非 kernel 小)
    mem_bytes = B * (Cin * T * H * W + out_ch * T_out * H_out * W_out) * 2
    mem_time = mem_bytes / (system_spec["hbm_bw"] * 1e9 * mem_bw_efficiency)
    
    return {
        "conv_ms": max(conv_time, mem_time) * 1000,
        "is_compute_bound": conv_time > mem_time,
    }
```

#### 2.4.5 FSDP 通信开销

```python
def simulate_fsdp_comm(
    param_bytes_per_layer: int,
    num_layers: int,
    fsdp_degree: int,
    system_spec: dict,
) -> dict:
    """
    FSDP 每层 forward:
    1. All-Gather 参数: param_bytes × (fsdp_degree - 1) / fsdp_degree
    2. 计算
    3. Reduce-Scatter 梯度: param_bytes × (fsdp_degree - 1) / fsdp_degree
    """
    per_layer_comm = param_bytes_per_layer * 2 * (fsdp_degree - 1) / fsdp_degree
    comm_time = per_layer_comm / (system_spec["nvlink_bw"] * 1e9)
    
    # 可与计算重叠 (理想情况)
    total_comm_per_step = comm_time * num_layers
    
    return {
        "fsdp_comm_ms_per_step": total_comm_per_step * 1000,
        "fsdp_comm_can_overlap": True,  # 理想重叠
    }
```

### 2.5 显存估算

```python
def estimate_qwenvideo_memory(
    model_config: dict,
    runtime_config: dict,
    parallel_config: dict,
    system_spec: dict,
) -> dict:
    """
    显存 = weights (FSDP 切分) + activations + communication buffer + others
    """
    D = 3072
    L = 60
    num_gpus = parallel_config["num_gpus"]
    fsdp = parallel_config["fsdp_degree"]
    
    # 1. Weights (FSDP 切分)
    # 每层参数: QKV (3×D²) + OutProj (3×D²) + FFN (2×D×4D×3) + Modulation (3×6×D²)
    params_per_layer = (
        6 * D * D +                    # QKV + OutProj (3 streams)
        24 * D * D +                   # FFN up+down (3 streams × 2 × 4D)
        18 * D * D                     # Modulation (3 streams × 2 × 6D)
    )
    total_params = params_per_layer * L + 2 * D * 3584 + 2 * D * 128  # txt_in + aud_in
    weights_bytes = total_params * 2  # fp16
    weights_per_gpu = weights_bytes / fsdp
    
    # 2. Activations (SP 切分后的 sequence)
    S_total = runtime_config["text_seq_len"] + runtime_config["image_seq_len"] + runtime_config["audio_seq_len"]
    S_local = S_total // parallel_config["sp_degree"]
    activation_bytes = (
        S_local * D * 2 +              # hidden_states (fp16)
        S_local * D * 2 * 3 +          # mod_params (3 streams)
        S_local * D * 2 * 6            # QKV cache (per stream)
    )
    
    # 3. Communication buffer (FSDP All-Gather)
    comm_buffer = params_per_layer * 2  # 一次 gather 一整层
    
    # 4. Others (cuda, nccl workspace, etc.)
    others = system_spec["misc"]["other_mem"]
    
    total_bytes = weights_per_gpu + activation_bytes + comm_buffer + others
    
    return {
        "total_gb": total_bytes / 1e9,
        "weights_gb": weights_per_gpu / 1e9,
        "activations_gb": activation_bytes / 1e9,
        "comm_buffer_gb": comm_buffer / 1e9,
        "others_gb": others / 1e9,
    }
```

---

## 三、执行计划

### 3.1 阶段一: 模型配置定义 (Day 1)

- [ ] 定义 `QwenVideoModelConfig` (从 HF config.json 或硬编码)
  - DiT: num_layers=60, hidden=3072, heads=24, head_dim=128, in_ch=64, out_ch=16
  - VAE: z_dim=16, dim_mult=[1,2,4,4], base_dim=96, temporal_downsample=[False,True,True]
  - Text: Qwen2.5-VL, joint_attention_dim=3584
  - Audio: audio_in_dim=128, audio_out_dim=128
- [ ] 定义 `QwenVideoParallelConfig`
- [ ] 定义 `QwenVideoRuntimeConfig`

### 3.2 阶段二: DiT 仿真核心 (Day 2-3)

- [ ] 实现 `QwenVideoDiTModel` 类
  - `context_ops`: 无 (diffusion 无 prefill/decode 区分)
  - `generation_ops`: [Modulation, QKVProjection, UlyssesAllToAll, LocalAttention, OutputProjection, FFN]
- [ ] 实现 `simulate_triple_stream_attention()`
- [ ] 实现 `simulate_dit_ffn()`
- [ ] 实现 `simulate_dit_modulation()`
- [ ] 实现 `simulate_fsdp_communication()`
- [ ] 单 Step 组装 → `per_step_ms`

### 3.3 阶段三: VAE 仿真 (Day 4)

- [ ] 实现 `QwenVideoVAEModel` 类
- [ ] 实现 `simulate_vae_conv3d()`
- [ ] 实现 `simulate_vae_encode()` 和 `simulate_vae_decode()`
- [ ] Tile 并行支持 (大空间分辨率切分)

### 3.4 阶段四: 端到端组装 (Day 5)

- [ ] 实现 `build_qwen_video_model()`
- [ ] 实现 `simulate_qwen_video()` (总延迟 = VAE_enc + N × 2 × DiT_step + VAE_dec)
- [ ] 显存估算集成
- [ ] 多系统支持 (H20, H100, B200, GB200)

### 3.5 阶段五: CLI + 报告 (Day 6)

- [ ] 创建 `tools/qwenvideo_breakdown/analyze.py`
- [ ] 复用 `breakdown_core.py` 的渲染函数或新建
- [ ] 支持 `--show-per-op`, `--top-k`, `--report`, `--json`
- [ ] 验证输出格式与 wan_breakdown 一致

### 3.6 阶段六: 验证与调参 (Day 7+)

- [ ] 对比 DiffSynth-Engine 实测延迟 (开启 MEM_PROFILE_DEBUG)
- [ ] 调整 flops_efficiency / mem_bw_efficiency
- [ ] 多分辨率验证 (480p, 720p, 1080p)
- [ ] 多帧数验证 (121, 237, 361 帧)
- [ ] 多 GPU 验证 (1, 2, 4, 8 卡)

---

## 四、关键输入参数

### 4.1 标准测试配置

| 参数 | 值 | 说明 |
|------|-----|------|
| height | 480 | 视频高度 |
| width | 848 | 视频宽度 |
| frame | 361 | 视频帧数 (≈15s @24fps) |
| sample_aud_length | 189 | 音频序列长度 |
| num_inference_steps | 50 | 去噪步数 |
| true_cfg_scale | 4.0 | CFG 系数 |
| true_audio_cfg_scale | 7.0 | 音频 CFG 系数 |
| max_sequence_length | 2048 | prompt 最大长度 |
| timeshift | 12.0 | scheduler 时间偏移 |

### 4.2 并行配置矩阵

| 配置名 | num_gpus | fsdp | sp | vae_parallel | cfg_parallel | 适用场景 |
|--------|---------|------|-----|-------------|-------------|---------|
| single | 1 | 1 | 1 | 1 | False | 显存够小分辨率 |
| fsdp_2 | 2 | 2 | 1 | 1 | False | 中等显存 |
| fsdp_sp_4 | 4 | 4 | 2 | 2 | False | 大分辨率 |
| full_8 | 8 | 8 | 4 | 2 | True | 最大分辨率 + 最快速度 |

### 4.3 Latent Sequence 长度公式

```python
# VAE 压缩
H_latent = H // 8
W_latent = W // 8
F_latent = F // 4  # temporal downsample [False, True, True] = 2^2

# Patch 打包 (2×2)
H_patch = H_latent // 2
W_patch = W_latent // 2

# Sequence 长度
S_img = F_latent * H_patch * W_patch
S_txt = min(len(prompt_tokens), max_sequence_length)  # 通常 512-2048
S_aud = sample_aud_length

S_total = S_img + S_txt + S_aud
```

**示例计算**:
```
H=480, W=848, F=361:
  H_latent = 60, W_latent = 106, F_latent = 90
  H_patch = 30, W_patch = 53
  S_img = 90 × 30 × 53 = 143,100
  S_txt = 2048
  S_aud = 189
  S_total = 145,337
```

---

## 五、预期输出

### 5.1 Markdown 报告结构

```markdown
# Qwen-Video DiT 拆解分析

## 紧凑汇总
| 卡型 | 分辨率 | 帧数 | 并行 | Steps | 总延迟 | frames/GPU/s | MFU |
|------|--------|------|------|-------|--------|-------------|-----|

## 详细指标 (per system)
### 配置
- 模型: Qwen/Qwen-Video
- 并行: FSDP=8, SP=4, VAE_PAR=2, CFG_PAR=True
- 分辨率: 848×480×361

### 端到端延迟
- VAE Encode: X ms
- DiT (50 steps × CFG×2): Y ms
  - Per Step: Z ms
- VAE Decode: W ms
- Total: X + Y + W ms

### 组件拆解
| 组件 | 延迟 (ms) | 占比 | Compute/Mem Bound |
|------|----------|------|-------------------|
| QKV Projection | ... | ...% | Compute |
| Ulysses All-To-All | ... | ...% | Communication |
| LocalAttention (FA) | ... | ...% | Memory |
| Output Projection | ... | ...% | Compute |
| FFN (3 streams) | ... | ...% | Compute |
| Modulation | ... | ...% | Compute |
| FSDP Communication | ... | ...% | Communication |

### 逐算子推导 (--show-per-op)
...

### 显存估算
| 分量 | 单卡 (GB) |
|------|----------|
| Weights (FSDP) | ... |
| Activations (SP) | ... |
| Comm Buffer | ... |
| Others | ... |
| Total | ... |
```

### 5.2 JSON 输出结构

```json
{
  "config": {
    "system": "h100_sxm",
    "model": "Qwen/Qwen-Video",
    "height": 480,
    "width": 848,
    "frame": 361,
    "num_gpus": 8,
    "fsdp": 8,
    "sp": 4,
    "vae_parallel": 2,
    "cfg_parallel": true
  },
  "result": {
    "total_ms": 12500.0,
    "vae_encode_ms": 150.0,
    "dit_per_step_ms": 240.0,
    "dit_total_ms": 12000.0,
    "vae_decode_ms": 350.0,
    "step_breakdown_ms": {
      "qkv_proj": 25.0,
      "ulysses_all2all": 15.0,
      "local_attention": 80.0,
      "out_proj": 20.0,
      "ffn": 70.0,
      "modulation": 30.0
    },
    "frames_per_gpu_per_s": 0.32
  },
  "memory": {
    "total_gb": 65.2,
    "weights_gb": 15.8,
    "activations_gb": 42.1,
    "comm_buffer_gb": 4.5,
    "others_gb": 2.8
  },
  "trace": [...]
}
```

---

## 六、风险与约束

### 6.1 约束清单（已处理）

| # | 约束 | 处理方式 | 数据来源 |
|---|------|---------|----------|
| 1 | **Ulysses All-To-All 通信延迟** | 通过 `db.query_nccl()` 查 NCCL 实测数据，自动适配 NVLink/PCIe/IB 拓扑 | PerfDatabase NCCL 表 |
| 2 | **FSDP All-Gather 通信延迟** | 通过 `db.query_nccl()` 查 all_gather 实测，区分单节点/跨节点 | PerfDatabase NCCL 表 |
| 3 | **FSDP 与 SP 正交并行** | num_gpus = max(fsdp_degree, sp_degree)，非相乘 | QwenVideoParallelConfig |

**约束 3 修复记录** (2026-04-27):
- **问题**: 初始实现使用 `num_gpus = fsdp_degree × sp_degree`，错误理解为 FSDP 和 SP 需要独立 GPU 集合
- **事实**: FSDP 和 SP 是完全正交的，都在同样的 GPU 集合上运行
  - FSDP: 切分模型参数（每个 GPU 存部分权重）
  - SP: 切分序列长度（每个 GPU 处理部分 tokens）
- **修复**: `num_gpus = max(fsdp_degree, sp_degree) × (2 if cfg_parallel else 1)`
- **示例**: FSDP=8 + SP=8 → num_gpus=8（非 64）
| 4 | **FlashAttention Memory Bound** | Roofline 模型自动取 max(compute_ms, mem_ms)，FA 的 IO-aware 实现已考虑 | 硬件 spec (HBM BW) |
| 5 | **CFG Parallel 通信开销** | 通过 `db.query_nccl()` 查 all_reduce 延迟（融合 cond/uncond 结果） | PerfDatabase NCCL 表 |
| 6 | **VAE Tile 并行开销** | 作为可配置参数 `vae_tile_overhead_factor`（默认 1.15，即 15% 额外开销） | 可调参数 |

### 6.2 假设清单（需验证）

| # | 假设 | 影响 | 风险等级 | 验证方式 |
|---|------|------|---------|----------|
| 1 | **FSDP 通信与计算 100% 重叠** | 实际重叠率可能 70-90%，低估延迟 5-15% | **中** | 实测对比，增加 `fsdp_overlap_ratio` 参数（默认 0.85） |
| 2 | **145K seq_len FlashAttention 不分块** | FA3/FA4 支持长序列但可能需要内部 tiling，实际延迟可能略高 | **低** | FA 内部 tiling 对 roofline 影响小（IO-aware 已优化） |
| 3 | **Audio stream 计算量可合并到 joint attention** | Audio sequence (189 tokens) 远小于 Video (143K)，影响 <0.2% | **极低** | 已在 joint attention 中统一计算，无需单独建模 |
| 4 | **Triple-Stream Attention 的三流 QKV 投影可独立计算** | 代码中用 `async_ulysses_mm_qkv_projection` 异步执行，实际可能有同步点 | **中** | 仿真按串行计算（保守估计），实测可能更快 |
| 5 | **Modulation (SiLU+Linear) 计算量按理论 FLOPs** | SiLU 激活函数实际 FLOPs 难精确建模，但占比小 (<2%) | **低** | 合并到 per-layer overhead |

### 6.3 已知限制

#### 已仿真组件

| 组件 | 仿真方式 | 精度 | 延迟占比 |
|------|---------|------|----------|
| **DiT Transformer (60 层)** | Roofline + NCCL 实测 | 高（逐算子） | ~99% |
| - Triple-Stream Joint Attention | FlashAttention O(N²) + Ulysses SP 通信 | 高 | 63.8% |
| - FFN (3 streams) | 3× MatMul (d→4d→d) | 高 | 14.4% |
| - Modulation | SiLU + Linear (d→6d) × 6 | 高 | 21.6% |
| - Norms + Residuals | Memory-bound (element-wise) | 中 | 0.2% |
| **VAE (可选)** | 常量 或 Roofline Conv3d | 中 | <1% |
| - Encoder: 14 Conv3d/tile | Tile 并行 (256x256, stride 192) | 中 | ~0.3% |
| - Decoder: 13 Conv3d/tile | Tile 并行 (256x256, stride 192) | 中 | ~0.3% |
| **Text Encoder (Qwen2.5-VL)** | 常量延迟 (50ms) | 低 | <0.001% |

#### VAE Tile 分配修复记录

**问题描述** (2026-04-27):
- VAE Tile 并行仿真时，`tiles_per_rank` 使用整除 `num_tiles // vae_par`
- 导致 15 tiles ÷ 8 GPUs = 1 tile/卡，实际应该是 ceiling(15/8) = 2 tiles/卡
- 只仿真了每个卡的 1 个 tile，遗漏了第二个 tile 的计算量

**修复方案**:
```python
# 修复前（错误）
tiles_per_rank = max(1, num_tiles // vae_par)  # 15 // 8 = 1

# 修复后（正确）
tiles_per_rank = (num_tiles + vae_par - 1) // vae_par  # (15 + 7) // 8 = 2
```

**影响验证**:
- **121 帧示例** (848×480×121, 15 tiles):
  - 修复前: VAE Encoder 218.66ms, Decoder 120.44ms (仅 tile 0)
  - 修复后: VAE Encoder 437.31ms, Decoder 240.87ms (tile 0 + tile 1)
  - VAE 总延迟: 339ms → 678ms (2x 增加)
  - 端到端延迟: 338.31s → 338.65s (+0.34s, 0.1% 影响)

**根本原因**:
- 15 tiles 分配到 8 卡，7 卡处理 2 tiles，1 卡处理 1 tile
- 仿真应该取最慢的卡（2 tiles）作为 representative
- 使用向上取整公式确保覆盖最坏情况

**适用场景**:
- 当 `num_tiles % vae_parallel_degree != 0` 时触发
- 例如: 15 tiles / 8 GPUs, 20 tiles / 6 GPUs 等

#### 未仿真组件

| 组件 | 未仿真原因 | 影响评估 | 后续计划 |
|------|-----------|----------|----------|
| **Scheduler** | 纯 CPU 计算（sigma 计算 + latent 更新） | 无 GPU 延迟，可忽略 | 不计划仿真 |
| **Audio VAE Decode** | 音频波形生成延迟极小 | <0.5% 总延迟 | 可通过 `audio_vae_decode_ms` 参数补充 |
| **PixelRefiner** | 后处理 super-resolution 模块，可选 | 独立于主流程，延迟可变 | 后续添加独立仿真模块 |
| **Sliding Window Attention** | 某些配置下使用滑动窗口降低显存 | 当前仿真假设全量 attention，高估延迟 5-10% | 添加 `--sliding-window-size` 参数 |
| **Activation Checkpointing** | 训练中使用，推理中通常关闭 | 推理阶段无影响 | 不适用 |
| **CPU-GPU 数据传输** | 假设数据已在 GPU 上 | 首帧延迟可能增加 10-50ms | 可通过 `data_transfer_ms` 参数补充 |

#### 仿真假设与约束

1. **Batch Size = 1**: 当前假设单视频生成。batch>1 时 sequence length 线性增长，显存和延迟都会增加。
2. **VAE Tile 重叠**: 默认 25% 重叠 (tile 256, stride 192)，实际延迟比理论高 15-30%。
3. **FlashAttention 不分块**: 假设 FA3/FA4 可以处理 145K sequence，实际可能需要内部 tiling，但 roofline 已考虑 IO-aware 优化。
4. **FSDP 通信重叠**: 默认 85% 重叠率，实际可能 70-95%，影响延迟 5-15%。
5. **NCCL 实测数据**: 所有通信延迟通过 `query_nccl()` 查表，自动适配 NVLink/PCIe/IB 拓扑。

### 6.4 与 WAN DiT 仿真的差异

| 维度 | WAN DiT 仿真 | Qwen-Video 仿真 | 说明 |
|------|-------------|----------------|------|
| Attention | Self-Attn + Cross-Attn (Text/Image) | **Triple-Stream Joint Attention** (Video+Text+Audio 拼接后统一计算) | Qwen-Video 的三流拼接导致 sequence 长度 145K vs WAN 的 ~10K |
| Sequence Parallel | Ulysses SP (可选) | **必须使用 Ulysses SP** (145K seq_len 单卡无法存下) | Qwen-Video 对 SP 依赖更强 |
| CFG | 串行 ×2 或 CFG Parallel | 同左 | 一致 |
| VAE | 常量延迟 | 常量延迟（可选 roofline） | 一致 |
| FSDP | 支持 | 支持 | 一致 |
| 通信建模 | `query_nccl()` | `query_nccl()` | **一致，都使用 NCCL 实测数据** |

---

## 七、后续扩展

1. **Qwen-Video v2**: 架构变更时更新 config
2. **PixelRefiner**: 后处理 super-resolution 模块仿真
3. **Video-to-Video (V2V)**: 输入视频而非图像的仿真
4. **批量生成**: batch_size > 1 的仿真 (当前假设 batch=1)

---

## 八、PixelRefiner 仿真执行计划

### 8.1 PixelRefiner 概述

**定位**: PixelRefiner 是 Qwen-Video 的后处理 super-resolution 模块，用于将低分辨率 latent 上采样并精化为高分辨率视频。

**参考代码**: 
- Pipeline: `DiffSynth-Engine/diffsynth_engine/pipelines/qwen_video/pipeline_qwenvideo_pixelrefiner.py`
- Transformer: `DiffSynth-Engine/diffsynth_engine/models/qwen_video/transformer_qwenvideo_pixelrefiner.py`
- Latent Upscaler: `DiffSynth-Engine/diffsynth_engine/models/qwen_video/latentupscaler_v1.py`

**典型使用场景**:
```python
# 输入: 低分辨率 latent (例如 480p)
# 输出: 高分辨率视频 (例如 1080p)
output = engine.generate(
    prompt=prompt,
    image="/path/to/image.png",
    width=1908,   # 目标分辨率
    height=1080,  # 目标分辨率
    num_inference_steps=4,  # 仅 4 步去噪 (vs 主流程 50 步)
    ref_latents=ref_latents,  # 参考 latent
    aud_latents=aud_latents,  # 音频 latent
    sr_tag="1080p",  # super-resolution 标签
)
```

### 8.2 PixelRefiner 架构分析

#### 8.2.1 核心组件

```
┌─────────────────────────────────────────────────────────────────┐
│              QwenVideoPixelRefinerPipeline                       │
├──────────────┬──────────────────────┬───────────────────────────┤
│ Text Encoder │   PixelRefiner DiT   │      Latent Upscaler      │
│ (复用)       │ QwenVideoPixelRefiner│   LatentUpscalerV1        │
│              │   Transformer3DModel │   (CNN-based Upscaler)    │
├──────────────┼──────────────────────┼───────────────────────────┤
│ 编码 prompt  │  去噪循环 (4 steps)  │  上采样 latent:           │
│              │  CFG × 1 (无 negative)│  2x spatial upscale       │
│              │                      │  + refiner                │
└──────────────┴──────────────────────┴───────────────────────────┘
         │                    │                     │
         └────────────────────┴─────────────────────┘
                           VAE (Decode)
                  AutoencoderKLQwenImage
                  (latent → 1080p video)
```

#### 8.2.2 关键参数

| 参数 | 主流程 DiT | PixelRefiner DiT | 说明 |
|------|-----------|------------------|------|
| **num_inference_steps** | 50 | **4** | PixelRefiner 使用蒸馏模型，仅需 4 步 |
| **CFG Scale** | 2.0 (cond + uncond) | **1.0** (仅 conditional) | PixelRefiner 不使用 CFG |
| **输入分辨率** | 480p (848×480) | **1080p** (1908×1080) | PixelRefiner 输出高分辨率 |
| **Sequence Length** | ~145K (480p) | **~730K** (1080p) | 5x 增加 (空间分辨率 2.25x) |
| **Transformer Layers** | 60 | **60** (相同架构) | 复用主流程 DiT 架构 |
| **Attention** | Triple-Stream (V+T+A) | **Window Attention** | 使用滑动窗口降低显存 |

### 8.3 仿真范围定义

#### 8.3.1 需要仿真的组件

| 组件 | 仿真方式 | 优先级 | 说明 |
|------|---------|--------|------|
| **Latent Upscaler** | Roofline (Conv2d) | **P0** | 上采样 latent 2x，计算密集 |
| **PixelRefiner DiT** | Roofline + Window Attention | **P0** | 4 steps 去噪，高序列长度 |
| **VAE Decode (1080p)** | Roofline Conv3d (tile) | **P1** | 高分辨率解码，显存瓶颈 |
| **Window Attention** | 建模滑动窗口 | **P0** | 关键优化，降低 O(N²) → O(N·W) |
| **Ulysses SP** | NCCL 查表 | **P0** | 730K seq_len 必须 SP |
| **FSDP** | 参数切分建模 | **P1** | 可选，降低显存 |

#### 8.3.2 不仿真的组件

| 组件 | 不仿真原因 | 影响评估 | 替代方案 |
|------|-----------|----------|----------|
| **Text Encoder** | 复用主流程，一次性执行 | <0.1% 总延迟 | 常量延迟 50ms |
| **Scheduler** | 纯 CPU 计算 | 无 GPU 延迟 | 忽略 |
| **Audio VAE Decode** | 音频延迟极小 | <0.5% | 常量延迟参数 |
| **Image Resize/Postprocess** | CPU-bound (PIL/torchvision) | 无 GPU 延迟 | 忽略 |
| **Data Loading** | IO-bound，非计算瓶颈 | 可并行隐藏 | 忽略 |
| **Memory Management** | empty_cache/reset_peak | 不产生计算 | 仅记录显存峰值 |

### 8.4 关键技术挑战

#### 8.4.1 Window Attention 建模

**问题**: PixelRefiner 使用滑动窗口注意力降低显存，而非全量 attention。

**代码实现**:
```python
# transformer_qwenvideo_pixelrefiner.py
def window_split(x, h, w, num_frames, num_window_h, num_window_w, Wh, Ww):
    # x: [b, h_local, f*h*w, d] -> [b*Nh*Nw, h_local, f*Wh*Ww, d]
    x = rearrange(
        x,
        "b h (f Nh Wh Nw Ww) d -> (b Nh Nw) h (f Wh Ww) d",
        f=num_frames,
        Nh=num_window_h,
        Nw=num_window_w,
        Wh=Wh,
        Ww=Ww,
    )
    return x
```

**仿真策略**:
1. **窗口大小**: 假设 `Wh=Ww=64` (latent space)，`num_window_h = H/64`, `num_window_w = W/64`
2. **计算量减少**: 
   - 全量 Attention: O(N²) = O((f·H·W)²)
   - Window Attention: O(N·W²) = O(f·H·W·Wh·Ww)
   - 加速比: `(f·H·W) / (Wh·Ww)` ≈ `(30·135·240) / (64·64)` ≈ **236x**
3. **显存减少**: 每个窗口独立计算，激活值从 O(N²) 降到 O(N·W²)

#### 8.4.2 超高分辨率显存建模

**挑战**: 1080p 输出的 sequence length 约 730K，是 480p 的 5x。

**显存估算** (per GPU, SP=8):
- **Latent Upscaler**: 
  - Input: 480p latent (30×60×106×16) = 3.4M elements
  - Output: 1080p latent (30×135×240×16) = 15.5M elements
  - Peak: ~15.5M × 2 bytes × 4 (intermediates) = **124 MB**
  
- **PixelRefiner DiT**:
  - Sequence: 730K / 8 (SP) = 91K tokens/GPU
  - Activation: 91K × 3072 × 2 bytes × 6 = **3.2 GB**
  - Weights (FSDP=8): 61 GB / 8 = **7.6 GB**
  
- **VAE Decode (1080p, tiled)**:
  - Tiles: 1080p / 256 = 8h × 15w = 120 tiles
  - VAE Parallel=8: 每卡 15 tiles
  - Peak per tile: ~50 MB × 15 = **750 MB**

**总显存**: ~3.2 + 7.6 + 0.12 + 0.75 = **11.67 GB/GPU** (96 GB GPU 安全)

#### 8.4.3 4-Step 蒸馏去噪

**特点**: PixelRefiner 使用蒸馏模型，仅需 4 步去噪 (vs 主流程 50 步)。

**仿真调整**:
- `num_inference_steps = 4`
- `cfg_factor = 1` (无 CFG)
- 总 DiT 延迟 = `per_step_ms × 4 × 1` (vs 主流程 `per_step_ms × 50 × 2`)
- 预期延迟: `15287ms × 4/100 = 611ms` (假设单步延迟相同)

**但注意**: 1080p 序列长度是 480p 的 5x，Attention 计算量是 25x！
- Window Attention 缓解后: 实际增加约 5-10x
- 预期 per_step_ms: `15287ms × 5~10 = 76~153s`
- 总 DiT 延迟: `76~153s × 4 = 304~612s = 5~10 分钟`

### 8.5 仿真实现计划

#### Phase 1: 核心模块 (P0)

**目标**: 实现 Latent Upscaler + PixelRefiner DiT 基础仿真

**任务**:
1. **创建 `pixelrefiner.py` 模块**:
   - `PixelRefinerConfig`: 分辨率、步数、窗口大小等
   - `LatentUpscalerOp`: Conv2d roofline 算子
   - `PixelRefinerDiTModel`: 60 层 Transformer，支持 Window Attention
   - `simulate_pixelrefiner()`: 端到端仿真函数

2. **Window Attention 建模**:
   - 实现 `window_attention_flops()` 计算
   - 对比全量 attention 的加速比
   - 验证显存降低效果

3. **CLI 工具**:
   - 创建 `tools/pixelrefiner_breakdown/analyze.py`
   - 支持 `--sr-tag 1080p|720p|4K`
   - 输出延迟分解和显存估算

**预期输出**:
```bash
python -m tools.pixelrefiner_breakdown.analyze \
    --system rtx_pro_6000 \
    --sr-tag 1080p \
    --num-steps 4 \
    --window-size 64 \
    --num-gpus 8 --fsdp 8 --sp 8
```

#### Phase 2: VAE 高分辨率解码 (P1)

**目标**: 仿真 1080p VAE Decode 的 tile 并行

**任务**:
1. **扩展 VAE tile 计算**:
   - 1080p: 1908×1080 → latent 239×135
   - Tiles: (239/24) × (135/24) ≈ 10h × 6w = 60 tiles
   - VAE Parallel=8: 每卡 8 tiles (ceiling)

2. **显存优化**:
   - 验证 tile 并行是否降低峰值显存
   - 对比不同 tile size 的影响

#### Phase 3: 完整 Pipeline 集成 (P2)

**目标**: 主流程 + PixelRefiner 端到端仿真

**任务**:
1. **串联仿真**:
   - 主流程 DiT (480p, 50 steps) → Latent Upscaler → PixelRefiner DiT (1080p, 4 steps) → VAE Decode
   - 输出完整延迟分解

2. **显存峰值分析**:
   - 各阶段显存峰值
   - 是否需要 empty_cache 过渡

3. **策略扫描**:
   - 扫描不同 SP/FSDP/VAE-Parallel 组合
   - 找出最优配置

### 8.6 验证策略

#### 8.6.1 单元测试

| 测试项 | 预期结果 | 验证方式 |
|--------|---------|----------|
| Window Attention FLOPs | 比全量注意力低 200x+ | 对比理论计算 |
| Latent Upscaler 延迟 | Conv2d roofline 准确 | 对比实测 |
| 显存估算 | 误差 <20% | 对比 PyTorch peak_memory |

#### 8.6.2 集成测试

**测试场景**:
```bash
# 场景 1: 480p → 1080p (典型)
python -m tools.pixelrefiner_breakdown.analyze \
    --input-res 480p --output-res 1080p \
    --system rtx_pro_6000 --num-gpus 8

# 场景 2: 480p → 4K (极端)
python -m tools.pixelrefiner_breakdown.analyze \
    --input-res 480p --output-res 4K \
    --system h100_sxm --num-gpus 8
```

#### 8.6.3 与实测对比

**数据来源**: `DiffSynth-Engine/examples/qwen_video/qwen_video_pixelrefiner.py`

**对比指标**:
- 端到端延迟 (pipeline __call__ 时间)
- 各阶段延迟 (encode_prompt, upscaler, transformer, vae_decode)
- 峰值显存 (per-phase memory tracking)

### 8.7 预期结果

#### 延迟估算 (RTX PRO 6000, 8卡)

| 阶段 | 延迟 | 说明 |
|------|------|------|
| 主流程 DiT (480p, 50 steps) | 25.5 min | 已完成仿真 |
| Latent Upscaler | ~5 s | Conv2d 上采样 |
| PixelRefiner DiT (1080p, 4 steps) | **5~10 min** | Window Attention + 高分辨率 |
| VAE Decode (1080p, tiled) | ~10 s | 120 tiles, VAE=8 |
| **总计** | **30~35 min** | 比主流程多 20% |

#### 显存估算 (per GPU)

| 阶段 | 显存 | 峰值 |
|------|------|------|
| 主流程 DiT | 8.74 GB | 8.74 GB |
| Latent Upscaler | 0.5 GB | 0.5 GB |
| PixelRefiner DiT | 11.67 GB | **11.67 GB** |
| VAE Decode (1080p) | 2 GB | 2 GB |
| **全局峰值** | - | **11.67 GB** (96 GB 安全) |

### 8.8 风险与约束

| 风险 | 影响 | 缓解措施 |
|------|------|----------|
| Window Attention 实现细节未知 | 可能低估/高估延迟 | 从源码提取窗口大小参数 |
| 4-step 蒸馏模型质量 | 可能需要更多步数 | 提供 `--num-steps` 参数扫描 |
| 1080p VAE tile 数量多 | 显存可能成为瓶颈 | 增加 VAE parallel degree |
| torch.compile 优化 | 实际延迟可能更低 | 标注 "without torch.compile" |

### 8.9 时间估算

| Phase | 工作量 | 交付物 |
|-------|--------|--------|
| Phase 1 (P0) | 3-5 天 | `pixelrefiner.py` + CLI 工具 |
| Phase 2 (P1) | 2-3 天 | VAE 1080p tile 仿真 |
| Phase 3 (P2) | 2-3 天 | 端到端集成 + 策略扫描 |
| 测试验证 | 2 天 | 单元测试 + 集成测试 |
| **总计** | **9-13 天** | 完整 PixelRefiner 仿真系统 |

---

**下一步**: 开始 Phase 1 实现，创建 `pixelrefiner.py` 核心模块。
5. **流式生成**: 增量帧生成的延迟分析
