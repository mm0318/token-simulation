---
name: breakdown-tools-style
description: >
  维护 tools/prefill_breakdown 和 tools/decode_breakdown 报告风格、数据口径、
  扩展约定的 skill。当需要新增一个分析段、一个新的算子组件分类、一个新的度量、
  一种新的硬件根因、一种新的对比维度时使用,保证 prefill 和 decode 两边风格一致、
  数据口径都走 SDK tracer(不自造 roofline)、不破坏已有结构。
metadata:
  author: chamuwlp
  version: '1.0'
---

# Prefill / Decode Breakdown 分析工具风格约定

## 触发场景

使用这个 skill,当且仅当做以下之一:

1. 给 `tools/prefill_breakdown/analyze.py` 或 `tools/decode_breakdown/analyze.py`
   新增一个分析段(一个新的 `##` 小节、一张新表格、一种新 insight)。
2. 扩展 `tools/breakdown_core.py` 的 render 函数集合(新增一种聚合口径、一个
   新的分类维度、一个新的硬件根因轴)。
3. 新增一种 `query_*` 或 Operation 之后,需要更新 `classify_op_component` 让
   报告能识别它。
4. 改动涉及 "prefill vs decode" 行为差异的地方(比如吞吐计算口径、SLO 约束、
   per-step vs per-request 概念)。

如果只是修 bug、改文案、调整 CLI 参数名这类局部改动,不需要这个 skill。

## 架构一图流

```
SDK 仿真层                           工具渲染层                      用户
┌──────────────────────┐       ┌─────────────────────────┐
│  InferenceSession     │       │  tools/breakdown_core   │
│   .run_static()       │──┐    │   PerfTracer entries     │
│                       │  │    │   → per-op-mean × scale  │
│  base_backend loop    │  │    │   → classify_component   │   ┌────────────┐
│   for op in ops:      │  │    │   → render_*(section)    │──>│ Markdown   │
│     tracer.set_op()   │──┼───>│                          │   │ report.md  │
│     op.query(db) ─────┼──┘    │  tools/*_breakdown/      │   └────────────┘
│                       │       │   analyze.py (CLI 入口)  │
│  db.query_*(...)      │       │                          │
│   _emit_trace(...) ───┼──────>│  PhaseRun.tracer.entries │
└──────────────────────┘        └─────────────────────────┘
```

**核心约束:报告里每一个数都必须可以追溯到某条 `TraceEntry`。** 不允许工具层
自己再跑一遍 roofline、自己乘 FLOPS、自己算带宽。用户的原话:"要按照 sdk 的
tracer 来,不要搞成自己的 roofline 分析而和 sdk 逻辑脱节"。

## 数据契约

### TraceEntry 的字段语义

| 字段 | 含义 | 谁填 | 聚合时怎么用 |
|---|---|---|---|
| `op_name` | 调用 op 的名字(`generation_gdn_moe`) | backend loop | 分组键 |
| `op_class` | Operation 子类名(`MoE`) | backend loop | 分类回退桶 |
| `query_fn` | SDK 哪个 query_*(`query_moe`) | `_dispatch_with_trace` | 展示 |
| `mode` | 实际走的 SDK mode | `_dispatch_with_trace` | 标签 |
| `inputs` | 算子的语义输入(m/n/k、num_tokens、…) | 各 `query_*` | 说明列 + 替换 |
| `hw` | 系统 YAML 常量(tc_flops_fp8、mem_bw、intra_node_bw、…) | 各 `query_*` | 说明列 + 替换 |
| `formula` | 每个中间量的文本公式 | 各 `query_*` | 逐算子推导展示 |
| `intermediates` | 数值(sol_math_ms、sol_mem_ms、ops、bytes、scale_factor、bound、…) | 各 `query_*` | 公式代入列 + 结果列 |
| `final_ms` | **单次 kernel 调用**的 latency | `_dispatch_with_trace` | 基础值 |
| `op_scale` | 多少层共享同 shape(Operation._scale_factor) | `base_backend.set_current_op` | **聚合必乘** |
| `silicon_hit` / `fallback` | HYBRID 回退标记 | `_dispatch_with_trace` | 标注 |

### TPOT 口径对账公式(不要违反)

```
per_op_per_step_ms  =  mean(final_ms across stride samples)  ×  op_scale
Σ all_ops.per_step_ms  ≈  SDK's generation_latency / (osl - 1)  =  TPOT
```

