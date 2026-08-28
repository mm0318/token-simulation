# wan_breakdown

WAN DiT（视频扩散）延时 / 显存 / 算子级拆解分析工具。

报告里每个算子数值来自 SDK 的 analytical roofline（`src/aiconfigurator/sdk/wan.py`）
和经验通信查询（`PerfDatabase.query_nccl`），通过 trace hook
（`src/aiconfigurator/sdk/perf_trace.py`）统一收集。公式、中间量、bound 判定
都和 `aiconfigurator cli estimate` 走的路径完全一致。

**黄金指标**: `frames/GPU/s`（唯一）

> **Agent 调用约定**
>
> 1. **`--num-gpus` 从 1 开始递增**。单卡效率最高（frames/GPU/s 最大）；多卡
>    FSDP 只分片权重降显存，**不降计算量**。策略：
>    - 先跑 `--num-gpus 1`（默认，不需要传）
>    - 如果报 OOM，改 `--num-gpus 2`
>    - 仍然失败则 `--num-gpus 4`、`--num-gpus 8`，依次倍增
>    - **不要一上来就用机器全部 GPU 数**。单卡推理 × N 份副本 = 最大总吞吐。
>
> 2. `--num-gpus` 是唯一需要配置的并行参数，它自动设 `--fsdp` 为相同值。
>    其他并行度（`--sp`、`--tp`、`--pp`）保持默认不需要传。

## 快速开始

```bash
# 基础用法:单卡(默认)
python -m tools.wan_breakdown.analyze \
    --system h100_sxm \
    --model Wan-AI/Wan2.2-I2V-A14B \
    --frames 81 --height 720 --width 1280 \
    --sample-steps 40 --cfg-factor 2 \
    --report wan_breakdown.md
```

```bash
# 多卡(OOM 时加卡):--num-gpus 自动设 FSDP
python -m tools.wan_breakdown.analyze \
    --system a100_sxm  ascend_950pr  b200_sxm  b300_sxm gb200  gb300  h100_sxm  h20  h200_sxm l20 mi308x  mi355x rtx4090  rtx5090  rtx_pro_5000  rtx_pro_6000 vera_rubin \
    --model Wan-AI/Wan2.2-I2V-A14B \
    --frames 81 --height 720 --width 1280 \
    --num-gpus 1 --sample-steps 40 --cfg-factor 2 \
    --report results/wan_breakdown.md
```

```bash
# 多卡型对比:报告顶端自动生成执行总结对比表
python -m tools.wan_breakdown.analyze \
    --system h100_sxm b300_sxm \
    --model Wan-AI/Wan2.2-I2V-A14B \
    --frames 81 --height 720 --width 1280 \
    --sample-steps 40 --cfg-factor 2 \
    --report wan_compare.md
```

```bash
# 逐算子推导 + JSON 导出
python -m tools.wan_breakdown.analyze \
    --system h100_sxm \
    --model Wan-AI/Wan2.2-I2V-A14B \
    --frames 81 --height 720 --width 1280 \
    --sample-steps 40 --cfg-factor 2 \
    --show-per-op --top-k 5 \
    --report wan_breakdown.md \
    --json wan_data.json
```

```bash
# 自定义效率系数(默认 flop=0.5, mem_bw=0.8)
python -m tools.wan_breakdown.analyze \
    --system h100_sxm \
    --model Wan-AI/Wan2.2-I2V-A14B \
    --frames 81 --height 720 --width 1280 \
    --sample-steps 40 --cfg-factor 1 \
    --num-gpus 4 \
    --flop-efficiency 0.6 --mem-bw-efficiency 0.9 \
    --report wan_tuned.md
```

```bash
# 高级:显式指定 SP 并行(覆盖默认 FSDP)
python -m tools.wan_breakdown.analyze \
    --system h100_sxm \
    --model Wan-AI/Wan2.2-I2V-A14B \
    --frames 81 --height 720 --width 1280 \
    --sample-steps 40 --cfg-factor 2 \
    --num-gpus 8 --sp 8 --fsdp 1 \
    --report wan_sp8.md
```

## 多卡配置最佳实践

**核心原则：用最少的卡跑通 = 最高 frames/GPU/s。** `--num-gpus` 自动配置
FSDP（权重分片），只降显存不降计算量。只有当单卡放不下模型时才需要多卡。

