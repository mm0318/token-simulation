# FLOPs 分解工具 — 已知问题清单（待处理）

本文档记录 `--flops-break-down` 功能已知但暂未修复的问题，供后续排期。

---

## #1 TP>1 时 `tps_theoretical` 与 `tps_simulated` 失配（误差 ≈ +(TP−1)×100%）

- **发现时间**：2026-04
- **状态**：⚠️ 已复现，**暂不修复**（计划外项）
- **严重度**：中 —— 不影响 TP=1 结果，但 TP>1 的 `flops_per_token_per_gpu` 与 JSON 中 `tps_theoretical` 会偏大 TP 倍
- **影响范围**：
  - [tools/breakdown_core.py](file:///Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/tools/breakdown_core.py) 中 `tps_from_flops()` (约 L849–L899)
  - [tools/decode_breakdown/analyze.py](file:///Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/tools/decode_breakdown/analyze.py)
  - [tools/prefill_breakdown/analyze.py](file:///Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/tools/prefill_breakdown/analyze.py)
  - 所有 JSON 输出的 `tps_from_flops.tokens_per_step_per_gpu` / `flops_per_token_per_gpu` / `tps_theoretical` / `delta_pct` 字段
  - Markdown "单卡 TPS 反推与仿真对比" 表 + "组件/大类分解表" 的 `GFLOPs/tok` 列

### 复现方式

```bash
cd token-simulation

# TP=1（恒等式成立）
python3 -m tools.decode_breakdown.analyze \
    --system h20 --model deepseek-ai/DeepSeek-V3 \
    --tp 1 --dp 8 --ep 8 --quant fp8 --db-mode sol \
    --isl 4000 --osl 200 --batch-size 39 \
    --flops-break-down --report /tmp/tp1.md --json /tmp/tp1.json
# → 理论 785.04 vs 仿真 785.89，误差 -0.11% ✅

# TP=2（恒等式失配）
python3 -m tools.decode_breakdown.analyze \
    --system h20 --model deepseek-ai/DeepSeek-V3 \
    --tp 2 --dp 4 --ep 8 --quant fp8 --db-mode sol \
    --isl 4000 --osl 200 --batch-size 39 \
    --flops-break-down --report /tmp/tp2.md --json /tmp/tp2.json
# → 理论 1034.60 vs 仿真 517.67，误差 +99.86% ⚠️（刚好翻 TP 倍）
```

实测数据（DeepSeek-V3 / h20 / fp8 / SOL）：

| 阶段 | TP | total_flops/step (GFLOPs) | tokens_per_step_per_gpu（当前实现） | tps_theo | tps_sim | 误差 |
|---|---|---|---|---|---|---|
| Decode | 1 | 5 562.9 | 39 | 785.04 | 785.89 | -0.11% ✅ |
| Decode | 2 | 2 958.3 | 39 ❌ 应为 19.5 | 1 034.60 | 517.67 | **+99.86%** |
| Prefill | 1 | 332 096.6 | 4 000 | 2 415.99 | 2 416.00 | -0.00% ✅ |
| Prefill | 2 | 169 742.2 | 4 000 ❌ 应为 2 000 | 4 703.70 | 2 352.00 | **+99.99%** |

### 根因

`tps_from_flops()` 对 `tokens_per_step` 的定义没有按 TP 组摊分：

```python
# 当前实现（breakdown_core.py:862-867）
bs = int(run.cfg.batch_size)
if run.phase == "prefill":
    tokens_per_step = bs * isl     # ← 未除 TP
else:
    tokens_per_step = bs           # ← 未除 TP
```

但 trace 采集的 `total_flops_per_step` 天然是**单卡视角**（SDK 的 m/n/k 已经按 1/TP 切分），
而 SDK 返回的 `summary.tokens/s/gpu` 也已经按 TP 组摊到每卡。
两边不一致导致 `tps_theoretical = (peak × MFU) / flops_per_token` 在 TP>1 时偏大 TP 倍。

### 修复方案（提供给后续）

```python
tp_group = max(1, run.cfg.tp * run.cfg.moe_tp)
if run.phase == "prefill":
    tokens_per_step = (bs * isl) / tp_group
else:
    tokens_per_step = bs / tp_group
```

同时需要：

1. 同步修改 [render_flops_breakdown](file:///Users/wuwenchao/work2026/awp/new/GPUMon/token-simulation/tools/breakdown_core.py) 里
   的 markdown 注释文本：`"bs × ISL (prefill)"` → `"bs × ISL / TP (prefill)"`；
   `"bs (decode)"` → `"bs / TP (decode)"`。
2. `tokens_per_step_per_gpu` 可能成为非整数（例如 TP=2, bs=39 → 19.5），
   JSON 里保持 float，markdown 里保留 2 位小数即可。
3. 补一组 TP=2 / TP=4 的回归验证（期望所有 `delta_pct` 绝对值 < 0.5%）。

### 当前的临时 Workaround（供下游使用）

如果现在就要用 TP>1 的 JSON 结果，可在后处理时自己校正：

```python
# 假设 cfg 里有 tp, moe_tp
tp_group = max(1, cfg["tp"] * cfg.get("moe_tp", 1))
flops_per_token_real = tps["flops_per_token_per_gpu"] * tp_group
tps_theoretical_real = tps["tps_theoretical"] / tp_group
```

MD 的"组件分解主表 / 大类汇总"里的 `GFLOPs/tok` 列也需要同样 × TP 才是"真·单卡每 token FLOPs"。

---

*发现人：会话 `8542e4cc` · 位置：`tools/breakdown_core.py::tps_from_flops`*
