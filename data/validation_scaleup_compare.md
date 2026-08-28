# Part 3：NVL72 scaleup 精度（EMP vs HYB 对比）

**L20A EMP 5/5 PASS | HYB 5/5 PASS | NVL72 回归 EMP 2/2 PASS | HYB 2/2 PASS** （|sim/meas| ∈ [0.5, 2.0]）  
对比：EMP = `sglang/simulation` db_mode=`EMPIRICAL`  |  HYB = `sglang/0.5.9` db_mode=`HYBRID`  （没有 silicon 数据的系统会静默回退到 empirical）

## L20A (GB200 NVL72) 实测

| 用例 | 实测 TPOT | EMP 仿真 | EMP 比值 | EMP 判定 | HYB 仿真 | HYB 比值 | HYB 判定 | 更贴近 | 数据来源 |
|---|---|---|---|---|---|---|---|---|---|
| DeepSeek-R1 FP4 TP4 ISL=1024 | 40.00 ms | 35.39 ms | 0.88× | **PASS** | 27.36 ms | 0.68× | **PASS** | EMP | data/集团L20A超节点交付&性能评测进展（10月）.md L343 (DeepSeek-R1-FP4 1024/128/128 TP4/TP4) |
| Qwen3-235B FP8 TP4 ISL=1024 | 22.00 ms | 22.85 ms | 1.04× | **PASS** | 24.41 ms | 1.11× | **PASS** | EMP | data/集团L20A超节点交付&性能评测进展（10月）.md L345 (Qwen3-235B-A22B-Thinking-2507-FP8 1024/128/128 TP4/TP4) |
| Qwen3-235B FP8 DP4EP4 ISL=1024 | 30.00 ms | 30.41 ms | 1.01× | **PASS** | 31.29 ms | 1.04× | **PASS** | EMP | data/集团L20A超节点交付&性能评测进展（10月）.md L346 (Qwen3-235B-A22B-Thinking-2507-FP8 1024/128/128 DP4/EP4) |
| Qwen3-235B FP8 TP4 ISL=4096 | 17.00 ms | 24.33 ms | 1.43× | **PASS** | 25.93 ms | 1.53× | **PASS** | EMP | data/集团L20A超节点交付&性能评测进展（10月）.md L347 (Qwen3-235B-A22B-Thinking-2507-FP8 4096/128/128 TP4/TP4) |
| Qwen3-235B FP8 DP4EP4 ISL=4096 | 26.00 ms | 31.89 ms | 1.23× | **PASS** | 32.95 ms | 1.27× | **PASS** | EMP | data/集团L20A超节点交付&性能评测进展（10月）.md L348 (Qwen3-235B-A22B-Thinking-2507-FP8 4096/128/128 DP4/EP4) |

## NVL72 wide-EP 回归（抽自 Part 2 SemiAnalysis）

| 用例 | 实测 TPOT | EMP 仿真 | EMP 比值 | EMP 判定 | HYB 仿真 | HYB 比值 | HYB 判定 | 更贴近 | 数据来源 |
|---|---|---|---|---|---|---|---|---|---|
| DS-V3 FP4 DP32EP32 GB200 (from SemiAnalysis) | 17.76 ms | 31.12 ms | 1.75× | **PASS** | 31.82 ms | 1.79× | **PASS** | EMP | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-gb200-dynamo-sglang (also in E2E) |
| DS-V3 FP4 DP32EP32 GB300 (from SemiAnalysis) | 17.37 ms | 31.12 ms | 1.79× | **PASS** | 31.93 ms | 1.84× | **PASS** | EMP | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-gb300-dynamo-sglang (also in E2E) |