**推荐策略（Agent 必须遵循）**：
1. 先不传 `--num-gpus`（默认单卡）
2. 如果报 OOM，改 `--num-gpus 2`
3. 仍然失败则 `--num-gpus 4` → `8`，依次倍增
4. 找到能跑通的最小 GPU 数即为最优配置

`--num-gpus` 的覆盖规则:
- `--num-gpus 8` → `fsdp=8, sp=1`（自动）
- `--num-gpus 8 --sp 8 --fsdp 1` → 显式覆盖，走 SP 并行
- 不传 → `num_gpus=1, fsdp=1, sp=1`（默认单卡）

## 数据精度

**固定 float16**。所有算子的 roofline 计算使用 `float16_tc_flops`（系统 YAML
中的 FP16 Tensor Core 算力），通信使用 `CommQuantMode.half`。没有 fp8/nvfp4
选项。这是 WAN DiT 模型的标准推理精度。

## 仿真模式

WAN **没有 `--db-mode` 参数**。仿真路径是固定的：
- **计算**: analytical roofline（`flops / (peak_flops × efficiency)`）
- **通信**: NCCL empirical 查询（`PerfDatabase.query_nccl`，固定 EMPIRICAL 模式）

与 LLM breakdown 不同，WAN 的算子全是自定义 analytical op，不存在 hybrid/sol
的区分。

## 并行策略详解

WAN 支持 5 种并行，`num_gpus = fsdp × sp × tp × pp × (2 if cfg_parallel)`：

| 策略 | 切什么 | 降延迟 | 降显存 | 通信代价 |
|---|---|---|---|---|
| **FSDP**（默认） | 模型权重 | 否 | 是 | all-gather ×1/层 |
| **SP** (Ulysses) | token 序列 | **是** | 是 | all-to-all ×2/层 |
| **TP** | hidden dim | 是 | 是 | all-reduce ×2/层 |
| **PP** | 层 | 否（bubble） | 是 | P2P send |
| **CFG∥** | CFG 步 | 是（减半） | 否 | 无额外通信 |

**为什么默认用 FSDP 而不是 SP？**

SP（Ulysses 序列并行）性能远优于 FSDP（8 卡 SP 比 FSDP 快约 8 倍），因为 SP
切分 token 序列真正减少了每卡计算量，而 FSDP 只分片权重不降计算量。但本工具
的目的是**用最简接口对比系统性能**，默认 FSDP 让 `--num-gpus` 成为唯一需要
配置的参数。如需评估真实 serving 性能，请显式指定 `--sp`。

参考数据（`h100_sxm`, Wan2.2-I2V-A14B, 81帧 720p, 40步 cfg=2, 8卡）:

| 配置 | per_step_ms | frames/GPU/s | 说明 |
|---|---|---|---|
| `--num-gpus 1` | 1558 | **0.0741** | 单卡，最高效率 |
| `--num-gpus 8`（FSDP=8） | 12469 | **0.0092** | 多卡 FSDP，仅降显存 |
| `--num-gpus 8 --sp 8 --fsdp 1` | 1559 | **0.0732** | 多卡 SP，接近单卡效率 |

## 报告包含什么

1. **执行总结** —— 多系统时自动生成对比表:系统、分辨率、帧数、步数、total_s、
   per_step_ms、**frames/GPU/s**、显存。

2. **配置** —— 完整输入参数:模型、系统、分辨率、帧数、步数、CFG 倍数、
   Patch Tokens、GPU 数、并行策略（SP/FSDP/TP/PP/CFG∥）、效率系数、显存。

3. **端到端指标** —— **frames/GPU/s**（黄金指标）、总延迟、每步延迟、
   DiT 延迟（步数×cfg）。

4. **每步耗时大类汇总** —— 按组件分类聚合:
   - Self-Attention 3D / Cross-Attention (Text) / Cross-Attention (Image)
   - FFN / Norms & Residuals
   - TP AllReduce / SP AlltoAll (Ulysses) / FSDP AllGather / PP Boundary
   - VAE Encode / VAE Decode / Text Encoder / Image Encoder

   每行展示延迟、占比、说明（含 bound 类型、关键输入、单次 × 层数 = 总计）。
   底部汇总通信 vs 计算比率。

