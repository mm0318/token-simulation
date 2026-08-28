# Decode 拆解分析

```bash
python -m tools.decode_breakdown.analyze --system h20 --model moonshotai/Kimi-K2.5 --best-parallel --wordy --quant fp8 --db-mode sol --isl 4000 --batch-size 32 --report results/kimi_k25_b300.md
```

# 运行失败:system=h20, model=moonshotai/Kimi-K2.5, TP=1 DP=8 EP=8 MoETP=1 PP=1, preset=fp8[gemm=fp8, moe=fp8, kv=fp8, fmha=fp8, comm=fp8], db_mode=sol, ISL=4000 OSL=1024 BS=32, backend=sglang version=latest

`cannot access local variable 'model' where it is not associated with a value`
