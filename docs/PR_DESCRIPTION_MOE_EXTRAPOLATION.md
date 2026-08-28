# PR 描述：MoE 外推重构

将以下各节内容复制到您的 PR 描述中，以满足模板要求。

---

#### 概述：

本 PR 对 MoE 性能查询行为进行了重构，主要变更如下：

- **溢出外推（Overflow extrapolation）**（当 `num_tokens` 超过已采集 token 的最大值时）使用一个统一的辅助函数，该函数始终返回 `PerformanceResult`；是否使用外推或插值的判断在调用处根据 `query_tokens > token_points[-1]` 决定。
- **MoE 的 SOL/roofline** 现已区分**门控（gated）与非门控（non-gated）**激活函数：`query_moe(..., is_gated=False)` 现在对 SOL 和溢出外推使用 2-GEMM roofline（非门控 / Relu2），与 `query_wideep_moe_compute()` 的行为保持一致。
- **采集器修复（Collector fixes）**：trtllm 1.0/1.1 MoE 采集器（v2）将路由器 logits 放置到正确的设备上，以修复"token_selected_experts must be a CUDA tensor"和"renorm_moe_routing_op CPU backend"错误；`load_cache` 仅在 API 支持时（trtllm >= 1.3）才传递 `rank` 参数；并对旧版 PyTorch 中的 `torch.AcceleratorError` 进行了保护处理。

为 `query_moe` 的 SILICON 路径添加了单元测试（包括范围内插值、溢出外推、最大 token 边界处的测试）。补充了缺失的文档字符串（docstrings）以满足覆盖率要求。

#### 详情：

- **`src/aiconfigurator/sdk/perf_database.py`**
  - `query_moe`：引入 `num_gemms = 3 if is_gated else 2`，并在内部的 `get_sol`（ops 和 mem_bytes）中使用，使 SOL 和溢出外推对门控（SwiGLU）与非门控（Relu2）MoE 使用正确的 roofline。
  - `_estimate_overflow_with_last_token_util`：不再返回 `None`；仅当 `query_tokens > token_points[-1]` 时调用方才会调用它。根据领域假设，移除了函数内部的检查和 `sol_last <= 0` 分支。
  - 调用处（tensorrt_llm、trtllm、vllm）：若 `num_tokens > token_points[-1]`，则返回 `_estimate_overflow_with_last_token_util(...)`；否则使用 1D 插值并返回结果。
- **`tests/unit/sdk/database/test_moe_mla.py`**
  - 新增测试：`test_query_moe_silicon_within_range_uses_interpolation`、`test_query_moe_silicon_overflow_uses_util_extrapolation`、`test_query_moe_silicon_boundary_at_max_tokens`。恢复了 `class TestMLABMM`（在早期编辑中被意外删除）。
- **`collector/trtllm/collect_moe_v2.py`**
  - 将路由器 logits 移至设备：`power_law_logits_v3(...).to(device=device, dtype=router_logits_dtype)` 和 `balanced_logits(...).to(device=device, dtype=router_logits_dtype)`，使 trtllm 1.0/1.1 运行时不再出现 CUDA/CPU tensor 错误。
  - 为 `get_moe_test_cases` 和 `run_moe_torch` 添加了文档字符串。
- **`collector/trtllm/collect_moe_v3.py`**
  - `load_cache`：使用 `inspect.signature(load_cache).parameters` 仅在支持时传递 `rank` 参数（trtllm >= 1.3）。
  - 为 `gc_collect`、`cleanup_empty_json_files`、`get_moe_test_cases`、`run_moe_torch` 添加了文档字符串。
- **`collector/trtllm/collect_wideep_moe_compute.py`**
  - 相同的 `load_cache` rank 检查；为 `cleanup_empty_json_files` 和 `moe_op` 属性添加了文档字符串。
- **`collector/collect.py`**
  - 在 `isinstance(e, ...)` 之前使用 `getattr(torch, "AcceleratorError", None)`，避免旧版不含 `AcceleratorError` 的 PyTorch 抛出异常。
- **`tools/sanity_check/validate_database.ipynb`**
  - MoE 的 `weight_bits` 由 `quant_mode.value.memory * 8` 推导得出；移除了未定义的 `size_of` 用法和冗余的 print 语句。

#### 审查者应从哪里开始？

1. **`src/aiconfigurator/sdk/perf_database.py`** — `query_moe` 及 `num_gemms` / `get_sol` / `_estimate_overflow_with_last_token_util`，以及决定外推与插值的三个后端分支（sglang、trtllm、vllm）。
2. **`tests/unit/sdk/database/test_moe_mla.py`** — 新增的 MoE SILICON 测试和 `TestMLABMM` 类。
3. **`collector/trtllm/collect_moe_v2.py`** — logits 的设备修复与文档字符串（trtllm 1.0/1.1 可运行性）。

#### 关联 Issue：（使用以下操作关键字之一：Closes / Fixes / Resolves / Relates to）

- 关联 MoE 溢出外推（overflow extrapolation）及门控/非门控 SOL 一致性问题。
- （如适用，请添加具体 issue 编号，例如 `Closes #123`。）
