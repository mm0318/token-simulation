<!--
SPDX-FileCopyrightText: Copyright (c) 2025 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->

## CLI E2E 测试

这些测试通过 `subprocess` 运行已安装的 `aiconfigurator` CLI。

### 运行

```bash
python3 -m pytest tests/e2e/cli
```

### 常用子集

```bash
# GitHub 构建工作流子集（快速/稳定；同时也是一个良好的快速健全性检查子集）
python3 -m pytest tests/e2e/cli -m build

# 兼容性矩阵（sweep）
python3 -m pytest tests/e2e/cli -m sweep
```


