---
name: add-sdk-trace-hook
description: >
  给 aiconfigurator SDK 的 query_* 方法添加 perf_trace hook,让 prefill/decode
  breakdown 工具能够抓取每个算子的推导过程(公式、中间量、final latency、
  silicon hit/miss)。当新增 query_* 方法、或修改已有 get_sol/get_empirical
  逻辑、或补齐漏掉 trace 的已有 query_* 时使用。
metadata:
  author: chamuwlp
  version: '1.0'
---

# 给 SDK query_* 函数加 perf_trace hook

## 触发场景

使用这个 skill,当且仅当以下之一成立:

1. 在 `src/aiconfigurator/sdk/perf_database.py` 新增一个 `query_*` 方法(新算子类型、新后端 kernel)。
2. 修改了一个已有 `query_*` 方法里的 `get_sol` / `get_empirical` / `get_silicon` 逻辑,导致公式文本、中间量或硬件常量变化。
3. 发现某个已有 `query_*` 没有发 trace(例如 `tools/*/analyze.py` 报告里出现 op 却没有 derivation),需要补上。

如果只是调用点变化、或者改的是外层 Operation 类,不需要这个 skill。

## 背景:为什么需要这些 hook

`tools/prefill_breakdown/analyze.py` 和 `tools/decode_breakdown/analyze.py` 直接从 SDK 模拟里抓每个算子的**推导过程**来渲染报告,让读报告的人能理解"这个 moe 耗时 0.3ms 是怎么算出来的"。实现路径:

1. 工具用 `with perf_trace.trace(databases=[db]) as tracer:` 包住 `session.run_static(...)`。
2. `base_backend._run_context_phase` / `_run_generation_phase` 在每次 `op.query(db)` 之前调 `tracer.set_current_op(op._name, type(op).__name__)`,告诉 tracer 下一个 trace entry 属于哪个算子。
3. SDK 各 `query_*` 在**每个 `return` 之前**调 `self._emit_trace(...)`,把"调用了哪个 query、用的什么 mode、公式是什么、中间量多少、最终多少 ms、是否命中 silicon 表"打包进一条 `TraceEntry`。
4. 工具从 `tracer.entries` 拉出来分类聚合、格式化成 MD。

当 tracer 没激活时,`self._emit_trace()` 第一行 `if perf_trace.get_active() is None: return` 直接返回,**零开销**。CLI 正常跑完全不受影响。

`tests/unit/sdk/test_perf_trace.py`(如果存在)是基线,改完 hook 后跑一遍验证。

## 模板:加一段 trace hook 到 `query_X`

基本结构每个 `query_*` 方法都一样:

