---
name: add-measurement-data
description: >
  把新的硬件实测数据合入 aiconfigurator 仿真准确度验证标准的 skill。
  当你从厂商测试报告 / SemiAnalysis / NVIDIA DGX docs / 内部评测文档里
  拿到新的实测数据、要把它加入 `tools/validate/cases.py` 作为新的 PASS/FAIL
  gate 时使用。重点:每个 case 必须可追溯到具体数据源,不允许凭空添加。
metadata:
  author: chamuwlp
  version: '1.0'
---

# 新增实测数据到验证标准

## 触发场景

使用这个 skill,当且仅当:

1. 收到一份新的硬件实测报告(`data/xxx.md`、钉钉文档 excel、PDF 等)
2. 在 SemiAnalysis / MLPerf / NVIDIA 官方 blog / SGLang 官方 benchmark
   里看到了新的公开数据
3. 自己在真机上跑了一组 NCCL / 端到端 benchmark,想加入验证基线
4. 要把以前漏掉的测试维度(新模型、新并行度、新 concurrency)补进来

---

## 统一工作流

### 第一步:把原始实测数据放到 `data/`

**原始**数据(非衍生)的 md 或 csv 放在 `data/`,命名规则 `<系统>测试报告.md` 或
`<vendor>-<model>-benchmark.md`。对 SemiAnalysis 这种公开数据源,建议
`data/semianalysis_<snapshot_date>.md` 或直接在 `cases.py` 里嵌入引用 URL
+ entry_name。

例子(以后加新卡型时):
```
data/
  950PR测试报告汇报.md           ← 已有
  AMD MI355X 性能测试报告.md     ← 已有
  RTX PRO 5000测试报告.md        ← 已有
  集团L20A超节点交付&性能评测进展（10月）.md  ← 已有
  mi308x评测报告.md              ← 你新加的
  semianalysis_2026-05.md        ← 你新拉的
```

**重要**:不要把衍生分析(`validation_*.md`)和原始实测放一起。衍生的是
`tools/validate.run_all` 自动产出的,不叫"原始"。

### 第二步:识别数据属于哪个 Part

| 数据类型 | Part | cases.py 列表 |
|---|---|---|
| NCCL/HCCL/RCCL `bus_bw` 或 `algbw`(某个 collective 在 N 卡下的吞吐) | 1 | `BANDWIDTH_CASES` |
| 具体 (model, parallel, concurrency, ISL/OSL) 下的 decode TPOT / throughput | 2 | `E2E_CASES` |
| NVL72 / NVL36 等 scaleup 硬件的 TPOT(`num_gpus_per_rack` 语义相关) | 3 | `SCALEUP_CASES` 或 `NVL72_REGRESSION_CASES` |
| Prefill TTFT(未在现有框架中) | — | 现在没有这一层,TODO |

如果同一份 md 有三类数据混合(例如 950PR 报告里既有集合通信又有端到端),
那就拆到对应的三个列表里去。

### 第三步:往 `tools/validate/cases.py` 加 dataclass 实例

#### Part 1: BandwidthCase

```python
BandwidthCase("<system_yaml_name>", <n_gpus>, "<op>", <measured_bus_bw_GBps>,
              "<source 文件:行号>")
```

- `system`: aiconfigurator 里 `src/aiconfigurator/systems/<name>.yaml` 的文件名
  去掉 `.yaml`。新卡先按 `skills/add-gpu-system` 加好 yaml 再来。
- `op`: 严格对应 `query_nccl(op, ...)` 接受的字符串:
  `"all_reduce"`, `"alltoall"`, `"all_gather"`, `"reduce_scatter"`。
- `measured_bus_bw_GBps`: 实测 bus_bw(NCCL 口径:`algbw × (N-1)/N` for 非 AR,
  `×2(N-1)/N` for AR)。如果你的 md 只给 `algbw`,手动换算。
- `msg_bytes`: 默认 2 GiB(大 msg 饱和)。如果 md 只有小 msg,显式传
  `msg_bytes=8*1024*1024`。
- `source`: **必填**。写明到 "文件名 L<行号>"(纯本地 md) 或
  "<vendor URL> <section>"(公开资源)。

示例:
```python
BandwidthCase("mi308x", 8, "all_reduce", 342.5, "data/mi308x评测报告.md L124"),
```

#### Part 2: E2ECase

```python
E2ECase(
    note="<short id>",               # 表格显示用,例如 "MI308X TP8 conc=64"
    system="<yaml name>",
    model="<hf id or local proxy>",  # HF 被 sandbox 挡时用本地 proxy
    quant="nvfp4"/"fp8"/"float16",
    isl=8192, osl=1024,
    decode_num_gpus=8,
    decode_tp=8, decode_ep=1,
    decode_dp_attn=False,
    decode_num_worker=1,
    concurrency=64,
    measured_tps_per_gpu=...,        # 注意:这是 per-decode-GPU,不是总 TPS
    measured_tpot_ms=...,            # median TPOT in ms
    source="<origin>",
)
```

**关键注意**:
- `measured_tps_per_gpu` 口径要核对:SemiAnalysis 给的是
  `throughput_per_decode_gpu_tok_s`(= total / num_decode_gpus)。
- `decode_dp_attn`:SGLang 里是否启用 attention DP。参考 SemiAnalysis 字段
  `decode_dp_attn`。对 DP-attention + wide-EP 的 wide-EP 场景必须设 True。
