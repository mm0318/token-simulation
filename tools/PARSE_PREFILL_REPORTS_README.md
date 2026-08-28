# parse_prefill_reports.py 使用说明

## 功能概述

解析 prefill MD 报告文件并生成 Excel，按照 `batch_all_1.py` 的思路和模式，从 md 报告中提取：

1. **主指标汇总**：TTFT、tok/s/gpu、MFU、vs H20 等关键性能指标
2. **详细指标**：MFU、MBU、comm% 等硬件利用率指标
3. **延迟拆解**：JSON 格式的组件级延迟分解（与 batch_all_1.py 格式一致）

## 支持报告类型

脚本自动检测并支持两种报告格式：

### 1. LLM Prefill 报告
- 文件示例：`llm-prefill-Qwen3-235B-A22B-FP8.md`
- 包含 SOL 和 EMPIRICAL 两种模式
- 多个 ISL（4k/32k/64k）数据
- 详细的延迟拆解表格

### 2. WAN DiT 视频生成报告
- 文件示例：`wan-Wan2.2-I2V-A14B.md`
- Diffusion Transformer 视频生成模型
- 包含：分辨率、帧数、步数、总延迟等指标
- 每步耗时大类汇总

## 使用方法

```bash
cd token-simulation
python3 tools/parse_prefill_reports.py
```

## 配置

编辑脚本顶部的 `REPORT_FILES` 列表来指定要解析的报告：

```python
REPORT_FILES = [
    "results/llm-prefill-Qwen3-235B-A22B-FP8.md",
    "results/llm-prefill-Qwen3.5-397B-A17B.md",
    "results/wan-Wan2.2-I2V-A14B.md",
]
```

## 输出文件

**位置**：`results/prefill_reports_combined.xlsx`

**包含 3 个 Sheet**：

### Sheet 1: 主指标汇总

| 列名 | 说明 | LLM Prefill | WAN DiT |
|------|------|-------------|---------|
| Model | 模型名称 | Qwen/Qwen3-235B-A22B-FP8 | Wan-AI/Wan2.2-I2V-A14B |
| GPU | 显卡型号 | h20, gb200, ... | h20, gb200, ... |
| Mode | 运行模式 | SOL / EMPIRICAL | DiT |
| Parallel | 并行配置 | 1/8/8 (TP/DP/EP) | 81f/40s (帧数/步数) |
| ISL | 输入序列长度 | 4000, 32000, 64000 | 分辨率 (720×1280) |
| BS | Batch Size | 1-64 | 总延迟 (7275.56s) |
| TTFT (ms) | 首 token 延迟 | 4521.8 ms | 每步延迟 (90944.55ms) |
| tok/s/gpu | 每 GPU 吞吐 | 5308 | frames/GPU/s (0.0111) |
| MFU | 计算利用率 | 99.1% | N/A |
| vs H20 | 相对 H20 性能 | 1.00x | 1.00x |

### Sheet 2: 详细指标

包含 MFU、MBU、comm% 等硬件利用率指标（仅 LLM Prefill 报告）

### Sheet 3: 延迟拆解

| 列名 | 说明 | 格式 |
|------|------|------|
| Model | 模型名称 | 字符串 |
| GPU | 显卡型号 | 字符串 |
| Mode | 运行模式 | SOL/EMPIRICAL/DiT |
| ISL | 输入序列长度 | 数字或 N/A |
| BS | Batch Size | 数字或 N/A |
| TTFT (ms) | 延迟 | 毫秒 |
| 分解 (JSON) | 延迟组件拆解 | JSON 数组 |

**JSON 格式示例**：

```json
[
  {
    "component": "Full Attn Compute",
    "latency_ms": 1186.79,
    "percentage": 28.8,
    "description": "context_qkv_gemm (query_gemm, compute): GEMM 24000×9216×4096 (fp8)..."
  },
  {
    "component": "* MoE Compute",
    "latency_ms": 2301.653,
    "percentage": 55.8,
    "description": "context_moe (query_moe, compute): MoE tok=192000·topk=8..."
  }
]
```

## 与 batch_all_1.py 的对应关系

| 特性 | batch_all_1.py | parse_prefill_reports.py |
|------|----------------|--------------------------|
| 数据来源 | 实时执行仿真 | 解析已有 md 报告 |
| --wordy 支持 | 是（自动添加） | 是（从报告提取） |
| 延迟拆解 | 从 stdout 解析 | 从 md 表格解析 |
| Excel 格式 | 相同 | 相同 |
| 分解列 JSON | ✅ | ✅ |
| 多模型支持 | ✅ | ✅ |
| 并行执行 | ✅（ThreadPoolExecutor） | ❌（顺序解析） |

## 数据处理流程

```
MD 报告文件
    ↓
自动检测类型 (LLM Prefill / WAN DiT)
    ↓
提取表格：
  - 紧凑汇总表
  - 详细指标表
  - 延迟拆解表格
    ↓
生成 Excel：
  - Sheet 1: 主指标汇总
  - Sheet 2: 详细指标
  - Sheet 3: 延迟拆解 (JSON)
```

## 注意事项

1. **依赖库**：需要安装 `openpyxl`
   ```bash
   pip3 install openpyxl
   ```

2. **WAN 报告特殊性**：
   - 没有 SOL/EMPIRICAL 模式概念
   - 没有 ISL 概念（使用分辨率替代）
   - 没有 Batch Size 概念（使用帧数/步数替代）
   - 这些字段在 Excel 中标记为 "N/A" 或使用相应替代值

3. **不支持的行**：自动跳过包含"不支持"字样的行（如 ppu_zw610 不支持 fp8）

## 扩展

如需添加新的报告类型解析，可以：

1. 在 `detect_report_type()` 中添加新的检测逻辑
2. 创建新的 `extract_*_tables()` 函数
3. 在 `create_excel()` 中添加对应的 Excel 写入逻辑

## 示例输出

```
================================================================================
Prefill MD 报告解析器
================================================================================

📄 解析: llm-prefill-Qwen3-235B-A22B-FP8.md
   报告类型: llm_prefill
   模型: Qwen/Qwen3-235B-A22B-FP8
   量化: fp8
   紧凑汇总表: 44 行
   详细指标: 38 行
   延迟拆解: 114 个配置

📄 解析: llm-prefill-Qwen3.5-397B-A17B.md
   报告类型: llm_prefill
   模型: Qwen/Qwen3.5-397B-A17B
   量化: fp8
   紧凑汇总表: 44 行
   详细指标: 38 行
   延迟拆解: 114 个配置

📄 解析: wan-Wan2.2-I2V-A14B.md
   报告类型: wan_dit
   模型: Wan-AI/Wan2.2-I2V-A14B
   量化: N/A
   紧凑汇总表: 23 行
   详细指标: 0 行
   延迟拆解: 23 个配置

✅ Excel 已保存: /Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/results/prefill_reports_combined.xlsx

================================================================================
处理完成！
  报告数量: 3
  输出文件: /Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/results/prefill_reports_combined.xlsx
================================================================================
```
