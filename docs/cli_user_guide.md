# CLI 用户指南
## 基本命令
如根目录 Readme 所述，CLI 支持五种模式：`default`（默认）、`exp`（实验）、`generate`（生成）、`estimate`（估算）和 `support`（支持检查）。我们将逐一介绍这些模式。

量化 (Quantization) 的默认值从 Hugging Face 模型配置（`config.json` 以及可选的 `hf_quant_config.json`）中自动推断。  
对于低精度模型，请使用量化后的 HF ID（例如 `Qwen/Qwen3-32B-FP8`）或包含上述文件的本地模型目录。

### Generate 模式（快速开始）
该模式无需运行完整的参数扫描即可生成可用配置。当你希望快速获取部署配置而无需 SLA 优化时，此模式非常实用。

```bash
aiconfigurator cli generate --model-path Qwen/Qwen3-32B-FP8 --total-gpus 8 --system h200_sxm
```

`generate` 模式使用公式 `TP * VRAM_per_GPU > 1.5 * model_weight_size` 计算能将模型装入内存的最小张量并行 (Tensor Parallel, TP) 大小。这确保了模型能够适配内存，并为 KV 缓存和激活值留有余量。

**必填参数：**
- `--model-path`（别名 `--model`）：HuggingFace 模型路径（例如 `Qwen/Qwen3-32B-FP8`）或包含 `config.json` 的本地路径
- `--total-gpus`：部署所用的 GPU 总数
- `--system`：系统名称（`h200_sxm`、`gb200`、`b200_sxm`）

**可选参数：**
- `--backend`：后端名称（`trtllm`、`vllm`、`sglang`）。默认值：`trtllm`
- `--save-dir`：保存生成产物的目录
- `--systems-paths`：覆盖系统 YAML/数据的搜索路径（逗号分隔；`default` 映射到内置系统路径）。对于相同的 system/backend/version，以第一个匹配项为准。

**输出示例：**
```
============================================================
  Naive Configuration Generated Successfully
============================================================
  Model:           Qwen/Qwen3-32B-FP8
  System:          h200_sxm
  Backend:         trtllm (1.2.0rc5)
  Total GPUs:      8 (using 8)
  Parallelism:     TP=1, PP=1
  Replicas:        8 (each using 1 GPUs)
  Max Batch Size:  128
  Output:          ./output/Qwen_Qwen3-32B-FP8_naive_tp1_pp1_123456
============================================================
```

**等效 Python API：**
```python
from aiconfigurator.cli import cli_generate

result = cli_generate(
    model_path="Qwen/Qwen3-32B-FP8",
    total_gpus=8,
    system="h200_sxm",
    backend="trtllm",
    save_dir="./output",
)
print(result["parallelism"])  # {'tp': 1, 'pp': 1, 'replicas': 8, 'gpus_used': 8}
```

> **注意：** 这是一个未经内存验证或性能优化的朴素配置。对于生产部署，请使用 `aiconfigurator cli default` 运行完整的参数扫描并进行 SLA 优化。

### Estimate 模式
该模式运行单点性能估算，预测给定模型、系统和配置下的 TTFT（首个 token 生成时间）、TPOT（每个输出 token 的生成时间）和功耗。与 `default` 模式不同，此模式不进行参数扫描或 SLA 优化——你指定确切的配置，工具返回预测的性能指标。

```bash
aiconfigurator cli estimate --model-path Qwen/Qwen3-32B --system h200_sxm --tp-size 2 --batch-size 64 --isl 2048 --osl 512
```

**必填参数：**
- `--model-path`（别名 `--model`）：HuggingFace 模型路径（例如 `Qwen/Qwen3-32B`）或包含 `config.json` 的本地路径
- `--system`：系统名称（`h200_sxm`、`h100_sxm`、`b200_sxm`、`gb200`、`a100_sxm`、`l40s`、`gb300`）

**可选参数（通用）：**
- `--estimate-mode`：`agg`（默认）或 `disagg`
- `--backend`：后端名称（`trtllm`、`vllm`、`sglang`）。默认值：`trtllm`
- `--backend-version`：后端数据库版本。默认值：最新版本
- `--database-mode`：数据库模式（`SILICON`、`HYBRID`、`EMPIRICAL`、`SOL`）。默认值：`SILICON`
- `--isl`：输入序列长度。默认值：`1024`
- `--osl`：输出序列长度。默认值：`1024`
- `--batch-size`：批大小（最大并发请求数，用于 agg 模式）。默认值：`128`
- `--ctx-tokens`：IFB 调度的上下文 token 预算。默认值：与 ISL 相同
- `--tp-size`：张量并行 (Tensor Parallelism) 大小。默认值：`1`
- `--pp-size`：流水线并行 (Pipeline Parallelism) 大小。默认值：`1`
- `--attention-dp-size`：注意力数据并行 (Attention Data Parallelism) 大小。默认值：`1`
- `--moe-tp-size`：MoE 张量并行大小（未指定时自动推断）
- `--moe-ep-size`：MoE 专家并行 (Expert Parallelism) 大小（未指定时自动推断）
- `--gemm-quant-mode`：GEMM 量化模式（未指定时从模型配置自动推断）
- `--kvcache-quant-mode`：KV 缓存量化模式（未指定时自动推断）
- `--fmha-quant-mode`：FMHA 量化模式（未指定时自动推断）
- `--moe-quant-mode`：MoE 量化模式（未指定时自动推断）
- `--comm-quant-mode`：通信量化模式（未指定时自动推断）
- `--print-per-ops-latency`：打印每个操作的延迟细分
- `--systems-paths`：覆盖系统 YAML/数据的搜索路径（逗号分隔；`default` 映射到内置系统路径）

**Disagg 专用参数**（当 `--estimate-mode disagg` 时使用）：
- `--decode-system`：解码 (decode) 工作节点的系统名称。默认与 `--system` 相同
- `--prefill-tp-size`、`--prefill-pp-size`、`--prefill-attention-dp-size`：预填充 (prefill) 并行参数覆盖（默认使用通用参数）
- `--prefill-moe-tp-size`、`--prefill-moe-ep-size`：预填充 MoE 并行参数覆盖
- `--prefill-batch-size`：预填充批大小（disagg 模式下必填）
- `--prefill-num-workers`：预填充工作节点数量（disagg 模式下必填）
- `--decode-tp-size`、`--decode-pp-size`、`--decode-attention-dp-size`：解码并行参数覆盖（默认使用通用参数）
- `--decode-moe-tp-size`、`--decode-moe-ep-size`：解码 MoE 并行参数覆盖
- `--decode-batch-size`：解码批大小（disagg 模式下必填）
- `--decode-num-workers`：解码工作节点数量（disagg 模式下必填）

