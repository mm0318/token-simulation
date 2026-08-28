# WAN DiT 拆解分析

```bash
python -m tools.wan_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e ppu_m890p ppu_m890l ppu_m530 --model Wan-AI/Wan2.2-I2V-A14B --frames 81 --height 720 --width 1280 --num-gpus 1 --sample-steps 40 --cfg-factor 2 --report results/wan-Wan2.2-I2V-A14B.md
```

# 执行总结

| 系统 | 分辨率 | 帧数 | 步数 | total (s) | per_step (ms) | frames/GPU/s | vs H20 | 显存 |
|---|---|---|---|---|---|---|---|---|
| `h20` | 720×1280 | 81 | 40 | 7275.56 | 90944.55 | **0.0111** | 1.00x | 80.3/141.0 GiB |
| `h20_96gb` | 720×1280 | 81 | 40 | 7275.56 | 90944.55 | **0.0111** | 1.00x | 80.3/96.0 GiB |
| `b200_sxm` | 720×1280 | 81 | 40 | 480.50 | 6006.23 | **0.1686** | 15.14x | 80.3/180.0 GiB |
| `b300_sxm` | 720×1280 | 81 | 40 | 480.50 | 6006.23 | **0.1686** | 15.14x | 80.3/288.0 GiB |
| `gb200` | 720×1280 | 81 | 40 | 432.67 | 5408.37 | **0.1872** | 16.82x | 80.3/185.0 GiB |
| `gb300` | 720×1280 | 81 | 40 | 432.67 | 5408.37 | **0.1872** | 16.82x | 80.3/277.5 GiB |
| `h100_sxm` | 720×1280 | 81 | 40 | 1093.40 | 13667.45 | **0.0741** | 6.65x | 80.3/80.0 GiB |
| `h800_sxm` | 720×1280 | 81 | 40 | 1093.40 | 13667.45 | **0.0741** | 6.65x | 80.3/80.0 GiB |
| `ascend_950pr` | 720×1280 | 81 | 40 | 2543.16 | 31789.56 | **0.0319** | 2.86x | 80.3/128.0 GiB |
| `a100_sxm` | 720×1280 | 81 | 40 | 3457.86 | 43223.25 | **0.0234** | 2.10x | 80.3/80.0 GiB |
| `h200_sxm` | 720×1280 | 81 | 40 | 1091.80 | 13647.51 | **0.0742** | 6.66x | 80.3/141.0 GiB |
| `l20` | 720×1280 | 81 | 40 | 4523.18 | 56539.72 | **0.0179** | 1.61x | 80.3/48.0 GiB |
| `mi308x` | 720×1280 | 81 | 40 | 5304.54 | 66306.80 | **0.0153** | 1.37x | 80.3/192.0 GiB |
| `mi355x` | 720×1280 | 81 | 40 | 429.83 | 5372.88 | **0.1884** | 16.93x | 80.3/288.0 GiB |
| `rtx4090` | 720×1280 | 81 | 40 | 3278.60 | 40982.49 | **0.0247** | 2.22x | 80.3/24.0 GiB |
| `rtx4090_48gb` | 720×1280 | 81 | 40 | 3278.60 | 40982.49 | **0.0247** | 2.22x | 80.3/48.0 GiB |
| `rtx5090` | 720×1280 | 81 | 40 | 2578.19 | 32227.44 | **0.0314** | 2.82x | 80.3/32.0 GiB |
| `rtx_pro_5000` | 720×1280 | 81 | 40 | 3940.70 | 49258.77 | **0.0206** | 1.85x | 80.3/72.0 GiB |
| `rtx_pro_6000` | 720×1280 | 81 | 40 | 2310.53 | 28881.68 | **0.0351** | 3.15x | 80.3/96.0 GiB |
| `ppu_zw610` | 720×1280 | 81 | 40 | 2578.72 | 32233.98 | **0.0314** | 2.82x | 80.3/48.0 GiB |
| `ppu_zw810` | 720×1280 | 81 | 40 | 2153.11 | 26913.85 | **0.0376** | 3.38x | 80.3/96.0 GiB |
| `ppu_zw810e` | 720×1280 | 81 | 40 | 9126.27 | 114078.38 | **0.0089** | 0.80x | 80.3/96.0 GiB |
| `ppu_m890p` | 720×1280 | 81 | 40 | 2598.32 | 32479.05 | **0.0312** | 2.80x | 80.3/144.0 GiB |
| `ppu_m890l` | 720×1280 | 81 | 40 | 2814.98 | 35187.27 | **0.0288** | 2.58x | 80.3/96.0 GiB |
| `ppu_m530` | 720×1280 | 81 | 40 | 4381.95 | 54774.31 | **0.0185** | 1.66x | 80.3/64.0 GiB |

