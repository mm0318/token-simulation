# PixelRefiner 超分辨率拆解分析

```bash
python -m tools.pixelrefiner_breakdown.analyze --system rtx_pro_6000 --sr-tag 1080p --num-steps 4 --num-gpus 8 --fsdp 8 --sp 8 --show-per-op --top-k 5 --report docs/pixelrefiner_1080p_example.md
```

# 执行总结

| 系统 | SR-Tag | 总延迟 (s) | 每步 (ms) | 显存 (GB) | 策略 |
|------|--------|-----------|----------|----------|------|
| rtx_pro_6000 | 1080p | 32.2 | 5548.9 | 7.1 | num_gpus=8 fsdp=8 sp=8 |

## 配置: rtx_pro_6000 - 1080p

- **模型**: Qwen/Qwen-Video-PixelRefiner
- **系统**: rtx_pro_6000
- **输入分辨率**: 480p (480×848)
- **输出分辨率**: 1080p (1080×1920)
- **Sequence**: 972000 (output)
- **步数**: 4
- **窗口大小**: 64
- **并行**: num_gpus=8 fsdp=8 sp=8 vae_parallel=1

## 端到端延迟

| 组件 | 延迟 (ms) | 占比 |
|------|----------|------|
| ffn_up | 9408.1 | 29.2% |
| ffn_down | 9408.1 | 29.2% |
| window_attn | 3136.0 | 9.7% |
| sp_alltoall | 197.9 | 0.6% |
| fsdp_all_gather | 45.4 | 0.1% |
| text_encoder | 50.0 | 0.2% |
| vae_decode | 10000.0 | 31.0% |
| **总计** | **32245.7** | **100%** |

## 显存使用

| 项目 | 用量 |
|------|------|
| 权重 (FSDP=8) | 2.80 GB |
| 激活 (SP=8) | 4.48 GB |
| 通信缓冲 | 0.37 GB |
| VAE 峰值 | 0.00 GB |
| **总计** | **7.13 GiB** |
| 容量 | 96.00 GiB |
| 状态 | ✅ OK |
| 余量 | 88.87 GiB |

