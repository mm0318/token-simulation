# vl_breakdown

VL（视觉语言）延时 / 算子级拆解分析工具。

将 Vision Tower 的解析式 roofline 仿真（`src/aiconfigurator/sdk/vision.py`）和
LLM agg 模式仿真（`src/aiconfigurator/sdk/inference_session`）在**同一个
tracer** 下运行，报告展示 vision + LLM 算子的完整耗时拆解和占比。

**黄金指标**: `tokens/GPU/s` + `total_ms`，含 vision vs LLM 拆分。

> **Agent 调用约定**
>
> 1. **固定 `--batch-size 1`**（默认值，不需要显式传）。Vision Tower O(n²)
>    attention 导致 batch>1 时 tokens/GPU/s 急剧下降，不反映真实 serving 性能。
>
> 2. **`--num-gpus` 从 1 开始递增**。单卡效率最高（tokens/GPU/s 最大）；多卡
>    只在单卡放不下（OOM）时才需要。策略：
>    - 先跑 `--num-gpus 1`（默认，不需要传）
>    - 如果报 OOM 或 TP 不整除 num_heads 错误，改 `--num-gpus 2`
>    - 仍然失败则 `--num-gpus 4`、`--num-gpus 8`，依次倍增
>    - **不要一上来就用机器的全部 GPU 数**（如 b200_sxm 8 卡），除非模型确实
>      需要那么多卡才能装下。单卡推理 × 8 份副本 = 最大总吞吐。

## 快速开始

```bash
# 基础用法:单卡
python -m tools.vl_breakdown.analyze \
    --system b200_sxm b300_sxm mi355x mi308x h200_sxm h100_sxm h20 mi355x gb300 gb200 h200_sxm \
    --model Qwen/Qwen2.5-VL-72B-Instruct \
    --image-size 1024 1024 --num-images 1 \
    --isl 1024 --osl 256 --batch-size 1 \
    --num-gpus 1 \
    --report results/vl_72b_1gpu.md
```

```bash
# 多卡(推荐写法):--num-gpus 自动设 LLM TP 和 Vision TP
python -m tools.vl_breakdown.analyze \
    --system h100_sxm \
    --model Qwen/Qwen2.5-VL-7B-Instruct \
    --image-size 1024 1024 --num-images 1 \
    --isl 1024 --osl 256 \
    --num-gpus 4 \
    --report vl_4gpu.md
```

```bash
# 8 卡(72B 大模型)
python -m tools.vl_breakdown.analyze \
    --system h100_sxm \
    --model Qwen/Qwen2.5-VL-72B-Instruct \
    --image-size 1024 1024 --num-images 1 \
    --isl 1024 --osl 256 \
    --num-gpus 8 \
    --report vl_72b_8gpu.md
```

```bash
# 精细控制:LLM TP 和 Vision TP 分开指定
python -m tools.vl_breakdown.analyze \
    --system h100_sxm \
    --model Qwen/Qwen2.5-VL-7B-Instruct \
    --image-size 1024 1024 --num-images 1 \
    --isl 1024 --osl 256 \
    --tp 2 --vision-tp 4 \
    --report vl_tp2_vtp4.md
```

```bash
# --num-gpus + --tp override:vision-tp 用 num-gpus,LLM tp 用显式值
python -m tools.vl_breakdown.analyze \
    --system h100_sxm \
    --model Qwen/Qwen2.5-VL-7B-Instruct \
    --image-size 1024 1024 --num-images 1 \
    --isl 1024 --osl 256 \
    --num-gpus 4 --tp 2 \
    --report vl_override.md
```

```bash
# 多 ISL 扫描
python -m tools.vl_breakdown.analyze \
    --system a100_sxm \
    --model Qwen/Qwen2.5-VL-7B-Instruct \
    --image-size 1024 1024 --num-images 1 \
    --isl 512 1024 2048 \
    --osl 256 \
    --report vl_isl_sweep.md
```

```bash
# 多数据库模式对比(hybrid vs sol)
python -m tools.vl_breakdown.analyze \
    --system a100_sxm \
    --model Qwen/Qwen2.5-VL-7B-Instruct \
    --image-size 1024 1024 --num-images 1 \
    --isl 1024 --osl 256 \
    --db-mode hybrid sol \
    --report vl_dbmode.md
```

