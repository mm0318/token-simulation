<!--
SPDX-FileCopyrightText: Copyright (c) 2025 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->

# aiconfigurator

[![Ask DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/ai-dynamo/aiconfigurator)

在分离式推理服务 (disaggregated serving) 中，配置一个有效的部署方案颇具挑战：你需要决定运行多少个预填充 (prefill) 和解码 (decode) worker，以及每个 worker 的并行策略。结合 TTFT（首 Token 延迟，Time to First Token）和 TPOT（每输出 Token 耗时，Time per Output Token）的 SLA 目标，在给定延迟下优化吞吐量变得更加复杂。

`aiconfigurator` 帮助你为分离式推理服务找到一个强有力的初始配置。给定模型、GPU 数量和 GPU 类型，它会搜索配置空间并生成可用于 Dynamo 部署的配置文件。

如需深入了解 AIConfigurator 的设计与方法论，请参阅我们的论文：  
[**AIConfigurator: Lightning-Fast Configuration Optimization for Multi-Framework LLM Serving**](https://arxiv.org/abs/2601.06288)。

该工具利用针对目标机器和框架收集的数据对 LLM 推理进行建模，能够评估数千种配置，并可通过 CLI 和 Web 应用在任意环境中运行。

让我们开始吧。

## 构建与安装

### 从 PyPI 安装

```bash
pip3 install aiconfigurator
```

### 从源码构建并安装

```bash
# 1. 安装 Git LFS
apt-get install git-lfs  # (Linux)
# brew install git-lfs   # (macOS)

# 2. 克隆仓库
git clone https://github.com/ai-dynamo/aiconfigurator.git
git lfs pull

# 3. 创建并激活虚拟环境
python3 -m venv myenv && source myenv/bin/activate # (需要 Python 3.9 或更高版本)

# 4. 安装 aiconfigurator
pip3 install .

# 5. 安装带 webapp 支持的 aiconfigurator
pip3 install .[webapp]
```

### 使用 Docker 构建

```bash
# 此命令将创建一个包含 wheel 文件的 ./dist/ 目录
docker build -f docker/Dockerfile --no-cache --target build -t aiconfigurator:latest .
docker create --name aic aiconfigurator:latest && docker cp aic:/workspace/dist dist/ && docker rm aic
```

## 运行

### CLI

```bash
aiconfigurator cli default --model Qwen/Qwen3-32B-FP8 --total-gpus 32 --system h200_sxm
aiconfigurator cli exp --yaml-path exp.yaml
aiconfigurator cli generate --model-path Qwen/Qwen3-32B-FP8 --total-gpus 8 --system h200_sxm
aiconfigurator cli support --model-path Qwen/Qwen3-32B-FP8 --system h200_sxm
```
- 共有四种模式：`default`、`exp`、`generate` 和 `support`。
- 使用 `default` 模式通过搜索配置空间找到估计最优的部署方案。
- 使用 `exp` 模式运行 YAML 文件中定义的自定义实验。
- 使用 `generate` 模式快速创建一个无需参数扫描的朴素配置。
- 使用 `support` 模式验证 AIC 是否支持某一模型/硬件组合的聚合 (agg) 和分离 (disagg) 模式。
- `--model` 是 CLI 中 `--model-path` 的别名。
- 使用 `--backend` 指定推理后端：`trtllm`（默认）、`vllm` 或 `sglang`。
- 使用 `exp` 模式，通过 `--yaml-path` 传入 exp.yaml，可自定义实验，甚至支持异构配置。
- 使用 `--save-dir DIR` 为 Dynamo 生成框架配置文件。
- 使用 `--database-mode` 控制性能估算模式：`SILICON`（默认，使用收集的硅数据）、`HYBRID`（有硅数据时使用硅数据，否则使用 SOL+经验模型）、`EMPIRICAL`（所有情况均使用 SOL+经验模型）或 `SOL`（仅使用光速极限）。请注意，只有 `SILICON` 模式的结果可复现，其他模式仅用于研究目的。
- 使用 `--systems-paths` 覆盖系统 YAML 和数据的加载路径（逗号分隔；`default` 映射到内置系统路径）。对于相同的系统/后端/版本，以第一个匹配项为准。
- 使用 `-h` 查看更多选项和自定义设置。
- SLA 约束：
  - `--ttft` 和 `--tpot` 会过滤超出任一上限的配置；省略某个标志表示不设该约束。
  - `--request-latency` 设置每请求端到端延迟上限。CLI 会搜索所有估计延迟在该预算内的配置，并可选地遵守所提供的 `--ttft`。
  当设置此标志时，`--tpot` 将被隐式处理并忽略。

量化默认值从 Hugging Face 模型配置（`config.json` 及可选的 `hf_quant_config.json`）中自动推断。  
对于低精度模型，请使用量化后的 HF ID（例如 `Qwen/Qwen3-32B-FP8`）或包含这些文件的本地模型目录。  
通过 `profiles` 或 YAML `config` 设置的任何量化选项将覆盖 HF 默认值。

完整的端到端操作流程（支持检查、参数扫描、部署、基准测试），请参阅 [CLI 用户指南 -- 端到端工作流](docs/cli_user_guide.md#end-to-end-workflow)。

参阅 [CLI 用户指南](docs/cli_user_guide.md)

### Python API

你也可以在 Python 中以编程方式使用 `aiconfigurator`：

```python
from aiconfigurator.cli import cli_default, cli_exp, cli_generate, cli_support

# 1. 运行默认的聚合 (agg) 与分离 (disagg) 对比
result = cli_default(model_path="Qwen/Qwen3-32B-FP8", total_gpus=32, system="h200_sxm")
print(result.best_configs["disagg"].head())

# 2. 从 YAML 文件或字典配置运行实验
result = cli_exp(yaml_path="my_experiments.yaml")
# 或直接使用字典配置
result = cli_exp(config={
    "my_exp": {
        "serving_mode": "disagg",
        "model_path": "Qwen/Qwen3-32B-FP8",
        "total_gpus": 32,
        "system_name": "h200_sxm",
        "isl": 4000,
        "osl": 1000,
    }
})

# 3. 生成朴素配置
result = cli_generate(model_path="Qwen/Qwen3-32B-FP8", total_gpus=8, system="h200_sxm")
print(result["parallelism"]) # {'tp': 1, 'pp': 1, 'replicas': 8, 'gpus_used': 8}

# 4. 检查某一模型/系统组合的支持情况
agg, disagg = cli_support(model_path="Qwen/Qwen3-32B-FP8", system="h200_sxm")
print(f"Agg supported: {agg}, Disagg supported: {disagg}")
```

示例如下：
```bash
aiconfigurator cli default --model-path Qwen/Qwen3-32B-FP8 --total-gpus 32 --system h200_sxm --isl 4000 --osl 500 --prefix 500 --ttft 300 --tpot 10
```

```text
********************************************************************************
*                     Dynamo aiconfigurator Final Results                      *
********************************************************************************
  ----------------------------------------------------------------------------
  Input Configuration & SLA Target:
    Model: Qwen/Qwen3-32B-FP8 (is_moe: False)
    Total GPUs: 32
    Best Experiment Chosen: disagg at 684.79 tokens/s/gpu (disagg 1.67x better)
  ----------------------------------------------------------------------------
  Overall Best Configuration:
    - Best Throughput: 21,913.22 tokens/s
    - Per-GPU Throughput: 684.79 tokens/s/gpu
    - Per-User Throughput: 100.31 tokens/s/user
    - TTFT: 295.71ms
    - TPOT: 9.97ms
    - Request Latency: 5270.24ms
  ----------------------------------------------------------------------------
  Pareto Frontier:
       Qwen/Qwen3-32B-FP8 Pareto Frontier: tokens/s/gpu_cluster vs tokens/s/user
      ┌────────────────────────────────────────────────────────────────────────┐
1250.0┤ •• agg                                                                 │
      │ ff disagg                                                              │
      │ xx disagg best                                                         │
      │                                                                        │
1041.7┤                                                                        │
      │          f                                                             │
      │          fffffffff                                                     │
      │                   fff                                                  │
 833.3┤                      ffff                                              │
      │                          f                                             │
      │       •                   ff                                           │
      │       ••                    fxfff                                      │
 625.0┤         •••••                   f                                      │
      │              •                  f                                      │
      │               ••••••••••••      f                                      │
      │                           •••   f                                      │
 416.7┤                              ••••ff                                    │
      │                                  ••ff                                  │
      │                                     •fffffffffffff                     │
      │                                           ••••••••ff•                  │
 208.3┤                                                     ff•••              │
      │                                                       ff ••••          │
      │                                                         fff •••        │
      │                                                                •       │
   0.0┤                                                                        │
      └┬─────────────────┬─────────────────┬────────────────┬─────────────────┬┘
       0                60                120              180              240 
tokens/s/gpu_cluster                 tokens/s/user                              

  ----------------------------------------------------------------------------
  Deployment Details:
    (p) stands for prefill, (d) stands for decode, bs stands for batch size, a replica stands for the smallest scalable unit xPyD of the disagg system
    Some math: total gpus used = replicas * gpus/replica
               gpus/replica = (p)gpus/worker * (p)workers + (d)gpus/worker * (d)workers; for Agg, gpus/replica = gpus/worker
               gpus/worker = tp * pp * dp = etp * ep * pp for MoE models; tp * pp for dense models (underlined numbers are the actual values in math)

agg Top Configurations: (Sorted by tokens/s/gpu)
+------+---------+--------------+---------------+--------+-----------------+-------------+-------------------+----------+--------------+-------------+----------+----+
| Rank | backend | tokens/s/gpu | tokens/s/user |  TTFT  | request_latency | concurrency | total_gpus (used) | replicas | gpus/replica | gpus/worker | parallel | bs |
+------+---------+--------------+---------------+--------+-----------------+-------------+-------------------+----------+--------------+-------------+----------+----+
|  1   |  trtllm |    410.22    |     108.48    | 251.10 |     4850.91     | 128 (=16x8) |    32 (32=8x4)    |    8     |      4       |  4 (=4x1x1) |  tp4pp1  | 16 |
|  2   |  trtllm |    361.33    |     107.43    | 224.48 |     4869.40     | 112 (=28x4) |    32 (32=4x8)    |    4     |      8       |  8 (=8x1x1) |  tp8pp1  | 28 |
|  3   |  trtllm |    117.92    |     122.25    | 292.72 |     4374.38     |  32 (=2x16) |    32 (32=16x2)   |    16    |      2       |  2 (=2x1x1) |  tp2pp1  | 2  |
+------+---------+--------------+---------------+--------+-----------------+-------------+-------------------+----------+--------------+-------------+----------+----+

disagg Top Configurations: (Sorted by tokens/s/gpu)
+------+---------+--------------+---------------+--------+-----------------+--------------+-------------------+----------+---------------+------------+----------------+-------------+-------+------------+----------------+-------------+-------+
| Rank | backend | tokens/s/gpu | tokens/s/user |  TTFT  | request_latency | concurrency  | total_gpus (used) | replicas |  gpus/replica | (p)workers | (p)gpus/worker | (p)parallel | (p)bs | (d)workers | (d)gpus/worker | (d)parallel | (d)bs |
+------+---------+--------------+---------------+--------+-----------------+--------------+-------------------+----------+---------------+------------+----------------+-------------+-------+------------+----------------+-------------+-------+
|  1   |  trtllm |    684.79    |     100.31    | 295.71 |     5270.24     | 272 (=68x4)  |    32 (32=4x8)    |    4     |  8 (=2x2+1x4) |     2      |    2 (=2x1)    |    tp2pp1   |   1   |     1      |    4 (=4x1)    |    tp4pp1   |   68  |
|  2   |  trtllm |    684.79    |     100.16    | 295.71 |     5277.73     | 240 (=120x2) |    32 (32=2x16)   |    2     | 16 (=4x2+1x8) |     4      |    2 (=2x1)    |    tp2pp1   |   1   |     1      |    8 (=8x1)    |    tp8pp1   |  120  |
|  3   |  trtllm |    404.71    |     100.35    | 295.71 |     5268.25     | 140 (=140x1) |    32 (24=1x24)   |    1     | 24 (=5x2+7x2) |     5      |    2 (=2x1)    |    tp2pp1   |   1   |     7      |    2 (=2x1)    |    tp2pp1   |   20  |
+------+---------+--------------+---------------+--------+-----------------+--------------+-------------------+----------+---------------+------------+----------------+-------------+-------+------------+----------------+-------------+-------+
********************************************************************************
2026-02-08 23:10:21,413 - aiconfigurator.cli.main - INFO - All experiments completed in 6.50 seconds
```

以上结果表明，在 **SLA 目标 TTFT ≤ 300 ms 且 TPOT ≤ 10 ms** 的约束下，以 ISL:OSL = 4000:500（前缀长度：500）在 h200_sxm 上以 FP8 精度部署 Qwen3-32B-FP8，分离式部署相比聚合式部署可实现 **1.67 倍**的更高 tokens/s/gpu。  
尝试不同的 ISL:OSL 值和 SLA 限制以适应你的使用场景，例如：

```bash
aiconfigurator cli default --model-path Qwen/Qwen3-32B-FP8 --total-gpus 32 --system h200_sxm --ttft 200 --tpot 10 --isl 8000 --osl 200 --prefix 500
```

你将得到不同的结果。

### aiconfigurator 的自定义配置

`default` 模式会创建两个实验，一个是 `agg`（聚合），另一个是 `disagg`（分离），然后对比结果。  
如需进一步自定义（包括搜索空间和各组件的量化策略），参数可在 YAML 文件中定义。  
内置 YAML 文件位于 `src/aiconfigurator/cli/example.yaml` 和 `src/aiconfigurator/cli/exps/*.yaml`。  
参考 YAML 文件并按需修改，然后将自定义 YAML 文件传入 `exp` 模式：

```bash
aiconfigurator cli exp --yaml-path customized_config.yaml
```
我们可以使用 `exp` 模式对比多组结果，包括分离 vs. 聚合、同构 vs. 异构，以及两个以上的实验对比。  
我们在 `src/aiconfigurator/cli/exps/*.yaml` 中提供了多个示例。  
完整指南请参阅 [CLI 用户指南](docs/cli_user_guide.md)。

### 为 Dynamo 生成配置文件并复现结果

关于部署和复现的详细说明（尤其是基准测试方法），请参阅 [部署指南](docs/dynamo_deployment_guide.md)。

为简化部署和结果复现，在 `aiconfigurator` CLI 中，若指定 `--save-dir`，工具将生成用于 Dynamo 部署的配置文件。  
该功能填补了配置生成与 Dynamo 部署之间的鸿沟。  
目录结构如下：

```text
results/QWEN3_32B_FP8_h200_sxm_trtllm_isl4000_osl1000_ttft1000_tpot20_904495
├── agg
│   ├── best_config_topn.csv
│   ├── config.yaml
│   ├── pareto.csv
│   ├── top1
│   │   ├── agg
│   │   │   ├── agg_config.yaml
│   │   │   ├── bench_run.sh          # aiperf 基准测试扫描脚本（裸金属）
│   │   │   ├── k8s_bench.yaml        # aiperf 基准测试扫描 Job（Kubernetes）
│   │   │   ├── k8s_deploy.yaml
│   │   │   └── node_0_run.sh 
│   │   └── generator_config.yaml
│   ...
├── disagg
│   ├── best_config_topn.csv
│   ├── config.yaml
│   ├── pareto.csv
│   ├── top1
│   │   ├── disagg
│   │   │   ├── bench_run.sh          # aiperf 基准测试扫描脚本（裸金属）
│   │   │   ├── decode_config.yaml
│   │   │   ├── k8s_bench.yaml        # aiperf 基准测试扫描 Job（Kubernetes）
│   │   │   ├── k8s_deploy.yaml
│   │   │   ├── node_0_run.sh
│   │   │   └── prefill_config.yaml
│   │   └── generator_config.yaml
│   ...
└── pareto_frontier.png
```

使用 `--generator-config path/to/file.yaml` 加载包含 `ServiceConfig`、`K8sConfig`、`DynConfig`、`WorkerConfig` 和 `Workers.<role>` 字段的 YAML 配置文件，或使用 `--generator-set KEY=VALUE`（可重复使用）指定内联覆盖项。示例：

- `--generator-set ServiceConfig.model_path=Qwen/Qwen3-32B-FP8`
- `--generator-set K8sConfig.k8s_namespace=dynamo \`

运行 `aiconfigurator cli default --generator-help` 可打印直接来源于 `src/aiconfigurator/generator/config/deployment_config.yaml` 和 `backend_config_mapping.yaml` 的说明信息。

## Web 应用

```bash
aiconfigurator webapp
```

访问 `127.0.0.1:7860`。  
运行实验前，请参阅 [高级调优](docs/advanced_tuning.md) 和 webapp 的 README 选项卡。

## 高级特性调优

提供多种高级特性，如不同的量化策略和并行策略，可在默认配置之外进一步优化性能。  
这些特性同时适用于 CLI 和 Web 应用。详情请参阅 [高级调优](docs/advanced_tuning.md)。

## 工作原理

### 建模机制

LLM 推理性能主要受以下因素影响：

1. 计算开销（如 GEMM 和注意力机制）。
2. 通信开销（如张量并行的 all-reduce 和流水线并行的 P2P 通信）。

为估算性能，我们采取以下步骤：

1. 将 LLM 推理分解为各类操作：GEMM、注意力、通信、Embedding、逐元素操作等。
2. 在目标硬件上收集各操作的执行时间。
3. 通过插值和外推组合各操作时间，估算某一配置的端到端执行时间。
4. 在此基础上对动态批处理（聚合式）和分离式服务进行建模。
5. 搜索数千种组合以找到最优配置，并根据结果生成 Dynamo 配置文件。

### 支持的特性

- **模型**：
  - GPT
  - LLAMA (2, 3)
  - MOE
  - QWEN
  - DEEPSEEK_V3
  - **视觉-语言（VL）**：Qwen3-VL 系列（ViT 视觉塔 + 原生 LLM 后端组合式仿真；见 `sdk/vision.py`、CLI `estimate-vl`）
  - **视频扩散（DiT）**：Wan2.x 系列（含 Wan2.2-I2V-A14B 两专家 MoE + SNR 切换；FSDP + Ulysses SP + TP + PP + CFG-parallel；见 `sdk/wan.py`、CLI `simulate-wan`）
  - 支持使用 Hugging Face 模型 ID，前提是该模型属于上述模型系列且不是 MoE 模型。

- **操作**：
  - 注意力机制 (Attention)
    - MHA/GQA (FP8, FP16)
    - MLA (FP8, FP16)
  - KV 缓存 (FP16, FP8, INT8)
  - GEMM (FP16, FP8, FP8-Block, FP8-OOTB, SQ, INT8 WO, INT4 WO, NVFP4)
  - CustomAllReduce (FP16)
  - Embedding
  - P2P
  - ElementWise
  - NCCL (all_reduce, all_gather, all-to-all, reduce_scatter)
  - MoE (FP16, FP8, FP8-Block, W4A-FP8, INT4 WO, NVFP4)
  - MLA BMM (FP16, FP8)

- **并行模式**：
  - 张量并行 (Tensor-parallel)
  - 流水线并行 (Pipeline-parallel)
  - 专家张量并行/专家并行 (Expert Tensor-parallel/Expert-parallel)
  - 注意力数据并行 (Attention DP)（用于 DEEPSEEK 和 MoE）

- **调度策略**：
  - 静态调度 (Static)
  - 聚合式服务（连续批处理，Aggregated serving/continuous batching）
  - 分离式服务 (Disaggregated serving)
  - MTP（用于 DEEPSEEK）

- **推理后端**：
  - TensorRT-LLM (trtllm)
  - vLLM
  - SGLang

### 数据采集

数据采集是构建 aiconfigurator 所用数据库的独立流程。默认情况下，你无需自行采集数据。  
数据库的微小变化通常不会对性能估算结果产生实质性影响。例如，你可以使用 `h200_sxm` 上 `trtllm` 的 1.0.0rc3 数据，然后将生成的配置文件用于 Dynamo 和 `trtllm` 1.0.0rc4 worker 的部署。

如需了解采集流程，请参阅 `collector` 目录下的[指南](collector/README.md)。

**新功能：** 采集器现在支持在内核执行期间可选的 GPU 功耗监测。使用 `--measure_power` 标志可在收集性能指标的同时采集功耗数据。详情请参阅 [collector README](collector/README.md#power-monitoring-optional)。

### 系统数据支持矩阵

| 系统 | 框架（版本） | 状态 |
|--------|-------------------|--------|
| h100_sxm | TRTLLM(1.0.0rc3, 1.2.0rc5), SGLang(0.5.6.post2), vLLM(0.12.0) | ✅ |
| h200_sxm | TRTLLM(1.0.0rc3, 1.2.0rc5), SGLang(0.5.6.post2), vLLM(0.12.0) | ✅ |
| b200_sxm | TRTLLM(1.0.0rc3, 1.2.0rc5), SGLang(0.5.6.post2) | ✅ |
| gb200 | TRTLLM(1.0.0rc3, 1.2.0rc5) | ✅ |
| a100_sxm | TRTLLM(1.0.0), vLLM(0.12.0) | ✅ |
（最后更新：2026/02/02）

> **注意**：b200 和 gb200 仍在开发中，结果尚待对齐，目前仅供预览。

#### 详细支持矩阵

如需查看支持聚合和分离模式的模型/系统/后端/版本组合的完整交互视图，请访问 **[GitHub Pages 上的支持矩阵](https://ai-dynamo.github.io/aiconfigurator/support-matrix/)**。该页面在加载时直接从 GitHub 获取 `support_matrix.csv`，支持按系统、模式、模型名称进行筛选，并可在不同分支之间切换。

原始数据也可作为 [CSV 文件](src/aiconfigurator/systems/support_matrix.csv) 访问。

你也可以通过 CLI 检查支持情况：
```bash
aiconfigurator cli support --model-path Qwen/Qwen3-32B-FP8 --system h100_sxm --backend-version 1.2.0rc5
```

## 仿真器准确度评测

为了让 "仿真器改得怎么样" 可以被量化回答，仓库提供了一套基于**公开 ground truth** 的五维度准确度评测框架——凡是对仿真器的改动，都以这套框架报出的数字作为评判标准。

- **golden KPI**：`D4 throughput MAPE`（SLA 约束下的 per-GPU token/s），release 门禁为 `≤ 0.20`。
- **PR 回归门禁**：任一维度 MAPE 相对基线恶化 > 5% 即阻塞合入。
- **五个维度**：D1 单算子（59 样本）· D2 集合通信（33）· D3 E2E 延迟 LLM/VL/视频（35）· **D4 SLA 吞吐（5，⭐ golden）** · D5 NVL72 大规模扩展（2）。共 **134 个用例**。
- **数据源**：SemiAnalysis InferenceX、MLPerf v5.0/v5.1、vLLM / SGLang / LMSYS 博客、gpustack.ai、morphicfilms、xDiT、LightX2V、NCCL-tests、950PR / MI355X / RTX Pro 5000 / L20A NVL72 内部报告等。

### 一键运行

```bash
# 全量 5 维度评测，写入 bench/reports/<git-sha>.{json,md}
python3 -m tools.validate.run_all --tag baseline --no-exit-gate

# 只跑部分维度
python3 -m tools.validate.run_all --dims D2,D4 --no-exit-gate

# 回归检查：HEAD 报告 vs baseline；MAPE 恶化 >5% 时 exit 1
python3 -m tools.validate.compare bench/reports/baseline.json bench/reports/<sha>.json

# 仅 schema 校验，不跑仿真
python3 -m tools.validate.loader --validate-schema
```

### 当前基线（commit `19c84ab`）

134 个用例，整体几何平均比值 **0.831**。

| 维度 | 用例数 | MAPE | Geomean | P50 | P90 | PASS@±15% | PASS@±50% |
|---|---:|---:|---:|---:|---:|---:|---:|
| D1 per_op         | 59 | 0.197 | 0.793 | 0.848 | 0.901 |  47.5% |  86.4% |
| D2 comm           | 33 | 0.725 | 1.306 | 1.050 | 2.842 |  57.6% |  60.6% |
| D3 e2e_latency    | 35 | 0.443 | 0.762 | 0.831 | 1.551 |   8.6% |  57.1% |
| **D4 throughput** ⭐ | **5** | **0.890** | 0.099 | 0.077 | 0.178 |   0.0% |   0.0% |
| D5 scale_up       |  2 | 0.772 | 1.772 | 1.772 | 1.787 |   0.0% |   0.0% |

已知主要偏差：GB200 NVL72 partition 带宽当成常量、wide-EP DP-attn all-to-all 建模简化、DS-V3 per-GPU 吞吐欠估 5–13×。这些都是 autoresearch 的优化靶子。

完整的设计架构、数据源清单、补数据流程、已知偏差清单见 [bench/README.md](bench/README.md)。

## 贡献与开发

我们欢迎来自社区的贡献！请查阅以下资源以开始参与：

- [DEVELOPMENT.md](DEVELOPMENT.md) - 搭建开发环境、运行测试及遵循编码规范
- [CONTRIBUTING.md](CONTRIBUTING.md) - 贡献指南与要求

### 如何添加新模型
添加新模型需要修改源代码，或许还需要为该模型收集新数据。请参阅 [如何添加新模型](docs/add_a_new_model.md)。

## 引用

如果你在研究中使用了 AIConfigurator，请引用我们的论文：

```bibtex
@article{xu2026aiconfigurator,
  title={AIConfigurator: Lightning-Fast Configuration Optimization for Multi-Framework LLM Serving},
  author={Tianhao Xu and Yiming Liu and Xianglong Lu and Yijia Zhao and Xuting Zhou and Aichen Feng and Yiyi Chen and Yi Shen and Qin Zhou and Xumeng Chen and Ilya Sherstyuk and Haorui Li and Rishi Thakkar and Ben Hamm and Yuanzhe Li and Xue Huang and Wenpeng Wu and Anish Shanbhag and Harry Kim and Chuan Chen and Junjie Lai},
  journal={arXiv preprint arXiv:2601.06288},
  year={2026}
}
```

## 已知问题

1. 后端的内存估算需要进一步研究。
2. 在低速高吞吐量区域，结果可能过于乐观。
3. **vLLM 和 SGLang 支持目前仍在评估中**。虽然这两个后端均可正常使用，但我们仍在完善全面的性能评估和对齐测试。建议在生产环境使用前通过真实基准测试对结果进行验证。

> **注意**：结果并非最终或绝对的，可能由于建模误差而不够准确，或仅指示性能提升空间。该工具旨在与框架的当前实现保持一致，并提供配置建议。请使用生成的配置在真实基准测试中验证结果，并进行后续调优。
