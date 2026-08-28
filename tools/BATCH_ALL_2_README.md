# batch_all_2.py 使用说明

## 功能概述

批量参数扫描脚本 v2，在 `batch_all_1.py` 基础上增加了**统一 db-mode** 功能。

### 核心增强

**用户可以统一指定 prefill 和 decode 使用相同的 db-mode（SOL 或 EMPIRICAL），不能混用。**

- `batch_all_1.py`: prefill 固定使用 EMPIRICAL，decode 固定使用 SOL
- `batch_all_2.py`: 用户可以通过 `--db-mode` 参数统一指定两者使用 SOL 或 EMPIRICAL

## 使用方法

### 基本用法

```bash
cd token-simulation

# 默认使用 SOL 模式（prefill 和 decode 都是 SOL）
python3 tools/batch_all_2.py

# 使用 EMPIRICAL 模式（prefill 和 decode 都是 EMPIRICAL）
python3 tools/batch_all_2.py --db-mode empirical

# 仅 decode 阶段，使用 SOL 模式
python3 tools/batch_all_2.py --phase decode --db-mode sol

# 仅 prefill 阶段，使用 EMPIRICAL 模式
python3 tools/batch_all_2.py --phase prefill --db-mode empirical
```

### 完整参数

```bash
python3 tools/batch_all_2.py \
    --db-mode sol|empirical \          # 统一设置 prefill 和 decode 的 db-mode（默认 sol）
    --phase decode|prefill|all \       # 运行阶段（默认 all）
    --gpu h20 gb200 \                  # 指定 GPU
    --model DeepSeek-V3 Qwen3-32B \    # 指定模型
    --quant fp8 nvfp4 \                # 指定量化
    --isl 4096 32768 \                 # 指定 ISL
    --batch-size 1 16 64 \             # 指定 batch size
    --workers 32 \                     # 并发数（默认 32）
    --output results/custom.xlsx \     # 输出文件路径
    --dry-run \                        # 仅打印命令不执行
    --resume                           # 续跑模式
```

## 与 batch_all_1.py 的对比

| 特性 | batch_all_1.py | batch_all_2.py |
|------|----------------|----------------|
| prefill db-mode | 固定 EMPIRICAL | 可配置（--db-mode） |
| decode db-mode | 固定 SOL | 可配置（--db-mode） |
| 能否混用模式 | ✅ 自动混用 | ❌ 必须统一 |
| --wordy 支持 | ✅ | ✅ |
| 延迟拆解 JSON | ✅ | ✅ |
| 硬件精度过滤 | ✅ | ✅ |
| 卡数限制 | ✅ | ✅ |

## 使用场景

### 场景 1：纯 SOL 模式分析

当你想比较所有 GPU 在理论峰值下的表现：

```bash
python3 tools/batch_all_2.py \
    --db-mode sol \
    --gpu h20 gb200 gb300 \
    --model Qwen3-235B \
    --phase all
```

### 场景 2：纯 EMPIRICAL 模式分析

当你想基于实测数据拟合的表现：

```bash
python3 tools/batch_all_2.py \
    --db-mode empirical \
    --gpu h20 h200 b200 \
    --model DeepSeek-V3 \
    --phase all
```

### 场景 3：对比 SOL vs EMPIRICAL

运行两次，对比差异：

```bash
# SOL 模式
python3 tools/batch_all_2.py \
    --db-mode sol \
    --output results/sol_mode.xlsx \
    --model Qwen3-32B --gpu h20

# EMPIRICAL 模式
python3 tools/batch_all_2.py \
    --db-mode empirical \
    --output results/empirical_mode.xlsx \
    --model Qwen3-32B --gpu h20
```

## 输出文件

**默认输出**：`results/batch_sweep_results_wordy_v2.xlsx`

**包含 4 个 Sheet**：
1. **All Results**: 所有任务结果（包含分解列 JSON）
2. **Decode Summary**: Decode 阶段汇总
3. **Prefill Summary**: Prefill 阶段汇总
4. **模型分页**: 按模型分别展示

## 启动摘要示例

```
======================================================================
  批量参数扫描（增强版：--wordy 延迟拆解）  2026-04-29 00:01:09
======================================================================

[INFO] GPU 精度支持映射:
  h20                 : float16, fp8
  gb200               : float16, fp8, nvfp4
  ...

  阶段:  all
  DB模式: SOL (prefill 和 decode 统一)
  模型:  ['Qwen3-32B'] (1个)
  GPU:   1 种
  量化:  ['fp8', 'nvfp4']
  ISL:   [1024, 4096, 8192, 16384, 32768]
  BS:    [1, 4, 16, 64]
  卡数:  [1, 2, 4]
  并行:  ['g1_tp1dp1', 'g2_tp1dp2', 'g4_tp1dp4', 'g4_tp2dp2', 'g4_tp4dp1']
  总任务: 120
  并发:  32 workers
  输出:  results/batch_sweep_results_wordy_v2.xlsx
======================================================================
```

## Dry Run 验证

使用 `--dry-run` 验证命令是否正确：

```bash
python3 tools/batch_all_2.py \
    --model Qwen3-32B \
    --gpu h20 \
    --phase decode \
    --db-mode sol \
    --dry-run
```

输出示例：

```
[DRY RUN] 打印前 10 个命令:

  [1] python3 -m tools.decode_breakdown.analyze --system h20 --model Qwen/Qwen3-32B-FP8 \
      --tp 1 --dp 1 --ep 1 --quant fp8 --db-mode sol \
      --isl 1024 --osl 200 --batch-size 1 --wordy --json /tmp/test.json
  
  [2] python3 -m tools.decode_breakdown.analyze --system h20 --model Qwen/Qwen3-32B-FP8 \
      --tp 1 --dp 1 --ep 1 --quant fp8 --db-mode sol \
      --isl 1024 --osl 200 --batch-size 4 --wordy --json /tmp/test.json
  
  ... 共 60 个任务
```

注意命令中的 `--db-mode sol` 参数。

## 注意事项

1. **统一模式约束**：prefill 和 decode 必须使用相同的 db-mode，不能一个用 SOL 一个用 EMPIRICAL
2. **默认值**：如果不指定 `--db-mode`，默认使用 `sol`
3. **输出文件**：默认输出到 `results/batch_sweep_results_wordy_v2.xlsx`（与 v1 区分）
4. **兼容性**：其他所有参数和逻辑与 `batch_all_1.py` 完全一致

## 技术实现

```python
# 全局变量（运行时设置）
DECODE_DB_MODE = None
PREFILL_DB_MODE = None

def main():
    # 解析参数
    args = parser.parse_args()
    
    # 统一设置 prefill 和 decode 的 db-mode
    global DECODE_DB_MODE, PREFILL_DB_MODE
    DECODE_DB_MODE = args.db_mode
    PREFILL_DB_MODE = args.db_mode
    
    # 传递 db_mode 到命令构建函数
    builder = build_decode_cmd if task["phase"] == "decode" else build_prefill_cmd
    cmd = builder(..., args.db_mode)
```

## 常见问题

### Q1: 为什么不能 prefill 用 SOL，decode 用 EMPIRICAL？

**A**: 这是设计决策，确保对比的一致性。如果需要混用，请使用 `batch_all_1.py`。

### Q2: 默认模式是什么？

**A**: 默认使用 `sol` 模式（理论峰值分析）。

### Q3: 如何续跑？

**A**: 使用 `--resume` 参数，自动跳过已完成的任务。

### Q4: 输出文件能自定义吗？

**A**: 可以，使用 `--output results/my_results.xlsx`。