# 系统 `h20` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `h20` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 141.0 GiB (fits) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0111** |
| 总延迟 | 7275564.2 ms (7275.56 s) |
| 每步延迟 | 90944.55 ms |
| DiT 延迟 (步数×cfg) | 7275564.2 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 65550.170 | 72.1% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **1638.7542 ms** × 40 层 = **65550.170 ms** |
| Cross-Attention (Text) | 4512.255 | 5.0% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **112.8064 ms** × 40 层 = **4512.255 ms** |
| Cross-Attention (Image) | 4300.355 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **107.5089 ms** × 40 层 = **4300.355 ms** |
| FFN | 16527.825 | 18.2% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **413.1956 ms** × 40 层 = **16527.825 ms** |
| Norms & Residuals | 53.947 | 0.1% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **1.3487 ms** × 40 层 = **53.947 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **90944.553** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:90944.55 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 4.100e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 1.480e+14 |
| work_split | 1 |

# 系统 `h20_96gb` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `h20_96gb` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 96.0 GiB (fits) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0111** |
| 总延迟 | 7275564.2 ms (7275.56 s) |
| 每步延迟 | 90944.55 ms |
| DiT 延迟 (步数×cfg) | 7275564.2 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 65550.170 | 72.1% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **1638.7542 ms** × 40 层 = **65550.170 ms** |
| Cross-Attention (Text) | 4512.255 | 5.0% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **112.8064 ms** × 40 层 = **4512.255 ms** |
| Cross-Attention (Image) | 4300.355 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **107.5089 ms** × 40 层 = **4300.355 ms** |
| FFN | 16527.825 | 18.2% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **413.1956 ms** × 40 层 = **16527.825 ms** |
| Norms & Residuals | 53.947 | 0.1% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **1.3487 ms** × 40 层 = **53.947 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **90944.553** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:90944.55 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 4.100e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 1.480e+14 |
| work_split | 1 |

# 系统 `b200_sxm` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `b200_sxm` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 180.0 GiB (fits) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.1686** |
| 总延迟 | 480498.4 ms (480.50 s) |
| 每步延迟 | 6006.23 ms |
| DiT 延迟 (步数×cfg) | 480498.4 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 4311.745 | 71.8% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **107.7936 ms** × 40 层 = **4311.745 ms** |
| Cross-Attention (Text) | 296.806 | 4.9% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **7.4202 ms** × 40 层 = **296.806 ms** |
| Cross-Attention (Image) | 282.868 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **7.0717 ms** × 40 层 = **282.868 ms** |
| FFN | 1087.164 | 18.1% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **27.1791 ms** × 40 层 = **1087.164 ms** |
| Norms & Residuals | 27.648 | 0.5% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **0.6912 ms** × 40 层 = **27.648 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **6006.230** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6006.23 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 8.000e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 2.250e+15 |
| work_split | 1 |

