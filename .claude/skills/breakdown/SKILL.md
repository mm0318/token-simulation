---
name: breakdown
description: Run breakdown analysis tools (decode/prefill/vl/wan) across systems, generate reports, and record results to results/run.md
argument-hint: <tool> <model> [options]
---

# Breakdown 分析工具

运行 breakdown 工具并将结果记录到 `results/run.md`。

## 用户输入

$ARGUMENTS

## 工具类型

四种 breakdown 工具，对应不同模型类型:

| 工具 | 命令 | 黄金指标 | 适用模型 |
|---|---|---|---|
| **vl** | `python -m tools.vl_breakdown.analyze` | tokens/GPU/s + total_ms | 视觉语言模型 (Qwen-VL 等) |
| **decode** | `python -m tools.decode_breakdown.analyze` | tokens/GPU/s | LLM decode 阶段 |
| **prefill** | `python -m tools.prefill_breakdown.analyze` | tokens/GPU/s | LLM prefill 阶段 |
| **wan** | `python -m tools.wan_breakdown.analyze` | frames/GPU/s | 视频生成模型 (WAN DiT) |

## 执行流程

1. **解析用户意图**: 从 `$ARGUMENTS` 中识别工具类型、模型、系统列表等参数
2. **读取现有结果**: 读取 `results/run.md` 了解已有数据，避免重复
3. **构造命令**: 按以下约定构造命令
4. **运行**: 执行命令，报告输出到 `results/` 目录
5. **更新 run.md**: 将命令 + 结果摘要表（从报告的执行总结中提取）追加到 `results/run.md` 对应章节
6. **汇报**: 向用户展示结果摘要

## 统一约定

- 系统列表（除非用户指定）: `a100_sxm ascend_950pr b200_sxm b300_sxm b60 gb200 gb300 h100_sxm h800_sxm h20 h20_96gb h200_sxm l20 l40s mi308x mi355x ppu_zw610 ppu_zw810 ppu_zw810e rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 vera_rubin`
- `--db-mode empirical`（VL/decode/prefill 默认，不需要显式传）
- 报告输出到 `results/` 目录，命名格式: `{tool}_{model_short}_{config}.md`

### VL 专属约定

- **固定 `--batch-size 1`**（默认值，不需要传）
- **`--num-gpus` 从 1 开始**，OOM 再递增到 2、4、8
- 单卡效率最高，不要一上来就用机器全部 GPU
- 详见 `tools/vl_breakdown/README.md` 的 Agent 调用约定

### WAN 专属约定

- 必须指定 `--frames`、`--height`、`--width`、`--sample-steps`
- **`--num-gpus` 从 1 开始**，OOM 再递增（自动设 FSDP，不需要手动配 SP/FSDP）
- 单卡效率最高，不要一上来就用机器全部 GPU
- 详见 `tools/wan_breakdown/README.md`

## 结果记录格式

更新 `results/run.md` 时，每个运行记录包含:

1. 子标题（模型 + 配置描述）
2. 完整复现命令（```bash 代码块）
3. 结果摘要表（从报告的"执行总结"中提取）
4. 详细报告链接

示例:

```markdown
### 1.1 Qwen2.5-VL-72B-Instruct (单卡)

\```bash
python -m tools.vl_breakdown.analyze \
    --system b200_sxm b300_sxm ... \
    --model Qwen/Qwen2.5-VL-72B-Instruct \
    --report results/vl_72b_1gpu.md
\```

| 系统 | total_ms | vision_ms | llm_ms | tokens/GPU/s |
|---|---|---|---|---|
| b200_sxm | 115.6 | 9.4 | 106.3 | **2213.8** |
| ... | ... | ... | ... | ... |

详细报告: [results/vl_72b_1gpu.md](vl_72b_1gpu.md)
```

## 常见用法示例

- `/breakdown vl Qwen/Qwen2.5-VL-72B-Instruct` — 跑 VL 72B 单卡全系统对比
- `/breakdown vl Qwen/Qwen2.5-VL-7B-Instruct --num-gpus 2` — 跑 VL 7B 双卡
- `/breakdown decode Qwen/Qwen3.5-397B-A17B --tp 1 --dp 8 --ep 8` — 跑 decode MoE 模型
- `/breakdown prefill Qwen/Qwen3.5-397B-A17B --isl 4096` — 跑 prefill 指定 ISL
- `/breakdown wan Wan-AI/Wan2.2-I2V-A14B --frames 81` — 跑 WAN 视频生成（默认单卡）