**输出示例（agg 模式）：**
```text
============================================================
  Performance Estimate (agg)
============================================================
  Model:            Qwen/Qwen3-32B
  System:           h200_sxm
  Backend:          trtllm (1.2.0rc5)
------------------------------------------------------------
  ISL:              2048
  OSL:              512
  Batch Size:       64
  Context Tokens:   2048
  TP Size:          2
  PP Size:          1
------------------------------------------------------------
  TTFT:             487.990 ms
  TPOT:             29.118 ms
  Request Latency:  15367.492 ms
  Power (per GPU):  0.0 W
------------------------------------------------------------
  tokens/s:         2,153.38
  tokens/s/gpu:     1,076.69
  tokens/s/user:    34.34
  seq/s:            4.214
  Concurrency:      64
  Memory (GPU):     54.55 GB
============================================================
```

**Disagg 模式示例：**
```bash
aiconfigurator cli estimate \
  --model-path Qwen/Qwen3-32B --system h200_sxm \
  --estimate-mode disagg --isl 2048 --osl 512 --tp-size 2 \
  --prefill-batch-size 4 --prefill-num-workers 2 \
  --decode-batch-size 64 --decode-num-workers 2
```

**等效 Python API：**
```python
from aiconfigurator.cli.api import cli_estimate

# 聚合模式估算
result = cli_estimate(
    "Qwen/Qwen3-32B", "h100_sxm",
    batch_size=64, isl=2048, osl=512, tp_size=2,
)
print(f"TTFT: {result.ttft:.2f} ms, TPOT: {result.tpot:.2f} ms")
print(f"Power: {result.power_w:.1f} W")
print(f"Throughput: {result.tokens_per_second_per_gpu:,.2f} tokens/s/gpu")

# 分离模式估算
result = cli_estimate(
    "Qwen/Qwen3-32B", "h100_sxm", mode="disagg",
    isl=2048, osl=512, tp_size=2,
    prefill_batch_size=4, prefill_num_workers=2,
    decode_batch_size=64, decode_num_workers=2,
)
```

### Support 模式（可选）
这是一个可选的预检步骤，用于验证 AIConfigurator 是否支持特定模型与硬件的组合，涵盖聚合 (aggregated) 和分离 (disaggregated) 两种服务模式。你可以跳过此步骤直接运行 `cli default`。支持情况由支持矩阵中共享相同架构模型的测试多数投票决定。

```bash
aiconfigurator cli support --model-path Qwen/Qwen3-32B-FP8 --system h200_sxm
```

**必填参数：**
- `--model-path`（别名 `--model`）：HuggingFace 模型路径（例如 `Qwen/Qwen3-32B-FP8`）或包含 `config.json` 的本地路径
- `--system`：系统名称（`h200_sxm`、`gb200`、`b200_sxm`、`h100_sxm`、`a100_sxm`、`l40s`）

**可选参数：**
- `--backend`：按特定后端过滤（`trtllm`、`vllm`、`sglang`）。默认值：`trtllm`。
- `--backend-version`：按特定后端版本过滤。默认为支持矩阵中该模型/架构/系统/后端组合的最新版本。
- `--systems-paths`：覆盖系统 YAML/数据的搜索路径（逗号分隔；`default` 映射到内置系统路径）。对于相同的 system/backend/version，以第一个匹配项为准。

**输出示例：**
```text
============================================================
  AIC Support Check Results
============================================================
  Model:           Qwen/Qwen3-32B-FP8
  System:          h200_sxm
  Backend:         trtllm
  Version:         0.18.0
------------------------------------------------------------
  Aggregated Support:    YES
  Disaggregated Support: YES
============================================================
```

**等效 Python API：**
```python
from aiconfigurator.cli import cli_support

agg_supported, disagg_supported = cli_support(
    model_path="Qwen/Qwen3-32B-FP8",
    system="h200_sxm",
    backend="trtllm"
)
print(f"Agg: {agg_supported}, Disagg: {disagg_supported}")
```

### Default 模式
该模式通过以下命令触发：
```bash
aiconfigurator cli default --model-path Qwen/Qwen3-32B-FP8 --total-gpus 32 --system h200_sxm
or
aiconfigurator cli default --model-path Qwen/Qwen3-32B-FP8 --total-gpus 32 --system h200_sxm --ttft 1000 --tpot 10 --isl 3000 --osl 512 --prefix 0
```
`model_path`、`total_gpus`、`system` 是定义问题所需的三个必填参数。  
如需更详细地描述问题，还可以定义 `ttft`、`tpot`、`isl`、`osl` 和 `prefix`。

#### 后端选择 (Backend Selection)

可以使用 `--backend` 标志指定推理后端：

```bash
# 使用 TensorRT-LLM（默认）
aiconfigurator cli default --model-path Qwen/Qwen3-32B-FP8 --total-gpus 32 --system h200_sxm --backend trtllm

# 使用 vLLM（仅限稠密模型，目前处于评估阶段）
aiconfigurator cli default --model-path Qwen/Qwen3-32B-FP8 --total-gpus 32 --system h200_sxm --backend vllm

# 使用 SGLang（支持稠密模型和 MoE 模型，目前处于评估阶段）
aiconfigurator cli default --model-path Qwen/Qwen3-32B-FP8 --total-gpus 32 --system h200_sxm --backend sglang
```

该命令会针对给定问题创建两个实验：`agg`（聚合）和 `disagg`（分离）。通过对比二者，找出更优方案并估算性能增益。

#### 系统路径 (Systems Paths)

可以使用 `--systems-paths` 覆盖系统 YAML 和性能数据的加载路径。

```bash
aiconfigurator cli default \
  --model-path Qwen/Qwen3-32B \
  --total-gpus 32 \
  --system h200_sxm \
  --systems-paths "default,/opt/aic/systems,/data/aic/systems"
```

- 路径按顺序搜索。
- 使用 `default` 可包含内置系统路径。
- 如果同一个 system/backend/version 在多个路径中均存在，以第一个匹配项为准。

命令将在终端打印结果，包含对比的基本信息、帕累托曲线（最优点标记为 `x`）以及工作节点配置供参考。下面分节说明。

