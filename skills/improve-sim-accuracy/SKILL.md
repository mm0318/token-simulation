---
name: improve-sim-accuracy
description: >
  诊断仿真 vs 实测偏差、定位根因并修复的方法论 skill。当 `tools.validate.run_all`
  的某些 case FAIL(|sim/meas| ∉ [0.5, 2.0])时使用。本 skill 给出"偏差归类 →
  根因追踪 → 针对性修复"的完整框架,基于 2026-04 当轮验证真实修过的 bug 总结
  而成(num_gpus_per_rack 修复、T_launch_ll 校准、OverlapOp tracer 修复等)。
metadata:
  author: chamuwlp
  version: '1.0'
---

# 仿真准确度持续优化方法论

## 触发场景

使用这个 skill,当且仅当 `tools.validate.run_all` 某个 case 给出
`FAIL`(|sim/meas| 越界 [0.5, 2.0])。不是用来"改仿真让它跟上任意随意
数据",而是用来**定位系统性偏差的根因**。

> 不要用来:(a) 调 `PASS_HI/PASS_LO` 宽松化;(b) 修改 `cases.py` 里的
> 实测数据去迎合仿真;(c) 隐藏新 FAIL。这些都是反向调试,违反 skill 的
> 初衷。

---

## 5 步诊断流程

### Step 1: 归类偏差方向

看 `sim/meas` 的比值,不要一上来就看绝对值。两种方向,处理策略完全不同:

| ratio | 方向 | 含义 | 典型成因 |
|---|---|---|---|
| < 0.5 | 仿真**过快** | SOL+empirical 漏算了某项开销 | 未建模 overhead(launch、scheduling、non-ideal pipelining) |
| > 2.0 | 仿真**过慢** | 某项成本被**错误地**加上或放大 | 拓扑分类错、efficiency 系数太保守、带宽用错字段 |

**同一 case 不会同时两向偏**。如果多个 case 都朝同一方向偏,先找
**共性**(同 topology? 同 BS 量级? 同 EP 规模? 同 backend?)。这是下一步的 pivot。

### Step 2: 归类到已知 pattern(是否复用老 fix?)

对照 2026-04 当轮验证识别出的 4 种 pattern:

#### Pattern A: Small-BS + small-EP, sim 过快(3-7×)

- 症状:BS ≤ 8 且 EP ≤ 1 的 decode case 系统性偏快
- 典型代表:`MI355X TP8 conc=1` ratio 0.14× → 0.53×(修复后)
- 根因:**SDK 不建模 per-kernel launch overhead**。decode 一步 ~500 小 kernel,
  每 kernel ~5 µs launch,BS=1 场景 launch 占比 ~90%
- 修复状态:**已修**(commit 将会跟本节一起 land,2026-04)。
  `PerfDatabase._dispatch_with_trace` 在 EMPIRICAL + HYBRID-miss 模式下,
  对 `final_ms < _LAUNCH_OVERHEAD_APPLY_BELOW_MS`(= 50 µs)的小 kernel
  加 `_KERNEL_LAUNCH_OVERHEAD_S`(= 5 µs)。SILICON-hit 路径不动(silicon 表
  已含真实 launch);SOL / SOL_FULL 不动(纯公式诊断路径)
- 5 µs 来源:SGLang CUDA-graph launch 公开数据 3-7 µs(LMSYS 2025
  large-scale-EP blog / DeepEP README),取中值
- 50 µs threshold 来源:BS=1 decode kernel 一般 < 50 µs;mid-BS (≥ 64)
  attention/GEMM kernel 大多 > 100 µs,避开 double-count

#### Pattern B: wide-EP on NVL72, sim 过慢(2-3×)

- 症状:NVL72 系统(gb200/gb300/vera_rubin)+ EP ≥ 8 的 decode 偏慢 2-3×
- 典型代表:`GB200 DP32EP32 conc=2048` 2.82× → 修复后 1.64×
- 根因:`_moe_alltoall_sol` 用 `num_gpus_per_node=4`(tray)切 intra/inter,
  结果 EP=32 的 87.5% 流量被按"跨 tray RDMA"(`eff_inter_ll=0.55`)算,
  但 NVL Fabric 在 rack 内是 NVSwitch 级 crossbar(应 `eff_intra_nvswitch=0.85`)
