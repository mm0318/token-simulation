<!--
SPDX-FileCopyrightText: Copyright (c) 2025 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->

## 测试套件使用说明

本仓库使用 **pytest**，并将测试组织为两个主要套件：

- **Unit（单元测试）**：快速、确定性、无需外部服务（`tests/unit/`）
- **E2E（端到端测试）**：端到端验证，包括 CLI 子进程测试（`tests/e2e/`）

测试运行器为**纯 pytest**（无自定义包装脚本）。

### 环境准备

E2E CLI 测试会执行已安装的 `aiconfigurator` 控制台脚本，请确保已进行可编辑安装：

```bash
python3 -m pip install -e ".[dev]"
```

### 快速开始

```bash
# 运行所有测试（除非按标记过滤，否则包含 sweep）
python3 -m pytest
```

### 推荐的测试套件

```bash
# PR / 本地快速检查（仅单元测试）
python3 -m pytest -m unit

# GitHub 构建工作流子集：单元测试 + 少量稳定的 E2E 子集
python3 -m pytest -m "unit or build"

# 完整验证：所有 E2E 测试 + 单元测试
TEST_SUPPORT_MATRIX=true python3 -m pytest -m "unit or e2e"
```

### 关键标记

标记在 `pytest.ini` 中定义：

- **unit**：快速测试（包含轻量级集成风格测试）
- **e2e**：端到端测试
- **build**：面向 GitHub 构建工作流的 E2E 子集（快速且稳定）
- **sweep**：大型兼容性矩阵（通常较慢）

示例：

```bash
# 仅运行快速/稳定的 CI 子集（快速健全性检查）
python3 -m pytest -m build

# 仅运行大型矩阵测试（较慢）
python3 -m pytest -m sweep

# E2E 测试，排除 sweep
python3 -m pytest -m "e2e and not sweep"

# 用于 github 工作流
python3 -m pytest -m "unit or build"
```

> 注意：如果遇到错误 `NotImplementedError: Implement enable_gui in a subclass`，请在命令中添加 `MPLBACKEND=agg`

### 测试文件位置

- **Unit（单元测试）**
  - `tests/unit/cli/`：CLI 解析器/工作流单元测试
  - `tests/unit/sdk/`：SDK 单元测试（数据库查询、任务配置、工具函数等）
- **E2E（端到端测试）**
  - `tests/e2e/cli/`：CLI E2E 测试（子进程方式；运行 `aiconfigurator cli ...`）
  - `tests/e2e/support_matrix/`：支持矩阵验证（由 `TEST_SUPPORT_MATRIX=true` 控制）

### 并行执行

如果已安装 `pytest-xdist`：

```bash
python3 -m pytest -n 4 -m "unit or build"
```


