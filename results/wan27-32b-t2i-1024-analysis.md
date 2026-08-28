# Wan 2.7 图像生成模型仿真分析报告

**生成时间**: 2026-05-07 23:21:07
**模型**: Wan 2.7 32B

## 配置参数

| 参数 | 值 |
|------|-----|
| 任务类型 | T2I |
| 分辨率 | 1024×1024 |
| 推理步数 | 50 |
| CFG | 启用 |
| Guidance Scale | 4.0 |
| Refiner | 启用 |
| Tensor Parallel | 4 |
| 计算效率 | 0.5 |
| 内存效率 | 0.8 |
| Attention 效率 | 0.4 |

## 序列长度

- **Text**: 100 tokens
- **Image**: 4096 tokens
- **Total**: 4196 tokens

## GPU 对比分析

| GPU | 总延迟 (s) | ViT (s) | MLLM (s) | VAE (s) | Refiner (s) |
|-----|-----------|---------|----------|---------|-------------|
| h100_sxm | 0.23 | 0.00 | 0.22 | 0.00 | 0.00 |
| b300_sxm | 0.09 | 0.00 | 0.09 | 0.00 | 0.00 |
| gb200 | 0.09 | 0.00 | 0.09 | 0.00 | 0.00 |
| ppu_m890p | 0.22 | 0.00 | 0.22 | 0.00 | 0.00 |
| ppu_m890l | 0.22 | 0.00 | 0.22 | 0.00 | 0.00 |
| ppu_m530 | 0.31 | 0.00 | 0.31 | 0.00 | 0.01 |

## Top 20 最慢算子

| 排名 | 算子 | 延迟 (ms) | 占比 |
|------|------|-----------|------|
| 1 | vae_dec_stage3_res0 | 0.05 | 0.0% |
| 2 | refiner_mllm_vis_l0_ffn | 0.04 | 0.0% |
| 3 | refiner_mllm_vis_l1_ffn | 0.04 | 0.0% |
| 4 | refiner_mllm_vis_l2_ffn | 0.04 | 0.0% |
| 5 | refiner_mllm_vis_l3_ffn | 0.04 | 0.0% |
| 6 | refiner_mllm_vis_l4_ffn | 0.04 | 0.0% |
| 7 | refiner_mllm_vis_l5_ffn | 0.04 | 0.0% |
| 8 | refiner_mllm_vis_l6_ffn | 0.04 | 0.0% |
| 9 | refiner_mllm_vis_l7_ffn | 0.04 | 0.0% |
| 10 | refiner_mllm_vis_l8_ffn | 0.04 | 0.0% |
| 11 | refiner_mllm_vis_l9_ffn | 0.04 | 0.0% |
| 12 | refiner_mllm_vis_l10_ffn | 0.04 | 0.0% |
| 13 | refiner_mllm_vis_l11_ffn | 0.04 | 0.0% |
| 14 | refiner_mllm_vis_l12_ffn | 0.04 | 0.0% |
| 15 | refiner_mllm_vis_l13_ffn | 0.04 | 0.0% |
| 16 | refiner_mllm_vis_l14_ffn | 0.04 | 0.0% |
| 17 | refiner_mllm_vis_l15_ffn | 0.04 | 0.0% |
| 18 | refiner_mllm_vis_l16_ffn | 0.04 | 0.0% |
| 19 | refiner_mllm_vis_l17_ffn | 0.04 | 0.0% |
| 20 | refiner_mllm_vis_l18_ffn | 0.04 | 0.0% |

## 总结

Wan 2.7 作为新一代图像生成模型，采用 ViT + MLLM + VAE 的三阶段架构：

1. **ViT (Vision Encoder)**: 提取输入图像特征，使用 Window/Full Attention 混合模式
2. **MLLM (DiT Backbone)**: 核心生成模型，Flow Matching 采样，占用主要计算时间
3. **VAE (Decoder)**: 将 Latent 解码为 RGB 图像
4. **Refiner (可选)**: 4 步快速精修，提升图像质量

---

*报告由 token-simulation Wan 2.7 分析器生成*