# 系统 `b300_sxm` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `b300_sxm` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 288.0 GiB (fits) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.1686** |
| 总延迟 | 480498.4 ms (480.50 s) |
| 每步延迟 | 6006.23 ms |
| DiT 延迟 (步数×cfg) | 480498.4 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 4311.745 | 71.8% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **107.7936 ms** × 40 层 = **4311.745 ms** |
| Cross-Attention (Text) | 296.806 | 4.9% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **7.4202 ms** × 40 层 = **296.806 ms** |
| Cross-Attention (Image) | 282.868 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **7.0717 ms** × 40 层 = **282.868 ms** |
| FFN | 1087.164 | 18.1% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **27.1791 ms** × 40 层 = **1087.164 ms** |
| Norms & Residuals | 27.648 | 0.5% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **0.6912 ms** × 40 层 = **27.648 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **6006.230** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:6006.23 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 8.000e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 2.250e+15 |
| work_split | 1 |

# 系统 `gb200` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `gb200` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 185.0 GiB (fits) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.1872** |
| 总延迟 | 432669.7 ms (432.67 s) |
| 每步延迟 | 5408.37 ms |
| DiT 延迟 (步数×cfg) | 432669.7 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 3880.570 | 71.8% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **97.0143 ms** × 40 层 = **3880.570 ms** |
| Cross-Attention (Text) | 267.125 | 4.9% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **6.6781 ms** × 40 层 = **267.125 ms** |
| Cross-Attention (Image) | 254.581 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **6.3645 ms** × 40 层 = **254.581 ms** |
| FFN | 978.447 | 18.1% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **24.4612 ms** × 40 层 = **978.447 ms** |
| Norms & Residuals | 27.648 | 0.5% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **0.6912 ms** × 40 层 = **27.648 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **5408.372** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5408.37 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 8.000e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 2.500e+15 |
| work_split | 1 |

# 系统 `gb300` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `gb300` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 277.5 GiB (fits) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.1872** |
| 总延迟 | 432669.7 ms (432.67 s) |
| 每步延迟 | 5408.37 ms |
| DiT 延迟 (步数×cfg) | 432669.7 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 3880.570 | 71.8% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **97.0143 ms** × 40 层 = **3880.570 ms** |
| Cross-Attention (Text) | 267.125 | 4.9% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **6.6781 ms** × 40 层 = **267.125 ms** |
| Cross-Attention (Image) | 254.581 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **6.3645 ms** × 40 层 = **254.581 ms** |
| FFN | 978.447 | 18.1% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **24.4612 ms** × 40 层 = **978.447 ms** |
| Norms & Residuals | 27.648 | 0.5% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **0.6912 ms** × 40 层 = **27.648 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **5408.372** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5408.37 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 8.000e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 2.500e+15 |
| work_split | 1 |

# 系统 `h100_sxm` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `h100_sxm` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 80.0 GiB (**OOM**) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0741** |
| 总延迟 | 1093396.0 ms (1093.40 s) |
| 每步延迟 | 13667.45 ms |
| DiT 延迟 (步数×cfg) | 1093396.0 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 9809.328 | 71.8% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **245.2332 ms** × 40 层 = **9809.328 ms** |
| Cross-Attention (Text) | 675.241 | 4.9% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **16.8810 ms** × 40 层 = **675.241 ms** |
| Cross-Attention (Image) | 643.531 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **16.0883 ms** × 40 层 = **643.531 ms** |
| FFN | 2473.325 | 18.1% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **61.8331 ms** × 40 层 = **2473.325 ms** |
| Norms & Residuals | 66.025 | 0.5% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **1.6506 ms** × 40 层 = **66.025 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **13667.450** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:13667.45 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 3.350e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 9.890e+14 |
| work_split | 1 |

