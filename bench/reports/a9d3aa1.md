# Bench accuracy report — commit a9d3aa1

- **Overall cases**: 151
- **Overall geomean ratio**: 0.685

## Per-dimension metrics

| Dim | Cases | MAPE | Geomean | P50 | P90 | PASS@±15% | PASS@±50% |
|---|---|---|---|---|---|---|---|
| D1 | 59 | 0.197 | 0.793 | 0.848 | 0.901 | 47.5% | 86.4% |
| D2 | 33 | 0.725 | 1.306 | 1.050 | 2.842 | 57.6% | 60.6% |
| D3 | 52 | 0.843 | 0.448 | 0.807 | 2.234 | 5.8% | 38.5% |
| D4 | 5 | 0.890 | 0.099 | 0.077 | 0.178 | 0.0% | 0.0% |
| D5 | 2 | 0.772 | 1.772 | 1.772 | 1.787 | 0.0% | 0.0% |

## Worst 10 cases (largest |ratio − 1|)

| Rank | Dim | Case | Measured | Simulated | Ratio |
|---|---|---|---|---|---|
| 1 | D2 | `gb200.all_reduce.12gpu.17gib.ring` | 196.720 | 1440.000 | 7.32× |
| 2 | D3 | `llama2-70b.h200.tp1.fp8.isl2048_osl128.b64` | 341.000 | 2476.764 | 7.26× |
| 3 | D2 | `gb200.all_reduce.12gpu.17gib.tree` | 234.430 | 1440.000 | 6.14× |
| 4 | D3 | `llama4-maverick.b200.tp8.fp8.c1024` | 1233.750 | 6285.310 | 5.09× |
| 5 | D3 | `llama4-maverick.h200.tp8.fp8.c1024` | 836.750 | 3824.458 | 4.57× |
| 6 | D2 | `gb200.all_reduce.24gpu.17gib.ring` | 393.660 | 1440.000 | 3.66× |
| 7 | D2 | `gb200.all_reduce.24gpu.17gib.tree` | 485.680 | 1440.000 | 2.96× |
| 8 | D3 | `llama2-70b.h200.tp1.fp8.isl128_osl128.b960` | 3803.000 | 9763.141 | 2.57× |
| 9 | D3 | `dsv3.b200.tp8ep8.nvfp4.isl8192_osl1024.c128` | 21.970 | 54.260 | 2.47× |
| 10 | D2 | `a100_sxm.all_reduce.8gpu.128mib` | 204.420 | 480.000 | 2.35× |