以运行 `aiconfigurator cli default --model-path Qwen/Qwen3-32B-FP8 --total-gpus 32 --system h200_sxm --ttft 1000 --tpot 10 --isl 3000 --osl 512 --prefix 0` 为例
> 注意：结果可能因 aiconfigurator 版本不同而有所差异。
1. 对比基本信息
```
  Input Configuration & SLA Target:
    Model: Qwen/Qwen3-32B-FP8 (is_moe: False)
    Total GPUs: 32
    Best Experiment Chosen: disagg at 913.82 tokens/s/gpu (1.43x better)
  ----------------------------------------------------------------------------
  Overall Best Configuration:
    - Best Throughput: 29,242.24 tokens/s
    - Per-GPU Throughput: 913.82 tokens/s/gpu
    - Per-User Throughput: 123.92 tokens/s/user
    - TTFT: 202.65ms
    - TPOT: 8.07ms
```
结果表明：对于在 32 张 H200 上部署 `Qwen/Qwen3-32B-FP8`，若要求 TTFT 低于 1000ms、TPOT 低于 10ms，且问题为 isl=3000、osl=512，则 disagg 方案的性能为 agg 的 1.43 倍。目标结果显示为 Overall Best Configuration。

**等效 Python API：**
```python
from aiconfigurator.cli import cli_default

result = cli_default(
    model_path="Qwen/Qwen3-32B-FP8",
    total_gpus=32,
    system="h200_sxm",
    ttft=1000,
    tpot=10,
    isl=3000,
    osl=512
)
# 访问 DataFrame 结果
print(result.best_configs["disagg"])
```

2. 帕累托前沿 (Pareto Frontier)
```
  Pareto Frontier:
              Qwen/Qwen3-32B-FP8 Pareto Frontier: tokens/s/gpu vs tokens/s/user          
    ┌──────────────────────────────────────────────────────────────────────────┐
2250┤ •• disagg                                                                │
    │ ff agg                                                                   │
    │ xx disagg best                                                           │
    │                                                                          │
1875┤  ff                                                                      │
    │   fff                                                                    │
    │     ff                                                                   │
    │      fff••                                                               │
1500┤         f •••                                                            │
    │         ff   ••••••••                                                    │
    │          ffff       •                                                    │
    │              f       •••••••                                             │
1125┤               ff            •                                            │
    │                ff            ••••                                        │
    │                  ffff            ••••x                                   │
    │                     fff              ••••                                │
 750┤                        fff               •                               │
    │                          ffffff           •                              │
    │                                ffffff      ••                            │
    │                                      fffffff ••••••                      │
 375┤                                             ff    •                      │
    │                                               fffffff•••••••••           │
    │                                                      ffffffffff          │
    │                                                                          │
   0┤                                                                          │
    └┬─────────────────┬──────────────────┬─────────────────┬─────────────────┬┘
     0                60                 120               180              240 
tokens/s/gpu                        tokens/s/user                               
```
帕累托前沿展示了生成速度 `tokens/s/user`（每用户每秒生成 token 数）与吞吐量 `tokens/s/gpu`（每 GPU 每秒生成 token 数）之间的权衡关系。最优点标记为 `x`。由于要求 TPOT 低于 10ms，即生成速度快于 1000/10ms = 100 tokens/s/user，因此在帕累托前沿上可读出标记为 x 的点。可以看出，不同的 TPOT 目标会得到不同的结果。有时 agg 优于 disagg（在相同 tokens/s/user 下吞吐量更高）。

3. 工作节点配置
```
  Deployment Details:
    (p) stands for prefill, (d) stands for decode, bs stands for batch size, a replica stands for the smallest scalable unit xPyD of the disagg system
    Some math: total gpus used = replicas * gpus/replica
               gpus/replica = (p)gpus/worker * (p)workers + (d)gpus/worker * (d)workers; for Agg, gpus/replica = gpus/worker
               gpus/worker = tp * pp * dp = etp * ep * pp for MoE models; tp * pp for dense models (underlined numbers are the actual values in math)

disagg Top Configurations: (Sorted by tokens/s/gpu)
+------+--------------+---------------+--------+-------------+------------------+----------+----------------+------------+----------------+-------------+-------+------------+----------------+-------------+-------+
| Rank | tokens/s/gpu | tokens/s/user |  TTFT  | concurrency | total_gpus(used) | replicas |  gpus/replica  | (p)workers | (p)gpus/worker | (p)parallel | (p)bs | (d)workers | (d)gpus/worker | (d)parallel | (d)bs |
+------+--------------+---------------+--------+-------------+------------------+----------+----------------+------------+----------------+-------------+-------+------------+----------------+-------------+-------+
|  1   |    913.82    |     123.92    | 202.65 |  256(=64x4) |   32 (32=4x8)    |    4     |  8 (=4x1+1x4)  |     4      |    1 (=1x1)    |    tp1pp1   |   1   |     1      |    4 (=4x1)    |    tp4pp1   |   64  |
|  2   |    873.07    |     126.28    | 202.65 |  240(=60x4) |   32 (32=4x8)    |    4     |  8 (=4x1+1x4)  |     4      |    1 (=1x1)    |    tp1pp1   |   1   |     1      |    4 (=4x1)    |    tp4pp1   |   60  |
|  3   |    852.77    |     133.94    | 202.65 | 240(=240x1) |   32 (32=1x32)   |    1     | 32 (=12x1+5x4) |     12     |    1 (=1x1)    |    tp1pp1   |   1   |     5      |    4 (=4x1)    |    tp4pp1   |   48  |
|  4   |    568.51    |     148.82    | 202.65 |  144(=72x2) |   32 (32=2x16)   |    2     | 16 (=4x1+3x4)  |     4      |    1 (=1x1)    |    tp1pp1   |   1   |     3      |    4 (=4x1)    |    tp4pp1   |   24  |
|  5   |    434.77    |     145.12    | 123.20 | 104(=104x1) |   32 (24=1x24)   |    1     | 24 (=4x2+4x4)  |     4      |    2 (=2x1)    |    tp2pp1   |   1   |     4      |    4 (=4x1)    |    tp4pp1   |   26  |
+------+--------------+---------------+--------+-------------+------------------+----------+----------------+------------+----------------+-------------+-------+------------+----------------+-------------+-------+

agg Top Configurations: (Sorted by tokens/s/gpu)
+------+--------------+---------------+--------+-------------+------------------+----------+--------------+-------------+----------+----+
| Rank | tokens/s/gpu | tokens/s/user |  TTFT  | concurrency | total_gpus(used) | replicas | gpus/replica | gpus/worker | parallel | bs |
+------+--------------+---------------+--------+-------------+------------------+----------+--------------+-------------+----------+----+
|  1   |    638.28    |     100.97    | 187.72 |  224(=28x8) |   32 (32=8x4)    |    8     |      4       |   4 (=4x1)  |  tp4pp1  | 28 |
|  2   |    612.50    |     101.49    | 274.98 | 224(=14x16) |   32 (32=16x2)   |    16    |      2       |   2 (=2x1)  |  tp2pp1  | 14 |
|  3   |    594.71    |     108.14    | 149.46 |  192(=24x8) |   32 (32=8x4)    |    8     |      4       |   4 (=4x1)  |  tp4pp1  | 24 |
|  4   |    592.60    |     111.22    | 199.08 |  192(=24x8) |   32 (32=8x4)    |    8     |      4       |   4 (=4x1)  |  tp4pp1  | 24 |
|  5   |    544.17    |     119.83    | 149.25 |  160(=20x8) |   32 (32=8x4)    |    8     |      4       |   4 (=4x1)  |  tp4pp1  | 20 |
+------+--------------+---------------+--------+-------------+------------------+----------+--------------+-------------+----------+----+
```