# 系统 `h800_sxm` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `h800_sxm` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 80.0 GiB (**OOM**) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0741** |
| 总延迟 | 1093396.0 ms (1093.40 s) |
| 每步延迟 | 13667.45 ms |
| DiT 延迟 (步数×cfg) | 1093396.0 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 9809.328 | 71.8% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **245.2332 ms** × 40 层 = **9809.328 ms** |
| Cross-Attention (Text) | 675.241 | 4.9% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **16.8810 ms** × 40 层 = **675.241 ms** |
| Cross-Attention (Image) | 643.531 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **16.0883 ms** × 40 层 = **643.531 ms** |
| FFN | 2473.325 | 18.1% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **61.8331 ms** × 40 层 = **2473.325 ms** |
| Norms & Residuals | 66.025 | 0.5% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **1.6506 ms** × 40 层 = **66.025 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **13667.450** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:13667.45 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 3.350e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 9.890e+14 |
| work_split | 1 |

# 系统 `ascend_950pr` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `ascend_950pr` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 128.0 GiB (fits) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0319** |
| 总延迟 | 2543164.5 ms (2543.16 s) |
| 每步延迟 | 31789.56 ms |
| DiT 延迟 (步数×cfg) | 2543164.5 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 22826.883 | 71.8% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **570.6721 ms** × 40 层 = **22826.883 ms** |
| Cross-Attention (Text) | 1571.326 | 4.9% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **39.2832 ms** × 40 层 = **1571.326 ms** |
| Cross-Attention (Image) | 1497.536 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **37.4384 ms** × 40 层 = **1497.536 ms** |
| FFN | 5755.572 | 18.1% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **143.8893 ms** × 40 层 = **5755.572 ms** |
| Norms & Residuals | 138.240 | 0.4% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **3.4560 ms** × 40 层 = **138.240 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **31789.557** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:31789.56 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 1.600e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 4.250e+14 |
| work_split | 1 |

# 系统 `a100_sxm` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `a100_sxm` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 80.0 GiB (**OOM**) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0234** |
| 总延迟 | 3457860.1 ms (3457.86 s) |
| 每步延迟 | 43223.25 ms |
| DiT 延迟 (步数×cfg) | 3457860.1 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 31094.311 | 71.9% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **777.3578 ms** × 40 层 = **31094.311 ms** |
| Cross-Attention (Text) | 2140.429 | 5.0% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **53.5107 ms** × 40 层 = **2140.429 ms** |
| Cross-Attention (Image) | 2039.912 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **50.9978 ms** × 40 层 = **2039.912 ms** |
| FFN | 7840.122 | 18.1% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **196.0031 ms** × 40 层 = **7840.122 ms** |
| Norms & Residuals | 108.477 | 0.3% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **2.7119 ms** × 40 层 = **108.477 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **43223.251** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:43223.25 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 2.039e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 3.120e+14 |
| work_split | 1 |

# 系统 `h200_sxm` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `h200_sxm` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 141.0 GiB (fits) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0742** |
| 总延迟 | 1091800.4 ms (1091.80 s) |
| 每步延迟 | 13647.51 ms |
| DiT 延迟 (步数×cfg) | 1091800.4 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 9809.328 | 71.9% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **245.2332 ms** × 40 层 = **9809.328 ms** |
| Cross-Attention (Text) | 675.241 | 4.9% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **16.8810 ms** × 40 层 = **675.241 ms** |
| Cross-Attention (Image) | 643.531 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **16.0883 ms** × 40 层 = **643.531 ms** |
| FFN | 2473.325 | 18.1% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **61.8331 ms** × 40 层 = **2473.325 ms** |
| Norms & Residuals | 46.080 | 0.3% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **1.1520 ms** × 40 层 = **46.080 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **13647.505** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:13647.51 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 4.800e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 9.890e+14 |
| work_split | 1 |

