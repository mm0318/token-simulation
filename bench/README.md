# `bench/` — 仿真器准确度评测框架

面向 `aiconfigurator` 仿真器与真实硬件测量之间差距的**定量、基于公开 ground truth** 的准确度评测框架。
它被设计为 autoresearch 式迭代的**唯一 KPI 来源**——任何对仿真器的改动都应以本框架报出的数字作为评判标准。

单一的 golden KPI 是 **D4 吞吐 MAPE**（SLA 约束下的 per-GPU token/s）。其他维度是支撑信号。

---

## 1. 设计架构

### 1.1 五个准确度维度

| 维度 | 衡量对象 | 对比目标 | Ground truth 格式 |
| --- | --- | --- | --- |
| **D1** | 单算子 kernel 延迟（GEMM / attention / MoE / …） | `systems/data/*_perf.txt` silicon CSV | JSONL：对 CSV 的采样规则，而非原始数字 |
| **D2** | 集合通信带宽（NCCL / HCCL / RCCL / DeepEP） | `PerfDatabase.query_nccl()` | JSONL：每行一个 `bus_bw` 实测点 |
| **D3** | 端到端延迟（tpot / ttft / 视频 `total_s`） | 仿真器（LLM / VL / 视频生成后端） | JSONL：每行一个延迟测量值 |
| **D4** ⭐ | **SLA 约束下的吞吐**——`tpot_ms ≤ X` 下最大 `tok/s/GPU` | 仿真器的 batch-sweep | JSONL：`(model, system, parallelism, sla, measured_max_tps_per_gpu)` |
| **D5** | NVL72 / wide-EP 扩展（num_gpus ≥ 16，EP ≥ 16） | 大规模下的仿真器 | JSONL：与 D3 结构一致，但仅限大规模配置 |

**D3 与 D4 严格分离**：D3 衡量*延迟*，D4 衡量*吞吐*。
只给出 `tps_per_gpu` 而没有 SLA 上下文的行必须归入 D4（需要 `sla.tpot_ms_max`）；只给出 `tpot_ms` 的行归入 D3。

### 1.2 目录布局

```
bench/
├── README.md                             ← 本文件
├── schemas/                              ← JSON Schema (draft-2020-12)，每维一份
│   ├── d1_per_op.schema.json
│   ├── d2_comm.schema.json
│   ├── d3_e2e_latency.schema.json
│   ├── d4_e2e_throughput.schema.json     ← 带 const per_gpu_convention
│   └── d5_scale_up.schema.json           ← 带 const per_gpu_convention
├── ground_truth/                         ← 实测数据，每子类别一个 *.jsonl
│   ├── d1_per_op/    gemm.jsonl
│   ├── d2_comm/      nccl.jsonl
│   ├── d3_e2e_latency/  llm.jsonl  vl.jsonl  video_gen.jsonl
│   ├── d4_e2e_throughput/  decode.jsonl
│   └── d5_scale_up/  llm.jsonl
└── reports/
    ├── baseline.json  + baseline.md      ← 指向当前基线的稳定入口
    └── <git-sha>.json + <git-sha>.md     ← run_all 每次运行一份快照
```

Runner 代码位于 `tools/validate/`：

```
tools/validate/
├── loader.py           ← JSONL + schema 校验器（零外部依赖）
├── metrics.py          ← MAPE、几何均值、P50/P90、PASS@strict/loose
├── run_all.py          ← 编排器，生成 reports/<sha>.{json,md}
├── compare.py          ← 对比两份报告（CI 风格的回归检查）
└── dimensions/
    ├── d1_per_op.py            （对 silicon CSV 采样，调 query_gemm）
    ├── d2_comm.py              （调 PerfDatabase.query_nccl）
    ├── d3_e2e_latency.py       (LLM → breakdown_core.run_phase；
    │                            VL → simulate_vl_latency；
    │                            video → sdk.wan.simulate)
    ├── d4_throughput.py        （batch-sweep，找 SLA 约束下最大 batch）
    └── d5_scale_up.py          （num_gpus ≥ 16 的 LLM）
```

### 1.3 Per-GPU 约定（D4 / D5）

D4 与 D5 schema 都要求 `per_gpu_convention` 字段，其值为常量字符串 `"aggregate_tps / num_gpus"`。
schema 用 `const` 关键字强制拒绝任何缺失该字段的行。这样就封堵了一类历史 bug——把聚合吞吐错报成 per-GPU 吞吐。

如果数据源给出的是聚合 tok/s（例如 "8-GPU 推理达到 3200 tok/s"），请**先除以 `num_gpus`** 再填到 `measured.max_tps_per_gpu`。

