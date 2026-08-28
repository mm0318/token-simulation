## 生成器概述（Generator Overview）

本文档介绍生成器的输出内容、各核心组件的职责，以及如何运行它来生成后端配置、bash 脚本和 Kubernetes YAML 文件。

### 端到端流程（End-to-End Flow）
```mermaid
flowchart TD
  A[<b>输入（Inputs）</b><br/>统一 YAML + 内联覆盖参数] --> B[<b>输入模式与默认值（Input schema & defaults）</b><br/>deployment_config.yaml]
  B --> C[<b>参数聚合（Parameters aggregation）</b><br/>service/k8s/role params]
  C --> D[<b>规则插件（Rule plugins）</b><br/>rule_plugin/*.rule]
  D --> E[<b>参数映射（Parameter mapping）</b><br/>config/backend_config_mapping.yaml]
  E --> F[<b>模板渲染（Template rendering）</b><br/>config/backend_templates/backend/...]
  F --> G[<b>生成物（Generated artifacts）</b><br/>k8s_deploy.yaml,<br/>run_*.sh,<br/>引擎配置/CLI 参数]
```

### 核心组件（Key Components）
- 部署模式（Deployment schema，`config/deployment_config.yaml`）：
  ```
  inputs:
    - key: ServiceConfig.port
    - key: ServiceConfig.served_model_name
    - key: K8sConfig.k8s_image
    - key: K8sConfig.k8s_model_cache
    - key: K8sConfig.k8s_hf_home
    - key: WorkerConfig.prefill_workers
    - key: SlaConfig.isl
  ```
  定义了超出后端标志（backend flags）之外的面向部署的输入项：服务端口与名称、每节点 GPU 数量、K8s 镜像/命名空间/引擎模式、模型缓存 PVC（PersistentVolumeClaim）、HuggingFace 主目录，以及 ISL/OSL 等 SLA 调节参数。

  **模型缓存配置（Model Cache Configuration）：**
  - `k8s_model_cache`：挂载用于缓存 HuggingFace 模型的 PersistentVolumeClaim（PVC）名称。该 PVC 在 worker 容器中挂载于 `/workspace/model_cache`。
  - `k8s_hf_home`：（可选）在 worker 容器中设置为 `HF_HOME` 环境变量的路径。当 `k8s_model_cache` 已配置但未显式设置 `k8s_hf_home` 时，该值自动默认为 `/workspace/model_cache`（即 PVC 挂载点），确保 HuggingFace 库将模型下载到持久卷而非临时存储。

- 后端参数映射（Backend parameter mapping，`config/backend_config_mapping.yaml`）：
  ```
  - param_key: tensor_parallel_size
    vllm: tensor-parallel-size
    sglang: tensor-parallel-size
    trtllm: tensor_parallel_size
  - param_key: cuda_graph_enable_padding
    sglang:
      key: disable-cuda-graph-padding
      value: "not cuda_graph_enable_padding"
    trtllm:
      key: cuda_graph_config.enable_padding
      value: "cuda_graph_enable_padding"
  ```
  在统一字段名下协调三个后端，并应用简单逻辑处理它们之间的细微语义差异。

- 规则插件（Rule plugins，`rule_plugin/*.rule`）：
  ```
  agg_prefill_decode gpus_per_worker = (tensor_parallel_size or 1) * (pipeline_parallel_size or 1) * (data_parallel_size or 1)
  prefill max_batch_size = (max_batch_size if max_batch_size else 1)
  ```
  用户可扩展的 DSL 规则，用于影响生成的配置。字段名来自 `backend_config_mapping.yaml` 和 `deployment_config.yaml`；`agg_`、`prefill_`、`decode_` 等前缀将影响范围限定在对应角色（role）的生成输出上。

  **规则选择（Rule selection）**：使用 `--generator-set rule=benchmark` 切换到 `src/aiconfigurator/generator/rule_plugin/` 下的不同规则插件文件夹。若未提供 `rule`，则使用默认生产规则（针对部署场景调优，包含最大批大小和 CUDA graph 批大小调整）。`benchmark` 规则设计用于使生成的配置与 AIC 仿真对齐，采用更宽松的 CUDA graph 批大小以及从仿真批大小推导的更严格最大批大小。你也可以在 `rule_plugin/` 下创建文件夹并通过 `--generator-set rule=<folder_name>` 选择自定义规则集。