# 系统 `l20` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `l20` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 48.0 GiB (**OOM**) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0179** |
| 总延迟 | 4523177.8 ms (4523.18 s) |
| 每步延迟 | 56539.72 ms |
| DiT 延迟 (步数×cfg) | 4523177.8 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 40591.737 | 71.8% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **1014.7934 ms** × 40 层 = **40591.737 ms** |
| Cross-Attention (Text) | 2794.200 | 4.9% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **69.8550 ms** × 40 层 = **2794.200 ms** |
| Cross-Attention (Image) | 2662.982 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **66.5745 ms** × 40 层 = **2662.982 ms** |
| FFN | 10234.804 | 18.1% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **255.8701 ms** × 40 层 = **10234.804 ms** |
| Norms & Residuals | 256.000 | 0.5% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **6.4000 ms** × 40 层 = **256.000 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **56539.722** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:56539.72 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 8.640e+11 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 2.390e+14 |
| work_split | 1 |

# 系统 `mi308x` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `mi308x` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 192.0 GiB (fits) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0153** |
| 总延迟 | 5304544.4 ms (5304.54 s) |
| 每步延迟 | 66306.80 ms |
| DiT 延迟 (步数×cfg) | 5304544.4 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 47790.272 | 72.1% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **1194.7568 ms** × 40 层 = **47790.272 ms** |
| Cross-Attention (Text) | 3289.723 | 5.0% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **82.2431 ms** × 40 层 = **3289.723 ms** |
| Cross-Attention (Image) | 3135.234 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **78.3809 ms** × 40 层 = **3135.234 ms** |
| FFN | 12049.843 | 18.2% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **301.2461 ms** × 40 层 = **12049.843 ms** |
| Norms & Residuals | 41.733 | 0.1% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **1.0433 ms** × 40 层 = **41.733 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **66306.805** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:66306.80 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 5.300e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 2.030e+14 |
| work_split | 1 |

# 系统 `mi355x` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `mi355x` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 288.0 GiB (fits) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.1884** |
| 总延迟 | 429830.4 ms (429.83 s) |
| 每步延迟 | 5372.88 ms |
| DiT 延迟 (步数×cfg) | 429830.4 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 3854.973 | 71.7% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **96.3743 ms** × 40 层 = **3854.973 ms** |
| Cross-Attention (Text) | 265.363 | 4.9% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **6.6341 ms** × 40 层 = **265.363 ms** |
| Cross-Attention (Image) | 252.902 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **6.3225 ms** × 40 层 = **252.902 ms** |
| FFN | 971.993 | 18.1% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **24.2998 ms** × 40 层 = **971.993 ms** |
| Norms & Residuals | 27.648 | 0.5% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **0.6912 ms** × 40 层 = **27.648 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **5372.879** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:5372.88 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 8.000e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 2.517e+15 |
| work_split | 1 |

# 系统 `rtx4090` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `rtx4090` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 24.0 GiB (**OOM**) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0247** |
| 总延迟 | 3278599.0 ms (3278.60 s) |
| 每步延迟 | 40982.49 ms |
| DiT 延迟 (步数×cfg) | 3278599.0 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 29398.258 | 71.7% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **734.9565 ms** × 40 层 = **29398.258 ms** |
| Cross-Attention (Text) | 2023.678 | 4.9% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **50.5919 ms** × 40 层 = **2023.678 ms** |
| Cross-Attention (Image) | 1928.644 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **48.2161 ms** × 40 层 = **1928.644 ms** |
| FFN | 7412.479 | 18.1% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **185.3120 ms** × 40 层 = **7412.479 ms** |
| Norms & Residuals | 219.429 | 0.5% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **5.4857 ms** × 40 层 = **219.429 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **40982.488** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:40982.49 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 1.008e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 3.300e+14 |
| work_split | 1 |

