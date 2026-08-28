# decode_breakdown

Decode-only 延时 / 显存 / SDK 公式拆解分析工具(用于 PD 分离)。

**v2 关键变化**:本工具**不再自己实现 roofline**。报告里的每个算子数值都直接来自
SDK 的 trace hook(`src/aiconfigurator/sdk/perf_trace.py`),公式、中间量、silicon
/ empirical / SOL 分支路径都和 `aiconfigurator cli estimate` 用的 `PerfDatabase`
查询函数完全一致。读这个报告等于在"看 SDK 在想什么"。

## 快速开始

```bash
# 方式 1:用 quant 预设(最省事) + 批次扫描 + max-BS OOM 二分
python -m tools.decode_breakdown.analyze \
    --system h20 --model Qwen/Qwen3.5-397B-A17B \
    --tp 1 --dp 8 --ep 8 --quant fp8 --db-mode sol \
    --isl 4000 --osl 2000 \
    --batch-sweep 1 32 128 237 \
    --find-max-batch \
    --report decode_analysis.md
```

> 默认 `--backend sglang`。要看 trtllm 行为加 `--backend trtllm`。

```bash
# 方式 2:逐维指定量化(和 `aiconfigurator cli estimate` 完全一致的 flag)
# 例如:gemm/moe 用 fp8_block,KV/FMHA/通信用 fp8
python -m tools.decode_breakdown.analyze \
    --system h20 --model Qwen/Qwen3.5-397B-A17B \
    --tp 1 --dp 8 --ep 8 \
    --db-mode sol --isl 4000 --osl 2000 --batch-size 30 \
    --gemm-quant-mode fp8_block \
    --moe-quant-mode fp8_block \
    --kvcache-quant-mode fp8 \
    --fmha-quant-mode fp8 \
    --comm-quant-mode fp8 \
    --report decode_analysis.md
```

```bash
# TPOT SLO:找满足 SLO 的最大 per-DP batch
python -m tools.decode_breakdown.analyze \
    --system h20 --model Qwen/Qwen3.5-397B-A17B \
    --tp 1 --dp 8 --ep 8 --quant fp8 --db-mode sol \
    --isl 4000 --osl 2000 \
    --tpot-slo 50
```

语义:`--quant <preset>` 是 baseline(默认 `fp8`);**每个 `--xxx-quant-mode`
只覆盖对应那一维**,不写就用 preset 值。合法 enum 值从 SDK 自动导出,写错
会立刻报告所有合法值。报告 header 和 Configuration 小节都会打印**实际生效**
的 5 种模式,避免 preset + override 搞混。

```bash
# 方式 3:多卡型对比(在 --system 后跟多个)
# 报告顶端会自动加一个"系统对比总览"小节:
#   - 硬件规格对比(HBM bw/cap, tc_flops FP8/FP16, intra/inter-node bw, 拓扑)
#   - 端到端对比(TTFT/TPOT/tok/s/gpu/MFU/MBU/mem)
#   - 大类耗时对比 + 差值 + 比率
#   - 瓶颈与根因:按大类给出主导性质(compute/memory/comm),
#                用硬件轴比率做"预测",和实测比对,方向一致则判定为根因
python -m tools.decode_breakdown.analyze \
    --system h20 b300_sxm \
    --model Qwen/Qwen3.5-397B-A17B \
    --tp 1 --dp 8 --ep 8 --quant fp8 --db-mode sol \
    --isl 4000 --osl 2000 --batch-size 100 \
    --report decode_compare.md
```

**iso-workload 提示**:当两个系统 batch 不同(例如都用了各自 SLO 下的 max_bs),
报告会显式警告"本对比不是 iso-workload",因为硬件比率推导出的预测和实测不会
重合。**想要严格的硬件对比,给一个共同的 `--batch-size N`**。

多个 `--system` / `--db-mode` / `--isl` / `--batch-sweep` 都可以组合,报告会为每
个组合生成一段完整 breakdown,串接到同一个 Markdown 文件里。

## 报告包含什么

每段针对一个 `(system, db-mode, ISL, batch)`:

1. **Configuration** —— 本次跑的全部输入参数。
2. **End-to-End** —— Decode 每步延时、TPOT、tokens/s/gpu、显存分解、OOM 标志、
   **SDK 自身口径的 MFU / MBU**(`Σ sol_math / Σ final` 和 `Σ sol_mem / Σ final`)。
3. **Category Breakdown** —— 按算子大类(GEMM / Attention / MoE Compute /
   MoE Communication / Communication / Linear Attention / Elementwise/Norm / …)
   聚合 ms 和占比。MoE Communication 行的"说明"列会显示具体走的通信原语:
   - `query_moe_alltoall_normal/ll`(DeepEP,需 `--enable-wideep`)
   - `query_nccl all_gather/reduce_scatter`(默认,与 SGLang 上游一致)
   - `query_trtllm_alltoall`(trtllm SM100+ WideEP)
4. **Magic Number Reference** —— 本次跑用到的所有硬件常量 + 经验缩放因子。包含
   新拓扑字段:`alltoall_bw_intra_Bps`、`inter_bw_Bps`、`eff_intra` /
   `eff_inter_normal/ll`、`interconnect_topology`。
5. **Max per-DP batch**(用 `--find-max-batch` 或 `--tpot-slo`) —— 用 SDK 的
   `summary.check_oom()` 和真实 TPOT 二分找最大 per-DP batch size。
