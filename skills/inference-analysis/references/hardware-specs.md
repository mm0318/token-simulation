# 硬件规格参考

## NVL72 Scale-Up 架构

72 张 GPU 通过 NVSwitch 全互联，rack 内全 NVLink。
EP=64 使用其中 64 张卡，全部在 NVLink 域内，不涉及跨 rack InfiniBand。

## 已支持系统

| 参数 | GB300 NVL72 | Vera Rubin NVL72 |
|------|-------------|------------------|
| FP4 算力 (PFLOPS/卡) | 15 | 50 |
| FP8 算力 (PFLOPS/卡) | 10 | 25 |
| HBM 带宽 (TB/s/卡) | 8.2 | 22 |
| HBM 容量 (GB/卡) | 288 | 288 |
| NVLink 双向 (TB/s/卡) | 1.8 | 3.6 |
| NVLink 单向 (GB/s/卡) | 900 | 1800 |
| GPU/node | 4 | 4 |
| GPU/rack | 72 | 72 |

## 硬件倍数关系（Vera Rubin / GB300）

| 维度 | 倍数 | 影响 |
|------|------|------|
| FP4 算力 | 3.3x | MoE 计算、GEMM |
| HBM 带宽 | 2.75x | KV cache 读取、attention |
| NVLink | 2x | EP=64 all-to-all 通信 |
| HBM 容量 | 1x | OOM 边界相同 |

关键 insight：
- Vera Rubin 算力 3.3x 但 NVLink 仅 2x → 通信占比反而更高（"加速器越强，通信瓶颈越突出"）
- 两者 HBM 容量相同 → OOM boundary 相同
- 长序列场景 Vera Rubin 优势最大（2.5x），因为计算主导
- 短序列高 BS 场景优势被压缩到 2.2x，因为通信主导

## NVL72 系统限制

SDK 中的限制（已在 scaleup 分支修改）：
- 仅 GB300、Vera Rubin 支持最高 72 卡（NVL72 架构）
- 其他系统（H100、B200 等）最高 8 卡
- 检查逻辑在 `operations.py` 的 `is_nvl72` 和 `task.py` 的 `NVL72_SYSTEMS`

## Huawei Ascend 950PR (Atlas 350 标卡, 对标 RTX Pro 5000-72G)

| 参数 | Ascend 950PR |
|------|-------------|
| FP4 算力 (TFLOPS/卡) | 1600 (mxfp4) |
| FP8 算力 (TFLOPS/卡) | 800 (mxfp8) |
| FP16 算力 (TFLOPS/卡) | 425 |
| 显存带宽 (GB/s/卡) | 1600 |
| 显存容量 (GB/卡) | 128 |
| 互联方式 | PCIe 5.0 ×16 |
| GPU/node | 8 |
| TDP | 600W |

注意：
- FP8/FP4 为 MXFP (microscaling) 格式，非标准 IEEE FP8
- 显存可能为 HiBL 1.0（华为自研类 HBM），非标准 HBM3/HBM3e
- 互联为 PCIe 5.0 ×16，无 GPU 直连（与 RTX Pro 5000 同级别）
- 姊妹型号 Ascend 950DT (训练优化) 配 144GB HiZQ 2.0 @ 4.0 TB/s，预计 Q4 2026

## 量化配置表

### NVFP4（默认 FP4 推理配置）

| 组件 | 精度 | SDK 枚举值 |
|------|------|-----------|
| GEMM weights | NVFP4 | `GEMMQuantMode.nvfp4` |
| MoE compute | NVFP4 | `MoEQuantMode.nvfp4` |
| FMHA | FP8 | `FMHAQuantMode.fp8` |
| KV Cache | FP8 | `KVCacheQuantMode.fp8` |
| 通信 | FP8 | `CommQuantMode.fp8` |

### FP8

| 组件 | 精度 | SDK 枚举值 |
|------|------|-----------|
| GEMM weights | FP8 | `GEMMQuantMode.fp8` |
| MoE compute | FP8 | `MoEQuantMode.fp8` |
| FMHA | FP8 | `FMHAQuantMode.fp8` |
| KV Cache | FP8 | `KVCacheQuantMode.fp8` |
| 通信 | FP8 | `CommQuantMode.fp8` |

### FP16 (Baseline)

| 组件 | 精度 | SDK 枚举值 |
|------|------|-----------|
| GEMM weights | FP16 | `GEMMQuantMode.float16` |
| MoE compute | FP16 | `MoEQuantMode.float16` |
| FMHA | FP16 | `FMHAQuantMode.float16` |
| KV Cache | FP16 | `KVCacheQuantMode.float16` |
| 通信 | Half | `CommQuantMode.half` |
