<!--
SPDX-FileCopyrightText: Copyright (c) 2025 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# 简介
数据采集（Data collection）是为 aiconfigurator 收集数据库的独立流程。默认情况下，您无需自行采集数据。
小版本的数据库不会带来显著的性能差异。例如，您可以使用 h200_sxm 上 trtllm 的 1.0.0rc3 数据，并通过 Dynamo + trtllm 1.0.0rc4 worker 部署生成的配置。

如果您希望自行完成该流程，可以尝试以下命令。但您需要自行准备环境，例如安装特定版本的 trtllm。
该流程尚未经过充分验证，有时需要进行调试。

# 准备工作
在采集数据之前，请确保您独占整个节点，且不存在任何干扰。
接下来，请启用节点的持久模式（persistent-mode）并锁定频率，并确保节点的散热系统正常工作。
```bash
sudo nvidia-smi -pm 1
```
```bash
sudo nvidia-smi -ac yyy,xxx
```
xxx、yyy 频率可通过 nvidia-smi -q -i 0 查询，参考 Max Clocks 部分，xxx 为 SM 频率，yyy 为显存（Memory）频率。
设置频率的脚本：
```
#!/bin/bash

# 运行 nvidia-smi 查询，从 Max Clocks 中提取 SM 和 Memory 频率
sm_freq=$(nvidia-smi -q -i 0 | grep -A 4 "Max Clocks" | grep "SM " | grep -o "[0-9]\+ MHz" | grep -o "[0-9]\+")
mem_freq=$(nvidia-smi -q -i 0 | grep -A 4 "Max Clocks" | grep "Memory " | grep -o "[0-9]\+ MHz" | grep -o "[0-9]\+")

# 检查频率是否成功提取
if [ -z "$sm_freq" ] || [ -z "$mem_freq" ]; then
    echo "Error: Could not extract SM or Memory frequency from Max Clocks."
    exit 1
fi

# 生成命令
echo "sudo nvidia-smi -ac $mem_freq,$sm_freq"
```
准备一个干净的环境，并安装目标框架和 nccl 库。

# 采集通信数据（comm data）
```bash
export PATH=$PATH:${NCCL_TEST_BIN_PATH}/
collect_comm.sh #all_reduce 数据将使用默认的 trtllm 后端采集
collect_comm.sh --all_reduce_backend vllm #all_reduce 数据将使用 vllm 后端采集
collect_comm.sh --all_reduce_backend vllm --device xpu #all_reduce 数据将使用 vllm 后端在 XPU 上采集
```
目前我们仅采集节点内（intra-node）通信数据。该脚本将在一个节点内采集 trtllm 的自定义 allreduce 数据，
同时使用 nccl 采集 nccl allreduce、all_gather、all2all、reduce_scatter 数据。
生成的文件为 comm_perf.txt 和 custom_all_reduce.txt。

# 版本管理（Version Management）

## 概述

每个后端（trtllm、vllm、sglang）都有一个 **注册表**（`registry.py`），用于将算子（op）映射到采集器模块；以及一个 **版本解析器**（`version_resolver.py`），在运行时选择正确的模块。各采集器文件通过 `__compat__` 声明其兼容性。

```
registry.py          — 声明哪个模块负责哪个版本范围
version_resolver.py  — 将运行时版本路由到对应模块（使用 packaging.version）
collect.py/collect_ops — 验证 __compat__ 并使不兼容的算子失败
__compat__           — 每个文件的元数据，声明所支持的框架版本
```

## 文件命名规范

- **无版本分支（No version fork）**：`collect_{op}.py`（无后缀）
- **有版本分支（Version forks）**：`collect_{op}_v1.py`、`collect_{op}_v2.py`、...（顺序编号）
- 编号仅作为排序键；实际版本范围在 `__compat__` 中定义

## `__compat__` 格式

每个采集器文件必须在许可证头之后声明 `__compat__`：

```python
# SPDX-FileCopyrightText: ...
# SPDX-License-Identifier: Apache-2.0

__compat__ = "trtllm>=1.1.0"
```

格式为 `<framework><constraints>`，使用 PEP 440 风格的运算符：
- `"trtllm>=1.1.0"` — 开放式（最新版本）
- `"trtllm>=0.21.0,<1.1.0"` — 有界范围
- `"sglang>=0.5.5"` — sglang 示例