### 1.4 指标

每个维度 runner 都会产出五个数字：

| 指标 | 公式 | 用途 |
| --- | --- | --- |
| **MAPE** | `mean(|sim - measured| / measured)` | 主要报告指标 |
| **geomean_ratio** | `exp(mean(ln(sim / measured)))` | 对称、抗离群 |
| **P50 / P90** of `sim / measured` | — | 分布尾部特征 |
| **PASS@strict** | `|ratio - 1| < 0.15`  (±15%) | 严格准确度门禁 |
| **PASS@loose** | `1/1.5 ≤ ratio ≤ 1.5`  (±50%) | 宽松合理性门禁 |

汇总 KPI：

- **Golden 单一数字**：`D4_throughput.MAPE`（autoresearch 的主优化目标）
- **Overall geomean**：按每维的用例数加权

门禁阈值：

- **Release 门禁**：`D4 MAPE ≤ 0.20`（`run_all.py` 违反时非零退出；可用 `--no-exit-gate` 绕过）
- **PR 回归门禁**：任一维度 MAPE 相对基线恶化超过 5%（`compare.py` 非零退出）

### 1.5 当前 ground-truth 覆盖（134 个用例）

| 维度 | JSONL 行数 | 参与打分 | 数据源 |
| --- | ---: | ---: | --- |
| D1 per_op | 2 条采样规则 → 59 个 silicon 样本 | 59 | `systems/data/b200_sxm/trtllm/1.2.0rc5/gemm_perf.txt`、H200 同版本 |
| D2 comm | 33 | 33 | 950PR HCCL、AMD MI355X、B300 NVSwitch、RTX Pro 5000、H100/H200/A100 nccl-tests、GB200 NVL72 |
| D3 e2e_latency | 66（35 打分，31 跳过） | 35 | SemiAnalysis InferenceX、NVIDIA 开发者博客、vLLM recipes / 博客、LMSYS、gpustack.ai、MLPerf v5.0/v5.1、morphicfilms、xDiT、LightX2V |
| D4 e2e_throughput | 5 | 5 | SemiAnalysis InferenceX（配对的 `(batch, tpot, tps)` 峰值点） |
| D5 scale_up | 2 | 2 | SemiAnalysis InferenceX（DS-V3 DP32EP32 回归） |

未参与打分的行分三类（都在 runner 的 `note` 字段里记录）：(a) 本地未缓存该 HF config；(b) 并行维度组合当前 `WanParallelConfig` 不可表达；(c) 缺少必要指标键（例如 D3 需要 `tpot_ms`，但数据源只给了 `tps_per_gpu`）。

---

## 2. 一键运行

```bash
# 全量 5 维度运行，写入 bench/reports/<git-sha>.{json,md}
#   传 --tag baseline 时同时刷新 bench/reports/baseline.{json,md}
python3 -m tools.validate.run_all --tag baseline --no-exit-gate

# 只跑部分维度（快速迭代）
python3 -m tools.validate.run_all --dims D2,D4 --no-exit-gate

# 单维度检视
python3 -c "from tools.validate.dimensions.d4_throughput import run; r = run(); \
            [print(f\"{c['id']:50s} ratio={c.get('ratio',0):.2f}x\") for c in r.cases]"

# 只做 schema 校验、不跑仿真
python3 -m tools.validate.loader --validate-schema

# 回归检查：当前 HEAD 的报告 vs baseline
python3 -m tools.validate.run_all --no-exit-gate                 # 写出 bench/reports/<sha>.json
python3 -m tools.validate.compare bench/reports/baseline.json \
                                  bench/reports/<sha>.json       # MAPE 恶化 >5% 时 exit 1
```

默认的 release 门禁（不带 `--no-exit-gate` 的 `run_all`）强制 `D4 MAPE ≤ 0.20`。当前基线 D4 MAPE 为 `0.890`——**远高于门禁**——这正是还需要继续校准的真实空间。

---

## 3. 当前基线（commit `19c84ab`）

**134 个用例，整体几何平均比值 0.831。**

| 维度 | 用例数 | MAPE | Geomean | P50 | P90 | PASS@±15% | PASS@±50% |
|---|---:|---:|---:|---:|---:|---:|---:|
| D1 per_op         | 59 | 0.197 | 0.793 | 0.848 | 0.901 |  47.5% |  86.4% |
| D2 comm           | 33 | 0.725 | 1.306 | 1.050 | 2.842 |  57.6% |  60.6% |
| D3 e2e_latency    | 35 | 0.443 | 0.762 | 0.831 | 1.551 |   8.6% |  57.1% |
| **D4 throughput** ⭐ | **5** | **0.890** | 0.099 | 0.077 | 0.178 |   0.0% |   0.0% |
| D5 scale_up       |  2 | 0.772 | 1.772 | 1.772 | 1.787 |   0.0% |   0.0% |

