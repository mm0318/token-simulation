# 如何添加新模型

## 了解 AIConfigurator 如何进行端到端延迟估算

如何添加新模型取决于该模型的"新颖程度"。首先，让我们回顾一下 aiconfigurator 是如何进行延迟估算的。

在 aiconfigurator 中，端到端延迟估算依赖于算子级别（operation-level）的延迟估算。实现这一目标需要以下 3 个步骤：

### 1. 将模型拆解为算子（Operations）

模型被拆解为算子，如源文件 [`models.py`](../src/aiconfigurator/sdk/models.py) 所示。模型由 [`operations.py`](../src/aiconfigurator/sdk/operations.py) 中定义的算子组成，例如 GEMM 和 MoE。

### 2. 获取算子延迟估算

这依赖于 **query** 方法：
```python
class Operation(object):
    """
    基础算子类。
    """
    def __init__(self, name: str, scale_factor: float) -> None:
        self._name = name
        self._scale_factor = scale_factor
    def query(self, database:PerfDatabase, **kwargs):
        raise NotImplementedError
    def get_weights(self, **kwargs):
        raise NotImplementedError
```
query 方法随后会调用 [`PerfDatabase`](../src/aiconfigurator/sdk/perf_database.py) 中对应的方法。以 MoE 算子为例：

```python
def query(self, database: PerfDatabase, **kwargs):
    # attention dp size 会按比例放大总输入 token 数量。
    x = kwargs.get('x') * self._attention_dp_size
    overwrite_quant_mode = kwargs.get('quant_mode', None)
    quant_mode = self._quant_mode if overwrite_quant_mode is None else overwrite_quant_mode
    return database.query_moe(num_tokens=x, 
                            hidden_size=self._hidden_size, 
                            inter_size=self._inter_size, 
                            topk=self._topk, 
                            num_experts=self._num_experts,
                            moe_tp_size=self._moe_tp_size,
                            moe_ep_size=self._moe_ep_size, 
                            quant_mode=quant_mode, 
                            workload_distribution=self._workload_distribution) * self._scale_factor
```

数据库中包含 **query_moe** 函数，该函数定义了如何通过插值（interpolation）来估算算子延迟，插值所用的数据是预先采集好的。

### 3. 为算子采集数据

以 TensorRT-LLM 的 MoE 为例，相关定义位于 `collector/trtllm/collect_moe_v*.py`（特定版本的文件，例如 trtllm >= 1.1.0 对应 `collect_moe_v3.py`）。

#### 3.1 添加新测试用例

如果当前继承的[数据库](../src/aiconfigurator/systems/data/h200_sxm/trtllm/1.0.0rc3/moe_perf.txt)未覆盖您所需的 MoE 算子，则需要在相应的 `collect_moe_v*.py` 中添加测试用例并自行采集数据。

例如，如果您想覆盖一个参数为 `num_experts=1024, topk=16` 的新模型，需要在与版本匹配的 `collect_moe_v*.py` 文件中，扩展 **`get_moe_test_cases()`** 函数里定义的 **model_config_list**。

#### 3.2 更新数据库

使用新生成的 `moe_perf.txt` 替换继承数据库中的 `moe_perf.txt` 文件，然后重新构建并重新安装 aiconfigurator。


## 添加新模型

现在让我们重新梳理如何在 aiconfigurator 中添加新模型。共有以下 3 种情况：

### 情况一：无需新算子的简单变体

如果该模型是现有架构的简单变体（例如，它与 Qwen3 32B 类似，仅存在细微差异，如不同的位置编码、GQA 的不同 q/k/v heads 数量、不同的层数、不同的隐藏层大小），则将其视为**简单变体（simple variants）**。

在这种情况下，您只需确保该架构已在 [`common.py`](../src/aiconfigurator/sdk/common.py) 的 **ARCHITECTURE_TO_MODEL_FAMILY** 中得到支持：

```python
"YourModelForCausalLM": "LLAMA",  # 或 "MOE"、"DEEPSEEK" 等。
```

当您使用 `--model-path your-org/Your-New-Model` 运行时，AIConfigurator 会自动从 HuggingFace 下载该模型的 `config.json`。模型配置会被解析以提取层数、隐藏层大小、注意力头数等信息。

**注意**：如果架构已存在于 `ARCHITECTURE_TO_MODEL_FAMILY` 中（例如 `LlamaForCausalLM`、`Qwen3ForCausalLM`、`MixtralForCausalLM`），则无需任何改动，直接使用该模型即可。