预发布版本顺序遵循以下规则：`1.1.0rc2 < 1.1.0 < 1.1.0.post1`。

## 注册表格式（Registry Format）

`registry.py` 中的每个条目是一个 `OpEntry` 数据类（定义于 `collector/registry_types.py`）。
`module`（未版本化）和 `versions`（版本化）中必须恰好提供一个——这在构建时进行验证。

```python
from collector.registry_types import OpEntry, VersionRoute

# 未版本化（无分支）：
OpEntry(op="gemm", module="collector.trtllm.collect_gemm", get_func="...", run_func="...")

# 版本化（有分支）—— VersionRoute 按 min_version 降序排列：
OpEntry(op="moe", get_func="...", run_func="...", versions=(
    VersionRoute("1.1.0", "collector.trtllm.collect_moe_v3"),
    VersionRoute("0.21.0", "collector.trtllm.collect_moe_v2"),
    VersionRoute("0.20.0", "collector.trtllm.collect_moe_v1"),
))
```

解析器选择第一个满足 `min_version <= runtime_version` 的 `VersionRoute`。

## 添加新算子（Op）

1. 创建 `collector/<backend>/collect_myop.py`
2. 在许可证头之后添加 `__compat__ = "<backend>>=X.Y.Z"`
3. 导出 `get_myop_test_cases()` 和 `run_myop()`（或 `run_myop_torch()`）
4. 在 `collector/<backend>/registry.py` 中添加条目：
   ```python
   OpEntry(op="myop", module="collector.<backend>.collect_myop", get_func="get_myop_test_cases", run_func="run_myop")
   ```
5. 运行 `pytest tests/unit/collector/ -m unit` 以验证注册表完整性

## 处理框架 API 变更

当上游框架 `X.Y.Z` 更改了某个采集器所依赖的 API 时：

1. 将原始文件重命名为 `collect_{op}_v1.py`（如果尚未版本化）
2. 创建 `collect_{op}_v2.py`，使用新的 API 调用
3. 在新文件中添加 `__compat__ = "<backend>>=X.Y.Z"`
4. 如果旧文件没有上界，则为其添加 `__compat__` 上界（例如将 `">=1.1.0"` 改为 `">=1.1.0,<X.Y.Z"`）
5. 将注册表条目从未版本化改为版本化（或在开头添加新的 `VersionRoute`）：
   ```python
   # 修改前（未版本化）：
   OpEntry(op="gemm", module="collector.trtllm.collect_gemm", ...)

   # 修改后（版本化——所有分支均带有显式 _vN 后缀）：
   OpEntry(op="gemm", versions=(
       VersionRoute("X.Y.Z", "collector.trtllm.collect_gemm_v2"),
       VersionRoute("0.0.0", "collector.trtllm.collect_gemm_v1"),
   ), ...)
   ```
6. 运行测试以验证

## 运行时行为（Runtime Behavior）

采集时：
1. `collect.py` 读取后端注册表
2. `build_collections()` 将每个算子解析到与检测到的框架版本对应的正确模块
3. 如果已解析的模块声明了 `__compat__`，则会与运行时版本进行验证——不匹配的算子会显式失败，并记录在错误摘要中
4. 不支持的版本（无匹配条目）将被跳过并输出警告

## 测试

```bash
pytest tests/unit/collector/ -m unit
```

覆盖范围：版本解析（PEP 440，含 rc/post）、`__compat__` 约束评估、模块路由，以及三个注册表的结构验证。

# 采集 gemm/attention/moe 等数据

## 冒烟测试（Smoke Test）

使用 `--smoke` 可快速验证采集器的端到端运行。它会对每个算子随机抽取 4 个测试用例，而不是运行完整的测试套件。

```bash
# 对 sglang 进行冒烟测试
python3 collect.py --backend sglang --smoke

# 对指定算子进行冒烟测试
python3 collect.py --backend trtllm --ops moe --smoke
```

## 功耗监控（Power Monitoring，可选）

采集器支持在内核（kernel）执行期间使用 NVML 进行 GPU 功耗监控。该功能为可选项，默认禁用。

