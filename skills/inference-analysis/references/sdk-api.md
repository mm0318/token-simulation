# SDK API 参考

## 关键导入

```python
from aiconfigurator.sdk import common, config, models
from aiconfigurator.sdk.backends.trtllm_backend import TRTLLMBackend
from aiconfigurator.sdk.inference_session import InferenceSession
from aiconfigurator.sdk.perf_database import get_database, get_latest_database_version
```

## 初始化 Database

```python
system_name = "gb300"  # 或 "vera_rubin"
version = get_latest_database_version(system_name, "trtllm")
db = get_database(system_name, "trtllm", version)

# EP=64 必须用 HYBRID 模式
db.set_default_database_mode(common.DatabaseMode.HYBRID)
```

Database 模式说明：
- `SILICON`: 纯查表（实测数据），没有数据就报错
- `SOL`: 纯理论计算（Speed of Light），不依赖实测
- `HYBRID`: 优先 SILICON，回退 SOL（推荐 EP=64 场景）
- `EMPIRICAL`: SOL × 经验系数（如 MoE scale_factor=0.4）

## 配置模型

```python
mc = config.ModelConfig(
    tp_size=1,
    pp_size=1,
    attention_dp_size=64,     # Attention 用 DP=64
    moe_tp_size=1,
    moe_ep_size=64,           # MoE 用 EP=64
    # 量化参数
    gemm_quant_mode=common.GEMMQuantMode.nvfp4,
    moe_quant_mode=common.MoEQuantMode.nvfp4,
    kvcache_quant_mode=common.KVCacheQuantMode.fp8,
    fmha_quant_mode=common.FMHAQuantMode.fp8,
    comm_quant_mode=common.CommQuantMode.fp8,
)

model = models.get_model("Qwen/Qwen3.5-397B-A17B", mc, "trtllm")
```

## 运行仿真

```python
backend = TRTLLMBackend()
sess = InferenceSession(model=model, database=db, backend=backend)
rc = config.RuntimeConfig(batch_size=1024, isl=1024, osl=1024)

# Decode-only (PD 分离)
summary = sess.run_static(runtime_config=rc, mode="static_gen")
```

仿真模式：
- `"static_gen"`: 仅 decode（PD 分离场景）
- `"static_ctx"`: 仅 prefill
- 默认: prefill + decode（aggregated）

## 提取结果

```python
# 汇总 DataFrame
df = summary.get_summary_df()
tpot = float(df["tpot"].iloc[0])           # ms
tps_gpu = float(df["tokens/s/gpu"].iloc[0])

# OOM 检测
is_oom = summary.check_oom()

# 显存详情
mem = summary.get_memory()  # dict: total, weights, kvcache, activations, others, nccl

# Per-op 延时 dict（总延时，需除以 steps 得到 per-step）
gen_lat = summary.get_generation_latency_dict()
# keys: generation_gdn_recurrence, generation_gdn_moe, generation_attention, ...

# 显存使用（更底层接口）
mem_detail = backend._get_memory_usage(model, db, batch_size, 1, isl, osl,
                                        num_tokens=batch_size, prefix=0)
```

## 量化枚举值

```python
# GEMMQuantMode: float16, fp8, nvfp4, mxfp4
# MoEQuantMode: float16, fp8, nvfp4, w4a16_mxfp4
# KVCacheQuantMode: float16, fp8
# FMHAQuantMode: float16, fp8
# CommQuantMode: half, fp8
```

## 帕累托分析（task.py）

SDK 的 `task.py` 提供完整的配置搜索 + 帕累托前沿分析。
当需要做多配置搜索时，参考 `tools/simple_sdk_demo/cli/main.py` 的用法。

## 系统规格

系统 YAML 文件在 `src/aiconfigurator/systems/` 下。
Vera Rubin 的 YAML 使用 `data_dir: data/gb300`（共享 GB300 的实测数据）。

关键参数在 YAML 的 `gpu` 和 `node` 段：
- `gpu.fp4_flops`, `gpu.fp8_flops`, `gpu.mem_bandwidth`, `gpu.mem_capacity`
- `node.inter_node_bw`（NVLink 单向带宽，Byte/s）
