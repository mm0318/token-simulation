---
name: validate-sim-accuracy
description: >
  一键评测 aiconfigurator SDK 仿真准确度的 skill。当你需要验证仿真是否
  与实测数据对齐、生成 3 份标准化的准确度报告时使用。涵盖三个层次:
  带宽/通信(Part 1)、端到端 decode(Part 2)、NVL72 scaleup(Part 3)。
  每个 case 都有来源引用(某 md 文件某行 / SemiAnalysis 具体 entry_name),
  维护者可追溯验证标准出处。
metadata:
  author: chamuwlp
  version: '1.0'
---

# 仿真准确度评测 skill

## 触发场景

使用这个 skill,当且仅当做以下之一:

1. 需要验证当前 `claude/add-sglang-deepseek-sim-wRZjS` 分支的仿真和实测数据
   是否对得上,在 commit 或发版前做一轮 sanity check
2. 修改过 `perf_database.py` / system yaml / empirical scale constants
   后,要确认没有引起回归
3. 合入了新的实测数据(见 `skills/add-measurement-data`),要重跑全部 case
4. 做了仿真优化(见 `skills/improve-sim-accuracy`),要复盘效果

如果只是小改局部代码不动 SOL 公式、不改拓扑常数,不需要这个 skill。

---

## 一句话使用

```bash
# 模式 1 (默认): 纯 simulation(空 silicon 表 + SOL+empirical 公式),
# 适合检验仿真公式本身
PYTHONPATH=. python -m tools.validate.run_all --report-dir data/

# 模式 2: 用 silicon 数据(需要先 git lfs pull 拉下 CSV 表)
# 对 Part 2/3 的算子(gemm/attn/moe)会优先命中实测表,公式只作 fallback
PYTHONPATH=. python -m tools.validate.run_all \
    --backend-version 0.5.9 --db-mode hybrid --report-dir data/

# 模式 3: EMP vs HYB 一次跑完并排(推荐默认用法)
# 产出 validation_e2e_compare.md / validation_scaleup_compare.md,
# 每条 case 都有 closer 列标注哪一侧更贴近实测
PYTHONPATH=. python -m tools.validate.run_all --compare-modes --report-dir data/
```

跑完会在 stdout 打印 3 份表,并写入 `data/validation_{bandwidth,e2e,scaleup}.md`。
exit code 0 即全部 PASS(`0.5 ≤ sim/measured ≤ 2.0`),否则 1。

> **什么时候用哪种模式?**
> - 纯 simulation:修改 `_topology_bw` / SOL 公式 / empirical 常数后验证,
>   避免 silicon 表"盖住"公式的偏差。是 "仿真公式质量"的 gate。
> - silicon+hybrid:想知道"在有实测表的平台上,工具给用户的最佳精度
>   是多少"。GB200/GB300/B200 这些主流卡 silicon 表完整时,算子级精度可
>   比纯 simulation 更高。
>
> **LFS 依赖**:silicon 数据通过 Git LFS 管理。Clone 后必须 `git lfs pull`,
> 否则 CSV 是 pointer stub,loader 会 fallback 到 SOL/empirical。Sandbox /
> 纯只读 checkout 环境往往跑的就是 fallback,所以 `--db-mode hybrid` 和
> `--db-mode empirical` 给出相同数字。

---

## 三个验证层的含义

| Part | 文件 | 验证点 | case 数 | 数据源 |
|---|---|---|---|---|
| 1 | `tools/validate/bandwidth.py` | 集合通信带宽公式 (`query_nccl` EMPIRICAL) | 20 | 3 份内部实测 md |
| 2 | `tools/validate/e2e.py` | PD-disagg decode TPOT/TPS | 14 | SemiAnalysis InferenceX |
| 3 | `tools/validate/scaleup.py` | NVL72 (GB200/GB300/VR) scaleup | 6 L20A + 2 regression | 内部 L20A md + SemiAnalysis |

判据:**`0.5 ≤ sim/measured ≤ 2.0`** (在 `tools/validate/cases.py::PASS_LO/PASS_HI`,
改这两个常数即能调整宽严)。

### Part 1: 带宽准确度

**标准**:20 条 NCCL/HCCL/RCCL `bus_bw` 实测(大 msg 饱和),对照
`query_nccl(EMPIRICAL)` 反推的等效 bus_bw。

| 系统 | cases | 数据源(精确到文件+行) |
|---|---|---|
| Ascend 950PR (HCCL 4 卡 UB fullmesh) | 4 ops × 4 GPU | `data/950PR测试报告汇报.md` L269-275 |
| AMD MI355X (RCCL 2/4/8 卡 XGMI fullmesh) | AR+AT × 3 tiers | `data/AMD MI355X 性能测试报告.md` L95-100 |
| NVIDIA B300 (NVSwitch,bonus 同上表) | AR+AT × 3 tiers | `data/AMD MI355X 性能测试报告.md` L95-100 (B300 列) |
| NVIDIA RTX Pro 5000 (PCIe 5.0 switch) | 4 ops × 8 GPU | `data/RTX PRO 5000测试报告.md` L458 (max col) |