- 修复状态:**已修**(commit `82eceba`)。引入 `domain_size = max(n_per_node, n_per_rack)`,
  跨域改走 `inter_rack_bw`(真 RDMA)
- 要再遇到:确认 yaml 是否有 `num_gpus_per_rack` 字段,`_moe_alltoall_sol`
  是否用 `domain_size`

#### Pattern C: DeepEP LL launch overhead 过大(~2× 偏慢)

- 症状:小 conc wide-EP decode 的 MoE alltoall 贡献偏高
- 根因:`_MOE_AT_T_LAUNCH_LL_S = 100 µs` 是 DeepEP README raw 数据(pre-CUDA-graph),
  现代 NVL72 部署启用 CUDA graph 后 launch 开销 ~5-20 µs
- 修复状态:**已修**(commit `82eceba`),调到 20 µs。来源:SemiAnalysis
  GB200/GB300 DP32EP32 反推
- 要再遇到:类似的拍脑袋常数都要实测反推校准,不要直接抄 paper

#### Pattern D: topology eff 系数拟合不够细

- 症状:某类系统某类 collective 系统性偏(Part 1 RTX Pro 5000 ReduceScatter 1.89×)
- 根因:`query_nccl` 的 empirical scale 写死 0.8,对所有拓扑都是 80%。
  PCIe + ReduceScatter 实测 eff 仅 42%,0.8 太乐观。XGMI fullmesh alltoall
  实测 67-71%,0.8 也偏乐观
- 修复状态:**已修**(commit `d756f1a`)。引入 `_NCCL_EMPIRICAL_EFF` 按
  (topology, op) 分桶 + `_nccl_topo_kind()` 识别 pcie / fullmesh / nvswitch。
  Part 1 偏差从 [0.86, 1.89] 收到 [0.85, 1.40]

#### Pattern E: MLA attention mem_bytes 把 KV 读取用 fmha_quant 计数,不用 kvcache_quant

- 症状:中/大 BS decode attention 过慢 2×(B200 TP8EP8 conc=128 ratio 2.41×
  FAIL,其中 attention 单项 28.6 ms 已超过实测总时 21.97 ms)
- 根因:`query_wideep_generation_mla` / `query_generation_mla` 的 `get_sol`
  里,`mem_bytes = (q_b_mem + q_w_kc_mem + attn_mem * 2 + s_w_vc_mem +
  attn_out_mem) * fmha_quant_mode.value.memory`。DeepSeek-V3 被
  `models.py:128-132` 强制 `fmha_quant_mode=float16`(memory=2)。这让
  **KV 读取也按 float16 算**,而实际 KV cache 存的是 fp8(memory=1),FMHA
  kernel 从 HBM 读到的是 1 byte/elem 不是 2 byte/elem。正确形式应当把
  `attn_mem * 2` 段乘 `kvcache_quant.memory`,其余保留 `fmha_quant.memory`
- 修复状态:**未修**,因为它和 Pattern A 紧耦合 —— 当前公式让小 BS decode
  的 attention mem 被系统性地高估 ~2×,恰好部分抵消了未建模的 per-kernel
  launch overhead。单独修 MLA attention 公式会让 small-BS case 变得更快
  2×(MI355X TP8 conc=1 现在 0.14× 会更悲观);单独修 launch overhead 又会
  让中/大 BS case 更过慢(B200 TP8EP8 conc=128 会更差)。只能 **P0 + 此 fix
  同时上**才能看到净收益
- 2026-04 当轮证据:B200 TP8EP8 conc=128(ratio 2.41×):attention 28.6 ms /
  MoE Compute 15.1 ms / MoE Comm 8.4 ms。降 attention 一半到 ~14 ms 会让
  sim 53→ 38,再配 P0 launch(+2 ms 小 BS / + small mid-BS)可能达到近实测
- 阈值:在 P0 启动之前不动。P0 改完后先跑 validate 看哪些 case 变更差,再
  决定是否要接着上 MLA fix

### Step 2.5: 先用 silicon 对比排除"数据源问题"

在深入调公式之前,先确认偏差是**公式问题**还是**缺 silicon 数据**:

```bash
git lfs pull  # 确保 CSV 实际已下载
PYTHONPATH=. python -m tools.validate.run_all > /tmp/sim.txt
PYTHONPATH=. python -m tools.validate.run_all --backend-version 0.5.9 --db-mode hybrid > /tmp/hybrid.txt
diff /tmp/sim.txt /tmp/hybrid.txt
```

