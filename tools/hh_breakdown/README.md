# hh_breakdown

HH (Qwen-Video) DiT + VAE 延时 / 显存 / 算子级拆解分析工具。

报告里每个算子数值来自 SDK 的 analytical roofline（`src/aiconfigurator/sdk/qwenvideo.py`）
和经验通信查询（`PerfDatabase.query_nccl`），通过 trace hook
（`src/aiconfigurator/sdk/perf_trace.py`）统一收集。公式、中间量、bound 判定
都和 `aiconfigurator cli estimate` 走的路径完全一致。

**关键特性**: Triple-Stream Joint Attention (Video 143K + Text 2K + Audio 189 tokens)

**黄金指标**: `videos/GPU/s`（唯一）

> **Agent 调用约定**
>
> 1. **Ulysses SP 是必须的**。Qwen-Video 的 145K+ sequence 无法在单卡上高效处理。
>    - 小分辨率 (480p): `--sp 4`
>    - 中分辨率 (720p): `--sp 8`
>    - 大分辨率 (1080p): `--sp 16` 或更高
>
> 2. **`--num-gpus` = `fsdp * sp * (2 if cfg_parallel)`**。
>    - 8 卡: `--num-gpus 8 --fsdp 2 --sp 4`
>    - 16 卡 + CFG: `--num-gpus 16 --fsdp 2 --sp 4 --cfg-parallel`
>
> 3. **通信延迟通过 `query_nccl()` 自动适配硬件拓扑**（NVLink/PCIe/IB），不假设 NVLink。

## 快速开始

```bash
# 基础用法: 8卡 H20, 480p
python -m tools.hh_breakdown.analyze \
    --system h20 \
    --model Qwen/Qwen-Video \
    --frames 361 --height 480 --width 848 \
    --num-steps 50 \
    --num-gpus 8 --fsdp 2 --sp 4 \
    --report hh_breakdown.md
```

```bash
# 多系统对比: H100 vs H20 vs PRO 5000
python -m tools.hh_breakdown.analyze \
    --system h100_sxm h20 rtx_pro_5000 \
    --model Qwen/Qwen-Video \
    --frames 361 --height 480 --width 848 \
    --num-steps 50 \
    --num-gpus 8 --fsdp 2 --sp 4 \
    --report results/hh_comparison.md
```

```bash
# 16卡 + CFG Parallel (最优策略)
python -m tools.hh_breakdown.analyze \
    --system h100_sxm \
    --model Qwen/Qwen-Video \
    --frames 361 --height 480 --width 848 \
    --num-steps 50 \
    --num-gpus 16 --fsdp 2 --sp 4 --cfg-parallel \
    --show-per-op \
    --report hh_16gpu_cfg.md
```

```bash
# 逐算子推导 (top-5)
python -m tools.hh_breakdown.analyze \
    --system h20 \
    --model Qwen/Qwen-Video \
    --frames 361 --height 480 --width 848 \
    --num-steps 50 \
    --num-gpus 8 --fsdp 2 --sp 4 \
    --show-per-op --top-k 5 \
    --json results/hh.json
```

## 命令行参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--system` | (必需) | 系统名，支持多个 (空格分隔) |
| `--model` | `Qwen/Qwen-Video` | 模型路径 |
| `--frames` | 361 | 视频帧数 (~15s @24fps) |
| `--height` | 480 | 视频高度 |
| `--width` | 848 | 视频宽度 |
| `--sample-aud-length` | 189 | 音频 latent 序列长度 |
| `--num-steps` | 50 | 去噪步数 |
| `--max-seq-len` | 2048 | 最大 prompt 序列长度 |
| `--num-gpus` | 1 | GPU 总数 |
| `--fsdp` | =num_gpus | FSDP 度 |
| `--sp` | 1 | Ulysses SP 度 (必须 ≥4 for 480p) |
| `--cfg-parallel` | False | 启用 CFG 并行 (需要 2x GPU) |
| `--flop-efficiency` | 0.5 | 计算效率 [0,1] |
| `--mem-bw-efficiency` | 0.8 | 内存带宽效率 [0,1] |
| `--vae-encode-ms` | 150.0 | VAE 编码延迟 (ms) |
| `--vae-decode-ms` | 350.0 | VAE 解码延迟 (ms) |
| `--vae-tile-overhead` | 1.15 | VAE tile 开销因子 |
| `--fsdp-overlap` | 0.85 | FSDP 通信/计算重叠率 |
| `--show-per-op` | False | 显示逐算子推导 |
| `--top-k` | 0 | 只显示 top-K 算子 |
| `--report` | None | 输出 Markdown 路径 |
| `--json` | None | 输出 JSON 路径 |

