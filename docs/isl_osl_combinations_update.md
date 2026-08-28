# ✅ ISL/OSL 固定组合扫描 - 修改完成

**修改日期**: 2026-05-07  
**修改文件**: `tools/batch_all_2_with_flosp_breakdown_fix_ols.py`

---

## 📋 修改内容

### 1. 新增固定 ISL/OSL 组合配置

**位置**: 第 193-201 行

```python
# 固定的 ISL/OSL 组合列表
# 格式: [(isl, osl), ...]
ISL_OSL_COMBINATIONS = [
    (4096, 512),    # <4K, 512>
    (8192, 512),    # <8K, 512>
    (32768, 4096),  # <32K, 4K>
    (65536, 4096),  # <64K, 4K>
]
```

### 2. 修改 `build_decode_cmd` 函数签名

**位置**: 第 345 行

```python
# 修改前:
def build_decode_cmd(gpu, model_path, tp, dp, ep, quant, isl, bs, json_path, db_mode, ...)

# 修改后:
def build_decode_cmd(gpu, model_path, tp, dp, ep, quant, isl, osl, bs, json_path, db_mode, ...)
```

**命令构建**:
```python
# 修改前: 使用全局 DECODE_OSL
"--isl", str(isl), "--osl", str(DECODE_OSL),

# 修改后: 使用任务自带的 osl
"--isl", str(isl), "--osl", str(osl),
```

### 3. 修改任务生成逻辑

**位置**: `generate_sweep_tasks` 函数 (第 641-704 行)

```python
# 如果指定了 --isl，使用固定 ISL/OSL 组合中匹配的 ISL
if args.isl:
    # 用户指定了 ISL，只使用组合中匹配的
    isls_osls = [(isl, osl) for isl, osl in ISL_OSL_COMBINATIONS if isl in args.isl]
else:
    # 使用模型定制的 ISL 列表，从固定组合中筛选
    model_isls = space["isls"]
    isls_osls = [(isl, osl) for isl, osl in ISL_OSL_COMBINATIONS if isl in model_isls]

# 如果没有匹配的组合，使用所有固定组合
if not isls_osls:
    isls_osls = list(ISL_OSL_COMBINATIONS)
```

**任务字典新增 `osl` 字段**:
```python
tasks.append({
    ...
    "isl": isl,
    "osl": osl,  # 新增 OSL 字段
    "batch_size": bs,
})
```

### 4. 更新 Excel 表头

**位置**: 第 741-748 行

```python
# 修改前:
ALL_HEADERS = [
    "Phase", "Model", "GPU", "TP", "DP", "EP", "Parallel", "Quant",
    "ISL", "Batch Size", "Global BS", "Num GPUs",
    ...
]

# 修改后:
ALL_HEADERS = [
    "Phase", "Model", "GPU", "TP", "DP", "EP", "Parallel", "Quant",
    "ISL", "OSL", "Batch Size", "Global BS", "Num GPUs",  # 新增 OSL 列
    ...
]
```

### 5. 更新 Worker 执行逻辑

**位置**: 第 1047-1058 行

```python
# decode 需要传 osl，prefill 不需要
if task["phase"] == "decode":
    cmd = builder(task["gpu"], task["model_path"],
                  task["tp"], task["dp"], task["ep"],
                  task["quant"], task["isl"], task.get("osl", 512), task["batch_size"], json_path,
                  args.db_mode, args.flops_mode)
else:
    cmd = builder(task["gpu"], task["model_path"],
                  task["tp"], task["dp"], task["ep"],
                  task["quant"], task["isl"], task["batch_size"], json_path,
                  args.db_mode, args.flops_mode)
```

### 6. 更新进度显示

**位置**: 第 1135-1141 行

```python
# 修改前:
print(f"  [{done_count:>5d}/{pending_total} {pct:5.1f}%] {tag}  "
      f"ISL={task['isl']:>6} BS={task['batch_size']:>4}  "
      ...)

# 修改后:
osl_val = task.get('osl', 0)
print(f"  [{done_count:>5d}/{pending_total} {pct:5.1f}%] {tag}  "
      f"ISL={task['isl']:>6} OSL={osl_val:>6} BS={task['batch_size']:>4}  "
      ...)
```

---

## 🎯 使用示例

### 基本用法

