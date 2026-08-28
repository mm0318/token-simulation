# prefill_breakdown

Prefill-only 延时 / 显存 / SDK 公式拆解分析工具(用于 PD 分离)。

**v2 关键变化**:本工具**不再自己实现 roofline**。报告里的每个算子数值都直接来自
SDK 的 trace hook(`src/aiconfigurator/sdk/perf_trace.py`),公式、中间量、silicon
/ empirical / SOL 分支路径都和 `aiconfigurator cli estimate` 用的 `PerfDatabase`
查询函数完全一致。读这个报告等于在"看 SDK 在想什么"。

## 快速开始

```bash
# 方式 1:用 quant 预设(最省事)
python -m tools.prefill_breakdown.analyze \
    --system h20 \
    --model Qwen/Qwen3.5-397B-A17B \
    --tp 8 --dp 1 --ep 8 \
    --quant fp8 \
    --db-mode hybrid \
    --isl 4096 \
    --ttft-slo 1 \
    --report prefill_analysis.md
```

> 默认 `--backend sglang`。要看 trtllm 行为加 `--backend trtllm`。

```bash
# 方式 2:逐维指定量化(和 `aiconfigurator cli estimate` 完全一致的 flag)
# 这里 gemm/moe 用 fp8_block,KV/FMHA/通信用 fp8 —— 没有内置预设能表达的组合
python -m tools.prefill_breakdown.analyze \
    --system h20 \
    --model Qwen/Qwen3.5-397B-A17B \
    --tp 8 --dp 1 --ep 8 \
    --db-mode hybrid --isl 4096 \
    --gemm-quant-mode fp8_block \
    --moe-quant-mode fp8_block \
    --kvcache-quant-mode fp8 \
    --fmha-quant-mode fp8 \
    --comm-quant-mode fp8 \
    --report prefill_analysis.md
```

语义:`--quant <preset>` 是 baseline(默认 `fp8`);**每个 `--xxx-quant-mode` 只
覆盖对应那一维**,不写就用 preset 值。所以 `--quant fp8 --gemm-quant-mode nvfp4`
等价于 "gemm=nvfp4,其余=fp8"。合法 enum 值从 SDK 自动导出,写错会立刻报告所
有合法值。报告 header 和 Configuration 小节都会打印**实际生效**的 5 种模式。

```bash
# 方式 3:多卡型对比(在 --system 后跟多个)
# 报告顶端会自动加一个"系统对比总览":
#   - 硬件规格对比(HBM bw/cap, tc_flops FP8/FP16, intra/inter-node bw, 拓扑)
#   - 端到端对比(TTFT / prefill tok/s/gpu / MFU / MBU / 显存)
#   - 大类耗时对比 + 差值 + 比率
#   - 瓶颈与根因:按大类给出主导性质(compute/memory/comm),
#                用硬件轴比率做"预测",和实测比对,方向一致则判定为根因
python -m tools.prefill_breakdown.analyze \
    --system h20 b300_sxm \
    --model Qwen/Qwen3.5-397B-A17B \
    --tp 8 --dp 1 --ep 8 --quant fp8 --db-mode sol \
    --isl 4096 --batch-size 4 \
    --report prefill_compare.md
```

**iso-workload 提示**:多卡型对比时,如果给定 `--batch-size N` 让两卡跑同样的
batch,得出的根因结论才严格有效;如果两卡都靠自己的 SLO max_bs(batch 不同),
报告会显式警告"本对比不是 iso-workload"。

每个 `(system, db-mode, ISL)` 组合都会生成一份完整报告,多个组合串接到同一个
Markdown 文件里。

## 报告包含什么

1. **Configuration** —— 这次跑的所有输入参数。
2. **End-to-End** —— TTFT / TPOT、显存分解、OOM 标志;以及从 tracer 汇总出的
   **SDK 自身口径的 MFU / MBU**(`Σ sol_math / Σ final` 和 `Σ sol_mem / Σ final`)。
3. **Category Breakdown** —— 按算子大类(GEMM / Attention / MoE Compute /
   MoE Communication / Communication / Linear Attention / Elementwise/Norm / …)
   聚合 ms 和占比。MoE Communication 行的"说明"列会显示具体走的通信原语:
   - `query_moe_alltoall_normal/ll`(DeepEP,需 `--enable-wideep`)
   - `query_nccl all_gather/reduce_scatter`(默认,与 SGLang 上游一致)
   - `query_trtllm_alltoall`(trtllm SM100+ WideEP)