这 20 条是 **最稳定、最可复现** 的那一层,应当始终 20/20 PASS。如果某条 FAIL,
先查 `_topology_bw` 或对应 yaml 的 `intra_node_bw` / `interconnect_topology` /
`num_gpus_per_node`。

### Part 2: E2E decode 准确度

**标准**:14 条 SemiAnalysis InferenceX PD-disagg 实测(MTP=off),
固定 ISL=8192/OSL=1024/FP4,对照 decode TPOT 和 per-GPU TPS。

| 系统 × 配置 | cases | 数据源 |
|---|---|---|
| B200 dynamo-sglang (TP8 EP1/EP8, DP8EP8 dp-attn, TP8EP8 5-worker) | 5 | `entry_name=dsr1-fp4-b200-dynamo-sglang[-mtp]` |
| GB200 NVL72 dynamo-sglang (TP4, DP32EP32 dp-attn) | 2 | `entry_name=dsr1-fp4-gb200-dynamo-sglang` |
| GB300 NVL72 dynamo-sglang (TP4 conc=8/64, DP32EP32) | 3 | `entry_name=dsr1-fp4-gb300-dynamo-sglang` |
| MI355X mori-sglang (TP8 conc=1/8, 2-worker, DP8EP8 dp-attn) | 4 | `entry_name=dsr1-fp4-mi355x-sglang-disagg` |

完整数据粘贴(70 条 raw pts 来自 user)见对话记录。

**PASS 判据以 TPOT 为准**(TPS 涉及 per-decode-pool vs per-worker 归一化差异,
仅作参考)。

### Part 3: NVL72 scaleup 准确度

**标准**:
- 6 条 **L20A (= GB200 NVL72)** 实测(`conc=128`, `OSL=128`):
  `data/集团L20A超节点交付&性能评测进展（10月）.md` L343-348
- 2 条 **NVL72 wide-EP regression**:GB200/GB300 DP32EP32 DS-V3
  (Part 2 同数据源,单独列出以验证 `num_gpus_per_rack` 修复未回退)

这一层关注 NVLink Fabric 的 rack-级拓扑(`num_gpus_per_rack=72`)在
`_moe_alltoall_sol` 里是否被正确消费。

---

## 报告产物结构

每份 md 报告有统一骨架:

```
# Part N: <topic> accuracy

**X/Y PASS** (|sim/meas| ∈ [0.5, 2.0])

| case | measured | sim | ratio | verdict | source |
|---|---|---|---|---|---|
| ... | 17.76 ms | 29.18 ms | 1.64× | PASS | SemiAnalysis ... |
```

一行对应一个 case,最后一列永远是数据来源引用。

---

## 增量使用姿势

### 只跑一个 Part
```bash
PYTHONPATH=. python -m tools.validate.bandwidth --report data/validation_bandwidth.md
PYTHONPATH=. python -m tools.validate.e2e       --report data/validation_e2e.md
PYTHONPATH=. python -m tools.validate.scaleup   --report data/validation_scaleup.md
```

### 先看 stdout 表、再决定写不写 md
```bash
PYTHONPATH=. python -m tools.validate.run_all
# 看 OVERALL 行,全 PASS 再加 --report-dir data/ 写报告
```

### 对比前后改动
```bash
# 改代码前:
PYTHONPATH=. python -m tools.validate.run_all > /tmp/before.txt
# 改代码后:
PYTHONPATH=. python -m tools.validate.run_all > /tmp/after.txt
diff /tmp/before.txt /tmp/after.txt
```

### 对比 simulation vs silicon

确认某个 Part 2/3 的 FAIL case 是公式问题还是缺 silicon 数据。

#### 推荐用法:`--compare-modes`(一次跑完并排对比)

```bash
# 先 git lfs pull 确保 silicon 数据在位
git lfs pull

# 一次跑,EMP (simulation/empirical) 和 HYB (sglang/0.5.9/hybrid) 并排
PYTHONPATH=. python -m tools.validate.run_all --compare-modes
PYTHONPATH=. python -m tools.validate.run_all --compare-modes --report-dir data/
# 额外参数:--silicon-version 0.5.9  默认即 0.5.9,可换 0.5.6.post2 等
```

产出:
- stdout 直接看并排表,每条 case 都标了 `closer`(HYB/EMP/≈),表示哪个模式
  更贴近实测 1.0×。
- `--report-dir data/` 时额外写:
  - `data/validation_e2e_compare.md`
  - `data/validation_scaleup_compare.md`
  - `data/validation_bandwidth.md`(Part 1 不分模式,silicon 对 `query_nccl` 无效)

Exit code 反映 **HYB 的 PASS 情况**(即生产环境实际精度)。

#### 并排表的解读