这里的 'LLAMA'、'MOE'、'DEEPSEEK' 是在 [`common.py`](../src/aiconfigurator/sdk/common.py) 的 **ModelFamily** 中定义的模型族（model families）。


### 情况二：模型需要额外的性能数据

这通常指 MoE 模型，因为新模型的 MoE 算子通常具有不同的 `num_experts` 和 `topk` 等参数值。这种差异在 aiconfigurator 中通过不同的数据点来体现。

您需要执行以下几个步骤：

1. 在与版本匹配的 `collect_moe_v*.py` 中定义新的 MoE 算子测试用例，并参照采集器的 [README](../collector/README.md) 为您的模型采集 MoE 数据点。

2. 将步骤 1 中得到的 `moe_perf.txt` 文件更新到继承数据库中，例如 `src/aiconfigurator/systems/data/h200_sxm/trtllm/1.0.0rc3/moe_perf.txt`。

3. 确保 **ARCHITECTURE_TO_MODEL_FAMILY** 中存在对应的架构映射（参见**情况一**）。

具有不同 MLA 算子的模型也遵循类似流程。例如，如果某模型是 'DEEPSEEK' 模型族的变体且具有不同的 MLA 定义，则需要采集新的 MLA 数据点。

### 情况三：模型需要新算子支持

目前，我们尚不支持 Mamba 模型。通过分析 Mamba 模型可知，它依赖于卷积（convolution）算子的支持。由于卷积尚未被支持，您需要添加一个新算子 `Conv`。

所需步骤：

1. 在 `operations.py` 中**定义新算子 `Conv`**
2. 在 `perf_database.py` 中**定义新方法 `query_conv`**
3. 参照现有算子的采集代码（如 `collect_gemm.py`），在采集器（collector）中**定义数据采集流程**
4. **采集 conv 的数据**，并将数据文件添加到 `src/aiconfigurator/systems/` 中的 systems 目录
5. 在 `perf_database.py` 中**添加数据加载代码**以加载您的数据，该代码由 `query_conv` 方法调用
6. 在 `models.py` 中**添加新模型定义**，使用新算子构建您的模型。新模型类对应一个新的模型族（model family）。  
在 [`common.py`](../src/aiconfigurator/sdk/common.py) 中定义的 ModelFamily 字典里更新您的模型

## 最后步骤

重新构建并重新安装 aiconfigurator，以添加对该模型的支持。

---

> **需要帮助？** 如果您在添加所需模型时仍遇到困难，请在 GitHub 上创建 issue。

## 参考工作流程
```mermaid
flowchart TD
    A[该模型是否属于现有的 model_family？]
    A --> |是| B([简单的密集（dense）或 MoE 变体，如 <i><b>Qwen/Qwen3-32B</b></i>，可直接使用现有的 <i><b>LLAMA</b></i> 或 <i><b>MOE</b></i> model_family])
    B --> C[确保架构存在于 <i><b>ARCHITECTURE_TO_MODEL_FAMILY</b></i> 中，然后直接使用 <i><b>--model-path</b></i>]
    A --> |否| D([<i><b>Nemotron</b></i> 中的每一层可以有不同的 <i><b>inter_size</b></i>，因此我们为该模型定义了新的类])
    D --> E[该模型是否需要新算子？]
    E --> |是| F([例如，新模型可能具有卷积（convolution）操作，而该操作未在 sdk/operations.py 中定义])
    F --> G[在 <b><i>sdk/operations.py</b></i> 中定义您的算子]
    G --> H[在 <i><b>sdk/models.py</b></i> 中使用 <i><b>sdk/operations.py</b></i> 中定义的算子，将模型定义为新的模型类]
    E --> |否|H
    H --> i[将架构映射添加到 <i><b>ARCHITECTURE_TO_MODEL_FAMILY</b></i>]
    i --> j[是否需要为新模型采集性能数据？]
    C --> j
    j --> |是|K([一些需要采集新数据的常见情况])
    K --> L[/• 您已定义了新算子<br/> • <i><b>MoE</b></i> 具有与现有不同的 <i><b>num_experts</b></i> 或 <i><b>topk</b></i><br/>• 新的 <i><b>attention</b></i> 变体，例如 <b><i>attention</b></i> 的 <b><i>head_size</b></i> 不是 64 或 128/]
    L --> M[将新测试用例添加到 aiconfigurator/collector/ 下相关的采集器文件中]
    M --> N[使用 <i><b>collect.py</b></i> 采集数据，生成 <i><b>XX_XX_perf.txt</b></i> 数据文件]
    N --> Z
    j --> |否|Z[<i><b>好消息，您现在已准备就绪</b></i>]
```