# 系统 `rtx4090_48gb` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `rtx4090_48gb` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 48.0 GiB (**OOM**) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0247** |
| 总延迟 | 3278599.0 ms (3278.60 s) |
| 每步延迟 | 40982.49 ms |
| DiT 延迟 (步数×cfg) | 3278599.0 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 29398.258 | 71.7% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **734.9565 ms** × 40 层 = **29398.258 ms** |
| Cross-Attention (Text) | 2023.678 | 4.9% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **50.5919 ms** × 40 层 = **2023.678 ms** |
| Cross-Attention (Image) | 1928.644 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **48.2161 ms** × 40 层 = **1928.644 ms** |
| FFN | 7412.479 | 18.1% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **185.3120 ms** × 40 层 = **7412.479 ms** |
| Norms & Residuals | 219.429 | 0.5% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **5.4857 ms** × 40 层 = **219.429 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **40982.488** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:40982.49 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 1.008e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 3.300e+14 |
| work_split | 1 |

# 系统 `rtx5090` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `rtx5090` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 32.0 GiB (**OOM**) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0314** |
| 总延迟 | 2578195.0 ms (2578.19 s) |
| 每步延迟 | 32227.44 ms |
| DiT 延迟 (步数×cfg) | 2578195.0 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 23153.759 | 71.8% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **578.8440 ms** × 40 层 = **23153.759 ms** |
| Cross-Attention (Text) | 1593.828 | 4.9% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **39.8457 ms** × 40 层 = **1593.828 ms** |
| Cross-Attention (Image) | 1518.980 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **37.9745 ms** × 40 层 = **1518.980 ms** |
| FFN | 5837.991 | 18.1% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **145.9498 ms** × 40 层 = **5837.991 ms** |
| Norms & Residuals | 122.880 | 0.4% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **3.0720 ms** × 40 层 = **122.880 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **32227.437** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:32227.44 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 1.800e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 4.190e+14 |
| work_split | 1 |

# 系统 `rtx_pro_5000` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `rtx_pro_5000` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 72.0 GiB (**OOM**) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0206** |
| 总延迟 | 3940701.4 ms (3940.70 s) |
| 每步延迟 | 49258.77 ms |
| DiT 延迟 (步数×cfg) | 3940701.4 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 35406.661 | 71.9% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **885.1665 ms** × 40 层 = **35406.661 ms** |
| Cross-Attention (Text) | 2437.276 | 4.9% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **60.9319 ms** × 40 层 = **2437.276 ms** |
| Cross-Attention (Image) | 2322.820 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **58.0705 ms** × 40 层 = **2322.820 ms** |
| FFN | 8927.438 | 18.1% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **223.1860 ms** × 40 层 = **8927.438 ms** |
| Norms & Residuals | 164.571 | 0.3% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **4.1143 ms** × 40 层 = **164.571 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **49258.767** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:49258.77 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 1.344e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 2.740e+14 |
| work_split | 1 |

# 系统 `rtx_pro_6000` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `rtx_pro_6000` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 96.0 GiB (fits) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0351** |
| 总延迟 | 2310534.6 ms (2310.53 s) |
| 每步延迟 | 28881.68 ms |
| DiT 延迟 (步数×cfg) | 2310534.6 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 20729.541 | 71.8% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **518.2385 ms** × 40 层 = **20729.541 ms** |
| Cross-Attention (Text) | 1426.952 | 4.9% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **35.6738 ms** × 40 层 = **1426.952 ms** |
| Cross-Attention (Image) | 1359.941 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **33.9985 ms** × 40 层 = **1359.941 ms** |
| FFN | 5226.748 | 18.1% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **130.6687 ms** × 40 层 = **5226.748 ms** |
| Norms & Residuals | 138.500 | 0.5% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **3.4625 ms** × 40 层 = **138.500 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **28881.683** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:28881.68 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 1.597e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 4.680e+14 |
| work_split | 1 |