### 最差 10 个用例（`|ratio − 1|` 最大）

| 排名 | 维度 | 用例 | 实测 | 仿真 | 比值 |
|---:|---|---|---:|---:|---:|
|  1 | D2 | `gb200.all_reduce.12gpu.17gib.ring`                | 196.7  | 1440.0 | 7.32× |
|  2 | D2 | `gb200.all_reduce.12gpu.17gib.tree`                | 234.4  | 1440.0 | 6.14× |
|  3 | D2 | `gb200.all_reduce.24gpu.17gib.ring`                | 393.7  | 1440.0 | 3.66× |
|  4 | D2 | `gb200.all_reduce.24gpu.17gib.tree`                | 485.7  | 1440.0 | 2.96× |
|  5 | D3 | `dsv3.b200.tp8ep8.nvfp4.isl8192_osl1024.c128`      |  22.0  |   54.3 | 2.47× |
|  6 | D2 | `a100_sxm.all_reduce.8gpu.128mib`                  | 204.4  |  480.0 | 2.35× |
|  7 | D2 | `a100_sxm.all_reduce.8gpu.512mib`                  | 225.5  |  480.0 | 2.13× |
|  8 | D3 | `qwen3-235b.h100.tp8.fp8.vllm`                     | 169.5  |    5.6 | 0.03× |
|  9 | D4 | `dsv3.gb300.dp32ep32.nvfp4.decode.sla18ms`         | 7120.6 |  485.4 | 0.07× |
| 10 | D4 | `dsv3.b200.tp8.nvfp4.decode.sla18ms`               | 2413.3 |  169.7 | 0.07× |

### 基线暴露出的问题

**D2（通信）—— MAPE 72.5%**：主要被 GB200 NVL72 和 A100 用例拖累——仿真器对这些拓扑返回常数带宽（`1440.0` / `480.0`）：NCCL 性能模型在 NVL72 partition 上没区分 ring 与 tree 协议，A100 经验缩放因子在超大消息下也没有衰减。**最差用例 7.32×**。

**D3（延迟）—— MAPE 44.3%，严格通过率仅 8.6%**：wide-EP DeepSeek 配置系统性过估 TPOT ~1.75–2.47×（DP-attention all-to-all 建模方式不匹配）；Qwen3-235B H100 batch=8 出现一个极端欠估（`ratio 0.03`），该配置下 MoE expert routing 代价未建模。

**D4（吞吐，GOLDEN）—— MAPE 89.0%，任一阈值通过率均为 0%**：仿真器对 DS-V3 的 per-GPU 吞吐预测值比 SemiAnalysis 实测低 5–13 倍。这是整个项目中最大的单一仿真偏差，**降低 D4 MAPE 是 autoresearch 的首要目标**。

**D5（NVL72 扩展）—— MAPE 77.2%**：与 D3 同类的 DP-attn wide-EP 偏差，在 32-GPU 规模下进一步放大。

---

## 4. 补充 ground-truth 数据

每一行都必须给出可引用的 URL，以及足够复现的配置细节。**编造的数字比没有更糟**。

### 4.1 典型流程

1. 选出匹配的维度：延迟 → D3；SLA 下吞吐 → D4；NVL72 ≥16 GPU → D5；NCCL → D2；silicon kernel 数据 → D1。
2. 打开对应的 `bench/schemas/<dim>.schema.json`，查阅必填字段。
3. 往对应的 `bench/ground_truth/<dim>/*.jsonl` 追加一行 JSON 对象。
4. 校验：`python3 -m tools.validate.loader --validate-schema`。
5. 重跑该维度并检视新用例：`python3 -m tools.validate.run_all --dims D2`。

### 4.2 示例 —— 新增 NCCL 测量

追加一行到 `bench/ground_truth/d2_comm/nccl.jsonl`：

```json
{"id": "h200_sxm.all_reduce.8gpu.16mib.fp16", "system": "h200_sxm", "num_gpus": 8, "topology": "nvswitch", "operation": "all_reduce", "dtype": "float16", "message_size_bytes": 16777216, "measured_bus_bw_GBs": 390.0, "source": "https://github.com/NVIDIA/nccl-tests#L123", "timestamp": "2026-04-20"}
```

### 4.3 示例 —— 新增 D4 吞吐点

