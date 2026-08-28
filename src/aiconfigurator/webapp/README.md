<!--
SPDX-FileCopyrightText: Copyright (c) 2025 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->

# 运行
安装 aiconfigurator 后执行：
```bash
 aiconfigurator webapp --server-name 0.0.0.0 --server-port 7860
```

可选：覆盖系统 YAML/数据搜索路径：

```bash
aiconfigurator webapp --systems-paths "default,/opt/aic/systems,/data/aic/systems"
```