# 系统 `ppu_zw610` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `ppu_zw610` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 48.0 GiB (**OOM**) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0314** |
| 总延迟 | 2578718.7 ms (2578.72 s) |
| 每步延迟 | 32233.98 ms |
| DiT 延迟 (步数×cfg) | 2578718.7 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 23131.677 | 71.8% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **578.2919 ms** × 40 层 = **23131.677 ms** |
| Cross-Attention (Text) | 1592.307 | 4.9% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **39.8077 ms** × 40 层 = **1592.307 ms** |
| Cross-Attention (Image) | 1517.531 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **37.9383 ms** × 40 层 = **1517.531 ms** |
| FFN | 5832.423 | 18.1% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **145.8106 ms** × 40 层 = **5832.423 ms** |
| Norms & Residuals | 160.046 | 0.5% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **4.0012 ms** × 40 层 = **160.046 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **32233.984** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:32233.98 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 1.382e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 4.194e+14 |
| work_split | 1 |

# 系统 `ppu_zw810` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `ppu_zw810` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 96.0 GiB (fits) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0376** |
| 总延迟 | 2153107.6 ms (2153.11 s) |
| 每步延迟 | 26913.85 ms |
| DiT 延迟 (步数×cfg) | 2153107.6 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 19352.534 | 71.9% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **483.8133 ms** × 40 层 = **19352.534 ms** |
| Cross-Attention (Text) | 1332.164 | 4.9% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **33.3041 ms** × 40 层 = **1332.164 ms** |
| Cross-Attention (Image) | 1269.604 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **31.7401 ms** × 40 层 = **1269.604 ms** |
| FFN | 4879.549 | 18.1% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **121.9887 ms** × 40 层 = **4879.549 ms** |
| Norms & Residuals | 79.994 | 0.3% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **1.9999 ms** × 40 层 = **79.994 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **26913.845** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:26913.85 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 2.765e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 5.013e+14 |
| work_split | 1 |

# 系统 `ppu_zw810e` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `ppu_zw810e` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 96.0 GiB (fits) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0089** |
| 总延迟 | 9126270.4 ms (9126.27 s) |
| 每步延迟 | 114078.38 ms |
| DiT 延迟 (步数×cfg) | 9126270.4 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 82215.467 | 72.1% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **2055.3867 ms** × 40 层 = **82215.467 ms** |
| Cross-Attention (Text) | 5659.438 | 5.0% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **141.4860 ms** × 40 层 = **5659.438 ms** |
| Cross-Attention (Image) | 5393.666 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **134.8417 ms** × 40 层 = **5393.666 ms** |
| FFN | 20729.814 | 18.2% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **518.2454 ms** × 40 层 = **20729.814 ms** |
| Norms & Residuals | 79.994 | 0.1% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **1.9999 ms** × 40 层 = **79.994 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **114078.380** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:114078.38 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 2.765e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 1.180e+14 |
| work_split | 1 |

# 系统 `ppu_m890p` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `ppu_m890p` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 144.0 GiB (fits) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0312** |
| 总延迟 | 2598324.2 ms (2598.32 s) |
| 每步延迟 | 32479.05 ms |
| DiT 延迟 (步数×cfg) | 2598324.2 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 23376.928 | 72.0% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **584.4232 ms** × 40 层 = **23376.928 ms** |
| Cross-Attention (Text) | 1609.190 | 5.0% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **40.2297 ms** × 40 层 = **1609.190 ms** |
| Cross-Attention (Image) | 1533.621 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **38.3405 ms** × 40 层 = **1533.621 ms** |
| FFN | 5894.260 | 18.1% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **147.3565 ms** × 40 层 = **5894.260 ms** |
| Norms & Residuals | 65.054 | 0.2% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **1.6264 ms** × 40 层 = **65.054 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **32479.053** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:32479.05 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 3.400e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 4.150e+14 |
| work_split | 1 |