6. **逐算子推导(Per-Op Derivation)** —— **默认不输出**(报告会很长),用
   `--show-per-op` 打开。每个唯一 `(op_name, query_fn)` 独立小节,展示:
   - 调用的 `PerfDatabase.query_*` 方法
   - 实际走的 mode 和 silicon 命中/回退信息
   - 所有**输入**(`num_tokens`, `hidden`, `topk`, `moe_ep_size`, …)
   - 从 system YAML 读出的**硬件常量**
   - **公式文本**(`sol_math_ms`, `sol_mem_ms`, `sol_time_ms`, `empirical_ms`,
     `silicon_ms`)
   - **本次调用的中间量数值** + Final ms + 多次调用 × 倍数

## CLI 参数

| Flag | 默认 | 用途 |
|---|---|---|
| `--system` | `[h20]` | 一个或多个系统 YAML |
| `--model` | Qwen/Qwen3.5-397B-A17B | HF 路径或本地 `config.json` 目录 |
| `--isl` / `--osl` | `[4096]` / `1024` | 输入 / 输出序列长度 |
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
| `--batch-size` | `None` | per-DP-rank batch size(主运行;默认 1 或 SLO/显存上限) |
| `--batch-sweep` | `None` | 多个 batch size:每个都会产出一段完整 breakdown |
| `--tpot-slo` | `None` | TPOT SLO(ms),触发最大 BS 二分 |
| `--find-max-batch` | OFF | 仅用显存边界找 max BS,不设 TPOT SLO |
| `--show-per-op` | **OFF** | 输出"逐算子推导"段(默认关掉,因为很长) |
| `--top-k` | `10` | Per-Op Derivation 展开 top-K 贵算子(仅在 `--show-per-op` 时生效) |
| `--expand-all` | OFF | 展开全部算子(仅在 `--show-per-op` 时生效) |
| `--stride` | `32` | Decode 步进步长(小 = 更准、更慢) |
| `--report` | stdout | Markdown 输出路径 |
| `--json` | `None` | 导出 raw trace + summary JSON |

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

报告会在 MoE Communication 行明确标出走的是哪条路径。详见
`docs/topology_and_comm.md`。

## 拓扑感知

集合通信耗时由 `PerfDatabase._topology_bw(num_gpus, role)` 统一计算,基于
`interconnect_topology` ∈ {`nvswitch`, `fullmesh`} 和 `num_gpus_per_node`(=高速
互联域大小)。MoE alltoall(`query_moe_alltoall_normal/ll`)进一步按
intra / inter-node 拆分流量并应用拓扑特定的效率因子。完整规则见
`docs/topology_and_comm.md`。

报告底部"魔数常量汇总"会显式列出本次跑用到的拓扑相关字段
(`intra_node_bw`、`inter_node_bw`、`alltoall_bw_intra_Bps`、`eff_intra` 等),
方便对照。

## Per-DP vs 全局 batch

Decode 在 `attention_dp_size=DP` 下每个 DP rank 处理自己的一份 batch。本工具的
`--batch-size` 是 **per-DP-rank** 的值,和 SDK / `aiconfigurator cli estimate`
的 `--decode-batch-size` 语义一致。报告会同时给出:
- per-DP batch(per-GPU,内存公式用)
- 全局 batch = per-DP × DP(集群级并发)

## 如何读一个 derivation 小节

需要先加 `--show-per-op`。以 Qwen3.5-397B decode 的 MoE 算子为例:

```
### `generation_gdn_moe`  → `query_moe`

- Multiplicity in this run: ×1,  Σ final = 0.168 ms
- Mode: `SOL`

**Inputs**
| num_tokens=240, hidden_size=4096, inter_size=1024, topk=10, num_experts=512,
| moe_tp_size=1, moe_ep_size=8, quant=fp8, is_gated=True, num_gemms=3,
| experts_per_gpu=64, tokens_per_gpu=300 |

**Hardware constants** (from system_spec)
| float16_tc_flops = 148 TFLOPS |
| mem_bw           = 4.8 TB/s   |

**Formula**
- ops         = num_tokens*topk * hidden * inter * num_gemms * 2 / moe_ep / moe_tp
- bytes       = quant.mem * ( tokens_per_gpu*hidden*2 + tokens_per_gpu*inter*num_gemms/moe_tp
                              + hidden*inter*num_gemms/moe_tp * min(experts_per_gpu, tokens_per_gpu) )
- sol_math_ms = ops / (float16_tc_flops * quant.compute) * 1000
- sol_mem_ms  = bytes / mem_bw * 1000
- sol_time_ms = max(sol_math_ms, sol_mem_ms)
- empirical_ms = sol_time_ms / 0.4   (MoE kernels typically 40% of SOL)
- silicon_ms  = table_lookup(num_tokens) per backend

**Intermediate values (this call)**
| sol_math_ms | sol_mem_ms | sol_time_ms | bound | scale_factor |

**Final** = `0.168 ms`
```

公式文本和代码里的 `query_moe.get_sol()` 一字不差地对应;输入、硬件常量、中间量
都是本次调用的实际数值。

## Python API

```python
from tools.breakdown_core import RunConfig, run_phase, render_report

cfg = RunConfig(
    system="h20", model="Qwen/Qwen3.5-397B-A17B",
    tp=1, dp=8, ep=8, moe_tp=1,
    quant="fp8", db_mode="sol",
    isl=4000, osl=2000, batch_size=30,
    backend="sglang",            # 默认 sglang
    enable_wideep=False,         # 默认 OFF;True 开 DeepEP
)
run = run_phase(cfg, phase="decode")
md = render_report(run, show_per_op=False)   # 默认不输出 Per-Op Derivation
md_full = render_report(run, show_per_op=True, top_k=10)  # 完整版
# run.tracer.entries 是全部 TraceEntry 列表,可以直接遍历做自定义分析
```

## 加新算子时

SDK 新增 `query_*` 方法时,报告里这个算子的 derivation 会缺失,直到它 return 之
前加上 `self._emit_trace(...)`。完整模板见
**`skills/add-sdk-trace-hook/SKILL.md`**。
