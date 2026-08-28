# 使用 Aiconfigurator 的 Dynamo 部署指南

本指南介绍以下操作步骤：
- 安装 aiconfigurator
- 构建 Dynamo 容器
- 生成配置文件（目前仅支持 trtllm）
- 部署 Dynamo（单节点与双节点）
- 服务基准测试与对比

以 [qwen3-32b-fp8](https://huggingface.co/Qwen/Qwen3-32B-FP8) 模型为示例。

> 目前自动配置／脚本生成仅支持 trtllm 后端

# 一键自动化流程

我们现在支持通过单个脚本自动完成所有操作，包括：配置部署参数、生成配置文件、准备 Docker 镜像与容器、拉取模型检查点、部署服务、基准测试与汇总结果。详情请参阅 [Automation](../tools/automation/README.md)。

# 逐步手动部署与性能对齐

## 方法论
首先，我们需要清晰地定义待解决的问题。对于给定模型，我们需要了解约束条件。使用 `ISL`、`OSL` 定义目标序列长度，使用 `TTFT`、`TPOT` 设置 SLA 约束。问题定义如下：
```
在给定 {ISL, OSL, 模型, GPU} 的条件下，是否能找到一组配置 {parallel, concurrency}，
在满足 TPOT 与 TTFT 约束的前提下，最大化 tokens/s/gpu？
```
来看一下帕累托前沿（Pareto Frontier）：
```text
  帕累托前沿：
              Qwen/Qwen3-32B Pareto Frontier: tokens/s/gpu vs tokens/s/user          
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
其中 `TPOT_limit=10ms`。帕累托前沿上的所有数据点均满足 `TTFT_limit=1000ms`。  
前沿上的每个点可以代表一种不同的配置 {parallel, concurrency}。  
帕累托前沿意味着，无论如何改变部署的并行策略、以不同并发度进行基准测试，数据点都不会超出该前沿。  
我们需要的是前沿上位于 `1000ms/TPOT_limit = 100 tokens/s/user` 左侧的最高点。  
标记为 `x` 的点就是我们找到的目标点，它同时指示了`并行策略`和`并发度`水平。  
可以发现，该并行策略中的配置**可能仅对当前并发度最优，而非普遍最优**。  
因此，我们需要相应的基准测试方法来加以验证。将并发度从 1 扫描至 aiconfigurator 预测的 target_concurrency，例如：[1 2 4 8 ... target_concurrency]。  
在 target_concurrency 处与 `TTFT、TPOT、tokens/s/gpu 以及已有基线` 进行结果对比。

> 为减少第一批请求的影响，我们使用 `concurrency * 10` 作为 `num_requests`。  
> 为避免使用随机数据进行基准测试时出现不确定的缓存命中率，我们特意禁用缓存复用以保证公平性。

## 逐步手动部署

**问题**：  
共 16 块 H200，使用 QWen3 32B FP8 模型。  
ISL=4000，OSL=512，TTFT=300ms，TPOT=10ms，优化 tokens/s/gpu。

如果希望自行部署，在运行 `aiconfigurator cli exp|default` 命令时，引擎配置文件和可执行脚本会自动生成到 `--save-dir` 指定目录的 `topx` 文件夹下。目录结构如下：

```
results/Qwen_Qwen3-32B_h200_sxm_trtllm_isl4000_osl1000_ttft1000_tpot20_904495
├── agg
│   ├── best_config_topn.csv
│   ├── exp_config.yaml
│   ├── pareto.csv
│   ├── top1
│   │   ├── agg_config.yaml
│   │   ├── bench_run.sh          # aiperf 基准测试并发扫描脚本（裸机）
│   │   ├── generator_config.yaml
│   │   ├── k8s_bench.yaml        # aiperf 基准测试并发扫描 Job（Kubernetes）
│   │   ├── k8s_deploy.yaml
│   │   └── run_0.sh
│   ...
├── disagg
│   ├── best_config_topn.csv
│   ├── exp_config.yaml
│   ├── pareto.csv
│   ├── top1
│   │   ├── bench_run.sh          # aiperf 基准测试并发扫描脚本（裸机）
│   │   ├── decode_config.yaml
│   │   ├── generator_config.yaml
│   │   ├── k8s_bench.yaml        # aiperf 基准测试并发扫描 Job（Kubernetes）
│   │   ├── k8s_deploy.yaml
│   │   ├── prefill_config.yaml
│   │   ├── run_0.sh
│   │   └── run_1.sh  （用于多节点配置）
│   ...
└── pareto_frontier.png
```

其中，`agg_config.yaml`、`prefill_config.yaml` 和 `decode_config.yaml` 是 TRTLLM 引擎配置文件，`run_x.sh` 是可执行脚本，`k8s_deploy.yaml` 用于在 K8S 中部署。`bench_run.sh` 和 `k8s_bench.yaml` 是运行 `aiperf` 并发扫描的基准测试辅助工具（详见 [CLI 用户指南](cli_user_guide.md#benchmark-artifacts)）。本指南不使用 K8S。

对于多节点配置，会生成多个 `run_x.sh` 脚本（每个节点一个），均调用同一个 TRTLLM 引擎配置文件。默认情况下，`run_0.sh` **同时启动前端服务和工作进程，前提是 ETCD 和 NATS 已在 node0 上运行，其他节点仅启动工作进程**。因此，在多节点部署中，请通过 **`--generator-set ServiceConfig.head_node_ip=<IP>`** 设置主节点 IP（没有独立的 `--head_node_ip` CLI 参数）。

通常，命令如下：

````bash
aiconfigurator cli default \
  --system h200_sxm \
  --model-path Qwen/Qwen3-32B \
  --isl 5000 \
  --osl 1000 \
  --ttft 2000 \
  --tpot 50 \
  --save-dir results \
  --total-gpus 16 \
  --generator-set ServiceConfig.model_path=/workspace/model_hub/Qwen3-32B-FP8 \
  --generator-set ServiceConfig.served_model_name=Qwen3-32B-FP8 \
  --generator-set ServiceConfig.head_node_ip=x.x.x.x
````

如需按工作进程类型自定义参数，可通过 `--generator-set` 覆盖 `Workers.<role>` 键。设置工作进程数量时，使用 `WorkerConfig.*`（例如 `WorkerConfig.prefill_workers=2`）。例如：

运行 `aiconfigurator cli default --generator-help` 可打印直接来源于 `src/aiconfigurator/generator/config/deployment_config.yaml` 和 `backend_config_mapping.yaml` 的信息。

```bash
aiconfigurator cli default \
  --system h200_sxm \
  --model-path Qwen/Qwen3-32B \
  --isl 5000 \
  --osl 1000 \
  --ttft 2000 \
  --tpot 50 \
  --save-dir results \
  --total-gpus 16 \
  --generator-set ServiceConfig.model_path=/workspace/model_hub/Qwen3-32B-FP8 \
  --generator-set ServiceConfig.served_model_name=Qwen3-32B-FP8 \
  --generator-set Workers.prefill.kv_cache_free_gpu_memory_fraction=0.8 \
  --generator-set ServiceConfig.head_node_ip=0.0.0.0
```

运行时，将生成的制品复制到各节点，设置引擎配置目录，然后执行对应脚本：

```bash
# 创建运行脚本所需的 engine_configs 目录
mkdir -p /workspace/engine_configs

# 将引擎配置文件复制到预期位置（制品直接位于 top1/ 下，没有嵌套的 agg/ 或 disagg/）
# 聚合（aggregated）模式：
# cp ${your_save_dir}/.../agg/top1/agg_config.yaml /workspace/engine_configs/
# 分离（disaggregated）模式：
cp ${your_save_dir}/.../disagg/top1/*_config.yaml /workspace/engine_configs/

# 切换到生成的 top1 目录，然后在 node0 上执行：
cd ${your_save_dir}/.../disagg/top1
bash run_0.sh

# 在其他节点上执行
bash run_1.sh
```

> 注意：生成的配置用于部署 1 个副本，而非整个集群（由 total_gpus 定义）。我们将在未来版本中弥补这一差距。

---

## 前置条件

* 支持 GPU 的 Docker

---

## 1. 环境配置

### 1.1 安装 aiconfigurator

使用已安装 Python 的最小化 Ubuntu 基础镜像。

```bash
# 安装 Git LFS
apt-get update && apt-get install -y git-lfs

# 克隆代码库
git clone https://github.com/ai-dynamo/aiconfigurator.git
cd aiconfigurator

# 安装构建工具和 aiconfigurator
pip3 install "."
```

### 1.2 构建 Dynamo 容器
本示例使用 Dynamo 0.5.0，请先切换到 release/0.5.0 分支。
```bash
# 也可使用其他版本的 trtllm
# 当前 dynamo 版本为 0.4.0，已在标签中注明
./container/build.sh \
  --framework TRTLLM \
  --tensorrtllm-pip-wheel tensorrt-llm==1.0.0rc6 \
  --tag dynamo:0.4.0-trtllm-1.0.0rc6
```

> 详细的 Dynamo 安装说明，请参阅 [Dynamo 快速入门](https://docs.nvidia.com/dynamo/latest/get_started.html)

### 1.3 下载模型检查点
```bash
HF_HUB_ENABLE_HF_TRANSFER=1 huggingface-cli download Qwen/Qwen3-32B-FP8 --local-dir /raid/hub/qwen3-32b-fp8
```
请根据实际路径修改 '/raid/hub/qwen3-32b-fp8'。

---

## 2. 运行 etcd 与 NATS

在 **Node 0** 上，启动 etcd 和 NATS.io：

```bash
docker compose -f deploy/docker-compose.yml up -d
```

---

## 3. 单节点部署

### 3.1 使用 aiconfigurator 生成配置

```bash
aiconfigurator cli default \
  --system h200_sxm \
  --isl 5000 \
  --osl 1000 \
  --ttft 1000 \
  --tpot 10 \
  --save-dir ./results \
  --model-path Qwen/Qwen3-32B \
  --total-gpus 8 \
  --generated-config-version 1.0.0rc4 \
  --generator-set ServiceConfig.head_node_ip=0.0.0.0 \
  --generator-set ServiceConfig.model_path=/workspace/model_hub/qwen3-32b-fp8 \
  --generator-set ServiceConfig.served_model_name=Qwen/Qwen3-32B-FP8 \
  --generator-set Workers.prefill.kv_cache_free_gpu_memory_fraction=0.9 \
  --generator-set Workers.decode.kv_cache_free_gpu_memory_fraction=0.5 \
  --generator-set Workers.agg.kv_cache_free_gpu_memory_fraction=0.7
```
我们使用 1.0.0rc3（最新数据）运行 aiconfigurator，并支持生成用于 trtllm 1.0.0rc4 工作进程的配置。  
*--model-path* 供 aiconfigurator 使用，*--served_model_name* 供 dynamo 部署使用。  
> 支持的其他配置，请运行 `aiconfigurator cli --help`。

### 3.2 验证生成的配置

引擎配置文件和可执行脚本自动生成到 `--save-dir` 指定目录下。目录结构如下：

````
${save_dir}/
├── agg/
│   ├── top1/
│   │   ├── agg_config.yaml
│   │   ├── bench_run.sh          # aiperf 基准测试并发扫描脚本（裸机）
│   │   ├── generator_config.yaml
│   │   ├── k8s_bench.yaml        # aiperf 基准测试并发扫描 Job（Kubernetes）
│   │   ├── k8s_deploy.yaml
│   │   └── run_0.sh
│   ├── best_config_topn.csv
│   ├── exp_config.yaml
│   └── pareto.csv
├── disagg/
│   ├── top1/
│   │   ├── bench_run.sh          # aiperf 基准测试并发扫描脚本（裸机）
│   │   ├── decode_config.yaml
│   │   ├── generator_config.yaml
│   │   ├── k8s_bench.yaml        # aiperf 基准测试并发扫描 Job（Kubernetes）
│   │   ├── k8s_deploy.yaml
│   │   ├── prefill_config.yaml
│   │   ├── run_0.sh
│   │   └── run_1.sh  （用于多节点配置）
│   ├── best_config_topn.csv
│   ├── exp_config.yaml
│   └── pareto.csv
└── pareto_frontier.png
````

### 3.3 启动 Dynamo 容器

```bash
cd ..
docker run --gpus all --net=host --ipc=host \
  -v $(pwd):/workspace/mount_dir \
  -v /raid/hub:/workspace/model_hub/ \
  --rm -it dynamo:0.4.0-trtllm-1.0.0rc4
```


### 3.4 部署服务

在容器内执行：

```bash
# 创建运行脚本所需的 engine_configs 目录
mkdir -p /workspace/engine_configs

# 将引擎配置文件复制到预期位置（制品直接位于 top1/ 下，没有嵌套的 agg/ 或 disagg/）
# 分离（disaggregated）模式（推荐）：
cp /workspace/mount_dir/${your_save_dir}/Qwen_Qwen3-32B_h200_sxm_trtllm_isl5000_osl1000_ttft1000_tpot10_*/disagg/top1/*_config.yaml /workspace/engine_configs/

# 聚合（aggregated）模式：
# cp /workspace/mount_dir/${your_save_dir}/Qwen_Qwen3-32B_h200_sxm_trtllm_isl5000_osl1000_ttft1000_tpot10_*/agg/top1/agg_config.yaml /workspace/engine_configs/

# 切换到生成的制品目录并启动 dynamo
cd /workspace/mount_dir/${your_save_dir}/Qwen_Qwen3-32B_h200_sxm_trtllm_isl5000_osl1000_ttft1000_tpot10_*/disagg/top1
bash run_0.sh
```

> **提示：** 如果遇到 Triton 版本不匹配错误，请重新安装 Triton：
>
> ```bash
> pip uninstall -y triton
> pip install triton==3.3.1
> ```

### 3.5 测试服务

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Accept: text/event-stream" \
  -d '{
    "model": "Qwen/Qwen3-32B-FP8",
    "messages": [
      { "role": "user", "content": "Introduce yourself" }
    ],
    "stream": true
  }'
```

### 3.6 基准测试

---

## 4. 双节点部署

### 4.1 生成双节点配置

```bash
# ServiceConfig.head_node_ip（通过下方 --generator-set 设置）必须是 node 0 的 IP；etcd 和 NATS.io 必须已在 node 0 上运行（步骤 2）
aiconfigurator cli default \
  --system h200_sxm \
  --isl 5000 \
  --osl 1000 \
  --ttft 200 \
  --tpot 8 \
  --save-dir ./ \
  --model-path Qwen/Qwen3-32B \
  --total-gpus 16 \
  --generator-set ServiceConfig.head_node_ip=NODE_0_IP \
  --generated-config-version 1.0.0rc4 \
  --generator-set ServiceConfig.model_path=/workspace/model_hub/qwen3-32b-fp8 \
  --generator-set ServiceConfig.served_model_name=Qwen/Qwen3-32B-FP8 \
  --generator-set Workers.prefill.kv_cache_free_gpu_memory_fraction=0.8 \
  --generator-set Workers.decode.kv_cache_free_gpu_memory_fraction=0.5 \
  --generator-set Workers.agg.kv_cache_free_gpu_memory_fraction=0.7
```

> 注意，即使指定了 `--total-gpus 16`，aiconfigurator 生成的最优配置也可能不需要 16 块 GPU。如果仅需要 8 块 GPU，它可能只生成一个 `run_0.sh`，然后在各节点上执行即可。

参考单节点示例，在 node 0 和 node 1 上分别运行容器。

### 4.2 在 Node 0 上部署
在容器内执行：
```bash
# 创建运行脚本所需的 engine_configs 目录
mkdir -p /workspace/engine_configs

# 将引擎配置文件复制到预期位置（制品直接位于 top1/ 下，没有嵌套的 disagg/）
cp /workspace/mount_dir/Qwen_Qwen3-32B_h200_sxm_trtllm_isl5000_osl1000_ttft200_tpot8_*/disagg/top1/*_config.yaml /workspace/engine_configs/

# 切换到生成的制品目录，在 node 0 上启动 dynamo（含前端）
cd /workspace/mount_dir/Qwen_Qwen3-32B_h200_sxm_trtllm_isl5000_osl1000_ttft200_tpot8_*/disagg/top1
bash run_0.sh
```

### 4.3 在 Node 1 上部署
在容器内执行：
```bash
# 切换到同一 top1 目录，在 node 1 上启动工作进程
cd /workspace/mount_dir/Qwen_Qwen3-32B_h200_sxm_trtllm_isl5000_osl1000_ttft200_tpot8_*/disagg/top1

# 在 node 1 上启动 dynamo（仅工作进程）
bash run_1.sh
```

### 4.4 测试服务

```bash
curl http://NODE_0_IP:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Accept: text/event-stream" \
  -d '{
    "model": "Qwen/Qwen3-32B-FP8",
    "messages": [
      { "role": "user", "content": "Introduce yourself" }
    ],
    "stream": true
  }'
```


---

## 5. 在 Kubernetes 上部署

生成器还可以输出用于 K8S 部署的 Kubernetes CR（`k8s_deploy.yaml`）。

关于在 Kubernetes 上部署 Dynamo，请参阅 [dynamo/deploy](https://github.com/ai-dynamo/dynamo/tree/main/deploy)，并确保先安装 CRD 和平台。

### 5.1 生成 K8S 配置

此操作将在 `--save-dir` 下生成 `disagg/k8s_deploy.yaml`（以及聚合模式的 `agg/k8s_deploy.yaml`）。

```bash
# 示例（Disagg 分离模式）
aiconfigurator cli default \
  --system h200_sxm \
  --isl 5000 \
  --osl 1000 \
  --ttft 200 \
  --tpot 8 \
  --save-dir ./ \
  --model-path Qwen/Qwen3-32B \
  --total-gpus 8 \
  --generated-config-version 1.0.0rc6 \
  --generator-set ServiceConfig.model_path=Qwen/Qwen3-32B-FP8 \
  --generator-set ServiceConfig.served_model_name=Qwen/Qwen3-32B-FP8 \
  --generator-set K8sConfig.k8s_image=nvcr.io/nvidia/ai-dynamo/tensorrtllm-runtime:0.7.0 \
  --generator-set K8sConfig.k8s_engine_mode=inline \
  --generator-set K8sConfig.k8s_model_cache=model-cache \
  --generator-set K8sConfig.k8s_namespace=dynamo-custom-ns \
  --generator-set Workers.prefill.kv_cache_free_gpu_memory_fraction=0.8 \
  --generator-set Workers.decode.kv_cache_free_gpu_memory_fraction=0.5 \
  --generator-set Workers.decode.cache_transceiver_backend=default
```

由于不同版本的 TensorRT-LLM 可能需要不同的配置字段，请将 `--generated-config-version` 设置为部署时实际使用的运行时版本。关于官方 Dynamo 镜像对应的 TensorRT-LLM 版本，请参阅 [pyproject](https://github.com/ai-dynamo/dynamo/blob/v0.5.0/pyproject.toml#L51)，或在容器内通过 `python -c "import tensorrt_llm; print(tensorrt_llm.__version__)"` 直接查看。对于 `nvcr.io/nvidia/ai-dynamo/tensorrtllm-runtime:0.5.0`，请使用 `--generated-config-version 1.0.0rc6`。


### 应用（inline 内联模式 - 默认）

`K8sConfig.k8s_engine_mode=inline`

内联模式将引擎配置嵌入到 Pod 启动脚本中；**无需 ConfigMap**：

```bash
kubectl apply -f disagg/k8s_deploy.yaml
# 或
kubectl apply -f agg/k8s_deploy.yaml
```


### Kubernetes 专有的额外参数

使用 `--generator-set K8sConfig.<field>=value`（或在 `--generator-config` 中设置相同的键）。默认值以**粗体**显示。

* `K8sConfig.k8s_engine_mode={inline|configmap}` - 引擎配置下发方式。默认为 **inline**。
* `K8sConfig.k8s_model_cache=<claimName>` - 可选的模型缓存 PVC 挂载（挂载路径为 `/workspace/model_cache`）。留空或不设置则禁用挂载。若需要 Pod 复用已有的模型缓存，请指定 PVC 名称；否则，若直接设置 `--generator-set ServiceConfig.model_path=Qwen/Qwen3-32B-FP8`，模型将从 Hugging Face 下载，无需 PVC。
* `K8sConfig.k8s_hf_home=<path>` - 可选，用于设置工作进程 Pod 中 `HF_HOME` 环境变量的路径。当配置了 `k8s_model_cache` 但未显式设置 `k8s_hf_home` 时，它会自动默认为 `/workspace/model_cache`，以确保 HuggingFace 库使用持久卷。如果卷挂载结构不同，可将其设置为自定义路径。
* `K8sConfig.k8s_namespace=<ns>` - 目标命名空间。默认为 **dynamo**。
* `K8sConfig.k8s_image=<image>` - 运行时镜像。默认为 **nvcr.io/nvidia/ai-dynamo/tensorrtllm-runtime:0.7.0**。
* `K8sConfig.k8s_image_pull_secret=<secret>` - 可选的镜像拉取 Secret 名称。


---