**重要**：该测量必须是 *SLA 约束下的最大吞吐*工作点（例如固定 TTFT/TPOT 上限的 batch-sweep 峰值点）。某个任意请求速率下的单点 *不是* D4 用例。SemiAnalysis InferenceX 的数据之所以合格，是因为它明确公布了这个峰值。

追加一行到 `bench/ground_truth/d4_e2e_throughput/decode.jsonl`：

```json
{"id": "qwen3-235b.gb200.dp32ep32.fp8.decode.tpot50ms", "phase": "decode", "model_hf_id": "Qwen/Qwen3-235B-A22B-FP8", "system": "gb200", "num_gpus": 32, "backend": "sglang", "backend_version": "0.5.6.post2", "parallelism": {"dp": 32, "ep": 32, "dp_attn": true}, "dtype": "fp8", "workload": {"isl": 8192, "osl": 1024, "num_workers": 1}, "sla": {"tpot_ms_max": 50}, "measured": {"max_tps_per_gpu": 68.2, "at_batch_size": 64, "at_tpot_ms": 48.7}, "per_gpu_convention": "aggregate_tps / num_gpus", "source": "<URL>"}
```

### 4.4 数据源清单（当前已收录）

仓库内已有：

- `data/950PR测试报告汇报.md` —— 昇腾 950PR HCCL
- `data/AMD MI355X 性能测试报告.md` —— MI355X RCCL + B300 SXM NVSwitch
- `data/RTX PRO 5000测试报告.md` —— RTX Pro 5000 PCIe
- `data/集团L20A超节点交付&性能评测进展（10月）.md` —— L20A NVL72（DS-R1 / Qwen3-235B）
- SemiAnalysis InferenceX（镜像 JSON 快照；2026-04-19）

从公开源收录（见每行的 `source` URL）：

- NVIDIA 开发者博客、NVIDIA TRT-LLM 性能博客
- vLLM 博客、vLLM recipes、vLLM Project GitHub issues
- SGLang 博客 / LMSYS 博客
- gpustack.ai 性能实验室
- MLPerf Inference v5.0、v5.1（HPCwire 报告、Nebius）
- morphicfilms Wan2.2 优化博客
- xDiT 性能文档（HunyuanVideo、ConsisID）
- LightX2V benchmark
- NVIDIA NCCL / NCCL-tests GitHub issues (#149, #272, #290, #1801)

---

## 5. Autoresearch 集成

本框架的存在就是为了驱动仿真器的迭代改进：

1. 贡献者（人类或 agent）提交一次仿真器变更。
2. CI 跑 `python3 -m tools.validate.run_all`，生成 `bench/reports/<sha>.json`。
3. `python3 -m tools.validate.compare bench/reports/baseline.json bench/reports/<sha>.json` 给出每维度的 MAPE 差异。
4. 只要任何一维 MAPE 相对恶化 > 5%，PR 就会被标红。改动要么**改进核心 KPI**，要么**被拒**。
5. 当 `D4_throughput.MAPE` 跌到 0.20 以下（或低于之前的基线），release 门禁翻绿，基线指针向前推进（`run_all --tag baseline`）。

基线替换是一次**主动、经过 review 的动作**——`compare.py` 会精确列出哪些维度改进、哪些回归、哪些持平。

---

## 6. 已知偏差与后续工作

在代码中记录在案，避免未来的贡献者踩坑：

| 差距 | 影响维度 | 当前近似 | 校准来源 |
| --- | --- | --- | --- |
| GB200 NVL72 partition 带宽 | D2 | 仿真器返回节点内 BW 常量 | 需要 NVL72-aware NCCL 模型（A5） |
| Wide-EP DP-attn all-to-all | D3 / D5 | 当单次 all-to-all 处理 | 需要 DeepEP 成本建模 |
| Per-GPU vs 聚合吞吐 | D4 | 仿真器给的是 per-GPU 估计 | SLA-sweep 逻辑正确，计算模型偏乐观 |
| HunyuanVideo MMDiT 联合 self-attn | D3 video_gen | 当 Wan 风格的 self-attn + cross-attn 分开处理 | 后续补 op variant |
| ConsisID / CogVideoX expert FFN | D3 video_gen | 用普通 SwiGLU 近似 | roofline 下 ~5% 偏差可接受 |
| Qwen2.5-VL 窗口化 SWA | D3 vl_compound | 按 full self-attn 近似 | attn FLOPs 多算 ~1.5× |
| InternViT / SigLIP 视觉算子 | D3 vl_compound | 通用 ViT 算子 | 结构正确，仅维度不同 |

上表中的每一项在数据集里都已经有对应的 ground-truth 行——一次 A5 风格的校准 pass 会**自动**度量出改进幅度。
