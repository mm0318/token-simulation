# Wan 2.7 图像生成模型仿真分析报告

**生成时间**: 2026-05-07 23:21:00
**模型**: Wan 2.7 7B

## 配置参数

| 参数 | 值 |
|------|-----|
| 任务类型 | I2I |
| 分辨率 | 1440×1440 |
| 推理步数 | 16 |
| CFG | 启用 |
| Guidance Scale | 1.0 |
| Refiner | 禁用 |
| Tensor Parallel | 4 |
| 计算效率 | 0.5 |
| 内存效率 | 0.8 |
| Attention 效率 | 0.4 |

## 序列长度

- **Text**: 100 tokens
- **Image**: 8100 tokens
- **Total**: 8200 tokens

## GPU 对比分析

| GPU | 总延迟 (s) | ViT (s) | MLLM (s) | VAE (s) | Refiner (s) |
|-----|-----------|---------|----------|---------|-------------|
| h100_sxm | 0.05 | 0.00 | 0.04 | 0.01 | 0.00 |
| b300_sxm | 0.02 | 0.00 | 0.02 | 0.00 | 0.00 |
| gb200 | 0.02 | 0.00 | 0.02 | 0.00 | 0.00 |
| ppu_m890p | 0.05 | 0.00 | 0.04 | 0.00 | 0.00 |
| ppu_m890l | 0.05 | 0.00 | 0.04 | 0.00 | 0.00 |
| ppu_m530 | 0.07 | 0.00 | 0.06 | 0.01 | 0.00 |

## Top 20 最慢算子

| 排名 | 算子 | 延迟 (ms) | 占比 |
|------|------|-----------|------|
| 1 | vae_enc_stage0_res0 | 0.29 | 0.6% |
| 2 | vae_enc_stage0_res1 | 0.29 | 0.6% |
| 3 | vae_enc_stage0_res2 | 0.29 | 0.6% |
| 4 | vae_enc_stage0_res3 | 0.29 | 0.6% |
| 5 | vae_enc_stage0_res4 | 0.29 | 0.6% |
| 6 | vae_enc_stage0_res5 | 0.29 | 0.6% |
| 7 | vae_enc_stage1_res1 | 0.14 | 0.3% |
| 8 | vae_enc_stage1_res2 | 0.14 | 0.3% |
| 9 | vae_enc_stage1_res3 | 0.14 | 0.3% |
| 10 | vae_enc_stage1_res4 | 0.14 | 0.3% |
| 11 | vae_enc_stage1_res5 | 0.14 | 0.3% |
| 12 | vae_enc_stage1_res6 | 0.14 | 0.3% |
| 13 | vae_enc_stage1_res7 | 0.14 | 0.3% |
| 14 | vae_enc_stage1_res8 | 0.14 | 0.3% |
| 15 | vae_enc_stage1_res9 | 0.14 | 0.3% |
| 16 | vae_enc_stage1_res0 | 0.11 | 0.2% |
| 17 | vae_dec_stage3_res0 | 0.11 | 0.2% |
| 18 | vae_enc_stage2_res1 | 0.07 | 0.2% |
| 19 | vae_enc_stage2_res2 | 0.07 | 0.2% |
| 20 | vae_enc_stage2_res3 | 0.07 | 0.2% |

## 总结

Wan 2.7 作为新一代图像生成模型，采用 ViT + MLLM + VAE 的三阶段架构：

1. **ViT (Vision Encoder)**: 提取输入图像特征，使用 Window/Full Attention 混合模式
2. **MLLM (DiT Backbone)**: 核心生成模型，Flow Matching 采样，占用主要计算时间
3. **VAE (Decoder)**: 将 Latent 解码为 RGB 图像
4. **Refiner (可选)**: 4 步快速精修，提升图像质量

---

*报告由 token-simulation Wan 2.7 分析器生成*