```bash
# 多卡型对比
python -m tools.vl_breakdown.analyze \
    --system a100_sxm h100_sxm \
    --model Qwen/Qwen2.5-VL-7B-Instruct \
    --image-size 1024 1024 --num-images 1 \
    --isl 1024 --osl 256 \
    --report vl_compare.md
```

```bash
# 逐算子推导 + JSON 导出
python -m tools.vl_breakdown.analyze \
    --system a100_sxm \
    --model Qwen/Qwen2.5-VL-7B-Instruct \
    --image-size 1024 1024 --num-images 1 \
    --isl 1024 --osl 256 \
    --show-per-op --top-k 5 \
    --report vl_breakdown.md \
    --json vl_data.json
```

```bash
# 不同量化预设
python -m tools.vl_breakdown.analyze \
    --system a100_sxm \
    --model Qwen/Qwen2.5-VL-7B-Instruct \
    --image-size 1024 1024 --num-images 1 \
    --isl 1024 --osl 256 \
    --quant nvfp4 \
    --report vl_nvfp4.md
```

> 默认 `--backend sglang`、`--quant fp8`、`--db-mode empirical`。Vision Tower
> 始终走 float16 analytical roofline，量化仅影响 LLM 侧。

## 多卡配置最佳实践

**核心原则：用最少的卡跑通 = 最高 tokens/GPU/s。** 多卡 TP 会引入 AllReduce
通信，单卡效率随 TP 增大而下降。只有当单卡放不下模型时才需要多卡。

**推荐策略（Agent 必须遵循）**：
1. 先不传 `--num-gpus`（默认单卡）
2. 如果报 OOM / num_heads 不整除，改 `--num-gpus 2`
3. 仍然失败则 `--num-gpus 4` → `8`，依次倍增
4. 找到能跑通的最小 GPU 数即为最优配置

以 `b200_sxm`（8 卡机器）为例:

| 模型 | 最优配置 | tokens/GPU/s | 说明 |
|---|---|---|---|
| 7B | `--num-gpus 1`（不传） | ~5400 | 单卡放得下，8 份副本 = 最大总吞吐 |
| 72B | `--num-gpus 8` | ~500 | 单卡放不下，必须 8 卡 TP |

7B 用 1 卡的 tokens/GPU/s 是 72B 用 8 卡的 **10 倍以上**，原因：
- 72B 有 80 层（7B 仅 28 层），每层都要算 + 通信
- TP=8 每层两次 AllReduce，通信代价远大于 TP=1
- tokens/GPU/s 还要除以 GPU 数（分母 8 vs 1）

`--num-gpus` 等价于 `--tp N --vision-tp N`。需要精细控制时再用
`--tp / --pp / --dp / --ep / --vision-tp / --vision-fsdp`。

| 场景 | 推荐命令 | 说明 |
|---|---|---|
| 能单卡放下 | 不传（默认 1） | 最高效率 |
| 单卡 OOM | `--num-gpus 2` | 最小可用卡数 |
| 大模型 72B+ | `--num-gpus 8` | 按需增加到能跑通为止 |
| MoE 模型 | `--tp 1 --ep 8 --moe-tp 1` | MoE 走 EP 更高效 |

`--num-gpus` 的覆盖规则:
- `--num-gpus 4` → `tp=4, vision_tp=4`
- `--num-gpus 4 --tp 2` → `tp=2`（显式覆盖），`vision_tp=4`（来自 num-gpus）
- `--tp 2 --vision-tp 2` → 不经过 num-gpus，直接使用

## 多卡并行效果参考（单卡效率递减）

以 `h100_sxm` + `Qwen2.5-VL-7B-Instruct` (1024×1024, ISL=1024, OSL=256, BS=1) 为例:

