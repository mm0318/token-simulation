# Bench accuracy report — commit 19c84ab

- **Overall cases**: 134
- **Overall geomean ratio**: 0.831

## Per-dimension metrics

| Dim | Cases | MAPE | Geomean | P50 | P90 | PASS@±15% | PASS@±50% |
|---|---|---|---|---|---|---|---|
| D1 | 59 | 0.197 | 0.793 | 0.848 | 0.901 | 47.5% | 86.4% |
| D2 | 33 | 0.725 | 1.306 | 1.050 | 2.842 | 57.6% | 60.6% |
| D3 | 35 | 0.443 | 0.762 | 0.831 | 1.551 | 8.6% | 57.1% |
| D4 | 5 | 0.890 | 0.099 | 0.077 | 0.178 | 0.0% | 0.0% |
| D5 | 2 | 0.772 | 1.772 | 1.772 | 1.787 | 0.0% | 0.0% |

## Worst 10 cases (largest |ratio − 1|)

| Rank | Dim | Case | Measured | Simulated | Ratio |
|---|---|---|---|---|---|
| 1 | D2 | `gb200.all_reduce.12gpu.17gib.ring` | 196.720 | 1440.000 | 7.32× |
| 2 | D2 | `gb200.all_reduce.12gpu.17gib.tree` | 234.430 | 1440.000 | 6.14× |
| 3 | D2 | `gb200.all_reduce.24gpu.17gib.ring` | 393.660 | 1440.000 | 3.66× |
| 4 | D2 | `gb200.all_reduce.24gpu.17gib.tree` | 485.680 | 1440.000 | 2.96× |
| 5 | D3 | `dsv3.b200.tp8ep8.nvfp4.isl8192_osl1024.c128` | 21.970 | 54.260 | 2.47× |
| 6 | D2 | `a100_sxm.all_reduce.8gpu.128mib` | 204.420 | 480.000 | 2.35× |
| 7 | D2 | `a100_sxm.all_reduce.8gpu.512mib` | 225.540 | 480.000 | 2.13× |
| 8 | D3 | `qwen3-235b.h100.tp8.fp8.vllm` | 169.520 | 5.641 | 0.03× |
| 9 | D4 | `dsv3.gb300.dp32ep32.nvfp4.decode.sla18ms` | 7120.600 | 485.371 | 0.07× |
| 10 | D4 | `dsv3.b200.tp8.nvfp4.decode.sla18ms` | 2413.300 | 169.653 | 0.07× |
