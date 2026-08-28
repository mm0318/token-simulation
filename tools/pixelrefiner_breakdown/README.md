# PixelRefiner Breakdown Analysis

PixelRefiner 是 Qwen-Video 的后处理超分辨率模块，将低分辨率 latent (480p) 上采样并精化为高分辨率视频 (720p/1080p/4K)。

## 核心特点

- **4-step distilled denoising**: 蒸馏模型，仅需 4 步去噪（vs 主流程 50 步）
- **Window Attention**: 滑动窗口注意力，降低显存 O(N²) → O(N·W²)
- **No CFG**: 仅 conditional forward，无 CFG overhead
- **Latent Upscaler**: CNN-based 2x spatial upsampling
- **超高分辨率**: 支持 720p, 1080p, 4K 输出

## 快速开始

### 基础仿真 (1080p)

```bash
python -m tools.pixelrefiner_breakdown.analyze \
    --system rtx_pro_6000 \
    --sr-tag 1080p \
    --num-steps 4 \
    --num-gpus 8 --fsdp 8 --sp 8 \
    --report pixelrefiner_1080p.md
```

**预期结果**:
- 总延迟: ~32.2s
- DiT 计算: 21.9s (68.1%)
- VAE Decode: 10.0s (31.0%)
- 显存峰值: 7.13 GiB / 96 GiB

### 对比不同分辨率

```bash
python -m tools.pixelrefiner_breakdown.analyze \
    --system rtx_pro_6000 \
    --sr-tag 720p 1080p 4K \
    --num-gpus 8 --fsdp 8 --sp 8 \
    --report pixelrefiner_comparison.md
```

### 显示逐算子推导

```bash
python -m tools.pixelrefiner_breakdown.analyze \
    --system rtx_pro_6000 \
    --sr-tag 1080p \
    --num-gpus 8 --fsdp 8 --sp 8 \
    --show-per-op --top-k 10 \
    --report pixelrefiner_per_op.md
```

### VAE Roofline 仿真

```bash
python -m tools.pixelrefiner_breakdown.analyze \
    --system rtx_pro_6000 \
    --sr-tag 1080p \
    --vae-mode roofline \
    --vae-parallel 8 \
    --num-gpus 8 --fsdp 8 --sp 8 \
    --report pixelrefiner_vae_roofline.md
```

### JSON 输出

```bash
python -m tools.pixelrefiner_breakdown.analyze \
    --system rtx_pro_6000 \
    --sr-tag 1080p \
    --num-gpus 8 --fsdp 8 --sp 8 \
    --json pixelrefiner_1080p.json
```

### 完整诊断命令

```bash
# 显示所有算子延迟分解
python -m tools.pixelrefiner_breakdown.analyze \
    --system rtx_pro_6000 \
    --sr-tag 1080p \
    --num-steps 4 \
    --num-gpus 8 --fsdp 8 --sp 8 \
    --show-per-op \
    --report pixelrefiner_full.md

# 扫描不同并行策略
python -m tools.pixelrefiner_breakdown.analyze \
    --system rtx_pro_6000 \
    --sr-tag 1080p \
    --num-gpus 8 --fsdp 4 --sp 8 \
    --report pixelrefiner_fsdp4.md

python -m tools.pixelrefiner_breakdown.analyze \
    --system rtx_pro_6000 \
    --sr-tag 1080p \
    --num-gpus 8 --fsdp 8 --sp 4 \
    --report pixelrefiner_sp4.md
```

## 参数说明

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--system` | (必需) | 系统名称，如 `rtx_pro_6000`, `h100_sxm` |
| `--sr-tag` | `1080p` | 超分辨率标签：`720p`, `1080p`, `4K` |
| `--frames` | `30` | 帧数（latent 空间，对应 121 帧原始视频） |
| `--num-steps` | `4` | 去噪步数（蒸馏模型） |
| `--window-size` | `64` | Window Attention 窗口大小（latent 空间） |
| `--num-gpus` | `1` | GPU 数量 |
| `--fsdp` | num_gpus | FSDP 并行度 |
| `--sp` | `1` | Ulysses Sequence Parallel 并行度 |
| `--vae-parallel` | `1` | VAE tile 并行度 |
| `--vae-mode` | `constant` | VAE 仿真模式：`constant` 或 `roofline` |
| `--show-per-op` | False | 显示逐算子推导 |
| `--top-k` | `0` | 仅显示 Top-K 算子（0=全部） |
| `--db-mode` | `sol` | 数据库模式：`sol` 或 `empirical` |

## 架构

```
┌─────────────────────────────────────────────────────────────┐
│            QwenVideoPixelRefinerPipeline                      │
├──────────────┬──────────────────────┬───────────────────────┤
│ Text Encoder │   PixelRefiner DiT   │   Latent Upscaler     │
│ (复用)       │ Window Attention     │ Conv2d 2x Upscale     │
│              │ 60 layers, 4 steps   │                       │
└──────────────┴──────────────────────┴───────────────────────┘
                           │
                    VAE Decode (1080p)
                 AutoencoderKLQwenImage (tiled)
```

## 与主流程 DiT 的差异

| 维度 | 主流程 DiT | PixelRefiner DiT |
|------|-----------|------------------|
| 分辨率 | 480p (848×480) | 1080p (1908×1080) |
| Steps | 50 | **4** (蒸馏) |
| CFG | 2.0 (cond+uncond) | **1.0** (仅 cond) |
| Attention | Global Triple-Stream | **Window Attention** |
| Sequence | ~145K | **~730K** |

## 实测性能 (RTX PRO 6000, 8卡, FSDP=8, SP=8)

| SR-Tag | 总延迟 | DiT 计算 | VAE Decode | 显存峰值 |
|--------|--------|---------|------------|----------|
| 1080p | **32.2s** | 21.9s (68.1%) | 10.0s (31.0%) | 7.13 GiB |

### 延迟分解 (1080p)

| 组件 | 延迟 | 占比 | 说明 |
|------|------|------|------|
| FFN Up | 9.4s | 29.2% | 60 层 × (d→4d) |
| FFN Down | 9.4s | 29.2% | 60 层 × (4d→d) |
| Window Attention | 3.1s | 9.7% | 60 层, window=64 |
| VAE Decode | 10.0s | 31.0% | 常量延迟 |
| SP All-To-All | 0.2s | 0.6% | 通信 |
| FSDP All-Gather | 0.05s | 0.1% | 权重收集 |
| Text Encoder | 0.05s | 0.2% | 一次性 |
| **总计** | **32.2s** | **100%** | 4 steps |

## 文件结构

```
tools/pixelrefiner_breakdown/
├── __init__.py
├── analyze.py          # CLI 分析工具
└── README.md           # 本文档
```

核心仿真模块: `src/aiconfigurator/sdk/pixelrefiner.py`