如需复现估算结果，请参考上述建议。以 disagg 排名第 1 的结果为例：  
预期在此配置下可达到 913.82 tokens/s/gpu 和 123.92 tokens/s/user。  
`replica`（副本）定义为 xPyD disagg 系统的副本数量。此处有 4 个副本，每个副本包含 8 张 GPU。  
每个副本由 4 个预填充工作节点和 1 个解码工作节点组成。每个预填充工作节点使用 tp1pp1，即每个工作节点 1 张 GPU；每个解码工作节点使用 tp4pp1，即每个工作节点 4 张 GPU。这些工作节点构成一个包含 8 张 GPU 的 4P1D 副本。由于需要在 32 张 GPU 上部署，因此共有 4 个副本。  
`bs`（批大小）需要在框架中设置，因为它限制工作节点的最大 batch_size，这对控制部署的 TPOT 至关重要。  
`concurrency`（并发数）= `每副本并发数 * 副本数`。以此在总 GPU 数上对部署进行基准测试。若只测试 1 个副本，则除以 `replicas`。

由于正确配置部署仍有一定难度，可以进一步指定 `--save-dir DIR` 将所有结果输出到该目录，并**自动生成框架所需的配置文件**。输出目录结构如下：
```text
results/Qwen_Qwen3-32B-FP8_h200_sxm_trtllm_isl4000_osl1000_ttft1000_tpot20_904495
├── agg
│   ├── best_config_topn.csv
│   ├── config.yaml
│   ├── pareto.csv
│   ├── top1
│   │   ├── agg
│   │   │   ├── agg_config.yaml
│   │   │   ├── bench_run.sh          # aiperf 基准测试扫描脚本（裸机）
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
│   │   │   ├── bench_run.sh          # aiperf 基准测试扫描脚本（裸机）
│   │   │   ├── decode_config.yaml
│   │   │   ├── k8s_bench.yaml        # aiperf 基准测试扫描 Job（Kubernetes）
│   │   │   ├── k8s_deploy.yaml
│   │   │   ├── node_0_run.sh
│   │   │   └── prefill_config.yaml
│   │   └── generator_config.yaml
│   ...
└── pareto_frontier.png
```
默认输出找到的前 5 个配置。在每个实验的文件夹下可获取部署所需的配置文件和脚本。`agg_config.yaml` 和 `node_0_run.sh` 是使用 Dynamo 部署所需的文件。若要使用 k8s 部署，可使用 `k8s_deploy.yaml`。关于基准测试，请参阅下方的[基准测试产物](#benchmark-artifacts)章节。部署相关信息请参阅[部署指南](dynamo_deployment_guide.md)。

`--save-dir DIR` 还支持指定更多信息，例如：使用 trtllm 1.0.0rc3 估算性能，但为 1.0.0rc6 生成配置。这是被允许且可行的。通过传入 `--generated-config-version 1.0.0rc6` 即可得到正确结果。

**Generator Dynamo 版本**
- 使用 `--generator-dynamo-version 0.7.1` 选择 Dynamo 发布版本。这会同时影响生成的后端配置版本和默认 K8s 镜像标签。
- 如未提供 `--generator-dynamo-version`，默认使用 `backend_version_matrix.yaml` 中的第一个条目（当前为 `1.0.0`）。
- 如提供了 `--generated-config-version`，它会覆盖生成的后端版本，但默认 K8s 镜像标签仍遵循所选 Dynamo 版本的映射。

使用 `--generator-config path/to/file.yaml` 提供 ServiceConfig/K8sConfig/DynConfig/WorkerConfig/Workers.<role> 配置节，或通过 `--generator-set KEY=VALUE` 添加内联覆盖。示例：

- `--generator-set ServiceConfig.model_path=Qwen/Qwen3-32B-FP8`
- `--generator-set K8sConfig.k8s_namespace=dynamo \`

#### 规则插件选择 (Rule Plugin Selection)
可以通过 `--generator-set rule=benchmark` 切换 generator 规则集。这将选择 `src/aiconfigurator/generator/rule_plugin/` 下的规则插件文件夹。

- **默认（生产环境）**：若未提供 `rule`，generator 使用默认生产规则。这些规则针对部署进行了调优（例如，调整了最大批大小和 CUDA graph 批大小）。
- **基准测试**：`--generator-set rule=benchmark` 启用旨在使生成配置与 AIC SDK 结果对齐的规则，包括：
  - 更宽泛的 CUDA graph 批大小覆盖范围，以匹配模拟结果
  - 更严格的最大批大小，遵循模拟批大小

你也可以通过在 `src/aiconfigurator/generator/rule_plugin/` 下添加新文件夹并通过 `--generator-set rule=<folder_name>` 选择，来自定义规则集。

运行 `aiconfigurator cli default --generator-help` 可打印直接来源于 `src/aiconfigurator/generator/config/deployment_config.yaml` 和 `backend_config_mapping.yaml` 的信息。

`--generator-help` 命令支持三种节选项：
- `--generator-help` 或 `--generator-help all`（默认）：同时显示完整的部署模式和后端参数映射
- `--generator-help deploy`：以 YAML 格式显示 `generator/config/deployment_config.yaml` 的完整内容，包括所有配置节（如 `ServiceConfig.*`、`K8sConfig.*`、`WorkerConfig.*` 等）
- `--generator-help backend`：仅显示 `generator/config/backend_config_mapping.yaml` 中的后端参数映射表，该表将统一参数键（例如 `kv_cache_free_gpu_memory_fraction`、`kv_cache_dtype`）映射到 trtllm、vllm 和 sglang 各自的后端参数名称

可以使用 `--generator-help --generator-help-backend BACKEND` 将后端映射输出过滤到特定后端，其中 BACKEND 可为 `trtllm`、`vllm` 或 `sglang`。例如：
- `aiconfigurator cli default --generator-help backend --generator-help-backend sglang`：仅显示 sglang 的特定参数映射
- `aiconfigurator cli default --generator-help backend --generator-help-backend trtllm`：仅显示 trtllm 的特定参数映射

该命令在打印帮助信息后退出，因此使用此标志时无需提供 `default` 模式的必填参数（如 `--model-path`、`--backend` 等）。

#### 请求延迟约束 (Request Latency Constraint)
`--request-latency <ms>` 为 TTFT + TPOT × (OSL − 1) 设置单一的端到端 SLA。设置此标志后，`default` 模式会自动枚举满足该预算的 TTFT/TPOT 组合（同时遵守显式指定的 `--ttft`，如有），并仅保留估算请求延迟在限制范围内的配置。由于 CLI 会从请求延迟目标推导 TPOT，在此模式下 `--tpot` 参数将被忽略。

- agg 和 disagg 的详细表格都会新增 `request_latency` 列；当所有实验均在此约束下运行时，全局帕累托图将切换为"请求延迟 vs tokens/s/gpu"。
- 仍可设置 `--ttft` 为预填充预留更多余量。不设置时，枚举器会自动尝试多种 TTFT 分割方案。

示例：为 16 张 H200 搜索满足 12 秒端到端预算且 TTFT 不超过 4 秒的配置。
```bash
aiconfigurator cli default \
  --model-path Qwen/Qwen3-32B-FP8 \
  --total-gpus 16 \
  --system h200_sxm \
  --backend trtllm \
  --request-latency 12000 \
  --isl 4000 \
  --osl 500 \
  --ttft 4000
```
摘要将突出显示估算请求延迟 ≤ 12,000 ms 的最快配置，并展示满足约束的推导 TTFT/TPOT 对。输出示例如下：
```
********************************************************************************
*                     Dynamo aiconfigurator Final Results                      *
********************************************************************************
  ----------------------------------------------------------------------------
  Input Configuration & SLA Target:
    Model: Qwen/Qwen3-32B-FP8 (is_moe: False)
    Total GPUs: 16
    Best Experiment Chosen: disagg at 932.91 tokens/s/gpu (disagg 1.09x better)
  ----------------------------------------------------------------------------
  Overall Best Configuration:
    - Best Throughput: 14,926.50 tokens/s
    - Per-GPU Throughput: 932.91 tokens/s/gpu
    - Per-User Throughput: 57.49 tokens/s/user
    - TTFT: 542.58ms
    - TPOT: 17.39ms
    - Request Latency: 9222.18ms
  ----------------------------------------------------------------------------
  Pareto Frontier:
          Qwen/Qwen3-32B-FP8 Pareto Frontier: tokens/s/gpu_cluster vs request_latency    
      ┌────────────────────────────────────────────────────────────────────────┐
1150.0┤ •• agg                                                                 │
      │ ff disagg                                                              │
      │ xx disagg best                                                         │
      │                                                                        │
 958.3┤                                                                        │
      │                                     ffffffffffffffx                    │
      │                                    f                            •      │
      │                                    f                         •••       │
 766.7┤                                    f                    •••••          │
      │                                   f                •••••               │
      │                                 ff            •••••                    │
      │                               ff         •••••                         │
 575.0┤                             ff     ••••••                              │
      │                           ff     •••                                   │
      │                         ff     ••                                      │
      │                              ••                                        │
 383.3┤                          ••••                                          │
      │                        •••                                             │
      │                   ••••••                                               │
      │                 •••                                                    │
 191.7┤                                                                        │
      │                                                                        │
      │                                                                        │
      │                                                                        │
   0.0┤                                                                        │
      └┬─────────────────┬─────────────────┬────────────────┬─────────────────┬┘
       0               3220              6440             9660            12880 
tokens/s/gpu_cluster                request_latency                             

  ----------------------------------------------------------------------------
  Deployment Details:
    (p) stands for prefill, (d) stands for decode, bs stands for batch size, a replica stands for the smallest scalable unit xPyD of the disagg system
    Some math: total gpus used = replicas * gpus/replica
               gpus/replica = (p)gpus/worker * (p)workers + (d)gpus/worker * (d)workers; for Agg, gpus/replica = gpus/worker
               gpus/worker = tp * pp * dp = etp * ep * pp for MoE models; tp * pp for dense models (underlined numbers are the actual values in math)

agg Top Configurations: (Sorted by tokens/s/gpu)
+------+--------------+---------------+--------+-----------------+--------------+-------------------+----------+--------------+-------------+----------+----+
| Rank | tokens/s/gpu | tokens/s/user |  TTFT  | request_latency | concurrency  | total_gpus (used) | replicas | gpus/replica | gpus/worker | parallel | bs |
+------+--------------+---------------+--------+-----------------+--------------+-------------------+----------+--------------+-------------+----------+----+
|  1   |    852.23    |     46.35     | 937.94 |     11704.26    | 320 (=40x8)  |    16 (16=8x2)    |    8     |      2       |  2 (=2x1x1) |  tp2pp1  | 40 |
|  2   |    748.51    |     49.46     | 711.67 |     10799.77    | 256 (=64x4)  |    16 (16=4x4)    |    4     |      4       |  4 (=4x1x1) |  tp4pp1  | 64 |
|  3   |    742.79    |     50.12     | 735.24 |     10691.50    | 256 (=16x16) |    16 (16=16x1)   |    16    |      1       |  1 (=1x1x1) |  tp1pp1  | 16 |
|  4   |    550.53    |     47.56     | 568.11 |     11060.92    | 192 (=96x2)  |    16 (16=2x8)    |    2     |      8       |  8 (=8x1x1) |  tp8pp1  | 96 |
+------+--------------+---------------+--------+-----------------+--------------+-------------------+----------+--------------+-------------+----------+----+

disagg Top Configurations: (Sorted by tokens/s/gpu)
+------+--------------+---------------+--------+-----------------+--------------+-------------------+----------+----------------+------------+----------------+-------------+-------+------------+----------------+-------------+-------+
| Rank | tokens/s/gpu | tokens/s/user |  TTFT  | request_latency | concurrency  | total_gpus (used) | replicas |  gpus/replica  | (p)workers | (p)gpus/worker | (p)parallel | (p)bs | (d)workers | (d)gpus/worker | (d)parallel | (d)bs |
+------+--------------+---------------+--------+-----------------+--------------+-------------------+----------+----------------+------------+----------------+-------------+-------+------------+----------------+-------------+-------+
|  1   |    932.91    |     57.49     | 542.58 |     9222.18     | 384 (=384x1) |    16 (16=1x16)   |    1     | 16 (=10x1+3x2) |     10     |    1 (=1x1)    |    tp1pp1   |   1   |     3      |    2 (=2x1)    |    tp2pp1   |  128  |
|  2   |    932.91    |     49.29     | 542.58 |     10666.29    | 384 (=192x2) |    16 (16=2x8)    |    2     |  8 (=5x1+3x1)  |     5      |    1 (=1x1)    |    tp1pp1   |   1   |     3      |    1 (=1x1)    |    tp1pp1   |   64  |
|  3   |    818.83    |     43.33     | 326.26 |     11842.68    | 328 (=328x1) |    16 (16=1x16)   |    1     | 16 (=6x2+1x4)  |     6      |    2 (=2x1)    |    tp2pp1   |   1   |     1      |    4 (=4x1)    |    tp4pp1   |  328  |
|  4   |    746.33    |     43.72     | 542.58 |     11955.71    | 496 (=496x1) |    16 (16=1x16)   |    1     | 16 (=8x1+1x8)  |     8      |    1 (=1x1)    |    tp1pp1   |   1   |     1      |    8 (=8x1)    |    tp8pp1   |  496  |
+------+--------------+---------------+--------+-----------------+--------------+-------------------+----------+----------------+------------+----------------+-------------+-------+------------+----------------+-------------+-------+
********************************************************************************
2025-12-01 23:36:41,892 - aiconfigurator.cli.main - INFO - All experiments completed in 1.92 seconds
```

#### 数据库模式 (Database Mode)

`--database-mode` 参数控制性能估算方式：

| 模式 | 描述 |
|------|-------------|
| `SILICON` | **（默认）** 使用实际收集的硅片数据。在有可用数据的配置下最为准确。 |
| `HYBRID` | 有硅片数据时使用硅片数据，数据缺失时回退到 SOL + 经验因子。适合探索可能没有完整硅片数据的配置。 |
| `EMPIRICAL` | 对所有估算使用光速 (Speed-of-Light, SOL) + 经验修正因子。不依赖收集数据时可用于粗略估算。 |
| `SOL` | 仅提供理论光速时间。适合了解理论极限。 |

使用混合模式的示例：
```bash
aiconfigurator cli default --model-path Qwen/Qwen3-32B-FP8 --total-gpus 32 --system h200_sxm --database-mode HYBRID
```

对于 exp 模式，可以在 YAML 文件中指定 `database_mode`：
```yaml
exp_hybrid:
  serving_mode: "agg"
  model_path: "Qwen/Qwen3-32B-FP8"
  system_name: "h200_sxm"
  total_gpus: 8
  database_mode: "HYBRID"
```

混合模式是支持新模型的快速方案，无需对操作建模和收集数据。但请注意，只有 `SILICON` 模式的结果是可复现的。其他模式仅供研究用途。


**等效 Python API：**
```python
from aiconfigurator.cli import cli_exp

# 从 YAML 文件运行实验
result = cli_exp(yaml_path="example.yaml")

# 或从字典运行实验
config = {
    "my_exp": {
        "serving_mode": "agg",
        "model_path": "Qwen/Qwen3-32B-FP8",
        "total_gpus": 8,
        "system_name": "h200_sxm"
    }
}
result = cli_exp(config=config)
```

参见 `src/aiconfigurator/cli/exps/database_mode_comparison.yaml` 查看比较不同数据库模式的示例。

### 基准测试产物 (Benchmark Artifacts)

使用 `--save-dir` 时，每个 `topN` 目录中除部署产物外还包含两个基准测试辅助文件：

- **`bench_run.sh`** — 裸机基准测试的 Shell 脚本。它遍历并发数数组，并对每个并发级别调用 [`aiperf profile`](https://github.com/ai-dynamo/aiperf)。运行前，请确保已部署的服务可在脚本中打印的端点访问，且已安装 `aiperf`（`pip install aiperf`）。用法：
  ```bash
  cd results/.../disagg/top1/disagg/
  bash bench_run.sh
  ```

- **`k8s_bench.yaml`** — 在集群内运行相同 `aiperf` 并发扫描的 Kubernetes Job 清单。在服务启动后应用：
  ```bash
  kubectl apply -f results/.../disagg/top1/disagg/k8s_bench.yaml
  ```

**并发扫描。** 两个产物都在基础并发列表 `[1, 2, 8, 16, 32, 64, 128]` 上迭代。当 AIConfigurator 运行中有可用的估算并发数时，额外添加三个点：估算值本身及其 +/-5% 的邻近值。这些点针对 AIConfigurator 认为最优的运行点。

**模板化参数。** 脚本中已预填模型名称、分词器、ISL/OSL、端点 URL 和流式传输模式（来自生成这些脚本的运行参数）——常见情况下无需手动编辑。

### Exp 模式
如果你希望在简单对比 disagg 和 agg 之外自定义实验，可以使用 `exp` 模式。命令如下：
```bash
aiconfigurator cli exp --yaml-path example.yaml
```
示例 YAML 文件如下，模板见[此处](../src/aiconfigurator/cli/example.yaml)  
下面将 YAML 文件分节说明。  
1. exps（实验列表）
```yaml
exps:
  - exp_agg_full
  - exp_agg_simplified
  - exp_disagg_full
  - exp_disagg_simplified
```
`exps` 节定义要运行的实验。若未指定，则运行所有实验。

2. 某个实验的定义
```yaml
exp_disagg_full:
  mode: "patch" # patch（补丁）或 replace（替换）config 节，必填
  serving_mode: "disagg" # 必填
  model_path: "deepseek-ai/DeepSeek-V3" # 必填
  total_gpus: 32 # 必填
  system_name: "h200_sxm" # 必填
  decode_system_name: "h200_sxm" # 可选，若不提供则使用与预填充系统相同的系统名称
  backend_name: "trtllm" # 可选，可为 "trtllm"（默认）、"vllm" 或 "sglang"
  backend_version: "0.20.0" # 可选，默认为数据库中的最新版本
  isl: 4000 # 输入序列长度，可选，默认为 4000
  osl: 1000 # 输出序列长度，可选，默认为 1000
  prefix: 0 # 前缀缓存长度，默认为 0
  ttft: 1000.0  # 目标 TTFT（毫秒），可选，默认为 1000.0
  tpot: 40.0   # 目标 TPOT（毫秒），可选，默认为 40.0
  enable_wideep: false # 为预填充/解码启用 wide ep，可选，默认为 false
  profiles: [] # 一些继承的预设，便于补丁操作，可选
  config: # 以下均为可选，用于补丁默认值
    nextn: 1 # mtp 1
    nextn_accept_rates: [0.85,0,0,0,0] # 每个位置对应第 i 个草稿 token 的接受率，nextn 1 只使用第一个草稿 token 的接受率
    # 每个预填充工作节点配置
    prefill_worker_config:
      gemm_quant_mode: "fp8_block" # fp8, fp8_block, float16
      moe_quant_mode: "fp8_block" # fp8, fp8_block, w4afp8, float16
      kvcache_quant_mode: "float16" # fp8, int8, float16
      fmha_quant_mode: "float16" # fp8, float16
      comm_quant_mode: "half" # half
      num_gpu_per_worker: [4, 8] # 每个工作节点的 GPU 数，请参考 utils.py 中的 enumerate_parallel_config
      tp_list: [1, 2, 4, 8]
      pp_list: [1]
      dp_list: [1] # 此处未启用注意力数据并行，如需可启用
      moe_tp_list: [1]
      moe_ep_list: [1, 2, 4, 8]
    # 每个解码工作节点配置
    decode_worker_config:
      gemm_quant_mode: "fp8_block" # fp8, fp8_block, float16
      moe_quant_mode: "fp8_block" # fp8, fp8_block, w4afp8, float16
      kvcache_quant_mode: "float16" # fp8, int8, float16
      fmha_quant_mode: "float16" # fp8, float16
      comm_quant_mode: "half" # half
      num_gpu_per_worker: [4, 8] # 每个工作节点的 GPU 数，请参考 utils.py 中的 enumerate_parallel_config
      tp_list: [1, 2, 4, 8]
      pp_list: [1]
      dp_list: [1, 2, 4, 8]
      moe_tp_list: [1]
      moe_ep_list: [1, 2, 4, 8]
    # 整体副本配置，副本是 disagg 部署的最小单元，包含 xP 个预填充和 yD 个解码工作节点
    # x 为预填充工作节点数，y 为解码工作节点数
    # 然后通过扩展副本数量来满足总 GPU 需求
    replica_config:
      num_gpu_per_replica: [8, 16, 24, 32, 40, 48, 56, 64, 72, 80, 88, 96, 104, 112, 120, 128] # 搜索到的副本总 GPU 数将在此列表范围内，该列表受 max_gpu_per_replica 上限约束
      max_gpu_per_replica: 128 # 每个副本的最大 GPU 数，若指定为 0 则无限制。每副本 GPU 过多会使预填充/解码工作节点对变得复杂，无需设置过大。
      max_prefill_worker: 32 # 每个副本中最多有 32 个预填充工作节点，x_max = 32
      max_decode_worker: 32 # 每个副本中最多有 32 个解码工作节点，y_max = 32
    advanced_tuning_config:
      # 高级调优配置
      prefill_latency_correction_scale: 1.1
      decode_latency_correction_scale: 1.08
      prefill_max_batch_size: 1
      decode_max_batch_size: 512
```
该节内容较多，下面简要介绍基本设置：  
    - `mode`：patch 表示下面的 `config` 节对默认配置进行补丁，replace 则覆盖全部内容。通常无需修改。  
    - `serving_mode`：定义该实验为 agg 还是 disagg  
    - `model_path`、`total_gpus`：定义模型和 GPU 资源
    - `backend_name`：指定推理后端——`trtllm`（默认）、`vllm` 或 `sglang`
    - `backend_version`、`isl`、`osl`、`ttft`、`tpot`：与 `default` 模式中的定义相同  
    - `enable_wideep`：将为细粒度 MoE 模型启用 wide-ep  
    - `profiles`：一些继承的补丁，目前支持 'fp8'、'fp8_static'、'float16'、'nvfp4'、'mxfp4'，用于强制指定工作节点的精度。  
    - `config`：最重要的部分。定义 MTP 的 `nextn`；还定义 agg_/prefill_/decode_worker 的量化和并行搜索空间；以及如何搜索 disagg 副本并进行修正以获得更好的性能对齐。详细内容参见[高级调优](advanced_tuning.md)。通常，你可能需要修改的只是工作节点的量化设置。

量化覆盖优先级：通过 `profiles` 或 YAML `config` 显式设置的量化优先级最高；缺失的值则从模型的 HF 量化元数据中补充。  
若使用 `mode: replace`，请确保替换后的配置包含所需的量化设置。

若不想修改 `config` 细节，可以直接删除。以下是简化版本：
```yaml
exp_disagg_simplified:
  mode: "patch"
  serving_mode: "disagg"
  model_path: "deepseek-ai/DeepSeek-V3"
  total_gpus: 512
  system_name: "gb200"
  enable_wideep: true # 为预填充/解码启用 wide ep，默认为 false，可选
  config: # 补丁以下默认值
    nextn: 2 # mtp 1
    nextn_accept_rates: [0.85,0.3,0,0,0] # 每个位置对应第 i 个草稿 token 的接受率，nextn 1 只使用第一个草稿 token 的接受率
    replica_config:
      max_gpu_per_replica: 512 # 每个副本的最大 GPU 数，wide ep 需要更大的 max_gpu_per_replica 值
```
该配置只定义要使用的系统，按需覆盖即可。

下面介绍一些预定义实验供参考。
1. 同构 vs. 异构 (Homogeneous vs. Heterogeneous)  
示例 [yaml](../src/aiconfigurator/cli/exps/hetero_disagg.yaml)
```yaml
exps:
  - exp_h200_h200
  - exp_b200_h200

exp_h200_h200:
  mode: "patch"
  serving_mode: "disagg" # 必填
  model_path: "Qwen/Qwen3-32B-FP8" # 必填
  total_gpus: 16 # 必填
  system_name: "h200_sxm" # 必填，用于预填充
  decode_system_name: "h200_sxm" # 可选，若不提供则使用与预填充系统相同的系统名称
  backend_name: "trtllm" # 也可为 "vllm" 或 "sglang"
  profiles: []
  isl: 4000 # 输入序列长度
  osl: 500 # 输出序列长度
  ttft: 300.0  # 目标 TTFT（毫秒）
  tpot: 50.0   # 目标 TPOT（毫秒）

exp_b200_h200:
  mode: "patch"
  serving_mode: "disagg" # 必填
  model_path: "Qwen/Qwen3-32B-FP8" # 必填
  total_gpus: 16 # 必填
  system_name: "b200_sxm" # 必填，用于预填充
  decode_system_name: "h200_sxm" # 可选，若不提供则使用与预填充系统相同的系统名称
  backend_name: "trtllm" # 也可为 "vllm" 或 "sglang"
  profiles: []
  isl: 4000 # 输入序列长度
  osl: 500 # 输出序列长度
  ttft: 300.0  # 目标 TTFT（毫秒）
  tpot: 50.0   # 目标 TPOT（毫秒）
```
定义了两个实验：`exp_h200_h200` 预填充和解码都使用 h200；`exp_b200_h200` 预填充使用 b200，解码使用 h200。

**注意**：也可以通过在实验中设置不同的 `backend_name` 值（trtllm、vllm、sglang）来比较不同后端。

2. 使用特定量化  
示例 [yaml](../src/aiconfigurator/cli/exps/qwen3_32b_disagg_pertensor.yaml)
```yaml
exps:
  - exp_agg
  - exp_disagg

exp_agg:
  mode: "patch"
  serving_mode: "agg" # 必填
  model_path: "Qwen/Qwen3-32B-FP8" # 必填
  total_gpus: 16 # 必填
  system_name: "h200_sxm" # 必填，用于预填充
  backend_name: "trtllm" # 也可为 "vllm" 或 "sglang"
  profiles: ["fp8"]
  isl: 4000 # 输入序列长度
  osl: 500 # 输出序列长度
  ttft: 600.0  # 目标 TTFT（毫秒）
  tpot: 16   # 目标 TPOT（毫秒）

exp_disagg:
  mode: "patch"
  serving_mode: "disagg" # 必填
  model_path: "Qwen/Qwen3-32B-FP8" # 必填
  total_gpus: 16 # 必填
  system_name: "h200_sxm" # 必填，用于预填充
  decode_system_name: "h200_sxm" # 可选，若不提供则使用与预填充系统相同的系统名称
  backend_name: "trtllm" # 也可为 "vllm" 或 "sglang"
  profiles: ["fp8"]
  isl: 4000 # 输入序列长度
  osl: 500 # 输出序列长度
  ttft: 600.0  # 目标 TTFT（毫秒）
  tpot: 16   # 目标 TPOT（毫秒）
```
此示例使用预定义的 profile 覆盖 Qwen/Qwen3-32B-FP8 的量化。默认为逐块 FP8 GEMM，此处改为逐张量 FP8。

更多参考 YAML 文件请参见 [src/aiconfigurator/cli/exps](../src/aiconfigurator/cli/exps)。

`exp` 模式适合灵活的自定义实验，`default` 模式适合方便的带 SLA 优化的 agg vs disagg 对比，`generate` 模式适合不进行扫描的快速配置生成。所有模式均支持通过 `--save-dir DIR` 自动为框架生成配置。

---


## 端到端工作流 (End-to-End Workflow)

本节介绍从检查硬件/模型支持到对已部署服务进行基准测试的完整典型工作流程。每个步骤都与下一步骤紧密衔接。

**场景：** 在 8 张 H200 GPU 上部署 Qwen3-32B-FP8，SLA 目标为 TTFT <= 600ms、TPOT <= 50ms。

### 第 1 步：检查支持情况（可选）

在运行参数扫描之前，可以选择验证你的模型/系统组合是否受支持。此步骤不是必需的——可以跳过直接运行 `cli default`。

```bash
aiconfigurator cli support --model Qwen/Qwen3-32B-FP8 --system h200_sxm
```

若输出显示 `Aggregated Support: YES` 和/或 `Disaggregated Support: YES`，则可继续。否则，请尝试其他后端（`--backend vllm` 或 `--backend sglang`）或系统。

### 第 2 步：寻找最优配置

运行参数扫描，比较聚合与分离服务方式，在 SLA 约束下找到最佳配置：

```bash
aiconfigurator cli default \
  --model Qwen/Qwen3-32B-FP8 \
  --total-gpus 8 \
  --system h200_sxm \
  --ttft 600 --tpot 50 \
  --isl 4000 --osl 500 \
  --save-dir results \
  --generator-set ServiceConfig.head_node_ip=0.0.0.0 \
  --generator-set ServiceConfig.model_path=/workspace/models/Qwen3-32B-FP8
```

`--save-dir` 会在 `results/` 下生成可直接用于部署的产物（引擎配置、运行脚本、K8s 清单和基准测试辅助文件）。

### 第 3 步：快速回退方案（可选）

如果 `cli support` 显示你的模型/系统组合不受支持，或 `cli default` 无法找到有效配置，`generate` 可以给出适配模型所需的最小 TP 方案。否则，可直接使用 `cli default` 的结果并跳过此步骤。

```bash
aiconfigurator cli generate \
  --model Qwen/Qwen3-32B-FP8 \
  --total-gpus 8 \
  --system h200_sxm \
  --save-dir results_naive
```

### 第 4 步：部署

使用生成的产物启动服务。裸机（单节点）方式：

```bash
mkdir -p /workspace/engine_configs
cp results/.../disagg/top1/*_config.yaml /workspace/engine_configs/
cd results/.../disagg/top1/
bash run_0.sh
```

Kubernetes 方式：

```bash
kubectl apply -f results/.../disagg/top1/k8s_deploy.yaml
```

多节点和 K8s 详情请参阅[部署指南](dynamo_deployment_guide.md)。

### 第 5 步：基准测试

服务健康运行后，运行生成的基准测试扫描脚本，在预测并发数下验证性能：

```bash
# 裸机
bash results/.../disagg/top1/bench_run.sh

# 或 Kubernetes
kubectl apply -f results/.../disagg/top1/k8s_bench.yaml
```

将实测的 TTFT、TPOT 和 tokens/s/gpu 与第 2 步中 AIConfigurator 打印的估算值进行比较。生成脚本的详细说明请参阅[基准测试产物](#benchmark-artifacts)章节。