- 后端模板（Backend templates，`config/backend_templates/<backend>/`）：
  Jinja 模板，将映射后的参数转化为 CLI 参数、引擎配置、运行脚本和 Kubernetes 清单（可选版本化）。

### 使用生成器（Using the Generator）
生成器有三种使用方式：AIConfigurator CLI、Web 应用（webapp）或独立模式（代码/CLI）。
- AIConfigurator CLI 端到端使用：
  ```
  aiconfigurator cli default \
    --backend sglang \
    --backend-version 0.5.6.post2 \
    --model-path Qwen/Qwen3-32B-FP8 \
    --system h200_sxm \
    --total-gpus 8 \
    --isl 5000 --osl 1000 --ttft 2000 --tpot 50 \
    --generator-set ServiceConfig.model_path=Qwen/Qwen3-32B-FP8 \
    --generator-set ServiceConfig.served_model_name=Qwen/Qwen3-32B-FP8 \
    --generator-set K8sConfig.k8s_engine_mode=inline \
    --generator-set K8sConfig.k8s_namespace=ets-dynamo \
    --save-dir ./results
  ```
  说明：
  - 使用 `--generator-dynamo-version 0.7.1` 选择 Dynamo 发布版本，该参数同时影响生成的后端配置版本和默认 K8s 镜像标签。
  - 若未提供 `--generator-dynamo-version`，默认使用 `backend_version_matrix.yaml` 中的第一个条目（当前为 `1.0.0`）。
  - 若提供了 `--generated-config-version`，将覆盖生成的后端版本，但默认 K8s 镜像标签仍遵循所选 Dynamo 版本的映射。
- Web 应用（Webapp）：启动 Web 应用时加上 `--enable_profiling` 参数，以显示生成器驱动的配置。
- 独立模式（Standalone）：
  - 代码调用：
    ```python
    from pathlib import Path
    from aiconfigurator.generator.api import (
        generate_backend_artifacts,
        generate_backend_config,
        generate_config_from_input_dict,
    )

    input_params = {
        "SlaConfig": {"isl": 32768, "osl": 1024},
        "ServiceConfig": {
            "model_path": "nvcr.io/nvidia/nemo-llm/llama-2-7b-chat-hf:1.0.0",
            "served_model_name": "llama-2-7b-chat",
            "head_node_ip": "10.0.0.100",
            "port": 8000,
            "include_frontend": True,
        },
        "K8sConfig": {
            "name_prefix": "llama7b",
            "mode": "disagg",
            "enable_router": True,
            "k8s_namespace": "dynamo",
            "k8s_image": "nvcr.io/nvidia/ai-dynamo/tensorrtllm-runtime:0.8.0",
            "k8s_engine_mode": "configmap",
            "k8s_model_cache": "pvc:model-cache-7b",
            "k8s_hf_home": "/workspace/model_cache",  # 可选：worker 的 HF_HOME 环境变量（当 k8s_model_cache 设置时默认为 /workspace/model_cache）
        },
        "Workers": {
            "prefill": {"tensor_parallel_size": 4, "max_batch_size": 8},
            "decode": {"tensor_parallel_size": 2, "max_batch_size": 16, "max_seq_len": 4096},
        },
        "WorkerConfig": {"prefill_workers": 1, "decode_workers": 2},
    }

    params = generate_config_from_input_dict(input_params, backend="trtllm")
    artifacts = generate_backend_artifacts(params, backend="trtllm", output_dir="./results/sample", backend_version="1.2.0rc5")
    ```
  - 命令行：`python -m aiconfigurator.generator.main render-artifacts --backend trtllm --version 1.2.0rc5 --config sample_input.yaml --output ./results`
    ```
    # 示例 sample_input.yaml
    
    ServiceConfig:
      model_path: Qwen/Qwen3-32B-FP8
      served_model_name: qwen3-32b
      head_node_ip: 0.0.0.0
      port: 8000
    K8sConfig:
      k8s_namespace: dynamo
      k8s_image: nvcr.io/nvidia/ai-dynamo/tensorrtllm-runtime:0.8.0
    WorkerConfig:
      prefill_workers: 1
      decode_workers: 1
    Workers:
      prefill:
        tensor_parallel_size: 2
        pipeline_parallel_size: 1
        data_parallel_size: 1
      decode:
        tensor_parallel_size: 2
        pipeline_parallel_size: 1
        data_parallel_size: 1
    SlaConfig:
      isl: 4000
      osl: 1000
    ```