| 并行配置 | GPU 数 | total_ms | vision_ms | llm_ms | tokens/GPU/s |
|---|---|---|---|---|---|
| `--num-gpus 1` | 1 | 47.2 | 21.20 | 26.04 | **5419** |
| `--num-gpus 2` | 2 | 30.6 | 13.35 | 17.21 | **4189** (−23%) |
| `--num-gpus 4` | 4 | 21.3 | 8.94 | 12.37 | **3004** (−45%) |
| `--tp 2 --pp 2 --vision-tp 2` | 4 | 30.9 | 13.35 | 17.56 | **2071** (−62%) |

观察:
- **GPU 越多，单卡效率越低** — tokens/GPU/s 从 5419 降到 3004（4 卡时已损失 45%）
- **PP 更差** — 延迟不降（流水线 bubble），tokens/GPU/s 直接减半
- **结论**:如果模型单卡放得下，**不加卡就是最优解**。8 卡机跑 7B，最优策略是
  单卡 × 8 份副本（总吞吐 5419×8 = 43352），而不是 8 卡 TP 一个实例

## 报告包含什么

1. **执行总结** —— 多配置对比表:系统、ISL、模式、total_ms、vision_ms、
   llm_ms、**tokens/GPU/s**。

2. **配置** —— 完整输入:模型、系统、图像尺寸、图像数、ISL/OSL/BS、
   LLM 并行（TP/DP/EP/PP）、Vision 并行（TP/FSDP）、量化、数据库模式。

3. **端到端指标** —— **tokens/GPU/s**（黄金指标）、**total_ms**、vision_ms、
   llm_ms、Vision 占比、LLM 占比。

4. **Vision vs LLM 阶段拆分** —— ASCII 条形图直观展示 vision 和 LLM 耗时占比:
   ```
   Vision [██████████████████                      ] 21.2 ms (44.9%)
   LLM    [██████████████████████                  ] 26.0 ms (55.1%)
   Total  ────────────────────────────────────────  47.2 ms
   ```

5. **大类耗时** —— 按组件聚合（Vision 和 LLM 混合排列）:
   - Vision 侧:Patch Embed / Self-Attention / FFN / Norm / Merger / Comm (TP/FSDP)
   - LLM 侧:Attention / MoE Compute / MoE AlltoAll / Comm (TP) / Other / Logits
   
   每行展示延迟、占比、说明。底部汇总 Vision 合计 vs LLM 合计。

6. **逐算子推导**（`--show-per-op`）—— Vision 和 LLM 算子混合，按延迟降序:
   - Vision ops:analytical roofline 的 inputs / intermediates / formula
   - LLM ops:PerfDatabase query 的 inputs / intermediates（与 prefill_breakdown 一致）

7. **硬件常量** —— 本次仿真用到的所有硬件常量。

## CLI 参数

| Flag | 默认 | 用途 |
|---|---|---|
| `--system` | （必填） | 一个或多个系统 YAML |
| `--model` | （必填） | VL 模型 HF 路径 |
| `--image-size` | `1024 1024` | 输入图像尺寸 (H W) |
| `--num-images` | `1` | 输入图像数 |
| `--isl` | `[1024]` | 一个或多个文本 ISL（多值扫描） |
| `--osl` | `256` | 输出序列长度 |
| `--batch-size` | `1` | Batch size（**固定 1**，见上方说明） |
| **`--num-gpus`** | `None` | **便捷参数:同时设 `--tp` 和 `--vision-tp`** |
| `--tp` | `1` | LLM Tensor Parallelism（显式指定时覆盖 `--num-gpus`） |
| `--pp` | `1` | LLM Pipeline Parallelism |
| `--dp` | `1` | LLM Data Parallelism |
| `--ep` | `1` | LLM Expert Parallelism |
| `--moe-tp` | `1` | MoE TP |
| `--vision-tp` | `1` | Vision Tower TP（显式指定时覆盖 `--num-gpus`） |
| `--vision-fsdp` | `1` | Vision Tower FSDP |
| `--quant` | `fp8` | 量化预设（`nvfp4` / `fp8` / `fp8_block` / `float16`） |
| `--db-mode` | `[empirical]` | 一个或多个 `silicon` / `hybrid` / `empirical` / `sol` |
| `--backend` | `sglang` | LLM backend（`sglang` / `trtllm` / `vllm`） |
| `--show-per-op` | OFF | 输出逐算子推导段 |
| `--top-k` | `0`（全部） | 只展示 Top-K 贵算子 |
| `--report` | stdout | Markdown 输出路径 |
| `--json` | `None` | JSON 导出路径 |