| closer 列 | 含义 | 行动 |
|---|---|---|
| `HYB` | silicon 数据让结果更准。FAIL→PASS 尤其值得注意,说明公式偏差被 silicon 盖住 | 有生产 silicon 即可用,公式改进可选 |
| `EMP` | silicon 反而让结果变差。通常是 silicon 表没覆盖该 config(interpolation 外推),或 silicon 数据采集环境与实测不同 | 回退 empirical 即可;silicon 表可能需要重采 |
| `≈` | 两模式结果一致(差 <1%)。通常意味着该 system/backend 没有 silicon 数据(LFS stub 或目录空),HYBRID 自动 fallback 到 empirical | 无额外信息;若想要 silicon 精度,先补数据 |

典型信号(来自 2026-04 当轮验证实跑):
- B200/GB200/GB300 `TP? conc=4-8`:EMP 过快(0.37-0.39×,FAIL),HYB 收敛到
  1.3-1.5×(PASS)。这是 Pattern A(launch overhead 未建模)的 silicon 矫正
- MI355X 全部 case:`closer=≈`。说明 mi355x/sglang/ 目录下没有 0.5.9 silicon 数据,
  HYBRID 自动 fallback 到 empirical。这种情况下要改精度,只能走
  `skills/improve-sim-accuracy` 改公式,没别的路
- DS-V3 DP32EP32 NVL72:EMP=1.68-1.72× 而 HYB=1.79-1.84×(`closer=EMP`)。
  silicon 表对 MoE alltoall 在 wide-EP 下反而略悲观,说明残差来自 launch
  常数或 eff 系数,不是数据问题

#### 手动两次跑(旧方式,仍可用)

```bash
# 改代码前后对比 / 跨 silicon 版本对比等,仍可手动跑两次
PYTHONPATH=. python -m tools.validate.run_all > /tmp/sim.txt
PYTHONPATH=. python -m tools.validate.run_all \
    --backend-version 0.5.9 --db-mode hybrid > /tmp/hybrid.txt
diff /tmp/sim.txt /tmp/hybrid.txt
```

- 若 hybrid 显著改善(某 case 从 FAIL 变 PASS)→ 该系统/算子的 SOL/empirical
  公式有系统性偏差,silicon 表能盖住;公式本身待改进(见
  `skills/improve-sim-accuracy`)
- 若两次一样 → 公式和 silicon 表一致,或者 silicon 没覆盖该 case,或者
  LFS 没拉。`logger.warning` 会显示具体哪些文件是 stub

---

## 扩展要点

- **新增实测 case** → 见 `skills/add-measurement-data/SKILL.md`。简短版:
  往 `tools/validate/cases.py` 的 `BANDWIDTH_CASES` / `E2E_CASES` /
  `SCALEUP_CASES` 列表里加 dataclass 实例,`source` 字段必填(写明
  文件路径 + 行号 / URL + entry_name)。
- **调整 PASS 阈值** → `tools/validate/cases.py::PASS_LO` (默认 0.5) /
  `PASS_HI` (默认 2.0)。用户约定 2× 容差,调更严/更宽都改这里。
- **发现偏差要修** → 见 `skills/improve-sim-accuracy/SKILL.md`。别在
  validate 里 mock/调整实测值"适配"仿真 —— 那是反方向。

---

## 维护约定

> `tools/validate/cases.py` 是实测 ground-truth 的**单一真源**。所有
> 数据增删改都改这个文件,跑 `run_all` 即可知道仿真是否跟得上。

> 每个 `*.source` 字段不能留空。出处要具体到文件:行 或 URL:section。
> 这是为了后续谁改了仿真就能反查"这个 case 我当时从哪来的"。

> PASS 判据只用 **TPOT(Part 2/3)** 和 **bus_bw(Part 1)**,**不用
> TPS 作 gate**。TPS 有归一化口径歧义(见 Part 2 报告说明)。

> 新添 case 后如果某 Part 从 100% PASS 降到 <100%,**优先调仿真而不是
> 调 case**。如果 case 本身有问题(比如实测环境不可复现),在 source 字段
> 标 `(known issue: ...)`,但保留入库。

---

## 常见失败模式 & 首查清单

| Part | 失败症状 | 首查的 3 个东西 |
|---|---|---|
| 1 | 某个 NCCL op 比值 >2× | (a) `intra_node_bw` 是否反映 P2P 实测?(b) `interconnect_topology` 字符串正确?(c) `_topology_bw` 公式是否最近改过? |
| 1 | 整个 fullmesh 系统偏 | `_topology_bw` 的 `per_link = intra/(N-1)` 和 `(N-1)×per_link` 公式是否对 |
| 2 | 小 BS(<4)系统性偏快 | 已知 SDK 局限,见 `skills/improve-sim-accuracy` 的 "small-BS launch overhead" 章节 |
| 2 | wide-EP on NVL72 偏慢 | 检查 `_moe_alltoall_sol` 是否用了 `num_gpus_per_rack`(不是 `num_gpus_per_node`)做 intra 域 |
| 3 | L20A 某条偏差大 | 先确认实测 md 条件严格(稳态 decode 还是 prefill-heavy),再查仿真 |
| 2/3 | simulation version 加载崩 | `perf_database.py::_read_csv_rows_or_none` 是否覆盖到该 loader;可能 LFS stub 没拉 |
