# SGLang 算子性能数据采集工具

本目录包含用于采集 SGLang 框架中 **预填充-解码（PD）分离部署** DeepSeek 模型算子性能数据的脚本。

## 目的

这些脚本用于在 PD 分离推理架构中采集 DeepSeek 模型的算子级性能数据，重点关注 DeepSeek 模型中规模最大的三个模块：

1. **Attention（MLA）**：多头潜在注意力机制
2. **MoE**：专家混合层
3. **共享专家（MLP）**：共享多层感知机层

采集到的性能数据可用于分离部署系统中的性能建模、调度优化和资源分配。

## 概览

- **collect_mla_module.py**：采集 MLA 和 DSA 注意力模块算子的性能数据
- **collect_wideep_deepep_moe.py**：采集 DeepSeek MoE 算子的性能数据
- **collect_wideep_mlp.py**：采集共享专家（MLP）算子的性能数据

## 环境要求

- SGLang 框架：v0.5.6.post2
```bash
docker run -itd --shm-size 32g --gpus all --ipc=host --network=host --name sglang lmsysorg/sglang:v0.5.6.post2-cu126
```
- DeepSeek 模型配置（或使用虚拟权重）

## 执行模式

wideep 采集器支持两种执行模式：

### 模式一：直接执行

使用命令行参数直接运行脚本，适用于单 GPU 采集：

```bash
# MLP
python collect_wideep_mlp.py --device cuda:0 --output-path /path/to/output/

# 注意力（MLA/DSA 模块）
python collect_mla_module.py --mode context --attn-type mla

# MoE
python collect_wideep_deepep_moe.py --device cuda:0 --output-path /path/to/output/
```

**参数说明：**
- `--device`：CUDA 设备（例如 `cuda:0`、`cuda:1`）
- `--output-path`：性能数据文件的保存目录

### 模式二：框架执行（collect.py）

使用 `collect.py` 框架与其他算子进行集成采集：

```bash
cd /path/to/collector/

# 运行所有 sglang 算子（共 13 个：8 个非 wideep + 5 个 wideep）
python collect.py --backend sglang

# 仅运行 wideep 采集器
python collect.py --backend sglang --ops wideep_mlp_context wideep_mlp_generation

# 运行 MLA/DSA 模块算子
python collect.py --backend sglang --ops wideep_mla_context wideep_mla_generation \
    dsa_context_module dsa_generation_module

# 混合模式：内核级 + 模块级（所有算子跨 GPU 并行运行）
python collect.py --backend sglang --ops mla_bmm_gen_pre dsa_context_module
```

**所有可用算子（未指定 `--ops` 时默认运行）：**

| 类别 | 算子 | 描述 |
|----------|----------|-------------|
| 内核 | `gemm` | GEMM 矩阵乘法 |
| 内核 | `mla_context` | MLA 预填充阶段 |
| 内核 | `mla_generation` | MLA 解码阶段 |
| 内核 | `mla_bmm_gen_pre` | MLA BMM 生成前处理 |
| 内核 | `mla_bmm_gen_post` | MLA BMM 生成后处理 |
| 内核 | `moe` | MOE 算子 |
| 内核 | `attention_context` | 标准注意力预填充 |
| 内核 | `attention_generation` | 标准注意力解码 |
| 模块 | `wideep_mla_context` | MLA 模块预填充（DeepSeek-V3） |
| 模块 | `wideep_mla_generation` | MLA 模块解码（DeepSeek-V3） |
| 模块 | `dsa_context_module` | DSA 模块预填充（DeepSeek-V3.2、GLM-5） |
| 模块 | `dsa_generation_module` | DSA 模块解码（DeepSeek-V3.2、GLM-5） |
| Wideep | `wideep_moe` | Wideep MOE |

**注意：** 所有算子跨多个 GPU 并行运行。模块级算子使用基于子进程的 GPU 隔离（通过 `CUDA_VISIBLE_DEVICES`），以避免 NCCL/分布式初始化冲突。

## 通用配置

所有脚本将结果保存至同一输出目录。在每个脚本中将 `output_path` 修改为所需路径：
```python
output_path = "/aiconfigurator/src/aiconfigurator/systems/data/h100_sxm/sglang/0.5.0/"
```


## 1. 注意力模块采集（collect_mla_module.py）

### 功能特性
- 统一的 MLA（DeepSeek-V3）和 DSA（DeepSeek-V3.2、GLM-5）基准测试
- SM 门控精度扫描（Hopper+ 架构支持 bfloat16 + fp8）
- 测试多种批次大小、序列长度和头数组合
- 支持预填充和解码两个阶段
- 可选虚拟权重模式，便于快速测试

### 使用方法

#### 直接模式
```bash
# MLA 上下文阶段
SGLANG_LOAD_FORMAT=dummy SGLANG_TEST_NUM_LAYERS=2 \
    python collect_mla_module.py --mode context --attn-type mla

# DSA 生成阶段
SGLANG_LOAD_FORMAT=dummy SGLANG_TEST_NUM_LAYERS=2 \
    python collect_mla_module.py --mode generation --attn-type dsa
```

#### 框架模式
```bash
python collect.py --backend sglang --ops wideep_mla_context wideep_mla_generation dsa_context_module dsa_generation_module
```