## 并行策略推荐

| 分辨率 | Sequence 长度 | 推荐 SP | 推荐配置 (8卡) | 推荐配置 (16卡) |
|--------|--------------|---------|---------------|----------------|
| 480p   | ~145K        | 4       | fsdp=2, sp=4  | fsdp=2, sp=4, cfg_parallel |
| 720p   | ~326K        | 8       | fsdp=1, sp=8  | fsdp=1, sp=8, cfg_parallel |
| 1080p  | ~726K        | 16+     | 不推荐 (OOM)  | fsdp=2, sp=8   |

## 架构说明

### Triple-Stream Joint Attention

Qwen-Video 将三种模态拼接为单一序列：
- **Video**: 143K tokens (848x480x361, VAE 8x8x4 压缩, 2x2 patch)
- **Text**: 2K tokens (max_sequence_length=2048)
- **Audio**: 189 tokens (sample_aud_length)

统一 Self-Attention: O(N²) where N = 145K

### 并行策略

1. **Ulysses SP**: 切分 sequence，每层 2 次 all-to-all
2. **FSDP (ZeRO-3)**: 切分权重，每层 all-gather 一次
3. **CFG Parallel**: cond/uncond 分支分到两个 GPU group

### 通信建模

所有通信延迟通过 `query_nccl()` 查表，自动适配：
- **NVLink** (H100 SXM): ~900 GB/s
- **PCIe** (PRO 5000/6000): ~64 GB/s
- **InfiniBand** (跨节点): ~200-400 Gb/s

## 输出示例

```
# 执行总结

| 系统 | 总延迟 (s) | 每步 (ms) | 显存 (GB) | 策略 |
|------|-----------|----------|----------|------|
| h100_sxm | 353.5 | 7059.4 | 58.5/80.0 | num_gpus=16 fsdp=1 sp=8 cfg_parallel=True |
| h20 | 4643.5 | 92859.1 | 59.1/141.0 | num_gpus=16 fsdp=1 sp=8 cfg_parallel=True |
| rtx_pro_5000 | 5126.1 | 51255.7 | 30.7/72.0 | num_gpus=8 fsdp=2 sp=4 cfg_parallel=False |

# 端到端延迟

| 组件 | 延迟 (ms) | 占比 |
|------|----------|------|
| DiT (50 steps × CFG×2) | 9285914.6 | 99.9% |
|   triple_stream_attn | 5928552.0 | 63.8% |
|   ffn_3streams | 1334502.5 | 14.4% |
|   modulation | 2001753.7 | 21.5% |
|   sp_alltoall | 6378.2 | 0.1% |
| vae_encode | 172.5 | 0.0% |
| vae_decode | 402.5 | 0.0% |
| **Total** | **9286489.6** | **100%** |
```

## 已知限制

1. **不仿真 Text Encoder (Qwen2.5-VL)**: 一次性执行，延迟 <1%
2. **不仿真 Scheduler**: 纯 CPU 计算
3. **不仿真 Audio VAE Decode**: 延迟 <0.5%
4. **VAE 使用常量延迟**: 后续可用 roofline 精确建模
5. **Batch Size = 1**: 当前假设单视频生成
