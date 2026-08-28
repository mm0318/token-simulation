# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system b300_sxm --model moonshotai/Kimi-K2.5 --best-parallel --quant nvfp4 --db-mode sol --isl 4000 --batch-size 32 --report results/kimi_test_Kimi-K2.5_B300.md
```
# 紧凑汇总

> **模型**:moonshotai/Kimi-K2.5  **量化**:`nvfp4`

| 卡型 | 模式 | 并行(TP/DP/EP) | ISL=4k BS | ISL=4k tok/s/gpu | ISL=4k MFU | ISL=4k vs H20 |
| --- | --- | --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 1/8/8 | 32 | **2875** | 6.5% | — |

# 执行总结 (decode)

> **模型**:moonshotai/Kimi-K2.5  **并行**:TP=1 DP=8 EP=8 MoE-TP=1  **量化 baseline**:`nvfp4` (per-system 实际见下面的 `preset` 行)

| 卡型 | 模式 | ISL=4000 BS | ISL=4000 TPOT | ISL=4000 tok/s/gpu |
| --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 32 | 11.1 ms | **2875** |

## 详细指标

| 卡型 | 模式 | ISL=4000 MFU | ISL=4000 MBU | ISL=4000 comm% |
| --- | --- | --- | --- | --- |
| `b300_sxm` | `SOL` | 6.5% | 100.0% | 0% |

> **MFU** = Σ sol_math / 实测延时 (compute 利用率,越高越说明算子榨干了 TFLOPS)
> **MBU** = Σ sol_mem / 实测延时 (memory-bandwidth 利用率,越高越说明 mem-bound 算子榨干了 HBM 带宽)
> 两者都 < 1;哪个更接近 1 哪个就是当前 workload 的主导约束。