**解读**:

| sim 模式 | hybrid(silicon)模式 | 含义 |
|---|---|---|
| FAIL | PASS | 纯公式偏差,silicon 能修正 → **不紧急**,silicon 版本对用户已经准了。未来有精力时改公式让 SOL/empirical 也达标 |
| FAIL | FAIL(数字差不多) | 公式+silicon 都不够 → **真问题**,继续往下走 Step 3。这是下面两种子情况: (a) silicon 数据本身没覆盖到这个 case(msg size / topk 超出采样范围→ interpolation 外推不准);(b) 仿真公式漏了某项关键开销(例如 Pattern A 的 launch overhead) |
| PASS | FAIL | 罕见,但可能是 silicon 表里混了噪音 / 不同版本数据。检查 `sglang/<version>/*.txt` 的源头 |
| PASS | PASS | 不是问题,跳过 |

这一步 2-3 分钟就能做,能省去后面 30 分钟的"改公式发现 silicon 本来就准了"。

### Step 3: 如果不是已知 pattern,用 breakdown 工具定位

```bash
# 用 decode_breakdown 看每类算子贡献
python -m tools.decode_breakdown.analyze \
    --system <sys> --backend sglang --backend-version simulation \
    --db-mode empirical --model <model> \
    --tp <...> --dp <...> --ep <...> --moe-tp <...> \
    --quant <...> --isl <...> --osl <...> --batch-size <bs> \
    --show-per-op \
    --report /tmp/probe.md
```

看报告里哪个大类占比最高 + SDK 的 `final_ms` vs Σ trace:
- 如果 `Σ trace < SDK TPOT`: 有些算子没 emit trace(见 `skills/add-sdk-trace-hook`)
- 如果某大类占 >50%: 重点查它对应的 `query_*` 函数

进一步用 python 直接 dump trace entry:

```python
from tools.breakdown_core import RunConfig, run_phase
cfg = RunConfig(...)
run = run_phase(cfg, phase="decode")
from collections import defaultdict
sums = defaultdict(float)
for e in run.tracer.entries:
    sums[(e.op_name, e.query_fn)] += e.final_ms * e.op_scale
for k, v in sorted(sums.items(), key=lambda x: -x[1]):
    print(f"  {k[0]:40s} {k[1]:30s}  {v:.4f} ms")
```

定位到最贵的 (op_name, query_fn) 组合 → 打开对应的 `query_*` 函数 →
审查 SOL 公式、输入、硬件常量。

### Step 4: 判断属于哪一类根因,采取针对性修复

| 根因类别 | 修复位置 | 修复方式 |
|---|---|---|
| Yaml 硬件常量不对 | `src/aiconfigurator/systems/<sys>.yaml` | 改 `intra_node_bw` / `inter_node_bw` / `num_gpus_per_node` / `num_gpus_per_rack` / `topology`。务必在改动注释里写上引用的实测出处 |
| 拓扑公式错 | `perf_database.py::_topology_bw` / `_moe_alltoall_sol` | 审查拓扑分支;注意 nvswitch / fullmesh / rack 三个层次 |
| Empirical scale 系数过宽 / 过紧 | `perf_database.py::_MOE_AT_EFF_*` / `_MOE_AT_T_LAUNCH_*` / `query_nccl` 的 scale_factor | 实测反推,不要拍脑袋 |
| 某 op 的 SOL 公式漏项 | `perf_database.py::query_<op>.get_sol()` | 参考 `skills/add-sdk-trace-hook` 的 trace schema 规范 |
| 某 op 根本不 emit trace | 同上,加 `_emit_trace(...)` | 见 `skills/add-sdk-trace-hook` |
| Model graph 漏了某层算子 | `sdk/models.py::<ModelClass>` | 罕见,但发生过 OverlapOp 把内嵌算子的 scale 弄丢 |

### Step 5: 验证 + 回归 + 写进报告

修改后:

1. **重跑 validate 全量**:`python -m tools.validate.run_all`
2. **确认目标 case 从 FAIL → PASS**(或至少从 X× 收敛到更接近 1×)
3. **确认老 PASS case 没退化到 FAIL**(回归检查)
4. **单元测试**:影响 `_topology_bw` 的改动要跑 `test_topology_bw.py`;
   影响 `_moe_alltoall_sol` 的改动要跑 `test_moe_alltoall_sol.py`
