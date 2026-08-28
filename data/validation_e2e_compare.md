# Part 2：端到端 decode 精度（EMP vs HYB 对比）

**EMP 13/14 PASS | HYB 13/14 PASS** （|sim/meas| ∈ [0.5, 2.0]）  
对比：EMP = `sglang/simulation` db_mode=`EMPIRICAL`  |  HYB = `sglang/0.5.9` db_mode=`HYBRID`  （没有 silicon 数据的系统会静默回退到 empirical）

| 用例 | 实测 TPOT | EMP 仿真 | EMP 比值 | EMP 判定 | HYB 仿真 | HYB 比值 | HYB 判定 | 更贴近 | 数据来源 |
|---|---|---|---|---|---|---|---|---|---|
| B200 TP8 conc=4 | 6.94 ms | 5.76 ms | 0.83× | **PASS** | 10.34 ms | 1.49× | **PASS** | EMP | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-b200-dynamo-sglang |
| B200 TP8 conc=16 | 9.93 ms | 11.79 ms | 1.19× | **PASS** | 15.17 ms | 1.53× | **PASS** | EMP | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-b200-dynamo-sglang |
| B200 TP8 conc=64 | 17.13 ms | 21.82 ms | 1.27× | **PASS** | 23.23 ms | 1.36× | **PASS** | EMP | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-b200-dynamo-sglang |
| B200 TP8EP8 conc=128 | 21.97 ms | 54.26 ms | 2.47× | **FAIL** | 55.15 ms | 2.51× | **FAIL** | EMP | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-b200-dynamo-sglang |
| B200 DP8EP8 dp-attn conc=1024 | 29.99 ms | 42.45 ms | 1.42× | **PASS** | 43.20 ms | 1.44× | **PASS** | EMP | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-b200-dynamo-sglang |
| GB200 TP4 conc=8 | 7.20 ms | 5.77 ms | 0.80× | **PASS** | 9.61 ms | 1.33× | **PASS** | EMP | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-gb200-dynamo-sglang |
| GB200 DP32EP32 conc=2048 | 17.76 ms | 31.12 ms | 1.75× | **PASS** | 31.82 ms | 1.79× | **PASS** | EMP | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-gb200-dynamo-sglang |
| GB300 TP4 conc=8 | 7.33 ms | 5.77 ms | 0.79× | **PASS** | 9.66 ms | 1.32× | **PASS** | EMP | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-gb300-dynamo-sglang |
| GB300 TP4 conc=64 | 12.14 ms | 19.46 ms | 1.60× | **PASS** | 16.00 ms | 1.32× | **PASS** | HYB | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-gb300-dynamo-sglang |
| GB300 DP32EP32 conc=2048 | 17.37 ms | 31.12 ms | 1.79× | **PASS** | 31.93 ms | 1.84× | **PASS** | EMP | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-gb300-dynamo-sglang |
| MI355X TP8 conc=1 | 7.90 ms | 4.19 ms | 0.53× | **PASS** | 4.19 ms | 0.53× | **PASS** | ≈ | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-mi355x-sglang-disagg |
| MI355X TP8 conc=8 | 10.10 ms | 7.59 ms | 0.75× | **PASS** | 7.59 ms | 0.75× | **PASS** | ≈ | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-mi355x-sglang-disagg |
| MI355X TP8 2worker conc=64 | 14.92 ms | 20.32 ms | 1.36× | **PASS** | 20.32 ms | 1.36× | **PASS** | ≈ | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-mi355x-sglang-disagg |
| MI355X DP8EP8 dp-attn conc=1024 | 99.28 ms | 62.80 ms | 0.63× | **PASS** | 62.80 ms | 0.63× | **PASS** | ≈ | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-mi355x-sglang-disagg |