对账失败意味着:
- 忘了乘 `op_scale`(当前 bug 模式:trace 是 kernel 单次,op.query 乘了 scale)。
- 没清 `lru_cache`,某些 op 被缓存掉了没 emit(当前 bug 模式:
  `generation_full_moe` 和 `generation_gdn_moe` shape 相同,第二次调用命中
  cache 不 emit,15 层 MoE 凭空消失)。
- 直接 `sum(final_ms)` 没按 op_name 先取 mean(当前 bug 模式:attention 按
  stride 采样 8 次、logits GEMM 只 emit 1 次,直接加和让 attention 权重爆表)。

所有聚合函数(`_per_op_mean` / `sum_latency_by_category` / `mfu_from_trace` /
`_group_entries_by_component`)都已经做了上述三步。**任何新增聚合函数必须
复用 `_per_op_mean`,不要自己写循环。**

### Prefill 吞吐口径

**SDK 的 `tokens/s/gpu` 在 `static_ctx` 路径下只算首 token**,对 prefill
毫无意义(见 `base_backend.run_static:275`:`if mode == "static_ctx":
tokens_s = seq_s * 1`)。

prefill 报告里的"吞吐"必须用:
```python
prefill_tokens_s_gpu = seq_s * isl / num_gpus
```
见 `_per_isl_metrics` 的 phase 分支。decode 继续用 SDK 原值。

## 具体长什么样 — 参考文件

`references/example-report-style.md` 是用户指定的**风格目标**,来自 main
分支的旧分析产物。**只当样式参考,不当数据源参考**:
- ✅ 段落顺序、表格列名、中文术语、对比叙事方式 —— 对照这份
- ❌ 数据源:它的数字来自 main 分支的自造 roofline(手写 FLOPS + 带宽),
  和 `aiconfigurator cli estimate` 对不上 —— 正是我们要避开的
- ❌ 公式:它硬编码的 `in_proj: 2×H×(3×16×128+2×64×128)` 是模型特化的,
  换模型就崩;我们必须从 `TraceEntry.inputs/hw/intermediates` 读

**加新段时的工作流**:
1. 在参考文件里找"这个分析应该在报告的哪个位置",
2. 回到本文件"canonical 结构"找对应渲染函数,
3. 实现新函数,**数据走 tracer**,
4. 对账:Σ 大类 ms ≈ SDK TPOT (decode) 或 ≈ SDK TTFT (prefill)。

## 报告的 canonical 结构

两个工具生成的 md 顶层结构如下。**增加新段时必须嵌入这个骨架,不要另起炉灶。**

```
# Prefill/Decode 拆解分析                     ← 文件标题(analyze.py 开头)

# 执行总结 (prefill/decode)                    ← render_executive_summary
  ( rows = (system, db_mode), columns = per-ISL {latency, tok/s/gpu,
    MFU, MBU, comm%}  +  glossary 提示 )

## 各 ISL × 卡型/模式 总览(BS=1)            ← render_multi_isl_overview
  ( 转置:rows = ISLs, columns per (system, db_mode),>1 ISL 或 >1 系统才渲染 )

# 各 ISL 详细拆解                             ← render_per_isl_detailed_breakdown
  ## ISL=N, `sys` (MODE), BS=X, {TTFT|TPOT}=Y ms
  | 组件 | 延迟 | 占比 | 说明 |
   (组件顺序 = COMPONENT_ORDER,每行"说明"列出 op_name + SDK 公式输入 +
    单次 × 层数 = 每步 ms)
  > 通信合计 / 计算合计 / 比率

## 通信 vs 计算汇总                           ← render_comm_vs_compute_summary
  ( per (system, db_mode) per-ISL comm vs compute )

# 系统对比总览                                 ← render_cross_system_comparison
  ## 硬件规格对比
  ## 端到端对比(含 preset 行、local+global batch 行、MFU 和 MBU 并列)
  ## SLO / max-batch 对比
  ## 大类耗时对比
  ## 瓶颈与根因(phase-aware 三步分析)

# 系统 `{sys}` 详细拆解                        ← render_report(run)
  ## 配置(含关键硬件规格、量化配置子表)
  ## 端到端(prefill/decode)(含显存占用子表)
  ## 大类耗时汇总
  ## 逐算子推导(Per-Op Derivation)
    ### `op_name` → `query_fn`(四列表:量 | 符号公式 | 代入数值 | 结果)
  ## 魔数常量汇总
```

## Design Principles(DO / DON'T)

### 数据层

- **DO** 聚合时始终用 `_per_op_mean(entries)` 的结果,不直接迭代 entries。
- **DO** 任何新的数值展示都要先在 `TraceEntry` 里找到来源,找不到就先去 SDK
  的 `query_*` 里把它加进 `intermediates` / `inputs` / `hw`,不要在工具层
  自己算。