5. **更新 `data/validation_*.md`**:`python -m tools.validate.run_all --report-dir data/`
6. **commit 信息要写清楚**:症状 → 根因 → 修改 → 前后 ratio

Commit message 模板:

```
fix(<module>): <one-line summary>

Symptom
- <which case>: sim X ms vs meas Y ms, ratio Z×

Root cause
- <specific reason>

Fix
- <which file, what change>

Validation
- <case>: <before ratio> → <after ratio>
- regression: <N>/<N> still PASS

Source: <实测依据>
```

---

## 拒绝做的事情(绝不)

- **不调 `PASS_LO` / `PASS_HI`** 去"宽容" FAIL case。这两个常数是
  user-defined tolerance,只在和 user 协商后才改
- **不在 validate 里加 `@skip`** 跳过 FAIL case
- **不调整 `cases.py` 里的实测数据**去"对齐"仿真。实测就是实测
- **不在 yaml 里乱改常数**去凑某个 case。yaml 常数必须有实测依据
- **不为一个 case 加一个 if-else 特判**。根因修复必须具备普适性

---

## 2026-04 当轮具体修复示例(可直接学)

### 示例 1: NVL72 wide-EP 偏慢 → num_gpus_per_rack domain fix

**诊断链**:
1. `run_all` 显示 `GB200 DP32EP32 conc=2048` ratio=2.82×(过慢)
2. 归类:Pattern B(wide-EP on NVL72 + 过慢方向)
3. 看 `_moe_alltoall_sol`:`n_inter = 32/4 = 8` → cross_node_frac=0.875 →
   `eff_inter_ll=0.55` 系数应用到 87.5% 流量
4. 但 GB200 yaml 的 `num_gpus_per_rack=72`, `inter_node_bw=intra_node_bw=900GB/s` —
   说明 inter 其实是 NVL Fabric 不是 RDMA,不应该用 LL 效率
5. 根因:公式用错域大小(`num_gpus_per_node` 是 tray=4,不是 rack=72)

**修复**:引入 `domain_size = max(n_per_node, n_per_rack)`。跨域才走
`inter_rack_bw`(真 RDMA)。

**验证**:GB200 2.82× → 1.64× PASS;GB300 2.88× → 1.68× PASS;
`test_moe_alltoall_sol.py` 需更新断言 `n_inter` → `n_domains_spanned`。

### 示例 2: T_launch_ll 100µs 过大 → 20µs 校准

**诊断链**:
1. 同上 NVL72 case 修完 domain 还是偏慢 (~1.7-1.8×)
2. 展开公式:`T_dispatch + T_combine = 2 × (max(t_intra, t_inter) + T_launch_ll)`
3. 对 intra-only 场景:`T_launch × 2 × 58 层 ≈ 11.6 ms` 占很大比例
4. DeepEP README 的 100µs 是 raw kernel launch;SGLang + CUDA graph 环境
   launch 开销 ~10 µs
5. 根因:常数拍得过保守

**修复**:`_MOE_AT_T_LAUNCH_LL_S: 1e-4 → 2e-5`。commit 里注明"校准来源
SemiAnalysis GB200/GB300 DP32EP32 实测反推"。

### 示例 3: OverlapOp tracer 丢失 inner op scale

**诊断链**:
1. decode breakdown 上,DeepSeek-V3 的 MoE 在"* Other"下只占 0.002 ms
2. SDK 自身 TPOT = 1.131 ms,但 Σ trace = 0.618 ms,gap = 0.5 ms
3. 用 raw trace dump 看 `(op_name, query_fn)` 分布:
   `(generation_moe_overlap, query_moe)` 存在 count=32 entries,但每个
   `op_scale=1.0`(不是 58 层)
4. 追 `base_backend.set_current_op`:它用 OverlapOp 的 `_scale_factor=1.0`
5. OverlapOp 内部调 inner ops 时,tracer 保留 outer scale
6. 根因:OverlapOp 没正确传 inner op 的 name/scale 给 tracer

**修复**:`operations.py::OverlapOp.query` 加 save/restore 逻辑,
inner op 调用前 `tracer.set_current_op(inner._name, inner._scale_factor)`,
调用后 restore。

