在普通模式和低延迟模式下收集 DeepEP 数据的操作指南。

注意事项：
- MASTER_ADDR：RANK=0 节点的 IP 地址。
- WORLD_SIZE：节点总数。
- RANK：当前节点从 0 开始的索引。
- {num_node}：节点总数（例如 2 或 4）。
- xxx：GPU 型号（例如 A100、H100）。

# 构建 Docker 镜像

注意：`deep_collector/` 目录下的测试文件来源于 [DeepEP](https://github.com/deepseek-ai/DeepEP/tree/main/tests)，并做了部分修改。

```bashzai
docker build -t deepep:latest -f docker/Dockerfile.deepep .
docker run -it --network host --gpus all  -v aiconfigurator/collector/deep_collector:/new_workspace --privileged deepep:latest bash
```

# 双节点配置

服务端：
```bash
export MASTER_ADDR=10.6.131.20
export WORLD_SIZE=2
export MASTER_PORT=40303
export RANK=0
```

客户端：
```bash
export MASTER_ADDR=10.6.131.20
export WORLD_SIZE=2
export MASTER_PORT=40303
export RANK=1
```

# 四节点配置

服务端：
```bash
export MASTER_ADDR=10.6.131.13
export WORLD_SIZE=4
export MASTER_PORT=40303
export RANK=0
```

客户端：
```bash
export MASTER_ADDR=10.6.131.13
export WORLD_SIZE=4
export MASTER_PORT=40303
export RANK=1

export MASTER_ADDR=10.6.131.13
export WORLD_SIZE=4
export MASTER_PORT=40303
export RANK=2

export MASTER_ADDR=10.6.131.13
export WORLD_SIZE=4
export MASTER_PORT=40303
export RANK=3
```

# 测试节点内模式

在单个节点上运行以下命令：
```bash
python /new_workspace/test_intranode.py |& tee deepep_node_1_mode_normal.log
```

# 测试节点间普通模式

在第一个节点上运行：
注意：将 {num_node} 替换为节点总数（例如 2 或 4）。
```bash
python /new_workspace/test_internode.py |& tee deepep_node_{num_node}_mode_normal.log
```
在其他节点上运行：
```bash
python /new_workspace/test_internode.py
```

# 测试低延迟模式

在第一个节点上运行：
注意：将 {num_node} 替换为节点总数（例如 2 或 4）。
```bash
python /new_workspace/test_internode.py  --test-ll-compatibility |& tee deepep_node_{num_node}_mode_ll.log
```
在其他节点上运行：
```bash
python /new_workspace/test_internode.py  --test-ll-compatibility
```

# 后处理日志文件
将处理后的 DeepEP 数据保存至路径 path/to/aiconfigurator/src/aiconfigurator/systems/data/xxx/sglang/0.5.0/。
将 xxx 替换为 GPU 型号（例如 A100）。将 --log-dir 指向该目录。
```bash
python aiconfigurator/collector/deep_collector/extract_data.py --log-dir path/to/aiconfigurator/src/aiconfigurator/systems/data/xxx/sglang/0.5.0/
```
