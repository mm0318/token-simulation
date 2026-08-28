# 高级调优（Advanced Tuning）
在 aiconfigurator 中，推理框架与服务建模相较于最简化的 CLI 入口点要复杂得多。
例如，执行以下命令时：
```bash
  aiconfigurator cli default --model-path Qwen/Qwen3-32B-FP8 --total-gpus 512 --system h200_sxm
```
背后隐藏了大量默认设置，例如每个组件的量化方式、矩阵乘法、注意力机制（attention）、混合专家（MoE）等，以及我们搜索可能参数组合时的并行配置。

CLI 的可选参数中包含 ISL、OSL、TTFT 和 TPOT 的定义，但上述隐藏参数并未在其中体现。在 CLI 中，`default` 模式下所有这些内容均自动填充，`exp` 模式下允许用户手动修改。由于 Web 应用（webapp）遵循相同逻辑，以下以 CLI 为例进行说明：
```bash
  aiconfigurator cli exp --yaml-path example.yaml
```
example.yaml 的定义详见[此处](../src/aiconfigurator/cli/example.yaml)。
下面来看 example.yaml 的内容：
```yaml
# exp_agg_full，聚合（agg）完整配置，请以此为模板参考。
exp_agg_full:
  mode: "patch" # 对配置区块执行 patch（补丁）或 replace（替换），必填
  serving_mode: "agg" # 必填
  model_path: "deepseek-ai/DeepSeek-V3" # 必填
  total_gpus: 8 # 必填
  system_name: "h200_sxm" # 必填
  backend_name: "trtllm" # 可选，默认为 trtllm
  backend_version: "0.20.0" # 可选，默认为数据库中的最新版本
  isl: 4000 # 输入序列长度（input sequence length），可选，默认为 4000
  osl: 1000 # 输出序列长度（output sequence length），可选，默认为 1000
  ttft: 1000.0  # 目标 TTFT（首 token 时延），单位毫秒，可选，默认为 1000.0
  tpot: 40.0   # 目标 TPOT（每输出 token 时延），单位毫秒，可选，默认为 40.0
  enable_wideep: false # 为 prefill/decode 启用 wide EP，可选，默认为 false
  profiles: [] # 一些可继承的预设，便于 patch，可选
  config: # 全部可选，用于覆盖默认值
    nextn: 1 # mtp 1
    nextn_accept_rates: [0.85,0,0,0,0] # 每个位置对应第 i 个草稿 token 的接受率，nextn 为 1 时仅使用第一个草稿 token 的接受率。
    worker_config: # 定义各组件的量化方式
      gemm_quant_mode: "fp8_block" # fp8, fp8_block, float16
      moe_quant_mode: "fp8_block" # fp8, fp8_block, w4afp8, float16
      kvcache_quant_mode: "float16" # fp8, int8, float16
      fmha_quant_mode: "float16" # fp8, float16
      comm_quant_mode: "half" # half
      num_gpu_per_worker: [4, 8] # 每个 worker 的 GPU 数量，请参阅 utils.py 中的 enumerate_parallel_config
      tp_list: [1, 2, 4, 8]
      pp_list: [1]
      dp_list: [1, 2, 4, 8]
      moe_tp_list: [1]
      moe_ep_list: [1, 2, 4, 8]

# exp_disagg_full，解聚合（disagg）完整配置，请以此为模板参考。
exp_disagg_full:
  mode: "patch" # 对配置区块执行 patch（补丁）或 replace（替换），必填
  serving_mode: "disagg" # 必填
  model_path: "deepseek-ai/DeepSeek-V3" # 必填
  total_gpus: 32 # 必填
  system_name: "h200_sxm" # 必填
  decode_system_name: "h200_sxm" # 可选，若未提供，将使用与 prefill 相同的系统名称。
  backend_name: "trtllm" # 可选，默认为 trtllm
  backend_version: "0.20.0" # 可选，默认为数据库中的最新版本
  isl: 4000 # 输入序列长度（input sequence length），可选，默认为 4000
  osl: 1000 # 输出序列长度（output sequence length），可选，默认为 1000
  ttft: 1000.0  # 目标 TTFT（首 token 时延），单位毫秒，可选，默认为 1000.0
  tpot: 40.0   # 目标 TPOT（每输出 token 时延），单位毫秒，可选，默认为 40.0
  enable_wideep: false # 为 prefill/decode 启用 wide EP，可选，默认为 false
  profiles: [] # 一些可继承的预设，便于 patch，可选
  config: # 全部可选，用于覆盖默认值
    nextn: 1 # mtp 1
    nextn_accept_rates: [0.85,0,0,0,0] # 每个位置对应第 i 个草稿 token 的接受率，nextn 为 1 时仅使用第一个草稿 token 的接受率。
    # 每个 prefill worker 的配置
    prefill_worker_config:
      gemm_quant_mode: "fp8_block" # fp8, fp8_block, float16
      moe_quant_mode: "fp8_block" # fp8, fp8_block, w4afp8, float16
      kvcache_quant_mode: "float16" # fp8, int8, float16
      fmha_quant_mode: "float16" # fp8, float16
      comm_quant_mode: "half" # half
      num_gpu_per_worker: [4, 8] # 每个 worker 的 GPU 数量，请参阅 utils.py 中的 enumerate_parallel_config
      tp_list: [1, 2, 4, 8]
      pp_list: [1]
      dp_list: [1] # 此处未启用 attention DP（注意力数据并行），如需可自行开启。
      moe_tp_list: [1]
      moe_ep_list: [1, 2, 4, 8]
    # 每个 decode worker 的配置
    decode_worker_config:
      gemm_quant_mode: "fp8_block" # fp8, fp8_block, float16
      moe_quant_mode: "fp8_block" # fp8, fp8_block, w4afp8, float16
      kvcache_quant_mode: "float16" # fp8, int8, float16
      fmha_quant_mode: "float16" # fp8, float16
      comm_quant_mode: "half" # half
      num_gpu_per_worker: [4, 8] # 每个 worker 的 GPU 数量，请参阅 utils.py 中的 enumerate_parallel_config
      tp_list: [1, 2, 4, 8]
      pp_list: [1]
      dp_list: [1, 2, 4, 8]
      moe_tp_list: [1]
      moe_ep_list: [1, 2, 4, 8]
    # 整个副本（replica）配置。副本是解聚合（disagg）部署的最小可扩展单元，由 xPyD 组成，
    # 即 x 个 prefill worker 和 y 个 decode worker。
    # 然后通过扩展副本数来满足总 GPU 数需求。
    replica_config:
      num_gpu_per_replica: [8, 16, 24, 32, 40, 48, 56, 64, 72, 80, 88, 96, 104, 112, 120, 128] # 搜索到的副本总 GPU 数将在此列表范围内，该列表受 max_gpu_per_replica 上限约束
      max_gpu_per_replica: 128 # 每个副本的最大 GPU 数，若指定为 0 则表示无限制。每个副本的 GPU 过多会使 prefill/decode worker 对变得复杂，无需设置过大。
      max_prefill_worker: 32 # 每个副本中最多有 32 个 prefill worker，即 x_max = 32
      max_decode_worker: 32 # 每个副本中最多有 32 个 decode worker，即 y_max = 32
    advanced_tuning_config:
      # 高级调优配置
      prefill_latency_correction_scale: 1.1 # 若预测的 prefill 时延过于乐观，可设置缩放系数使其更贴近实际，latency_corrected = prefill_latency * prefill_latency_correction_scale
      decode_latency_correction_scale: 1.08 # 若预测的 decode 性能过于乐观，可设置缩放系数使其更贴近实际，latency_corrected = decode_latency * decode_latency_correction_scale
      prefill_max_batch_size: 1
      decode_max_batch_size: 512
```
我们删去了简化版的 exp 定义，仅保留聚合（agg）和解聚合（disagg）的完整版本。可以看到：
1. 聚合（agg）模式下有 `agg_worker_config`，解聚合（disagg）模式下有 `prefill_worker_config` 和 `decode_worker_config`，两者结构非常相似。
2. 此外，disagg 模式额外有两个区块：`replica_config` 和 `advanced_tuning_config`。

