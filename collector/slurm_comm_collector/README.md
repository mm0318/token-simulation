<!--
SPDX-FileCopyrightText: Copyright (c) 2025 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->

# 1. nccl-test 数据收集步骤说明

## 1.1 将脚本中的 "/path/to" 替换为实际路径

## 1.2 构建 nccl test
```
git clone https://github.com/nvidia/nccl-tests
cd nccl-tests
make MPI=1 MPI_HOME=/usr/local/mpi
```

## 1.3 使用 slurm 运行 nccl test
```
sbatch -N 1 ./slurm_nccl_test_1node2gpu.sh
sbatch -N 1 ./slurm_nccl_test_1node4gpu.sh
sbatch -N 2 ./slurm_nccl_test_2node8gpu.sh
sbatch -N 4 ./slurm_nccl_test_4node16gpu.sh
sbatch -N 8 ./slurm_nccl_test_8node32gpu.sh
sbatch -N 16 ./slurm_nccl_test_16node64gpu.sh
```
*如果某些节点因某种原因无法正常工作，请指定具体的节点 ID，例如：sbatch --nodelist s03-p1-dgx-01-c06,s03-p1-dgx-01-c07 slurm_nccl_test_16node64gpu.sh

## 1.4 提取 nccl 数据
```
cat log_nccl/1node2gpu.out | grep 0:\ \  > 1u2g
```

## 1.5 使用 cvt_log_to_perf_txt.py 获取结果
```
python3 cvt_log_to_perf_txt.py
```

# 2. 单节点自定义 allreduce 数据收集

## 2.1 将脚本中的 "/path/to" 替换为实际路径

## 2.2 运行收集器
```
sbatch -N 1 ./slurm_custom_ar_2gpu.sh
sbatch -N 1 ./slurm_custom_ar_4gpu.sh
```

# 3. TensorRT-LLM MoE AlltoAll 数据收集（NVLink）

对 NVLink 上的 MoE alltoall **dispatch** 和 **combine** 进行基准测试。支持两种内核来源：**NVLinkTwoSided**（WideEP/MNNVL）和 **NVLinkOneSided**（CutlassFusedMoE）。结果写入 `results/trtllm_alltoall_perf.txt`。运行前请在 `submit_trtllm_alltoall.sh` 中配置 `SCRIPT_DIR`、`CONTAINER_IMAGE`、`CONTAINER_MOUNTS`、`ACCOUNT`、`PARTITION`、`GPU_COUNTS` 和 `GPUS_PER_NODE`。

## 3.1 参数说明（在 `submit_trtllm_alltoall.sh` 中编辑）

| 参数 | 说明 | 示例 |
|-----------|-------------|---------| 
| `SCRIPT_DIR` | 本脚本所在目录 | `/path/to/slurm_comm_collector` |
| `CONTAINER_IMAGE` | TensorRT-LLM 容器镜像（.sqsh） | `/path/to/tensorrt-llm.sqsh` |
| `CONTAINER_MOUNTS` | 容器挂载路径（源:目标） | `/yourdata:/yourdata` |
| `ACCOUNT` | Slurm 账户名 | `your account` |
| `PARTITION` | Slurm 分区名 | `your partition` |
| `GPU_COUNTS` | 待测试的 GPU 数量数组 | `(2 4 8 16 32 48 64 72)` |
| `GPUS_PER_NODE` | 每节点 GPU 数量 | `4`（例如 GB200 NVL72） |

## 3.2 运行收集器

```bash
# 默认：NVLinkTwoSided，GPU 数量为 2,4,8,16,32,48,64,72
bash submit_trtllm_alltoall.sh

# NVLinkOneSided，仅测试 2 和 4 个 GPU
bash submit_trtllm_alltoall.sh --kernel-source NVLinkOneSided --gpu-list 2,4

# NVLinkTwoSided，自定义 GPU 数量
bash submit_trtllm_alltoall.sh --gpu-list 4,8,16
```

## 3.3 查看结果
```bash
squeue -u $USER
cat results/trtllm_alltoall_perf.txt
```