4. **Magic Number Reference** —— 本次仿真里出现过的所有硬件常量和经验缩放因子,
   每个数都能指回到 `system_spec` YAML 的某个字段或 `perf_database.py` 里的
   一个命名 scale。包含新拓扑字段:`alltoall_bw_intra_Bps`、`inter_bw_Bps`、
   `eff_intra` / `eff_inter_normal/ll`、`interconnect_topology`。
5. **TTFT SLO Sweep**(用 `--ttft-slo`) —— 用 SDK 的 OOM 判定 + 真实 TTFT 二分
   找满足 SLO 的最大 prefill batch。
6. **逐算子推导(Per-Op Derivation)** —— **默认不输出**(报告会很长),用
   `--show-per-op` 打开。每个唯一 `(op_name, query_fn)` 给出独立小节,展示:
   - 调用的 `PerfDatabase.query_*` 方法
   - 实际走的 mode(`SOL` / `EMPIRICAL` / `SILICON` / `HYBRID`),以及是否命中
     silicon 表、HYBRID 回退原因
   - 所有**输入**(`m`, `n`, `k`, `quant`, `num_tokens`, `topk`, …)
   - 从 system YAML 读出的**硬件常量**(`tc_flops`, `mem_bw`,
     `intra_node_bw`, `alltoall_bw_intra_Bps`, …)
   - **公式文本**:`sol_math_ms`、`sol_mem_ms`、`sol_time_ms`、`empirical_ms`、
     `silicon_ms`,逐项对应 SDK 实际代码
   - **本次调用的中间量数值**(例如 `sol_math=0.289 ms, sol_mem=0.011 ms`)
   - **Final ms**(backend 真实累加的值) + 多次调用的 × 倍数

## CLI 参数

| Flag | 默认 | 用途 |
|---|---|---|
| `--system` | `h20` | 一个或多个系统 YAML(如 `h20 b300_sxm ascend_950pr`) |
| `--model` | Qwen/Qwen3.5-397B-A17B | HF 路径或本地 `config.json` 目录 |
| `--isl` | `[4096]` | 一个或多个输入序列长度 |
| `--tp` / `--dp` / `--ep` / `--moe-tp` | 1/1/1/1 | 并行度(`TP×DP = MoE_TP×EP` 约束) |
| `--quant` | `fp8` | 量化预设 baseline:`nvfp4` / `fp8` / `fp8_block` / `float16` |
| `--gemm-quant-mode` | preset | 覆盖 preset 的 gemm 量化(从 `GEMMQuantMode` 自动导出) |
| `--moe-quant-mode` | preset | 覆盖 preset 的 moe 量化(`MoEQuantMode`) |
| `--kvcache-quant-mode` | preset | 覆盖 preset 的 KV cache 量化(`KVCacheQuantMode`) |
| `--fmha-quant-mode` | preset | 覆盖 preset 的 FMHA 量化(`FMHAQuantMode`) |
| `--comm-quant-mode` | preset | 覆盖 preset 的通信量化(`CommQuantMode`) |
| `--db-mode` | `[hybrid]` | 一个或多个 `silicon` / `hybrid` / `empirical` / `sol` |
| `--backend` | **`sglang`** | `sglang` / `trtllm` / `vllm`(全局已对齐 sglang 默认) |
| `--backend-version` | `None` | 显式指定数据库版本(默认取最新,`None` → 自动) |
| `--enable-wideep` / `--no-enable-wideep` | **OFF** | 启用 wide-EP / DeepEP 路径。默认 OFF 与 SGLang 上游 `--moe-a2a-backend=none` 一致;详见下面「DeepEP 何时打开」 |
| `--batch-size` | `1` | Prefill batch size(disagg 典型值);`--ttft-slo` 设置时自动找 max_bs |
| `--ttft-slo` | `None` | TTFT SLO(秒),触发最大 BS 二分搜索 |
| `--show-per-op` | **OFF** | 输出"逐算子推导"段(默认关掉,因为很长) |
| `--top-k` | `10` | Per-Op Derivation 展开 top-K 贵算子(仅在 `--show-per-op` 时生效) |
| `--expand-all` | OFF | 展开全部算子(可能很长;仅在 `--show-per-op` 时生效) |
| `--report` | stdout | Markdown 输出路径 |
| `--json` | `None` | 可选:导出 raw trace + summary JSON |

## DeepEP 何时打开(`--enable-wideep`)