下面逐一介绍。基础内容请先参阅 [CLI 用户指南](cli_user_guide.md)。

我们重点关注搜索系统配置区块，以 `disagg config` 为例：

## 副本配置（replica config）
副本（replica）是最小可扩展单元，由 xPyD 构成，即 x 个 prefill worker 和 y 个 decode worker。
在副本配置中，使用列表 `num_gpu_per_replica` 定义单个副本可使用的 GPU 数量。该参数有助于限制副本的最大 GPU 数，避免出现单个副本包含 2048 个 GPU 这类不合理的结果——即便理论性能再好，实际上也不可行。它还有助于将副本 GPU 数对齐到 8 的倍数，与典型服务器的 GPU 数匹配。
`max_gpu_per_replica` 会对 `num_gpu_per_replica` 列表进行上限裁剪（如已指定）。
`max_prefill_worker` 和 `max_decode_worker` 分别限制 xPyD 中的 x 和 y 值，有助于缩小搜索空间。在某些极端场景下（如 ISL:OSL 为 8000:2），这会限制解聚合性能，但大多数情况下设为 32 是合理的。

## prefill/decode worker 配置（prefill/decode worker config）
确定 xPyD 配置后，我们来看 prefill（p）或 decode（d）worker 的配置。
配置分为两类：量化（quantization）和并行（parallelism）。