## 联合 Tracer 架构

VL 工具的核心设计:一个 `PerfTracer` 实例贯穿 Vision + LLM 两个阶段:

```python
tracer = PerfTracer()

# ① Vision 阶段:simulate_vision() 在 tracer 上下文中发射 analytical trace
vision_result = simulate_vision(vision_model, system, tracer=tracer)

# ② LLM agg 阶段:effective_isl = text_isl + visual_tokens
effective_isl = isl + vision_result.llm_tokens
with perf_trace.trace(tracer, databases=[db]):
    summary = session.run_static(runtime_config=rc, mode="static_ctx")
```

两阶段的 trace entries 累积在同一个 tracer 中，报告能同时看到 vision
和 LLM 算子的比例关系。

**tokens/GPU/s 计算**:
```
num_gpus = tp × pp × dp          # LLM 侧总 GPU 数
total_tokens = batch_size × osl
total_s = (vision_ms + llm_ms) / 1000
tokens_per_gpu_per_s = total_tokens / total_s / num_gpus
```

## 为什么固定 batch=1

Vision Tower 把 batch 内所有图像的 patch 拼成一条大序列做 self-attention，
代价是 O(num_tokens²)，其中 num_tokens = batch × patches_per_image。

以 `b200_sxm` + `Qwen2.5-VL-7B-Instruct` TP=2 为例:

| batch | total_ms | vision_ms | tokens/GPU/s |
|---|---|---|---|
| 1 | 20.0 | 6.2 | **6401** |
| 4 | 170.7 | 48.3 | **2999** |
| 16 | 2,544 | 590 | **805** |
| 64 | 56,811 | 8,713 | **144** |
| 128 | 295,422 | 34,366 | **56** |

batch 增大时 vision attention 呈 O(n²) 增长，tokens/GPU/s 急剧下降。这不是
真实 serving 的行为（serving 中 vision tower 按请求独立处理），因此本工具
**固定 batch=1 评估单请求延迟**。

## 扫描维度

支持三重扫描（组合展开）:

| 维度 | CLI | 示例 |
|---|---|---|
| ISL | `--isl 512 1024 2048` | 文本长度扫描 |
| 数据库模式 | `--db-mode hybrid sol` | 不同仿真策略对比 |
| 系统 | `--system a100_sxm h100_sxm` | 多卡型对比 |

每个 `(system, db_mode, isl)` 组合生成一份完整拆解，串接到同一个 Markdown 里，
顶部有统一的执行总结对比表。

## JSON 导出格式

```json
[
  {
    "config": {
      "system": "a100_sxm",
      "model": "Qwen/Qwen2.5-VL-7B-Instruct",
      "image_size": [1024, 1024],
      "isl": 1024, "osl": 256, "batch_size": 1, ...
    },
    "result": {
      "vision_ms": 21.2,
      "llm_ms": 26.0,
      "total_ms": 47.2,
      "tokens_per_gpu_per_s": 5419.3,
      "visual_tokens_for_llm": 1332
    },
    "trace": [ { "op_name": "...", "final_ms": ..., ... }, ... ]
  }
]
```

## Python API

```python
from tools.breakdown_core import VLRunConfig, VLRun
from tools.vl_breakdown.analyze import _build_and_simulate

cfg = VLRunConfig(
    system="a100_sxm",
    model="Qwen/Qwen2.5-VL-7B-Instruct",
    image_size=(1024, 1024), num_images=1,
    isl=1024, osl=256, batch_size=1,       # 固定 batch=1
    quant="fp8", db_mode="hybrid",
)
run = _build_and_simulate(cfg)
print(f"tokens/GPU/s = {1 * 256 / (run.total_ms / 1000):.1f}")
print(f"vision: {run.vision_ms:.1f} ms ({run.vision_ms/run.total_ms*100:.1f}%)")
print(f"LLM:    {run.llm_ms:.1f} ms ({run.llm_ms/run.total_ms*100:.1f}%)")
# run.tracer.entries 包含 vision + LLM 全部 trace entries
```
