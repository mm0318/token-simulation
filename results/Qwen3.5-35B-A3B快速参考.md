# Qwen3.5-35B-A3B 快速参考

> **模型**: Qwen/Qwen3.5-35B-A3B  
> **架构**: Hybrid MoE (Linear Attention + Full Attention)  
> **仿真日期**: 2026-05-07

---

## 📊 核心性能指标

### Prefill (SOL 模式)

| GPU | ISL | Batch | TTFT | tok/s/gpu | MFU | 量化 |
|-----|-----|-------|------|-----------|-----|------|
| **H20** | 4k | 51 | 4.92s | 41,488 | 94.6% | NVFP4 |
| **H20** | 32k | 4 | 4.08s | 31,392 | 95.1% | NVFP4 |
| **H20** | 64k | 1 | 2.61s | 24,560 | 95.6% | NVFP4 |
| **B300** | 4k | 64 | 945ms | **270,971** | 81.9% | NVFP4 |
| **B300** | 32k | 37 | 4.97s | **238,292** | 82.7% | NVFP4 |
| **B300** | 64k | 16 | 4.89s | **209,248** | 83.6% | NVFP4 |

### Decode (SOL 模式)

| GPU | ISL | Batch | TPOT | tok/s/gpu | MFU | 量化 |
|-----|-----|-------|------|-----------|-----|------|
| **H20** | 4k | 809 | 50ms | 17,485 | 57.4% | FP8 |
| **H20** | 32k | 105 | 50ms | 6,975 | 43.0% | FP8 |
| **H20** | 64k | 52 | 50ms | 4,026 | 38.2% | FP8 |
| **B300** | 4k | 1740 | 50ms | **55,187** | 24.7% | FP8 |
| **B300** | 32k | 227 | 50ms | **16,220** | 18.9% | FP8 |
| **B300** | 64k | 113 | 50ms | **8,928** | 17.8% | FP8 |

---

## 🎯 关键发现

### ✅ 优势
1. **极高的 Prefill MFU**: 94.6% (H20), 几乎达到理论峰值
2. **Linear Attention 高效**: ISL 从 4k→64k，吞吐仅下降 40% (vs Dense 模型的 70%+)
3. **MoE 稀疏性优化**: 35B 参数仅激活 3B (8.6% 激活率)
4. **3D RoPE 支持**: 文本/图像/视频多模态

### ⚠️ 注意事项
1. **Decode MFU 较低**: 57.4% (H20), 24.7% (B300) - Memory-Bound
2. **量化模式差异**: Prefill 用 NVFP4, Decode 用 FP8
3. **Batch Size 受限**: ISL=64k 时 BS 显著下降

---

## 🚀 部署建议

### 推荐配置

```yaml
生产环境:
  GPU: B300 SXM
  Prefill:
    quantization: NVFP4
    batch_size: 64
    throughput: 270K tok/s/gpu
  Decode:
    quantization: FP8
    batch_size: 1740
    throughput: 55K tok/s/gpu
```

### 性价比配置

```yaml
预算有限:
  GPU: H20
  Prefill:
    quantization: NVFP4
    batch_size: 51
    throughput: 41K tok/s/gpu
  Decode:
    quantization: FP8
    batch_size: 809
    throughput: 17K tok/s/gpu
```

---

## 📁 报告文件

- **Prefill**: [llm-prefill-Qwen3.5-35B-A3B.md](llm-prefill-Qwen3.5-35B-A3B.md) (138K)
- **Decode**: [llm-decode-Qwen3.5-35B-A3B.md](llm-decode-Qwen3.5-35B-A3B.md) (139K)
- **详细分析**: [Qwen3.5-35B-A3B仿真报告.md](Qwen3.5-35B-A3B仿真报告.md) (完整报告)

---

## 🔧 复现命令

### Prefill

```bash
python3 -m tools.prefill_breakdown.analyze \
  --system h20 b300_sxm \
  --model Qwen/Qwen3.5-35B-A3B \
  --best-parallel --wordy --quant best \
  --db-mode sol empirical \
  --ttft-slo 5 --isl 4000 32000 64000 \
  --report results/llm-prefill-Qwen3.5-35B-A3B.md
```

### Decode

```bash
python3 -m tools.decode_breakdown.analyze \
  --system h20 b300_sxm \
  --model Qwen/Qwen3.5-35B-A3B \
  --best-parallel --wordy --quant best \
  --db-mode sol empirical \
  --tpot-slo 50 --isl 4000 32000 64000 --osl 200 \
  --report results/llm-decode-Qwen3.5-35B-A3B.md
```

---

*快速参考生成时间: 2026-05-07 20:36 CST*