- **DON'T** 写 `sum(e.final_ms for e in entries)` 当作"总延时" —— 那个数
  没有物理意义(stride 采样 × op_scale 未乘)。
- **DON'T** 从 `model_configs/*.json` 去反推 FLOPS / 带宽 —— 直接读
  `TraceEntry.hw` 就是系统 YAML 的原值。

### 展示层

- **DO** 所有段落用单级 `#` 或 `##`,不带序号("# 1. 配置"被用户明确否了)。
- **DO** 区分 prefill vs decode 的术语:TTFT vs TPOT、seq_s × isl 吞吐 vs
  SDK 原值、SLO 触发时用对应约束名。
- **DO** 对比表只要 batch 或 preset 不同就显式警告(iso-workload caveat)。
- **DO** 根因 narrative 用"why is loser slower"框架,不要变成"why is
  winner slower"(max_bs 大的那个自然 Σ ms 也大,没意义)。
- **DO** 硬件轴比较给出 **counterfactual**("若 loser 拥有 winner 的
  {axis},此段会降到 X ms,省 Y ms,{latency} 放松后 max batch 才能拉大")。
- **DON'T** 在表格单元格里用 markdown bullet(`- `) —— 在 table cell 里
  渲染混乱,用 `<br>` 分行。
- **DON'T** 在说明列里 hardcode 模型维度("45 层 × MoE")—— 必须从
  `op_scale` 读,否则换 model 就崩。

### CLI 层

- **DO** prefill 和 decode 参数对称:同名 flag(`--system`、`--db-mode`、
  `--quant`、`--gemm/moe/kvcache/fmha/comm-quant-mode`、`--report`、
  `--json`、`--top-k`、`--expand-all`),只是 SLO flag 名不同
  (`--ttft-slo` 秒 vs `--tpot-slo` 毫秒)。
- **DO** `--quant best` 两边都支持,`best_quant_for_system` 是唯一选择器。
- **DO** 跨多 `--system` / `--db-mode` / `--isl` / `--batch-sweep` 时,
  `master_runs` 收集所有 primary run,在报告末尾统一渲染顶层 summary
  段。避免 per-ISL loop 里 inline 渲染(会重复)。

### Phase-aware wording(容易漏的地方)

搜索并统一:

| 硬编码 | 改法 |
|---|---|
| `"TPOT"`  | `"TTFT" if phase=="prefill" else "TPOT"` |
| `"tpot_ms"`  | `"ttft_ms" if phase=="prefill" else "tpot_ms"` |
| `"decode step"` | `"prefill 单请求" if phase=="prefill" else "decode step"` |
| `"逐 token"` | `"per request" if phase=="prefill" else "per token"` |
| `"TPOT SLO 约束"` | `f"{slo_label} SLO 约束"` |

当前主报告结构里的所有 phase-aware 位置:
- `render_end_to_end`(`phase_row` 按 phase 分支)
- `render_executive_summary`(`lat_label` / `lat_key`)
- `render_multi_isl_overview`(同上)
- `render_per_isl_detailed_breakdown`(`latency_label`)
- `render_cross_system_comparison.瓶颈与根因`(`slo_label`, `loser_latency_ms`)

## 如何扩展

### 场景 A:新增一个渲染段(例如"pareto 前沿对比")

1. 在 `tools/breakdown_core.py` 里加函数:
   ```python
   def render_pareto_comparison(runs: list[PhaseRun], *,
                                 heading_level: int = 2) -> str:
       ...
   ```
   - 输入必须是 `list[PhaseRun]`(不接 SDK 对象、不接原始 trace)。
   - 输出是 Markdown 字符串,以 `{_h(heading_level, None, "段名")}` 开头。
   - 数据聚合必须复用 `_per_op_mean` / `_group_entries_by_component` /
     `mfu_from_trace` / `_per_isl_metrics`。

2. 在 `tools/prefill_breakdown/analyze.py` 和
   `tools/decode_breakdown/analyze.py` **两侧**的 `summary_sections`
   构建块里加一行:
   ```python
   summary_sections.append(render_pareto_comparison(master_runs, heading_level=2))
   ```
   两侧必须同步。

3. 如果段里有 phase-aware 文案,按"Phase-aware wording"那一节处理。

### 场景 B:新增一种算子组件(例如添加 LongRoPE 位置编码的特殊类别)

1. 在 `COMPONENT_ORDER`(`breakdown_core.py`)里追加新分类名,位置遵循逻辑
   顺序(attn compute → attn comm → moe compute → moe comm → 其他)。
2. 在 `classify_op_component(op_name, op_class)` 里加一个 branch 匹配新
   op_name 模式(优先于最后的回退分支)。
3. 无需改 render 逻辑 —— 新分类自动出现在 `各 ISL 详细拆解` 里。
4. 验证:跑一次 `tools/*_breakdown/analyze.py`,grep 新类名是否出现,且
   "总计"行的数值和之前一致(分类不改变总量,只改变分桶)。

### 场景 C:新增一种度量(例如 power、energy/token)

1. 在 `_per_isl_metrics(run)`(`breakdown_core.py`)里加一条 key:
   ```python
   "power_w": float(row.get("power_w", 0.0)),
   ```
   数据源只有两种合法:SDK `summary_df` 的某列,或 tracer 聚合(用
   `_per_op_mean`)。

2. 在 `render_executive_summary` / `render_multi_isl_overview` 的 header
   构造里加一列,row 里加对应取值。**两个函数必须同步改**(它们共享
   header 结构约定)。

3. 如果是 decode 特有 / prefill 特有,用 `phase ==` 分支,不要把 prefill
   拉出空列。

### 场景 D:新增一种硬件根因轴(例如 L2 cache 容量、NVLink link 数)

1. `_axis_for_bound(bound, spec_a, spec_b)` 里加一个 bound 分支,返回
   `(axis_label, value_a, value_b, topology_note)`。

2. 这个函数被根因 narrative 的"第三步"调用 —— 不要改 narrative 代码,
   只改 axis 解析,counterfactual 公式自动沿用。

3. 系统 YAML 里必须有对应字段;如果该字段不是所有系统都有,在
   `_HW_FIELDS_COMPARE` 里加入,硬件规格对比表也会自动展示。

### 场景 E:新增一个 CLI flag(例如 `--osl-sweep`)

1. prefill 和 decode 的 analyze.py **两边都要加**,保持对称。参数说明
   文案一致、default 一致、choices 从 SDK 自动导出(不要 hardcode enum)。

2. flag 最终必须落到 `RunConfig` 字段 —— 如果 RunConfig 缺字段,先在
   `tools/breakdown_core.py` 的 `RunConfig` dataclass 加上。

3. `--quant best` 是唯一一个需要 per-system resolve 的 flag 模板,其他 flag
   直接存就行。

## 扩展前自检清单

改动前:

```text
[ ] 要展示的数据能从 TraceEntry 找到,找不到就先改 SDK query_* 吐出来
[ ] 聚合走 _per_op_mean / _group_entries_by_component,不直接迭代 entries
[ ] 任何 "TPOT" / "decode step" 文案都用 phase-aware 变体
[ ] 报告段融入现有 canonical 结构,不另起 top-level #
[ ] prefill 和 decode 两边的 analyze.py 都更新
[ ] CLI flag 两边对称
[ ] 表格单元格不含 `- ` bullet,只用 <br>
[ ] 对比表有 batch / preset 不同时要 iso-workload caveat
```

改动后验证:

```text
[ ] 单系统 decode:tools.decode_breakdown.analyze --system h20 --db-mode sol --tpot-slo 50
    - Σ 大类 ≈ TPOT(对账)
    - 每个段都出现,没有重复 / 缺失
[ ] 单系统 prefill:tools.prefill_breakdown.analyze --system h20 --db-mode sol --ttft-slo 5
    - 吞吐合理(非 "1 tok/s/gpu" 假数字)
    - 根因 narrative 用 TTFT 不是 TPOT
[ ] 多系统多 ISL:tools.{prefill,decode}_breakdown.analyze --system h20 b300_sxm
        --db-mode sol --quant best --isl 1024 4096
    - 执行总结表出现所有组合 × MFU + MBU 列
    - 各 ISL 详细拆解逐组合出现
    - 系统对比总览有 batch 行 + preset 行
```

## 维护约定

> 任何工具层的新渲染函数,**输入只能是 `PhaseRun` / `list[PhaseRun]`**,不能直接接 SDK
> objects。数据聚合只能通过 `_per_op_mean` / `_group_entries_by_component` /
> `mfu_from_trace` / `_per_isl_metrics` 完成。需要新字段先扩展 TraceEntry /
> SDK `query_*`,再在工具层用。

> `tools/breakdown_core.py` 是唯一的样式 source of truth,`analyze.py` 只负责
> 参数解析、run 采集、段组装。**不要**在 analyze.py 里内嵌复杂的渲染逻辑。

> 添加涉及 SDK 的改动时,同时 load `skills/add-sdk-trace-hook/SKILL.md`,保证
> 新 `query_*` 也发 trace。