### 启用功耗监控
```bash
# 基本功耗监控
python3 collect.py --backend trtllm --measure_power

# 自定义最小持续时间（默认值：1.0s）
python3 collect.py --backend trtllm --measure_power --power_test_duration_sec 2.0
```

### 选项
- `--measure_power`：启用基于 NVML 的功耗监控（每 100ms 采样一次）
- `--power_test_duration_sec`：获取准确功耗读数所需的最小测试持续时间（默认值：1.0s）

### 输出
启用功耗监控后，性能 CSV 文件将包含额外的列：
- `power`：内核执行期间的平均功耗（瓦特，Watts）
- `power_limit`：GPU 功耗管理限制（瓦特，Watts）

**输出示例：**
```csv
framework,version,device,op_name,kernel_source,gemm_dtype,m,n,k,latency,power,power_limit
TRTLLM,1.2.0,NVIDIA H200 SXM,gemm,torch_flow,float16,1024,4096,4096,0.234,523.4,700.0
```

### 依赖要求
功耗监控需要：
- `pynvml` Python 包：`pip install pynvml`
- NVML 支持（NVIDIA 驱动程序）

如果不可用，将记录警告并在不含功耗数据的情况下继续执行。

### 注意事项
- 功耗监控的额外开销极小（< 1%）
- 内核迭代次数会自动调整，以满足准确测量所需的最小持续时间
- 向后兼容：不使用 `--measure_power` 时，CSV 文件保持不变

## CUDA Graph 回退支持（CUDA Graph Fallback Support）

`benchmark_with_power` 辅助函数现在支持在 CUDA graph 捕获失败时优雅地回退到急切执行（eager execution）。这对于复杂操作（如大批量的 MOE（Mixture of Experts））尤为有用。

### 功能特性
- **自动回退**：当 `allow_graph_fail=True` 时，CUDA graph 捕获失败将触发急切执行，而不是抛出异常
- **两种路径均支持功耗测量**：功耗监控在 graph 重放和急切执行两种模式下均可正常工作
- **内存安全**：在 graph 捕获失败时自动调用 `torch.cuda.empty_cache()`，防止内存碎片化
- **透明性**：结果包含 `used_cuda_graph` 标志，用于指示实际使用的执行路径

### 使用示例
```python
from helper import benchmark_with_power

def my_kernel():
    # 您的内核代码
    moe.forward(hidden_states, logits)

# 使用支持回退的 benchmark_with_power
with benchmark_with_power(
    device=device,
    kernel_func=my_kernel,
    num_warmups=3,
    num_runs=6,
    repeat_n=1,
    allow_graph_fail=True,  # 启用优雅回退
) as results:
    latency = results["latency_ms"]
    power_stats = results["power_stats"]  # 两种路径均可用

    # 检查实际使用的执行路径
    if not results["used_cuda_graph"]:
        print("CUDA graph capture failed, used eager execution")
```

### 适用场景
- **复杂操作**：MOE、动态内存模式，或可能不兼容 graph 的操作
- **大批量**：graph 捕获因内存限制而失败时
- **开发/调试**：确保即使 graph 捕获失败，采集也能继续进行

### 向后兼容性
- 默认行为不变：`allow_graph_fail=False` 保持原有行为
- 现有采集器无需修改即可使用
- 仅在特定用例需要时选择启用

