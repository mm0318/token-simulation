# Part 1：带宽 / 通信精度

**20/20 PASS**（|sim/meas| ∈ [0.5, 2.0]）  
后端：`sglang/simulation`（Part 1 始终用纯仿真）

| 系统 | 卡数 | 算子 | 实测 (GB/s) | 仿真 EMP | 比值 | 仿真 SOL | 判定 | 数据来源 |
|---|---|---|---|---|---|---|---|---|
| ascend_950pr | 4 | all_reduce | 120.00 | 112.50 | 0.94× | 150.00 | **PASS** | data/950PR测试报告汇报.md L269 |
| ascend_950pr | 4 | alltoall | 132.00 | 112.50 | 0.85× | 150.00 | **PASS** | data/950PR测试报告汇报.md L271 |
| ascend_950pr | 4 | all_gather | 133.20 | 127.50 | 0.96× | 150.00 | **PASS** | data/950PR测试报告汇报.md L273 |
| ascend_950pr | 4 | reduce_scatter | 118.20 | 120.00 | 1.02× | 150.00 | **PASS** | data/950PR测试报告汇报.md L275 |
| mi355x | 2 | all_reduce | 59.13 | 57.59 | 0.97× | 76.79 | **PASS** | data/AMD MI355X 性能测试报告.md L95 |
| mi355x | 4 | all_reduce | 170.53 | 172.77 | 1.01× | 230.36 | **PASS** | data/AMD MI355X 性能测试报告.md L96 |
| mi355x | 8 | all_reduce | 407.13 | 403.12 | 0.99× | 537.50 | **PASS** | data/AMD MI355X 性能测试报告.md L97 |
| mi355x | 2 | alltoall | 59.24 | 57.59 | 0.97× | 76.79 | **PASS** | data/AMD MI355X 性能测试报告.md L98 |
| mi355x | 4 | alltoall | 162.52 | 172.77 | 1.06× | 230.36 | **PASS** | data/AMD MI355X 性能测试报告.md L99 |
| mi355x | 8 | alltoall | 362.22 | 403.12 | 1.11× | 537.50 | **PASS** | data/AMD MI355X 性能测试报告.md L100 |
| b300_sxm | 2 | all_reduce | 635.20 | 720.00 | 1.13× | 900.00 | **PASS** | data/AMD MI355X 性能测试报告.md L95 (B300 col) |
| b300_sxm | 4 | all_reduce | 686.03 | 720.00 | 1.05× | 900.00 | **PASS** | data/AMD MI355X 性能测试报告.md L96 (B300 col) |
| b300_sxm | 8 | all_reduce | 833.40 | 720.00 | 0.86× | 900.00 | **PASS** | data/AMD MI355X 性能测试报告.md L97 (B300 col) |
| b300_sxm | 2 | alltoall | 448.81 | 630.00 | 1.40× | 900.00 | **PASS** | data/AMD MI355X 性能测试报告.md L98 (B300 col) |
| b300_sxm | 4 | alltoall | 675.83 | 630.00 | 0.93× | 900.00 | **PASS** | data/AMD MI355X 性能测试报告.md L99 (B300 col) |
| b300_sxm | 8 | alltoall | 675.20 | 630.00 | 0.93× | 900.00 | **PASS** | data/AMD MI355X 性能测试报告.md L100 (B300 col) |
| rtx_pro_5000 | 8 | all_reduce | 38.40 | 38.40 | 1.00× | 48.00 | **PASS** | data/RTX PRO 5000测试报告.md L458 (max col) |
| rtx_pro_5000 | 8 | alltoall | 26.50 | 26.40 | 1.00× | 48.00 | **PASS** | data/RTX PRO 5000测试报告.md L458 (max col) |
| rtx_pro_5000 | 8 | all_gather | 29.00 | 28.80 | 0.99× | 48.00 | **PASS** | data/RTX PRO 5000测试报告.md L458 (max col) |
| rtx_pro_5000 | 8 | reduce_scatter | 20.30 | 21.60 | 1.06× | 48.00 | **PASS** | data/RTX PRO 5000测试报告.md L458 (max col) |