# 系统 `ppu_m890l` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `ppu_m890l` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 96.0 GiB (fits) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0288** |
| 总延迟 | 2814981.8 ms (2814.98 s) |
| 每步延迟 | 35187.27 ms |
| DiT 延迟 (步数×cfg) | 2814981.8 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 25330.092 | 72.0% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **633.2523 ms** × 40 层 = **25330.092 ms** |
| Cross-Attention (Text) | 1743.639 | 5.0% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **43.5910 ms** × 40 层 = **1743.639 ms** |
| Cross-Attention (Image) | 1661.756 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **41.5439 ms** × 40 层 = **1661.756 ms** |
| FFN | 6386.731 | 18.2% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **159.6683 ms** × 40 层 = **6386.731 ms** |
| Norms & Residuals | 65.054 | 0.2% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **1.6264 ms** × 40 层 = **65.054 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **35187.272** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:35187.27 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 3.400e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 3.830e+14 |
| work_split | 1 |

# 系统 `ppu_m530` 详细拆解
### 配置

| 项目 | 值 |
|---|---|
| 模型 | `Wan-AI/Wan2.2-I2V-A14B` |
| 系统 | `ppu_m530` |
| 分辨率 | 720×1280 |
| 帧数 | 81 |
| 去噪步数 | 40 |
| CFG 倍数 | 2 |
| Patch Tokens | 72,000 |
| GPU 数 | 1 |
| 并行策略 | SP=1 FSDP=1 TP=1 PP=1 CFG∥=False |
| 计算效率 | 50% |
| 带宽效率 | 80% |
| 显存 | 80.3 / 64.0 GiB (**OOM**) |
### 端到端指标

| 指标 | 值 |
|---|---|
| **frames/GPU/s** | **0.0185** |
| 总延迟 | 4381945.0 ms (4381.95 s) |
| 每步延迟 | 54774.31 ms |
| DiT 延迟 (步数×cfg) | 4381945.0 ms |
### 每步耗时大类汇总

| 组件 | 延迟 (ms) | 占比 | 说明 |
|---|---|---|---|
| Self-Attention 3D | 39436.688 | 72.0% | `self_attn_3d` (analytical_WanSelfAttn3D, compute): num_tokens=72,000, hidden_size=5,120, num_heads=40  → 单次 **985.9172 ms** × 40 层 = **39436.688 ms** |
| Cross-Attention (Text) | 2714.690 | 5.0% | `cross_attn_text` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=512  → 单次 **67.8672 ms** × 40 层 = **2714.690 ms** |
| Cross-Attention (Image) | 2587.206 | 4.7% | `cross_attn_image` (analytical_WanCrossAttn, compute): num_tokens=72,000, hidden_size=5,120, kv_len=257  → 单次 **64.6801 ms** × 40 层 = **2587.206 ms** |
| FFN | 9943.569 | 18.2% | `ffn` (analytical_WanFFN, compute): num_tokens=72,000, hidden_size=5,120, ffn_dim=13,824  → 单次 **248.5892 ms** × 40 层 = **9943.569 ms** |
| Norms & Residuals | 92.160 | 0.2% | `norms_and_residuals` (analytical_WanNorms, memory): num_tokens=72,000, hidden_size=5,120, layers=40  → 单次 **2.3040 ms** × 40 层 = **92.160 ms** |
| VAE Encode | 0.000 | 0.0% | `vae_encode` (analytical_WanConstantModule, compute): name=vae_encode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| VAE Decode | 0.000 | 0.0% | `vae_decode` (analytical_WanConstantModule, compute): name=vae_decode, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Text Encoder | 0.000 | 0.0% | `text_encoder` (analytical_WanConstantModule, compute): name=text_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| Image Encoder | 0.000 | 0.0% | `image_encoder` (analytical_WanConstantModule, compute): name=image_encoder, ms=0, layers=1  → 单次 **0.0000 ms** × 1 层 = **0.000 ms** |
| **总计** | **54774.313** | **100%** | |

> 通信合计:0.00 ms(0.0%)  — 计算合计:54774.31 ms(100.0%)  — 通信/计算 = 0.00×
### 硬件常量

| 常量 | 值 |
|---|---|
| flop_efficiency | 0.5 |
| mem_bw | 2.400e+12 |
| mem_bw_efficiency | 0.8 |
| peak_flops | 2.460e+14 |
| work_split | 1 |