## 适用于 TensorRT-LLM
### 可选（仅在采集 mxfp4 内核数据时阅读）
要采集 GPTOSS 模型中 mxfp4 内核的性能数据，根据 TensorRT-LLM 的版本，您可能需要手动安装 triton-kernels。如果您的版本 **>= 1.3.0rc2**，则无需任何操作，可以直接运行采集流程。对于 **1.3.0rc2 之前**的任何版本，请按照以下说明安装 triton-kernels 并将其暴露给 TensorRT-LLM：
1. 构建并安装 Triton（已使用以下提交测试）：
```bash
git clone https://github.com/triton-lang/triton.git
cd triton
# 已与 TensorRT-LLM 验证的特定提交
git checkout f3067cd3bd0c29065fa4ecdb724b6f29cbabea5f
pip install -r python/requirements.txt # 构建时依赖
pip install wheel build
python3 setup.py bdist_wheel # 如果此步骤因 CUDA 相关错误而失败，您可能需要按照可选步骤设置 CUDA_HOME
pip install ./dist/*.whl
```
2.（可选）您可能需要设置 CUDA_HOME 环境变量以成功构建 triton：
```bash
export CUDA_HOME=/usr/local/cuda
export CPLUS_INCLUDE_PATH=$CUDA_HOME/include:$CPLUS_INCLUDE_PATH
export C_INCLUDE_PATH=$CUDA_HOME/include:$C_INCLUDE_PATH
python3 setup.py bdist_wheel
```
3. 将 Triton 内核暴露给 TensorRT-LLM。内核未打包在 wheel 中，因此请将环境变量 TRITON_ROOT 设置为您的 Triton 克隆目录：
```bash
export TRITON_ROOT=/local/user/triton
# TensorRT-LLM 期望内核位于：
#   $TRITON_ROOT/python/triton_kernels
```
### 运行所有可用算子的采集
```bash
python3 collect.py --backend trtllm
```
对于 trtllm，整个采集过程大约需要 30 GPU 小时。在 8 GPU 环境下，需要 3-4 小时。
请注意，整个过程会报告大量缺失数据点的错误，但这是正常的。我们的系统对一定数量的缺失数据具有较强的鲁棒性。
完成后，您可能会在同一文件夹下看到多个 xxx.txt 文件。请参考 src/aiconfigurator/systems/ 文件夹，了解如何准备数据库，包括所需文件数量等。

## 断点续传（Resume Collection / Checkpoint）

检查点文件（checkpoint）会始终写入，以便中断的运行可以在之后恢复：

```bash
# 正常运行（将检查点写入 .collector_checkpoint/）
python3 collect.py --backend trtllm

# 恢复中断的运行（跳过已尝试的任务）
python3 collect.py --backend trtllm --resume

# 自定义检查点目录
python3 collect.py --backend trtllm --resume --checkpoint-dir /path/to/checkpoints
```

任务一旦被尝试（无论成功或失败），即标记为 **已完成（done）**。
仅未完成的任务会在 `--resume` 时重新加入队列。
不使用 `--resume` 时，始终从头开始（覆盖旧检查点）。

## 适用于 SGLang

建议从 lmsysorg 的 Docker 镜像开始。例如，对于 0.5.6.post2，可以使用 lmsysorg/sglang:v0.5.6.post2-cu126：
```bash
python3 collect.py --backend sglang
```
这将在单次运行中采集所有 SGLang 算子，包括：
- GEMM 操作（FP8、FP16、INT8、INT4）
- MLA（Multi-head Latent Attention，多头潜在注意力）上下文和生成
- MLA BMM（Batch Matrix Multiplication，批量矩阵乘法）操作
- MoE（Mixture of Experts，混合专家）操作
- 普通注意力（Normal attention）操作
- WideEP / DeepSeek 专用采集器（MLA、MLP、DeepEP MoE）

### DeepEP 多节点采集器
对于使用 DeepEP MoE 的 **DeepSeek V3** 模型，节点间通信数据需要单独的多节点配置：
```bash
# 请按照 deep_collector/README.md 中的说明操作
```
完整的多节点配置说明请参见 `deep_collector/README.md`。

# 测试
重新构建并安装新的 aiconfigurator。请确保您已准备好新的系统定义文件，路径为 src/aiconfigurator/systems/xxx.yaml。

# 验证正确性
目前，我们验证数据库的手段有限。您可以尝试使用 tools/sanity_check 对数据库进行初步验证。但这在很大程度上依赖于您对 GPU 系统和内核优化的理解。

# 已知问题

## NFS 文件锁（Worker 死锁）

**现象**：采集在少数测试用例后停滞，且没有任何错误信息。

**原因**：`fcntl.flock()` 在 NFS 上无法可靠工作。Worker 在向共享输出文件写入时发生死锁。

**解决方案**：将 `/tmp/` 用于输出文件，采集完成后再复制结果。

# 支持矩阵（Support Matrix）
请参阅 [**支持矩阵 CSV 文件**](src/aiconfigurator/systems/support_matrix.csv)