5. **逐算子推导**（`--show-per-op`）—— 每个算子的完整推导:
   - inputs（num_tokens, hidden_size, num_heads, layers 等）
   - intermediates（compute_ms, mem_ms, bound, flops, memory_bytes）
   - formula（compute_ms / mem_ms / total_ms 的计算公式文本）

6. **硬件常量** —— 本次仿真用到的所有硬件常量:peak_flops、mem_bw、
   效率系数、NCCL 拓扑参数等。

## CLI 参数

| Flag | 默认 | 用途 |
|---|---|---|
| `--system` | （必填） | 一个或多个系统 YAML（如 `h100_sxm b300_sxm`） |
| `--model` | （必填） | WAN 模型 HF 路径 |
| `--frames` | `81` | 视频帧数 |
| `--height` | `720` | 视频高度 |
| `--width` | `1280` | 视频宽度 |
| `--sample-steps` | `40` | 去噪步数 |
| `--cfg-factor` | `1` | CFG 倍数（Classifier-Free Guidance） |
| **`--num-gpus`** | **`1`** | **GPU 数，自动设 `--fsdp` 为相同值** |
| `--sp` | `1` | Sequence Parallelism 度（显式指定时覆盖自动配置） |
| `--fsdp` | 同 `--num-gpus` | FSDP 度（显式指定时覆盖自动配置） |
| `--tp` | `1` | Tensor Parallelism 度 |
| `--pp` | `1` | Pipeline Parallelism 度 |
| `--cfg-parallel` | OFF | 启用 CFG 并行 |
| `--flop-efficiency` | `0.5` | 计算效率系数 |
| `--mem-bw-efficiency` | `0.8` | 显存带宽效率系数 |
| `--show-per-op` | OFF | 输出逐算子推导段 |
| `--top-k` | `0`（全部） | 只展示 Top-K 贵算子（仅 `--show-per-op` 时生效） |
| `--report` | stdout | Markdown 输出路径 |
| `--json` | `None` | JSON 导出路径（含 config + result + trace entries） |

## 仿真模型

WAN DiT 的延迟由以下部分组成:

```
total_ms = per_step_ms × sample_steps × cfg_factor
per_step_ms = Σ(analytical op latency per layer × layers) + comm + constants
```

每个 analytical op 使用 roofline 模型:
```
compute_ms = flops / work_split / (peak_flops × flop_efficiency) × 1000
mem_ms     = bytes / work_split / (mem_bw × mem_bw_efficiency) × 1000
op_ms      = max(compute_ms, mem_ms)
```

通信 op（FSDP all-gather / SP all-to-all / TP all-reduce）走
`PerfDatabase.query_nccl()` 经验查询。

Constant ops（VAE encode/decode、Text Encoder、Image Encoder）目前为占位值，
待实测数据填入。

## JSON 导出格式

```json
[
  {
    "config": { "system": "...", "model": "...", "frames": 81, ... },
    "result": {
      "total_ms": 138312.9,
      "per_step_ms": 1728.91,
      "step_breakdown_ms": { "self_attn_3d": 1226.17, "ffn": 159.70, ... },
      "constants_ms": { "vae_encode": 0, "vae_decode": 0, ... },
      "comm_breakdown_ms": { ... },
      "pp_boundary_ms": 0,
      "frames_per_gpu_per_s": 0.0732
    },
    "trace": [ { "op_name": "...", "final_ms": ..., ... }, ... ]
  }
]
```

## Python API

```python
from tools.breakdown_core import WanRunConfig, WanRun
from tools.wan_breakdown.analyze import _build_and_simulate

cfg = WanRunConfig(
    system="h100_sxm",
    model="Wan-AI/Wan2.2-I2V-A14B",
    frames=81, height=720, width=1280,
    sample_steps=40, cfg_factor=2,
    num_gpus=1,         # 默认单卡
    fsdp=1, sp=1,       # 自动配置
)
run = _build_and_simulate(cfg)
print(f"frames/GPU/s = {cfg.frames / (run.result.total_ms / 1000) / cfg.num_gpus:.4f}")
# run.tracer.entries 即 TraceEntry 列表
```
