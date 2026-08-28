# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system h20 h20_96gb b200_sxm b300_sxm gb200 gb300 h100_sxm h800_sxm ascend_950pr a100_sxm h200_sxm l20 mi308x mi355x rtx4090 rtx4090_48gb rtx5090 rtx_pro_5000 rtx_pro_6000 ppu_zw610 ppu_zw810 ppu_zw810e vera_rubin --model GLM-5 --best-parallel --quant best --db-mode sol empirical --tpot-slo 50 --osl 200 --isl 4000 32000 64000 --wordy --report results/llm-decode-GLM-5.md
```
# 紧凑汇总

> **模型**:GLM-5  **量化**:`float16`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 | ISL=32k BS | ISL=32k tok/s/gpu | ISL=32k MFU | ISL=32k vs H20 | ISL=64k BS | ISL=64k tok/s/gpu | ISL=64k MFU | ISL=64k vs H20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `a100_sxm` | `SOL` | — | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — | — | — | — |

# 执行总结 (decode)

> **模型**:GLM-5  **并行**:TP=1 DP=1 EP=1 MoE-TP=1  **量化 baseline**:`float16` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TPOT | ISL=4000 tok/s/gpu | ISL=32000 BS | ISL=32000 TPOT | ISL=32000 tok/s/gpu | ISL=64000 BS | ISL=64000 TPOT | ISL=64000 tok/s/gpu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `a100_sxm` | `SOL` | **不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行** | — | — | — | — | — | — | — | — |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% | ISL=32000 MFU | ISL=32000 MBU | ISL=32000 comm% | ISL=64000 MFU | ISL=64000 MBU | ISL=64000 comm% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

# 各 ISL 详细拆解


# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h20, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h20_96gb, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=b200_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=b300_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=gb200, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=gb300, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h100_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h800_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ascend_950pr, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h200_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=l20, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=mi308x, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=mi355x, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx4090, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx4090_48gb, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx5090, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx_pro_5000, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx_pro_6000, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ppu_zw610` 详细拆解

## 最大 batch 与吞吐:`ppu_zw610` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ppu_zw610, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ppu_zw810` 详细拆解

## 最大 batch 与吞吐:`ppu_zw810` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ppu_zw810, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ppu_zw810e` 详细拆解

## 最大 batch 与吞吐:`ppu_zw810e` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ppu_zw810e, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `sol` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=vera_rubin, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h20, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h20_96gb, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=b200_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=b300_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=gb200, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=gb300, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h100_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h800_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ascend_950pr, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h200_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=l20, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=mi308x, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=mi355x, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx4090, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx4090_48gb, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx5090, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx_pro_5000, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx_pro_6000, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ppu_zw610` 详细拆解

## 最大 batch 与吞吐:`ppu_zw610` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ppu_zw610, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ppu_zw810` 详细拆解

## 最大 batch 与吞吐:`ppu_zw810` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ppu_zw810, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ppu_zw810e` 详细拆解

## 最大 batch 与吞吐:`ppu_zw810e` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ppu_zw810e, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `sol` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=vera_rubin, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h20, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h20_96gb, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=b200_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=b300_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=gb200, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=gb300, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h100_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h800_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ascend_950pr, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h200_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=l20, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=mi308x, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=mi355x, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx4090, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx4090_48gb, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx5090, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx_pro_5000, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx_pro_6000, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ppu_zw610` 详细拆解

## 最大 batch 与吞吐:`ppu_zw610` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ppu_zw610, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ppu_zw810` 详细拆解

## 最大 batch 与吞吐:`ppu_zw810` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ppu_zw810, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ppu_zw810e` 详细拆解

## 最大 batch 与吞吐:`ppu_zw810e` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ppu_zw810e, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `sol` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=vera_rubin, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h20, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h20_96gb, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=b200_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=b300_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=gb200, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=gb300, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h100_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h800_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ascend_950pr, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h200_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=l20, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=mi308x, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=mi355x, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx4090, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx4090_48gb, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx5090, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx_pro_5000, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx_pro_6000, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ppu_zw610` 详细拆解

## 最大 batch 与吞吐:`ppu_zw610` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ppu_zw610, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ppu_zw810` 详细拆解