### 生成输出（Generated Outputs）
- [vllm 和 sglang] 每个角色（prefill/decode/agg）的 CLI 参数字符串，可用于调试或手动运行。
- [trtllm] 引擎配置文件（`agg_config.yaml`、`prefill_config.yaml`、`decode_config.yaml`），当后端提供 `extra_engine_args*.j2` 时生成。
- 运行脚本（`run_0.sh`、`run_1.sh`、……），将 worker 分配到各节点，并在第一个节点上启用前端（frontend）。
  - 注意：若 `model_path` 为空且需要自动下载 HuggingFace 模型，多个进程可能并发拉取同一模型并触发 HF 缓存锁。此时请在运行脚本前，先将模型单独下载到目标路径。
- Kubernetes 清单（`k8s_deploy.yaml`），包含镜像、命名空间、卷、引擎参数（内联或 ConfigMap 方式）以及各角色的专属配置。
- 基准测试辅助文件（Benchmark helpers）：
  - `bench_run.sh` 和 `k8s_bench.yaml` 与部署物一同生成，用于运行 `aiperf` 基准测试。
  - `concurrency_array` 由基础列表（`1 2 8 16 32 64 128`）加上 `BenchConfig.estimated_concurrency` 及其 ±5% 的相邻值构成（当估算值可用时）。

### TRT-LLM 部署说明（TRT-LLM Deployment Notes）
使用 TRT-LLM 部署时，生成的运行脚本（`run_x.sh`）会引用位于 `/workspace/engine_configs/` 的引擎配置文件。在执行运行脚本前，必须完成以下步骤：

1. 创建引擎配置目录：
   ```bash
   mkdir -p /workspace/engine_configs
   ```

2. 将生成的引擎配置文件复制到该目录：
   ```bash
   # 聚合（aggregated）模式：
   cp agg_config.yaml /workspace/engine_configs/
   
   # 解聚合（disaggregated）模式：
   cp prefill_config.yaml decode_config.yaml /workspace/engine_configs/
   ```

3. 执行运行脚本：
   ```bash
   bash run_0.sh
   ```

详细部署说明请参阅 [Dynamo 部署指南](dynamo_deployment_guide.md)。

### 生成器验证器（Generator Validator）
生成器验证器用于检查生成的引擎配置或 CLI 参数是否被对应的后端运行时版本所接受。它使用各后端的参数模式（argument schema）解析生成输出，并提前报告未知或无效的标志。

**使用方法（在对应运行时镜像内执行）：**
- TRT-LLM 运行时镜像（如 `tensorrtllm-runtime`）：
  ```
  python tools/generator_validator/validator.py \
    --backend trtllm \
    --path /path/to/results
  ```
- vLLM 运行时镜像：
  ```
  python tools/generator_validator/validator.py \
    --backend vllm \
    --path /path/to/results
  ```
- SGLang 运行时镜像：
  ```
  python tools/generator_validator/validator.py \
    --backend sglang \
    --path /path/to/results
  ```

**`--path` 参数说明（文件或目录）：**
- 文件：直接指向单个引擎配置 YAML（TRT-LLM）或 `k8s_deploy.yaml`（vLLM/SGLang）。
- 目录：指向具有预期布局的生成器结果根目录：
  - TRT-LLM：`agg/top1/agg_config.yaml` 和 `disagg/top1/{decode,prefill}_config.yaml`
  - vLLM / SGLang：`agg/top1/k8s_deploy.yaml` 和 `disagg/top1/k8s_deploy.yaml`

**工作原理（高层概述）：**
- TRT-LLM：加载 `tensorrt_llm.llmapi.llm_args.TorchLlmArgs` 并根据运行时模式（schema）验证各键名。
- vLLM：加载 `vllm.engine.arg_utils.EngineArgs` 并解析 CLI 参数以构建引擎配置。
- SGLang：加载 `sglang.srt.server_args.ServerArgs` 并解析生成的 Kubernetes 清单中的 CLI 参数。