#### 环境变量
- `DEEPSEEK_MODEL_PATH`：DeepSeek 模型路径
- `SGLANG_LOAD_FORMAT`：加载格式，设置为 `dummy` 可跳过权重加载
- `SGLANG_TEST_NUM_LAYERS`：仅加载指定数量的层（与虚拟模式配合使用）
- `SGLANG_TEST_LAYER`：待测试的层索引（默认值：0）

### 测试参数
脚本将自动测试以下配置组合：
- 注意力后端：`flashinfer`、`fa3`
- 头数：128、64、32、16
- 批次大小：1、2、4、8、16、32、64、128、256、512、1024
- 序列长度：4、8、16、32、64、128、256、512、1024、2048、4096、8192、16384

### 输出
结果保存至：
- `wideep_context_mla_perf.txt` / `dsa_context_module_perf.txt`：预填充阶段性能数据
- `wideep_generation_mla_perf.txt` / `dsa_generation_module_perf.txt`：解码阶段性能数据

输出格式：
```csv
framework,version,device,op_name,kernel_source,model,architecture,mla_dtype,kv_cache_dtype,gemm_type,num_heads,batch_size,isl,tp_size,step,latency
```

## 2. MoE 算子采集（collect_wideep_deepep_moe.py）

### 功能特性
- 测试 DeepEP MoE 算子性能
- 支持不同的专家数量配置
- 测试预填充和解码两个阶段
- 支持幂律分布和均匀分布模式

### 使用方法

#### 直接模式
```bash
export DEEPSEEK_MODEL_PATH=/path/to/deepseek-v3
python collect_wideep_deepep_moe.py --device cuda:0 --output-path /path/to/output/
```

#### 框架模式
```bash
python collect.py --backend sglang --ops wideep_moe
```

#### 环境变量
- `DEEPSEEK_MODEL_PATH`：DeepSeek 模型路径

#### 修改配置

**多 GPU 并行模式**：脚本支持通过子进程隔离在多个 GPU 上并行执行，每个 GPU 同时运行不同的 EP 配置。

编辑脚本底部的配置：
```python
# 配置变量（按需修改）
num_experts_list = [128, 64, 32, 16, 8, 4, 2, 1]  # 用于模拟不同 EP 规模的专家数量列表

# 服务器参数（每个 GPU 子进程）
server_args = ServerArgs(
    tp_size=1,                   # 每个子进程使用 1 个 GPU
    ep_size=1,                   # 每个子进程使用 1 个 GPU
)
```

**模拟不同 EP 配置**：

`num_experts` 参数用于模拟不同的专家并行（EP）规模。在 `tp_size=1` 和 `ep_size=1`（单 GPU）的情况下：

- `num_experts=128` → 模拟 **EP 2**（256 / 128 = 2）
- `num_experts=64` → 模拟 **EP 4**（256 / 64 = 4）
- `num_experts=32` → 模拟 **EP 8**（256 / 32 = 8）
- `num_experts=16` → 模拟 **EP 16**（256 / 16 = 16）
- `num_experts=8` → 模拟 **EP 32**（256 / 8 = 32）
- `num_experts=4` → 模拟 **EP 64**（256 / 4 = 64）
- `num_experts=2` → 模拟 **EP 128**（256 / 2 = 128）
- `num_experts=1` → 模拟 **EP 256**（256 / 1 = 256）

模拟 EP 规模的计算公式为：`simulated_ep_size = 256 / num_experts * ep_size`

### 测试参数
- 专家数量：可配置（建议：16、32、64、128、256）
- Token 数量：4、8、16、32、64、128、256、512、1024、2048、4096、8192、16384
- 分布模式：`power_law`（幂律分布）或 `uniform`（均匀分布）

### 输出
结果保存至：
- `wideep_context_moe_perf.txt`：预填充阶段性能数据
- `wideep_generation_moe_perf.txt`：解码阶段性能数据

输出格式：
```
framework,version,device,op_name,kernel_source,moe_dtype,num_tokens,hidden_size,inter_size,topk,num_experts,moe_tp_size,moe_ep_size,distribution,latency
```

## 3. MLP 算子采集（collect_wideep_mlp.py）

### 功能特性
- 测试 DeepSeek V2/V3 MLP 算子性能
- 支持 FP8 量化
- 分别测试预填充（上下文阶段，直接执行）和解码（生成阶段，CUDA Graph）两个阶段

### 使用方法

#### 直接模式
```bash
export DEEPSEEK_MODEL_PATH=/path/to/deepseek-v3
python collect_wideep_mlp.py --device cuda:0 --output-path /path/to/output/
```

#### 框架模式
```bash
python collect.py --backend sglang --ops wideep_mlp_context wideep_mlp_generation
```

#### 环境变量
- `DEEPSEEK_MODEL_PATH`：DeepSeek 模型路径（默认值：`/deepseek-v3`）

### 测试参数
脚本将自动测试预填充和解码两个阶段的以下配置：
- 量化方式：FP8 块量化
- Token 数量：1、2、4、8、16、32、64、128、256、512、1024、2048、4096、8192、16384、32768、65536、131072
- 隐藏层大小：7168
- 中间层大小：2048

### 测试阶段
1. **预填充阶段**：不使用 CUDA Graph 的直接执行
2. **解码阶段**：启用 CUDA Graph 以优化性能

### 输出
结果保存至：
- `wideep_context_mlp_perf.txt`：预填充阶段性能数据
- `wideep_generation_mlp_perf.txt`：解码阶段性能数据

输出格式：
```
framework,version,device,op_name,kernel_source,quant_type,num_token,hidden_size,intermediate_size,avg_ms
```