### 量化（quantization，包含 gemm_quant_mode 等）
允许用户为不同组件指定不同的量化方法，即使框架本身不对外开放此设置，也可用于研究性能影响。请选择所需方法。
可选项均以注释形式列出。fp8 表示 fp8 per-tensor 量化，fp8_block 表示块量化（blockwise quant），float16 实际为 bf16。

量化默认值从 Hugging Face 模型配置（`config.json` 以及可选的 `hf_quant_config.json`）中推断。
在 `profiles` 或 YAML `config` 中显式指定的量化设置将覆盖这些默认值。

### 并行（parallelism，包含 num_gpus_per_worker、tp_list 等）
这是搜索空间定义中最复杂的部分。
首先，`num_gpu_per_worker` 定义单个 worker 使用的 GPU 数量，搜索结果将精确匹配该值。
然后，为不同组件定义选项：tp 对应注意力模块（attention module），pp 对应 Transformer 层（transformer layer）。对于 MoE（混合专家）而言，dp 对应注意力数据并行（attention data parallel），moe_tp 对应 MoE 张量并行（tensor parallel），moe_ep 对应 MoE 专家并行（expert parallel）。
以下是根据各列表定义枚举有效配置的伪代码：
```python
    for config in space[tp x pp x dp x moe_tp x moe_ep]:
        if config.tp * config.dp == config.moe_tp * config.moe_ep: # 有效配置，确保注意力模块与 FFN MoE 模块的 GPU 数一致
            if config.tp * config.dp * config.pp in num_gpus: # 有效 GPU 数
                yield config
```
每个有效组合都会打印一行日志，例如：`Enumerated Disagg decode parallel config: tp=1, pp=1, dp=1, moe_tp=1, moe_ep=1`
随后从这些枚举结果中找出最优配置。

## 高级调优配置（advanced tuning config）
最终的调优配置用于修正和部署目的。
`prefill/decode_latency_correction_scale` 用于缩放 prefill/decode worker 的性能预测值。若预测的时延过于乐观，可设置缩放系数使其更贴近实际：latency_corrected = latency_predicted * latency_correction_scale，从而生成更符合实际部署的配置。
`prefill/decode_max_batch_size`：实际部署中，decode 的批大小（batch size）无需过大，512 已是非常高的值，且为本地排名（local rank）而非全局批大小。对于 prefill，当典型 ISL 大于 1000 时，计算 FLOPS 几乎已饱和，增加批大小带来的性能提升有限，但 TTFT 会随批大小倍数增加。

## 聚合配置（agg config）
聚合（agg）模式的配置与上述相同。可将 agg 视为一个 prefill 或 decode worker。

## Web 应用（webapp）
Web 应用实际上是这些功能的 UI 界面，逻辑完全相同，均基于同一个 SDK 构建。

## 实践建议（Practical suggestion）
为节省搜索时间，需要通过减少并行选项来缩小搜索空间。例如对于 `num_gpu_per_worker`，以带有 6710 亿参数的 DeepSeek V3 模型为例，使用 fp8_block 量化时，模型权重的粗略估算约为 671GB，无法装入 4/2/1 张 GPU，可将其修改为仅 `[8]`。当然，大多数情况下我们希望默认设置直接可用，理想情况下用户无需修改。但针对特定性能研究时，可按需调整。