## 最大 batch 与吞吐:`ppu_zw810` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ppu_zw810, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ppu_zw810e` 详细拆解

## 最大 batch 与吞吐:`ppu_zw810e` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ppu_zw810e, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `empirical` / ISL=4000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=vera_rubin, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=4000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h20, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h20_96gb, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=b200_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=b300_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=gb200, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=gb300, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h100_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h800_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ascend_950pr, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h200_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=l20, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=mi308x, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=mi355x, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx4090, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx4090_48gb, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx5090, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx_pro_5000, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx_pro_6000, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ppu_zw610` 详细拆解

## 最大 batch 与吞吐:`ppu_zw610` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ppu_zw610, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ppu_zw810` 详细拆解

## 最大 batch 与吞吐:`ppu_zw810` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ppu_zw810, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ppu_zw810e` 详细拆解

## 最大 batch 与吞吐:`ppu_zw810e` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ppu_zw810e, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `empirical` / ISL=32000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=vera_rubin, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=32000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h20` 详细拆解

## 最大 batch 与吞吐:`h20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h20, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h20_96gb` 详细拆解

## 最大 batch 与吞吐:`h20_96gb` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h20_96gb, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `b200_sxm` 详细拆解

## 最大 batch 与吞吐:`b200_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=b200_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `b300_sxm` 详细拆解

## 最大 batch 与吞吐:`b300_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=b300_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `gb200` 详细拆解

## 最大 batch 与吞吐:`gb200` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=gb200, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `gb300` 详细拆解

## 最大 batch 与吞吐:`gb300` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=gb300, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h100_sxm` 详细拆解

## 最大 batch 与吞吐:`h100_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h100_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `h800_sxm` 详细拆解

## 最大 batch 与吞吐:`h800_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h800_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ascend_950pr` 详细拆解

## 最大 batch 与吞吐:`ascend_950pr` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ascend_950pr, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `a100_sxm` 详细拆解

> 不支持 — 该系统无 FP8/FP4 Tensor Core，float16 精度无法高效运行

# 系统 `h200_sxm` 详细拆解

## 最大 batch 与吞吐:`h200_sxm` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=h200_sxm, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `l20` 详细拆解

## 最大 batch 与吞吐:`l20` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=l20, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `mi308x` 详细拆解

## 最大 batch 与吞吐:`mi308x` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=mi308x, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `mi355x` 详细拆解

## 最大 batch 与吞吐:`mi355x` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=mi355x, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx4090` 详细拆解

## 最大 batch 与吞吐:`rtx4090` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx4090, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx4090_48gb` 详细拆解

## 最大 batch 与吞吐:`rtx4090_48gb` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx4090_48gb, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx5090` 详细拆解

## 最大 batch 与吞吐:`rtx5090` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx5090, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx_pro_5000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_5000` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx_pro_5000, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `rtx_pro_6000` 详细拆解

## 最大 batch 与吞吐:`rtx_pro_6000` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=rtx_pro_6000, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ppu_zw610` 详细拆解

## 最大 batch 与吞吐:`ppu_zw610` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ppu_zw610, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ppu_zw810` 详细拆解

## 最大 batch 与吞吐:`ppu_zw810` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ppu_zw810, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `ppu_zw810e` 详细拆解

## 最大 batch 与吞吐:`ppu_zw810e` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=ppu_zw810e, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`

# 系统 `vera_rubin` 详细拆解

## 最大 batch 与吞吐:`vera_rubin` / `empirical` / ISL=64000  (TPOT ≤ 50.0 ms 约束)

**没有任何 batch size 能同时满足 OOM 和 SLO 约束**。
TPOT SLO = 50.0 ms 可能过紧,或者 batch=1 已经 OOM。

## 运行失败:system=vera_rubin, model=GLM-5, TP=1 DP=1 EP=1 MoETP=1 PP=1, preset=nvfp4[gemm=nvfp4, moe=nvfp4, kv=fp8, fmha=fp8, comm=fp8], db_mode=empirical, ISL=64000 OSL=200 BS=1, backend=sglang version=latest

`Failed to download GLM-5's config.json from HuggingFace: <urlopen error [Errno 54] Connection reset by peer>`