**验证**:breakdown 现在显示 `* MoE Compute: 0.474 ms`(58 层合计),
语义正确。SDK TPOT 不变(因为 OverlapOp 的返回值逻辑没改)。

### 示例 4: Git LFS pointer 导致 PerfDatabase crash

**诊断链**:
1. `PerfDatabase("b200_sxm", "sglang", "simulation")` → `KeyError: 'nccl_dtype'`
2. 看 `load_nccl_data` 调用栈 → 文件存在但 CSV 缺列
3. `head nccl/2.27.3/nccl_perf.txt` → "version https://git-lfs..." 是 LFS stub
4. 根因:LFS 文件没拉,CSV DictReader 读 stub 时 header 当数据行

**修复**:加 `_read_csv_rows_or_none(path, required_col)` 辅助,如果
header 里没有 `required_col` 就当文件"不存在",返回 None。应用到所有
`load_*_data` 入口。

**验证**:simulation version 在所有系统下能加载。

---

## 已知未修的局限(长期跟踪)

把这里当做 TODO 池,每次发现或修复就更新:

| # | 局限 | 影响范围 | 暂行策略 |
|---|---|---|---|
| 1 | ~~Per-kernel launch overhead 不建模~~ | ~~BS=1 decode 仿真快 3-7×~~ | **已修**(2026-04):`_dispatch_with_trace` 对 final_ms < 50 µs 的 EMPIRICAL 路径加 5 µs。剩余残差 ~2×(MI355X conc=1 仍 0.53× FAIL)由 #5 MLA attention 补足 |
| 2 | `query_nccl` empirical scale 固定 0.8 | PCIe / XGMI alltoall/RS 略偏乐观(1.3-1.9×,仍 PASS) | ~~future: 按 (topology, op) 分桶~~ **已修**(commit `d756f1a`,2026-04) |
| 3 | MoE compute kernel 启动抖动(L20A 绑核 vs 不绑核 ±15%) | 实测噪音,不是仿真问题 | 取最优工况作 baseline |
| 4 | `OverlapOp.query` 返回 `max(a, b)` 但 breakdown 是 Σ,会过报 | breakdown 报告偏大 ~15-20% | ~~不影响 SDK TPOT,仅报告显示问题~~ **已修**(commit `e0a47f2`,2026-04,`overlap_parent/overlap_group` 标记 + 聚合层 filter loser-group) |
| 5 | MLA attention `mem_bytes` 把 KV 读取按 `fmha_quant.memory` 计(应按 `kvcache_quant.memory`) | 中/大 BS decode attention 过慢 2×(e.g. B200 TP8EP8 conc=128 ratio 2.41×);小 BS case 此偏差 accidentally 抵消了 #1 | 和 #1 耦合,要同时修才有净收益(见 Pattern E) |

---

## 扩展前自检清单

改动前:
```text
[ ] 看了当前 FAIL case 的 ratio 方向(过快/过慢)
[ ] 对照 Pattern A-D 是否可复用已知 fix
[ ] 如果不是已知 pattern,用 breakdown + trace dump 定位到具体 (op_name, query_fn)
[ ] 检查根因类型:yaml / 公式 / scale / trace emit / model graph
```

改动后:
```text
[ ] run_all 通过,或 FAIL 收敛(从 N× 降到 ≤ 2×)
[ ] 老 PASS case 没退化
[ ] 相关单测过(test_topology_bw, test_moe_alltoall_sol)
[ ] 更新 data/validation_*.md
[ ] Commit 写清楚:症状 → 根因 → 修复 → ratio 前后
```

---

## 维护约定

> 修复之前先理解:**仿真的职责是匹配物理现实,不是匹配某个实测**。
> 实测 case 是采样点,仿真公式要能覆盖整个参数空间。一个 case 的
> 过拟合往往会让其他 case 变差。

> 每次修复都要 commit 消息写清三段:症状、根因、验证。这样半年后
> 有人回头 `git blame` 能快速理解为什么是这个值。

> Yaml 常数变动必须带实测出处。没有出处的改动会被 revert。

> 涉及 SOL 公式的修改同时更新 `docs/topology_and_comm.md` 和
> `skills/add-sdk-trace-hook` 里的公式列。公式代码是唯一真源,
> 文档跟着代码走。