DeepEP / wide-EP 路径默认 **OFF**。这个默认刻意对齐 SGLang 自己的
`--moe-a2a-backend=none`,因为:

- SGLang 官方文档把 DeepEP 归类为 "**large-scale EP deployments only**"
- DeepEP 强约束 `ep_size == tp_size`;在 `ep < tp` 配置下强行打开会被
  SGLang 隐式提升 ep_size,改变了用户实际的并行结构
- DeepEP 的"asymmetric NVLink+RDMA forwarding"是为 DeepSeek-V3 的
  group-limited gating 设计;Qwen3 / Qwen3.5 / Qwen3-Next 这种**均匀**
  top-k 路由下这个优化失效,通信量反而更大
- DeepEP normal 模式禁用 CUDA graph,小 batch 下负优化

**建议加 `--enable-wideep` 的场景**:

- DeepSeek-V3 / V3.2 / R1 + EP ≥ 8 或跨节点 EP
- "如果我把 X 模型切成 DeepEP 部署,通信会怎样"的对照仿真

报告会在 MoE Communication 行明确标出走的是哪条路径,可以一眼看到默认/wideep
两种结果差异。详见 `docs/topology_and_comm.md`。

## 拓扑感知

集合通信耗时由 `PerfDatabase._topology_bw(num_gpus, role)` 统一计算,基于
`interconnect_topology` ∈ {`nvswitch`, `fullmesh`} 和 `num_gpus_per_node`(=高速
互联域大小)。MoE alltoall(`query_moe_alltoall_normal/ll`)进一步按
intra / inter-node 拆分流量并应用拓扑特定的效率因子。完整规则见
`docs/topology_and_comm.md`。

报告底部"魔数常量汇总"会显式列出本次跑用到的拓扑相关字段
(`intra_node_bw`、`inter_node_bw`、`alltoall_bw_intra_Bps`、`eff_intra` 等),
方便对照。

## 如何读一个 derivation 小节

需要先加 `--show-per-op`。以一个 `query_gemm` 的 Full-Attention QKV GEMM 为例:

```
### `context_qkv_gemm`  → `query_gemm`

- Multiplicity in this run: ×15,  Σ final = 1.24 ms
- Mode: `HYBRID`,  silicon_hit=False,  fallback=`silicon_miss->empirical (scale=0.8)`

**Inputs**
| m | n | k | quant_mode | ... |

**Hardware constants**  (from system_spec)
| tc_flops | mem_bw |

**Formula**
- sol_math_ms = 2 * m * n * k / tc_flops * 1000
- sol_mem_ms  = quant.memory * (m*n + m*k + n*k) / mem_bw * 1000
- sol_time_ms = max(sol_math_ms, sol_mem_ms)
- empirical_ms = sol_time_ms / scale_factor  (scale=0.8)
- silicon_ms  = table_lookup(m, n, k, quant_mode)  ...

**Intermediate values (this call)**
| sol_math_ms | sol_mem_ms | sol_time_ms | bound | scale_factor |

**Final** = `0.083 ms`  (one invocation;  ×15 aggregated = 1.24 ms)
```

公式文本是从 `perf_database.py` 里一字一句抄出来的;输入、硬件常量、中间量都是
**这次调用实际跑的数值**。SDK 的 `query_*` 公式有改动,公式文本必须同步更新 ——
约定写在 `skills/add-sdk-trace-hook/SKILL.md`。

## Python API

工具是 `tools/breakdown_core.py` 的薄封装。程序里直接调用:

```python
from tools.breakdown_core import RunConfig, run_phase, render_report

cfg = RunConfig(
    system="h20", model="Qwen/Qwen3.5-397B-A17B",
    tp=8, dp=1, ep=8, moe_tp=1,
    quant="fp8", db_mode="sol",
    isl=4096, osl=1, batch_size=1,
    backend="sglang",            # 默认 sglang
    enable_wideep=False,         # 默认 OFF;True 开 DeepEP
)
run = run_phase(cfg, phase="prefill")
md = render_report(run, show_per_op=False)   # 默认不输出 Per-Op Derivation
md_full = render_report(run, show_per_op=True, top_k=10)  # 完整版
# run.tracer.entries 就是 TraceEntry 列表,想自己分析可以直接遍历
```

## 给 SDK 加新算子时

SDK 新增一个 `query_*` 方法时,报告里这个算子的 derivation 会缺失,直到在它的
return 之前加上 `self._emit_trace(...)`。完整模板见
**`skills/add-sdk-trace-hook/SKILL.md`**。
