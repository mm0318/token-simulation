# 新增 / 更新 GPU 卡型到 SDK

## 概述

当需要在 aiconfigurator SDK 中新增一个 GPU 系统（卡型）时，需要完成以下三步。

## 步骤

### 1. 创建空 data 目录

在 `src/aiconfigurator/systems/data/<system_name>/` 下创建 backend/version 子目录。
无实测数据的系统只需空目录 + `.gitkeep`：

```bash
mkdir -p src/aiconfigurator/systems/data/<system_name>/trtllm/1.2.0rc5
touch src/aiconfigurator/systems/data/<system_name>/trtllm/1.2.0rc5/.gitkeep
```

**关键原则：**
- **绝不借用其他 GPU 的 data 目录**。SDK 的 `_correct_data()` 只修正 GEMM 和 attention，不修正 MoE。
  借用会导致 MoE 按错误的峰值运行（如 H20 借 H100 的 data → MoE 快 6.7x）。
- 无实测数据的系统，HYBRID 模式下 `get_silicon()` 会抛异常，自动 fallback 到 empirical（SOL/scale_factor）。
- GEMM empirical scale_factor = 0.8，MoE empirical scale_factor = 0.4。
- version 目录名应与 SDK 当前最新版本一致（检查已有 GPU 的目录）。

### 2. 创建 system YAML

在 `src/aiconfigurator/systems/<system_name>.yaml` 中定义硬件规格。

**必填字段：**

```yaml
data_dir: data/<system_name>  # 指向步骤 1 创建的目录

gpu:
  mem_bw: <bytes/s>                    # HBM/GDDR 带宽 (Bytes/s)
  mem_bw_empirical_scaling_factor: 0.8 # 经验缩放因子
  mem_empirical_constant_latency: 0.000003  # 3us 常数延迟
  mem_capacity: <bytes>                # 显存容量 (Bytes)，用 GiB 换算
  float16_tc_flops: <flops>            # BF16/FP16 Tensor Core TFLOPS (不含 sparsity)
  int8_tc_flops: <flops>               # INT8 TOPS
  fp8_tc_flops: <flops>                # FP8 TFLOPS (0 = 不支持)
  # fp4_tc_flops: <flops>              # FP4 TFLOPS (可选，仅 Blackwell+)
  power: <watts>                       # TDP (Watt)
  sm_version: <int>                    # NVIDIA SM 版本 (89=Ada, 90=Hopper, 100=Blackwell)
                                       # AMD 设为 0

node:
  num_gpus_per_node: <int>             # 单机 GPU 数量
  inter_node_bw: <bytes/s>             # 节点间带宽 (Byte/s per GPU, 单向)
  intra_node_bw: <bytes/s>             # 节点内带宽 (Byte/s per GPU, 单向, NVLink/XGMI/PCIe)
  pcie_bw: <bytes/s>                   # PCIe 带宽 (Byte/s, 单向)
  p2p_latency: <seconds>               # P2P 延迟 (秒)

misc:
  nccl_mem:                            # NCCL 内存占用 (按 GPU 数量)
    1: 0
    2: 358612992   # 342MB
    4: 411041792   # 392MB
    8: 411041792   # 392MB
  other_mem: 3758096384                # 其他内存开销 3.5GB
  nccl_version: '2.27.3'              # NCCL 版本
```

**单位换算参考：**
- GiB → Bytes: `N * (1024**3)` — 例如 141 GiB = `151397597184`
- TB/s → Bytes/s: `N * 1e12` — 例如 4.8 TB/s = `4800000000000`
- TFLOPS → FLOPS: `N * 1e12` — 例如 148 TFLOPS = `148000000000000`

**AMD GPU 注意事项：**
- `sm_version: 0`（非 NVIDIA SM 架构）
- `intra_node_bw` 使用 XGMI 单向带宽（双向总带宽 / 2）
- SDK 的 SOL 公式基于 NVIDIA Tensor Core 设计，AMD CDNA matrix engine 不同，仅供参考

**华为 Ascend NPU 注意事项：**
- `sm_version: 0`（非 NVIDIA SM 架构）
- PCIe 互联的系统，`intra_node_bw` = PCIe 单向带宽（如 PCIe 5.0 ×16 = 64 GB/s 单向）
- FP8/FP4 可能为 MXFP (microscaling) 格式，非标准 IEEE 格式
- SDK 的 SOL 公式基于 NVIDIA Tensor Core 架构，Da Vinci 核心结构不同，结果仅供参考
- 参考实现：`ascend_950pr.yaml`

### 3. 注册到 common.py

在 `src/aiconfigurator/sdk/common.py` 的 `SupportedSystems` 集合中添加新系统名。
按类别分组：NVIDIA Data Center / Consumer / Workstation / AMD。

```python
SupportedSystems = {
    # NVIDIA Data Center
    "a100_sxm",
    ...
    # NVIDIA Consumer / Workstation
    "l20",
    ...
    # AMD
    "mi355x",
    ...
}
```

### 4. 验证

```bash
cd aiconfigurator
PYTHONPATH=src:$PYTHONPATH python3 -c "
from aiconfigurator.sdk.perf_database import get_supported_databases
supported = get_supported_databases()
print('<system_name>' in supported)
"
```

## 已知限制

- **MoE empirical 偏保守**：scale_factor=0.4 意味着 MoE 延迟 = SOL × 2.5，对于优化好的 kernel 可能偏慢。
  但比借用其他 GPU 的数据（导致 MFU > 100%）好得多。
- **AMD 仿真精度**：SDK 架构面向 NVIDIA，AMD 的 matrix engine / 缓存层次 / 通信模型与 NVIDIA 不同，
  结果仅供数量级参考。

## 数据来源优先级

| 级别 | 来源 | 示例 |
|------|------|------|
| L1 | NVIDIA/AMD 官方 whitepaper、规格页、dev blog | H100 whitepaper |
| L2 | Chips and Cheese (C&C) 实测微基准 | C&C Blackwell 文章 |
| L3 | 内部表格 (hw_specs.py, Excel) | 用户提供的 GPU 规格 |
| L4 | 第三方对比页 (verda.com 等) | 公开对比数据 |
| EST | 无直接来源的估算 | 基于相同 die 推算 |
