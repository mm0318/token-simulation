# batch_all_1.py 使用说明

## 功能特性

`batch_all_1.py` 是 `batch_all.py` 的增强版本，新增以下功能：

1. **--wordy 参数**：所有执行命令自动添加 `--wordy`，输出详细延迟拆解
2. **延迟拆解解析**：自动解析 stdout 中的组件级延迟分解表格
3. **分解列（JSON）**：在 Excel 结果中新增"分解 (JSON)"列，包含结构化的延迟拆解数据

## 延迟拆解数据格式

每个任务的"分解"列包含 JSON 格式的数组，每个组件包含：

```json
[
  {
    "component": "Full Attn Compute",
    "latency_ms": 10.197,
    "percentage": 29.1,
    "description": "generation_attention (query_wideep_generation_mla, compute): ...\ngeneration_qkv_a_proj_gemm ..."
  },
  {
    "component": "* MoE Compute",
    "latency_ms": 21.006,
    "percentage": 60.0,
    "description": "generation_moe (query_moe, memory): MoE tok=128·topk=8, H=7168, I=2048, E=256/EP=8"
  },
  ...
]
```

## 使用示例

### 基本用法

```bash
cd token-simulation

# 全量扫描（自动添加 --wordy）
python3 tools/batch_all_1.py --model DeepSeek-V3

# 仅测试单个配置
python3 tools/batch_all_1.py --model DeepSeek-V3 --gpu h20 --phase decode --isl 4096 --batch-size 16 --quant fp8

# 使用更多 worker 加速
python3 tools/batch_all_1.py --model DeepSeek-V3 --workers 64
```

### 输出文件

- **Excel**: `results/batch_sweep_results_wordy.xlsx`
- **缓存**: `results/batch_sweep_results_wordy_cache.json`

### Excel 结构

**Sheet 1: All Results**
- 包含所有原始数据 + "分解 (JSON)"列（第 24 列）
- "分解"列包含完整的延迟拆解 JSON 数据

**Sheet 2-3: Decode/Prefill Summary**
- 按 GPU×模型×并行×量化×ISL 分组的最优 BS 汇总

**Sheet 4+: 按模型分页**
- 每个模型单独的详细数据页

## 解析的延迟组件

典型 DeepSeek-V3 decode 任务会解析出 6 个主要组件：

1. **Full Attn Compute** (29.1%) - Attention 计算
2. **Logits + Other** (0.0%) - Embedding 等
3. **\* Elementwise / Norm** (0.0%) - 归一化/激活
4. **\* GEMM** (2.5%) - 矩阵乘法
5. **\* MoE Communication** (8.2%) - MoE AllToAll 通信
6. **\* MoE Compute** (60.0%) - MoE 专家计算

## 数据分析示例

```python
import openpyxl
import json

wb = openpyxl.load_workbook('results/batch_sweep_results_wordy.xlsx')
ws = wb['All Results']

# 读取分解列
headers = [cell.value for cell in ws[1]]
breakdown_idx = headers.index('分解 (JSON)')

for row in ws.iter_rows(min_row=2, values=True):
    breakdown_json = row[breakdown_idx]
    if breakdown_json:
        breakdown = json.loads(breakdown_json)
        
        # 分析各组件占比
        for comp in breakdown:
            print(f"{comp['component']}: {comp['percentage']}%")
```

## 注意事项

1. **性能影响**：`--wordy` 会略微增加执行时间（需要生成详细输出）
2. **输出大小**：Excel 文件会更大（因为包含 JSON 数据）
3. **解析精度**：基于 Markdown 表格解析，如果输出格式变化可能需要调整

## 与 batch_all.py 的区别

| 特性 | batch_all.py | batch_all_1.py |
|------|-------------|----------------|
| --wordy | ❌ | ✅ 自动添加 |
| 延迟拆解 | ❌ | ✅ 解析并保存 |
| 分解列 | ❌ | ✅ JSON 格式 |
| 输出文件 | batch_sweep_results.xlsx | batch_sweep_results_wordy.xlsx |
| 执行速度 | 稍快 | 稍慢（+5-10%） |
