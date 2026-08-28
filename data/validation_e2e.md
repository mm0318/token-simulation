# Part 2：端到端 decode 精度

**13/14 PASS**（|sim/meas| ∈ [0.5, 2.0]）  
后端：`sglang/simulation` &nbsp;|&nbsp; db_mode：`EMPIRICAL`

| 用例 | 实测 TPOT | 仿真 TPOT | 比值 | 实测 TPS/GPU | 仿真 TPS/GPU | 判定 | 数据来源 |
|---|---|---|---|---|---|---|---|
| B200 TP8 conc=4 | 6.94 ms | 5.76 ms | 0.83× | 400.7 | 86.7 | **PASS** | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-b200-dynamo-sglang |
| B200 TP8 conc=16 | 9.93 ms | 11.79 ms | 1.19× | 1097.1 | 169.7 | **PASS** | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-b200-dynamo-sglang |
| B200 TP8 conc=64 | 17.13 ms | 21.82 ms | 1.27× | 2413.3 | 366.6 | **PASS** | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-b200-dynamo-sglang |
| B200 TP8EP8 conc=128 | 21.97 ms | 54.26 ms | 2.47× | 3554.7 | 294.9 | **FAIL** | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-b200-dynamo-sglang |
| B200 DP8EP8 dp-attn conc=1024 | 29.99 ms | 42.45 ms | 1.42× | 5971.1 | 1507.7 | **PASS** | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-b200-dynamo-sglang |
| GB200 TP4 conc=8 | 7.20 ms | 5.77 ms | 0.80× | 459.5 | 86.7 | **PASS** | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-gb200-dynamo-sglang |
| GB200 DP32EP32 conc=2048 | 17.76 ms | 31.12 ms | 1.75× | 6325.0 | 2056.8 | **PASS** | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-gb200-dynamo-sglang |
| GB300 TP4 conc=8 | 7.33 ms | 5.77 ms | 0.79× | 457.8 | 86.7 | **PASS** | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-gb300-dynamo-sglang |
| GB300 TP4 conc=64 | 12.14 ms | 19.46 ms | 1.60× | 2093.7 | 205.6 | **PASS** | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-gb300-dynamo-sglang |
| GB300 DP32EP32 conc=2048 | 17.37 ms | 31.12 ms | 1.79× | 7120.6 | 2056.8 | **PASS** | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-gb300-dynamo-sglang |
| MI355X TP8 conc=1 | 7.90 ms | 4.19 ms | 0.53× | 66.8 | 29.9 | **PASS** | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-mi355x-sglang-disagg |
| MI355X TP8 conc=8 | 10.10 ms | 7.59 ms | 0.75× | 405.8 | 131.7 | **PASS** | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-mi355x-sglang-disagg |
| MI355X TP8 2worker conc=64 | 14.92 ms | 20.32 ms | 1.36× | 1382.3 | 196.9 | **PASS** | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-mi355x-sglang-disagg |
| MI355X DP8EP8 dp-attn conc=1024 | 99.28 ms | 62.80 ms | 0.63× | 3632.0 | 2038.1 | **PASS** | SemiAnalysis InferenceX (2026-04-19 snapshot, MTP=off) entry_name=dsr1-fp4-mi355x-sglang-disagg |