```bash
cd token-simulation

# 使用默认固定 ISL/OSL 组合
python3 tools/batch_all_2_with_flosp_breakdown_fix_ols.py \
    --gpu h20 \
    --model DeepSeek-V3 \
    --num-gpus 8 \
    --quant fp8 \
    --phase decode \
    --workers 4

# 指定特定 ISL（会从固定组合中筛选）
python3 tools/batch_all_2_with_flosp_breakdown_fix_ols.py \
    --gpu h20 \
    --model DeepSeek-V3 \
    --isl 4096 8192 \
    --num-gpus 8 \
    --quant fp8 \
    --phase decode

# Dry-run 查看生成的命令
python3 tools/batch_all_2_with_flosp_breakdown_fix_ols.py \
    --dry-run \
    --gpu h20 \
    --model DeepSeek-V3 \
    --num-gpus 8 \
    --quant fp8 \
    --phase decode
```

### 生成的命令示例

```bash
# ISL=4096, OSL=512
python3 -m tools.decode_breakdown.analyze \
    --system h20 \
    --model deepseek-ai/DeepSeek-V3 \
    --tp 1 --dp 8 --ep 8 \
    --quant fp8 \
    --db-mode sol \
    --isl 4096 \
    --osl 512 \
    --batch-size 32 \
    --wordy \
    --flops-break-down \
    --json /tmp/test.json

# ISL=32768, OSL=4096
python3 -m tools.decode_breakdown.analyze \
    --system h20 \
    --model deepseek-ai/DeepSeek-V3 \
    --tp 1 --dp 8 --ep 8 \
    --quant fp8 \
    --db-mode sol \
    --isl 32768 \
    --osl 4096 \
    --batch-size 32 \
    --wordy \
    --flops-break-down \
    --json /tmp/test.json
```

---

## 📊 输出 Excel 格式

| Phase | Model | GPU | TP | DP | EP | ... | ISL | **OSL** | Batch Size | ... |
|-------|-------|-----|----|----|----|-----|-----|---------|------------|-----|
| decode | DeepSeek-V3 | h20 | 1 | 8 | 8 | ... | 4096 | **512** | 32 | ... |
| decode | DeepSeek-V3 | h20 | 1 | 8 | 8 | ... | 8192 | **512** | 32 | ... |
| decode | DeepSeek-V3 | h20 | 1 | 8 | 8 | ... | 32768 | **4096** | 32 | ... |
| decode | DeepSeek-V3 | h20 | 1 | 8 | 8 | ... | 65536 | **4096** | 32 | ... |

**新增列**: `OSL` (第 10 列)

---

## ✅ 验证测试

### Dry-run 输出

```
  ISL/OSL 组合: [(4096, 512), (8192, 512), (32768, 4096), (65536, 4096)]
  
  [1] ... --isl 4096 --osl 512 --batch-size 1 ...
  [2] ... --isl 4096 --osl 512 --batch-size 4 ...
  ...
  [10] ... --isl 8192 --osl 512 --batch-size 1 ...
  ...
  [20] ... --isl 32768 --osl 4096 --batch-size 1 ...
  ...
  [30] ... --isl 65536 --osl 4096 --batch-size 1 ...
```

### 任务数量计算

以 DeepSeek-V3 为例：
- **ISL/OSL 组合**: 4 个 (4096/512, 8192/512, 32768/4096, 65536/4096)
- **并行配置**: 4 个 (TP1DP8, TP2DP4, TP4DP2, TP8DP1)
- **Batch Size**: 9 个 (1, 4, 16, 64, 128, 256, 512, 768, 1024)
- **量化**: 1 个 (fp8)
- **GPU**: 1 个 (h20)

**总任务数**: 4 × 4 × 9 × 1 × 1 = **144 个任务**

---

## 🔧 如何修改固定组合

如果需要修改 ISL/OSL 组合，编辑文件第 197-201 行：

```python
ISL_OSL_COMBINATIONS = [
    (4096, 512),    # 修改这里
    (8192, 512),    # 修改这里
    (32768, 4096),  # 修改这里
    (65536, 4096),  # 修改这里
    # 可以添加更多组合
    (16384, 1024),  # 新增组合
]
```

---

## 📝 修改总结

| 修改项 | 状态 | 说明 |
|--------|------|------|
| 固定 ISL/OSL 组合配置 | ✅ | 4 个组合 |
| `build_decode_cmd` 函数 | ✅ | 新增 `osl` 参数 |
| 任务生成逻辑 | ✅ | 遍历 ISL/OSL 组合 |
| Excel 表头 | ✅ | 新增 OSL 列 |
| Worker 执行 | ✅ | 传递 osl 参数 |
| 进度显示 | ✅ | 显示 ISL 和 OSL |
| Dry-run 测试 | ✅ | 命令正确生成 |

---

**修改完成时间**: 2026-05-07 17:34  
**测试状态**: ✅ Dry-run 验证通过  
**下一步**: 可以运行实际仿真测试
