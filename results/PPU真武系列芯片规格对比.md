# PPU 真武系列芯片规格对比

## 概述

已成功将阿里 PPU1.5 真武系列三款芯片添加到 token-simulation 系统中，均支持 64 卡 ICN Switch 全带宽互联。

## 芯片规格对比表

| 参数 | PPU-M890P | PPU-M890L | PPU-M530 |
|------|-----------|-----------|----------|
| **定位** | 旗舰版 | 标准版 | 入门版 |
| **显存类型** | HBM3e | HBM3e | HBM3 |
| **显存容量** | 144 GB | 96 GB | 64 GB |
| **显存带宽** | 3400 GB/s | 3400 GB/s | 2400 GB/s |
| **FP16/BF16** | 415 TFLOPS | 383 TFLOPS | 246 TFLOPS |
| **FP8** | 830 TFLOPS | 766 TFLOPS | 491 TFLOPS |
| **FP4** | 1660 TFLOPS | 1532 TFLOPS | 982 TFLOPS |
| **INT8** | 830 TOPS | 766 TOPS | 491 TOPS |
| **Vector FP32** | 12.9 TFLOPS | 12.9 TFLOPS | 7.7 TFLOPS |
| **Tensor TF32** | 207 TFLOPS | 191 TFLOPS | 123 TFLOPS |
| **芯片互联** | ICN Link 800 GB/s | ICN Link 800 GB/s | Chip-link 400 GB/s |
| **PCIe** | 5.0 x16 (128 GB/s) | 5.0 x16 (128 GB/s) | 5.0 x16 (128 GB/s) |
| **功耗 TDP** | ~1000W | ~850W | 450W |
| **服务器形态** | ICN64 | OAM8 | PCIe |
| **单节点 GPU 数** | 64 | 64 | 64 |
| **互联拓扑** | ICN Switch | ICN Switch | ICN Switch |
| **Scale-up 支持** | 双层 1024 PPU | 双层 1024 PPU | 双层 1024 PPU |

## 与主流 GPU 对比

### 显存带宽对比

| 芯片 | 显存带宽 | 相对于 M890P |
|------|----------|-------------|
| PPU-M890P | 3400 GB/s | 100% |
| GB200 | 8000 GB/s | 235% |
| H200 SXM | 4800 GB/s | 141% |
| B300 SXM | 4800 GB/s | 141% |
| Vera Rubin | 8000 GB/s | 235% |
| PPU-ZW810 | 2765 GB/s | 81% |
| PPU-M530 | 2400 GB/s | 71% |

### FP16 算力对比

| 芯片 | FP16 TFLOPS | 相对于 M890P |
|------|-------------|-------------|
| Vera Rubin | ~3000 TFLOPS | 723% |
| GB200 | 2500 TFLOPS | 602% |
| B300 SXM | 1500 TFLOPS | 361% |
| PPU-M890P | 415 TFLOPS | 100% |
| PPU-M890L | 383 TFLOPS | 92% |
| H200 SXM | 989 TFLOPS | 238% |
| PPU-ZW810 | 501 TFLOPS | 121% |
| PPU-M530 | 246 TFLOPS | 59% |

## 64 卡互联架构

### ICN Switch 配置（参考 GB200 NVSwitch）

所有三款 PPU 均采用 64 卡全带宽互联架构：

| 参数 | M890P/M890L | M530 | GB200 (参考) |
|------|-------------|------|-------------|
| **互联技术** | ICN Link | Chip-link | NVLink 5th |
| **单卡双向带宽** | 800 GB/s | 400 GB/s | 900 GB/s |
| **单卡单向带宽** | 400 GB/s | 200 GB/s | 450 GB/s |
| **Serdes** | 112G | 112G | - |
| **Switch 端口** | 64 端口 | 64 端口 | - |
| **单端口带宽** | 100 GB/s | 100 GB/s | - |
| **Scale-up 扩展** | 双层 1024 PPU | 双层 1024 PPU | NVLink 144 GPUs |

### 带宽配置说明

**M890P/M890L (ICN Link)**:
- `inter_node_bw`: 800 GB/s (双向总和)
- `intra_node_bw`: 800 GB/s (64 卡 ICN Switch 内互联)
- `inter_rack_bw`: 100 GB/s (跨机架双层扩展)

**M530 (Chip-link 减半)**:
- `inter_node_bw`: 400 GB/s (双向总和，为 M890P 的一半)
- `intra_node_bw`: 400 GB/s (Chip-link 降规)
- `inter_rack_bw`: 100 GB/s (跨机架双层扩展)

## 配置文件位置

- [ppu_m890p.yaml](file:///Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/src/aiconfigurator/systems/ppu_m890p.yaml)
- [ppu_m890l.yaml](file:///Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/src/aiconfigurator/systems/ppu_m890l.yaml)
- [ppu_m530.yaml](file:///Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/src/aiconfigurator/systems/ppu_m530.yaml)

数据目录：
- `data/ppu_m890p/` - M890P 性能数据库目录（待填充实测数据）
- `data/ppu_m890l/` - M890L 性能数据库目录（待填充实测数据）
- `data/ppu_m530/` - M530 性能数据库目录（待填充实测数据）

## 使用示例

### Prefill 仿真

```bash
uv run python -m aiconfigurator prefill_breakdown.analyze \
  --model "Qwen/Qwen3.5-35B-A3B" \
  --system ppu_m890p \
  --report results/llm-prefill-Qwen3.5-35B-A3B-ppu-m890p.md
```

### Decode 仿真

```bash
uv run python -m aiconfigurator decode_breakdown.analyze \
  --model "Qwen/Qwen3.5-35B-A3B" \
  --system ppu_m890l \
  --report results/llm-decode-Qwen3.5-35B-A3B-ppu-m890l.md
```

### 全量 GPU 对比（包含 PPU）

```bash
uv run python -m aiconfigurator prefill_breakdown.analyze \
  --model "Qwen/Qwen3.6-Max" \
  --system all \
  --report results/llm-prefill-Qwen3.6-Max.md
```

## 关键技术特性

### PPU 架构特点

1. **非 NVIDIA 架构**：`sm_version: 0`，仿真时使用 empirical 模式 (SOL/0.4)
2. **FP8/FP4 支持**：M890P/M890L/M530 均支持 FP8 和 FP4 量化
3. **64 卡全互联**：采用 ICN Switch 实现 64 卡全带宽互联，类似 GB200 的 NVSwitch
4. **Scale-up 扩展**：支持双层扩展至 1024 个 PPU

### 仿真模式

由于 PPU 是非 NVIDIA 架构，当前仿真使用 **HYBRID 模式**：
- 有实测 kernel 数据 → 使用实测数据
- 无实测 kernel 数据 → 自动 fallback 到 empirical 模式 (SOL/0.4)

## 下一步工作

1. **收集实测数据**：对典型 LLM workload 进行 profiling，填充 `data/ppu_*` 目录
2. **验证仿真精度**：与实测 TPS/TTFT/TPOT 对比，调整 `mem_bw_empirical_scaling_factor`
3. **量化支持测试**：测试 FP8/FP4 量化在 PPU 上的实际性能增益
4. **MoE 优化**：验证 PPU 对 MoE 模型的 All-to-All 通信优化效果

## 参考资料

- 阿里 PPU 芯片规格表（用户提供图片）
- [GB200 YAML 配置](file:///Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/src/aiconfigurator/systems/gb200.yaml) - 64 卡 NVSwitch 互联参考
- [PPU-ZW810 YAML 配置](file:///Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/src/aiconfigurator/systems/ppu_zw810.yaml) - 现有 PPU 配置模板