```python
def query_xxx(self, <inputs>, database_mode: common.DatabaseMode | None = None):
    def get_sol(...) -> tuple[float, float, float]:
        ...
        return sol_time, sol_math, sol_mem

    def get_empirical(...) -> float:
        ...

    if database_mode is None:
        database_mode = self._default_database_mode

    # ── 1. SOL_FULL 早返回(不发 trace,这是 SDK 内部自用)──
    if database_mode == common.DatabaseMode.SOL_FULL:
        return get_sol(...)

    # ── 2. 先算 sol 三件套和硬件常量,作为 trace 的中间量和 hw 字段 ──
    sol_time, sol_math, sol_mem = get_sol(...)
    tc_flops = self._get_quant_tc_flops(quant_mode)  # 或 system_spec 里相关字段
    mem_bw = self.system_spec["gpu"]["mem_bw"]

    # ── 3. 根据 mode 算出 final_ms,记录 silicon_hit / fallback / scale_factor ──
    silicon_hit: bool | None = None
    fallback: str | None = None
    scale_factor = 1.0

    if database_mode == common.DatabaseMode.SOL:
        final_ms = sol_time
        result = PerformanceResult(final_ms, energy=0.0)
    elif database_mode == common.DatabaseMode.EMPIRICAL:
        scale_factor = 0.8  # 或从 system_spec 里读 empirical scale,视算子而定
        final_ms = sol_time / scale_factor
        result = PerformanceResult(final_ms, energy=0.0)
    else:
        # SILICON or HYBRID
        try:
            result = get_silicon()  # returns PerformanceResult
            silicon_hit = True
            final_ms = float(result)
        except Exception as e:
            if database_mode == common.DatabaseMode.HYBRID:
                silicon_hit = False
                fallback = "silicon_miss->empirical (scale=0.8)"
                scale_factor = 0.8
                final_ms = sol_time / scale_factor
                result = PerformanceResult(final_ms, energy=0.0)
                logger.debug("Failed to query xxx data for <args>. Will try empirical mode.")
            else:
                # SILICON mode → 抛出并追加 hint
                exception_msg = "Failed to query xxx data for <args>. Consider using HYBRID mode."
                logger.exception(exception_msg)
                if e.args:
                    e.args = (str(e.args[0]) + " " + exception_msg,) + e.args[1:]
                else:
                    e.args = (exception_msg,)
                raise

    # ── 4. 发一条 trace ──
    self._emit_trace(
        query_fn="query_xxx",
        mode=database_mode,
        inputs={
            # 所有语义有意义的输入(不要照抄 signature,是 report 里会显示给人看的)
            "m": m, "n": n, "k": k,
            "quant_mode": quant_mode.name,              # enum → .name
            "quant_memory_bytes_per_elem": quant_mode.value.memory,
        },
        hw={
            # 当前算子用到的硬件常量(直接拿 system_spec 的值,单位原样)
            "tc_flops": tc_flops,
            "mem_bw": mem_bw,
        },
        formula={
            # 每个中间量的文本公式(LaTeX-ish 纯字符串,和 get_sol/get_empirical 的实际公式一一对应)
            "sol_math_ms": "2 * m * n * k / tc_flops * 1000",
            "sol_mem_ms":  "quant.memory * (m*n + m*k + n*k) / mem_bw * 1000",
            "sol_time_ms": "max(sol_math_ms, sol_mem_ms)",
            "empirical_ms": "sol_time_ms / scale_factor  (scale=0.8)",
            "silicon_ms":   "table_lookup(...)",
        },
        intermediates={
            # 上面那些公式真实算出来的数值
            "sol_math_ms": sol_math,
            "sol_mem_ms": sol_mem,
            "sol_time_ms": sol_time,
            "bound": "compute" if sol_math >= sol_mem else "memory",
            "scale_factor": scale_factor,
        },
        final_ms=final_ms,
        silicon_hit=silicon_hit,
        fallback=fallback,
        # notes=...  # 可选:说明早返回、特殊路径
    )
    return result
```

## 填字段的规范

### `inputs`

- 所有**语义**输入,不要只抄 signature。例如 `quant_mode` 不要放 enum 对象,放 `.name`;必要时顺手补 `.value.memory` 和 `.value.compute`,因为公式会用到。
- 不要放 `database_mode`(已经在顶层 `mode=` 字段里)。
- 不要放 `self`、closures 捕获的东西。
- 所有值必须是 **JSON 可序列化**(int/float/str/bool/list/dict),因为报告可能导出 JSON。

### `hw`

- 只放**当前算子真实用到的**系统常量。GEMM 用 `tc_flops` + `mem_bw`;通信算子用 `intra_node_bw` / `inter_node_bw` / `p2p_latency`;mem_op 只用 `mem_bw`。
- 保持 SI 单位原样(字节/s、FLOPS/s、秒)。不要预先换单位,工具展示层会换。

### `formula`

- 每个中间量一行,key 用中间量名(和 `intermediates` 一一对应),value 是**纯字符串**。
- 不要用 `**kwargs`、不要用内部 python 变量名。用**数学符号**,让读报告的人看得懂:`"2 * m * n * k / tc_flops * 1000"`。
- 保持和 `get_sol`/`get_empirical` 里实际代码的**逐行对应**,改代码时一起改公式文本。
- 把**魔数**写在公式里,让人看到:`"sol_time_ms / 0.8"` 比 `"sol_time_ms / scale_factor"` 更好(但也可以写 `(scale=0.8)` 作为注释)。

### `intermediates`

- 计算 **`get_sol`** 的返回三件套(`sol_math`/`sol_mem`/`sol_time`),**总是**放进去(用 ms 为单位,与 `formula` 一致)。
- 放 `bound`:`"compute"` / `"memory"` / `"comm"`(通信算子)/ `"overhead"`(调度等),便于报告分类。
- 放 `scale_factor`(EMPIRICAL / 未命中 HYBRID 时)。
- 通信算子还应放 `message_bytes`、`effective_bw`。