- `decode_num_worker`:DP 实例数。concurrency 会被均分到各 worker。
- 如果模型在 HuggingFace 上 gated(R1-0528 / Qwen3.5-thinking)而我们
  sandbox 不能下载,用**架构同名的 public proxy**(`DeepSeek-V3` 替代
  `DeepSeek-R1`,`Qwen3-235B-A22B` 替代 `Qwen3-235B-A22B-Thinking-2507`)。
  在 `note` 或 `source` 里标明 proxy。

#### Part 3: ScaleupCase

```python
ScaleupCase(
    note="<short id>",
    system="gb200"/"gb300"/"vera_rubin",
    model="<hf id or proxy>",
    quant="...",
    isl=..., osl=...,
    parallel={"tp": 4, "dp": 1, "ep": 1, "moe_tp": 4},
    batch_size=128,                  # per-DP-rank batch(= per-worker-conc / dp)
    measured_tpot_ms=...,
    source="...",
)
```

`batch_size` 是 `aiconfigurator cli estimate` 语义的 per-DP-rank batch。
换算:`batch_size = (concurrency / num_worker) / dp`,其中 dp = 1
(非 dp_attn)或 dp = decode_tp(dp_attn=on)。

### 第四步:重跑 validation 验证

```bash
PYTHONPATH=. python -m tools.validate.run_all
```

**三种可能结果**:

1. **新 case 全 PASS** ← 最理想,仿真本来就准。直接 commit。
2. **新 case FAIL,但老 case 全 PASS** ← 说明仿真对这个新场景不够准。
   **不要改新 case 数据迎合仿真**。走 `skills/improve-sim-accuracy`,
   找根因 → 修 `_topology_bw` / yaml / scale_factor / 公式。
3. **新 case FAIL 且老 case 也部分 FAIL** ← 新 case 的引入暴露了原本
   被遗漏的偏差。这种时候尤其不要 hide(`PASS_HI` 调宽)。走
   `skills/improve-sim-accuracy`。

### 第五步:如果仿真确实改不好(架构性局限)

有些场景 SDK 当前架构表达不出(例如 per-kernel launch overhead 对 BS=1
decode 的主导)。这时候:

1. 在新 case 的 `source` 字段后附 `(known-limitation: <reason>)`
2. 在 `skills/improve-sim-accuracy/SKILL.md` 的"已知局限"章节追加一行
3. 把 case **仍保留在 cases.py**(继续 FAIL,作为跟踪),直到改进
4. `PASS_HI` **不要** 调宽到覆盖这类 case。让它 FAIL 是诚实的。

---

## 数据来源规范

每条 case 的 `source` 字段必须答三个问题:

1. **哪份资料**?(md 文件、URL、excel、内部 wiki)
2. **资料里的哪个位置**?(行号、section、entry_name、sheet 名)
3. **数据的原始口径**?(bus_bw vs algbw;per-gpu vs total;FP4 vs FP8 …)

允许的 source 写法例子:

| 来源类型 | source 写法 |
|---|---|
| 本 repo md | `data/mi308x测试报告.md L156` |
| 公开 URL | `https://lmsys.org/blog/2025-05-large-scale-ep/ table 3` |
| 公开代码库 | `github.com/SemiAnalysisAI/InferenceX tree/main/entries/dsr1-fp4-b200-dynamo-sglang.yaml` |
| 内部钉钉 doc | `DingTalk: <doc_id>#anchor_X02<id>` |
| 内部 wiki | `aliyuque.antfin.com/<path>` |
| 自测 | `selftest 2026-04-19 by @chamuwlp (raw: /tmp/nccl.log)` |

**不允许**的 source 写法:
- ❌ `"MI308X official"`(太宽泛)
- ❌ `"SemiAnalysis"`(没说是哪个 entry)
- ❌ 完全留空

---

## 何时要改变测试口径

如果实测条件和现有 cases 不兼容(比如 SemiAnalysis 改了归一化口径、
新实测用了小 msg 而不是大 msg),应当:

1. **新增一个条目到 `cases.py`,不要改旧的**。旧 case 是历史记录,
   对应的 source 是当时的条件。
2. 如果要废弃旧 case,在代码里加 `# DEPRECATED: <reason>` 注释,保留一
   个版本周期再删。

---

## 扩展前自检清单

改动前:
```text
[ ] 新数据来源已放 data/ 或有可引用的稳定 URL
[ ] 读懂原始口径:bus_bw vs algbw / per-gpu vs total / 量化位宽
[ ] 分清 Part 1/2/3
[ ] 找好对应的 aiconfigurator system yaml(没有就先走 add-gpu-system)
```

改动后:
```text
[ ] tools.validate.run_all 跑过
[ ] 新 case 的 source 字段非空且可回溯
[ ] 老 case 没被意外影响(比率变化 <5%)
[ ] 如果有 FAIL,已定位到仿真(看 improve-sim-accuracy)而不是调数据
[ ] data/validation_*.md 已更新(运行 run_all --report-dir data/)
```

---

## 维护约定

> 实测数据入库单向:从 `data/*.md` 原件 → `cases.py` dataclass。
> 不要反向(不要从 cases.py 反推去改 md)。

> 每次 PR 只加一类数据(同一份报告的同类 cases),不要一次混多种来源。

> 新加卡型优先补 Part 1(bandwidth)再补 Part 2/3,因为带宽层对仿真
> 的其他层都有支撑作用,带宽不准上面就不用看。