### `final_ms`

- 就是 `float(result)` —— 也就是 backend 真实累加到 latency dict 的那个数。

### `silicon_hit` / `fallback`

- `silicon_hit=True`:SILICON 表命中。
- `silicon_hit=False` + `fallback="silicon_miss->empirical (scale=X)"`:HYBRID 下命中失败回退。
- `silicon_hit=None`:mode 本身不走 silicon(SOL/EMPIRICAL)。

### `notes`(可选)

- 特殊路径的一句话说明,如 `"tp_size=1, no comm"` / `"moe_backend=deepep_normal"` / `"operation=allgather"`。

## 通信类算子的 hw/formula 约定

非 GEMM/attention 类算子公式不同,参照:

| 算子 | hw 字段 | formula keys |
|---|---|---|
| `query_custom_allreduce`, `query_p2p` | `intra_node_bw`, `inter_node_bw` | `sol_comm_ms`, `message_bytes`, `effective_bw` |
| `query_nccl` | 同上 + `num_gpus`, `p2p_latency` | `sol_comm_ms = 2*S*(N-1)/(N*BW)` |
| `query_trtllm_alltoall`, `query_moe_alltoall_*` | 同上 + `interconnect_topology` | `sol_dispatch_ms`, `sol_combine_ms` |
| `query_mem_op` | `mem_bw` | `sol_mem_ms = bytes / mem_bw` |

通信算子通常没有 SILICON 数据回退路径,全是 SOL 或 EMPIRICAL。也要发 trace,`inputs` 放 `message_size`、`num_gpus`、`dtype` 这类。

## 检查清单

改完一个 `query_*` 的 hook 后:

```text
[ ] inputs 里所有 enum 用 .name,没有对象引用
[ ] hw 里只有该算子用到的硬件字段
[ ] formula 和 get_sol/get_empirical 的代码逻辑一一对应
[ ] intermediates 的 key 和 formula 的 key 完全相同
[ ] sol_math/sol_mem/sol_time + bound 都放进 intermediates
[ ] SILICON mode 命中时 silicon_hit=True, 失败抛异常
[ ] HYBRID fallback 时 silicon_hit=False + fallback 文本
[ ] SOL/EMPIRICAL 时 silicon_hit=None
[ ] final_ms 等于 float(result)
[ ] 函数顶部 SOL_FULL 早返回,不发 trace
[ ] 跑一遍 tests/unit/sdk/test_perf_trace.py(如存在)
[ ] 用 `tools/decode_breakdown/analyze.py --verbose` 验证新 op 出现在报告 Per-Op Derivation 里
```

## 新增 `query_*` 方法时额外要做的

1. 在本 SKILL 上面的清单之外,确认 `base_backend._run_context_phase` / `_run_generation_phase` 的 op 循环里已经有 `tracer.set_current_op(...)`(应当早就有,因为它对所有 Operation 生效,不是 per-query)。
2. 如果新算子的 Operation 类 `query()` 调了**多个** `query_*`(如 GDN 同时调 `query_gdn` + `query_mem_op`),那会产生**多条 trace entry**,都挂在同一个 `op_name` 下,报告渲染时需要按 `op_name + query_fn` 二维分组 —— 工具已经支持,但要在新 op 的测试里验证。
3. 在 `tools/*/analyze.py` 的 `OP_CATEGORIES` 里把新 op_name 归类(已有工具会显示"Uncategorized"类别,不会报错,但不美观)。

## 维护约定

> 改 `get_sol` / `get_empirical` 里的任何数学,**必须**同步改上面模板第 4 步 `formula` 字段的字符串。
>
> 新增魔数常量,优先提到 `system_spec` YAML(让 hw 字段能读到),不得已写在代码里时,在 formula 文本里明示数值。
>
> 加新算子时,完成本 SKILL 后,跑 `tools/decode_breakdown/analyze.py` 或 `tools/prefill_breakdown/analyze.py` 一次,确认报告里新算子的 derivation 正常渲染。
